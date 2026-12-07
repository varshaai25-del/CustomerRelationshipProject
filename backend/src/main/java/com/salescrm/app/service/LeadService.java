package com.salescrm.app.service;

import com.salescrm.app.dto.LeadRequest;
import com.salescrm.app.entity.Company;
import com.salescrm.app.entity.Contact;
import com.salescrm.app.entity.Lead;
import com.salescrm.app.entity.LeadRating;
import com.salescrm.app.entity.LeadStatus;
import com.salescrm.app.exception.ApiException;
import com.salescrm.app.repository.ActivityRepository;
import com.salescrm.app.repository.CompanyRepository;
import com.salescrm.app.repository.ContactRepository;
import com.salescrm.app.repository.LeadRepository;
import com.salescrm.app.repository.OpportunityRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.Map;
import java.util.Set;

@Service
@Transactional
public class LeadService {

    /**
     * Allowed lead status transitions:
     * NEW -> CONTACTED -> QUALIFIED -> CONVERTED / LOST.
     * CONVERTED and LOST are terminal.
     */
    private static final Map<LeadStatus, Set<LeadStatus>> ALLOWED_TRANSITIONS = Map.of(
            LeadStatus.NEW, Set.of(LeadStatus.CONTACTED),
            LeadStatus.CONTACTED, Set.of(LeadStatus.QUALIFIED),
            LeadStatus.QUALIFIED, Set.of(LeadStatus.CONVERTED, LeadStatus.LOST),
            LeadStatus.CONVERTED, Set.of(),
            LeadStatus.LOST, Set.of()
    );

    private final LeadRepository leadRepository;
    private final CompanyRepository companyRepository;
    private final ContactRepository contactRepository;
    private final ActivityRepository activityRepository;
    private final OpportunityRepository opportunityRepository;

    public LeadService(LeadRepository leadRepository,
                       CompanyRepository companyRepository,
                       ContactRepository contactRepository,
                       ActivityRepository activityRepository,
                       OpportunityRepository opportunityRepository) {
        this.leadRepository = leadRepository;
        this.companyRepository = companyRepository;
        this.contactRepository = contactRepository;
        this.activityRepository = activityRepository;
        this.opportunityRepository = opportunityRepository;
    }

    @Transactional(readOnly = true)
    public Page<Lead> list(String search, int page, int size, String status) {
        Pageable pageable = PageRequest.of(page, size);
        LeadStatus leadStatus = parseStatus(status);
        boolean hasSearch = search != null && !search.isBlank();
        if (hasSearch && leadStatus != null) {
            // Search first, then filter by status in memory is not possible on a
            // page; fall back to the search query and let the UI filter.
            return leadRepository.search(search.trim(), pageable);
        }
        if (hasSearch) {
            return leadRepository.search(search.trim(), pageable);
        }
        if (leadStatus != null) {
            return leadRepository.findByLeadStatus(leadStatus, pageable);
        }
        return leadRepository.findAll(pageable);
    }

    @Transactional(readOnly = true)
    public Lead getById(Long id) {
        return leadRepository.findById(id)
                .orElseThrow(() -> ApiException.notFound("Lead not found with id: " + id));
    }

    public Lead create(LeadRequest request) {
        Company company = companyRepository.findById(request.getCompanyId())
                .orElseThrow(() -> ApiException.notFound(
                        "Company not found with id: " + request.getCompanyId()));
        Contact contact = resolveContact(request.getContactId(), company);
        Lead lead = new Lead();
        lead.setLeadSource(request.getLeadSource());
        lead.setCompany(company);
        lead.setContact(contact);
        lead.setAssignedTo(request.getAssignedTo());
        lead.setCreatedDate(request.getCreatedDate() == null
                ? LocalDate.now() : request.getCreatedDate());
        // A new lead always starts as NEW.
        lead.setStatus(LeadStatus.NEW);
        lead.setRating(request.getRating() == null ? LeadRating.WARM : request.getRating());
        lead.setNotes(request.getNotes());
        return leadRepository.save(lead);
    }

    public Lead update(Long id, LeadRequest request) {
        Lead lead = getById(id);
        Company company = lead.getCompany();
        if (!company.getCompanyId().equals(request.getCompanyId())) {
            company = companyRepository.findById(request.getCompanyId())
                    .orElseThrow(() -> ApiException.notFound(
                            "Company not found with id: " + request.getCompanyId()));
        }
        Contact contact = resolveContact(request.getContactId(), company);
        lead.setLeadSource(request.getLeadSource());
        lead.setCompany(company);
        lead.setContact(contact);
        lead.setAssignedTo(request.getAssignedTo());
        if (request.getCreatedDate() != null) {
            lead.setCreatedDate(request.getCreatedDate());
        }
        if (request.getStatus() != null) {
            validateTransition(lead.getStatus(), request.getStatus());
            lead.setStatus(request.getStatus());
        }
        if (request.getRating() != null) {
            lead.setRating(request.getRating());
        }
        lead.setNotes(request.getNotes());
        return leadRepository.save(lead);
    }

    public Lead updateStatus(Long id, LeadStatus nextStatus) {
        Lead lead = getById(id);
        validateTransition(lead.getStatus(), nextStatus);
        lead.setStatus(nextStatus);
        return leadRepository.save(lead);
    }

    public void delete(Long id) {
        Lead lead = getById(id);
        if (activityRepository.existsByLeadLeadId(id)
                || opportunityRepository.existsByLeadLeadId(id)) {
            throw ApiException.badRequest(
                    "Cannot delete lead " + lead.getLeadId()
                            + " because activities or opportunities exist for this lead. "
                            + "Mark the lead LOST instead and retain history.");
        }
        leadRepository.delete(lead);
    }

    private Contact resolveContact(Long contactId, Company company) {
        if (contactId == null) {
            return null;
        }
        Contact contact = contactRepository.findById(contactId)
                .orElseThrow(() -> ApiException.notFound(
                        "Contact not found with id: " + contactId));
        if (!contact.getCompany().getCompanyId().equals(company.getCompanyId())) {
            throw ApiException.badRequest(
                    "Contact " + contact.getFirstName() + " " + contact.getLastName()
                            + " does not belong to company " + company.getCompanyName() + ".");
        }
        return contact;
    }

    private void validateTransition(LeadStatus from, LeadStatus to) {
        if (from == to) {
            return;
        }
        if (!ALLOWED_TRANSITIONS.getOrDefault(from, Set.of()).contains(to)) {
            throw ApiException.badRequest(
                    "Lead status cannot change from " + from + " to " + to + ".");
        }
    }

    private LeadStatus parseStatus(String status) {
        if (status == null || status.isBlank()) {
            return null;
        }
        try {
            return LeadStatus.valueOf(status.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw ApiException.badRequest("Unknown lead status: " + status);
        }
    }
}
