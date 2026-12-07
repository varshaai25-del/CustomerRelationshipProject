package com.salescrm.app.service;

import com.salescrm.app.dto.ContactRequest;
import com.salescrm.app.entity.Company;
import com.salescrm.app.entity.Contact;
import com.salescrm.app.exception.ApiException;
import com.salescrm.app.repository.CompanyRepository;
import com.salescrm.app.repository.ContactRepository;
import com.salescrm.app.repository.LeadRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional
public class ContactService {

    private final ContactRepository contactRepository;
    private final CompanyRepository companyRepository;
    private final LeadRepository leadRepository;

    public ContactService(ContactRepository contactRepository,
                          CompanyRepository companyRepository,
                          LeadRepository leadRepository) {
        this.contactRepository = contactRepository;
        this.companyRepository = companyRepository;
        this.leadRepository = leadRepository;
    }

    @Transactional(readOnly = true)
    public Page<Contact> list(String search, int page, int size) {
        Pageable pageable = PageRequest.of(page, size);
        if (search != null && !search.isBlank()) {
            return contactRepository.search(search.trim(), pageable);
        }
        return contactRepository.findAll(pageable);
    }

    @Transactional(readOnly = true)
    public Contact getById(Long id) {
        return contactRepository.findById(id)
                .orElseThrow(() -> ApiException.notFound("Contact not found with id: " + id));
    }

    public Contact create(ContactRequest request) {
        if (contactRepository.existsByEmail(request.getEmail())) {
            throw ApiException.conflict(
                    "Contact email already exists: " + request.getEmail());
        }
        if (contactRepository.existsByPhone(request.getPhone())) {
            throw ApiException.conflict(
                    "Contact phone already exists: " + request.getPhone());
        }
        Company company = companyRepository.findById(request.getCompanyId())
                .orElseThrow(() -> ApiException.notFound(
                        "Company not found with id: " + request.getCompanyId()));
        Contact contact = new Contact();
        contact.setCompany(company);
        apply(request, contact);
        return contactRepository.save(contact);
    }

    public Contact update(Long id, ContactRequest request) {
        Contact contact = getById(id);
        if (!contact.getEmail().equals(request.getEmail())
                && contactRepository.existsByEmail(request.getEmail())) {
            throw ApiException.conflict(
                    "Contact email already exists: " + request.getEmail());
        }
        if (!contact.getPhone().equals(request.getPhone())
                && contactRepository.existsByPhone(request.getPhone())) {
            throw ApiException.conflict(
                    "Contact phone already exists: " + request.getPhone());
        }
        if (!contact.getCompany().getCompanyId().equals(request.getCompanyId())) {
            Company company = companyRepository.findById(request.getCompanyId())
                    .orElseThrow(() -> ApiException.notFound(
                            "Company not found with id: " + request.getCompanyId()));
            contact.setCompany(company);
        }
        apply(request, contact);
        return contactRepository.save(contact);
    }

    public void delete(Long id) {
        Contact contact = getById(id);
        if (leadRepository.existsByContactContactId(id)) {
            throw ApiException.badRequest(
                    "Cannot delete contact " + contact.getFirstName() + " " + contact.getLastName()
                            + " because leads exist for this contact. "
                            + "Keep the contact so the lead history is retained.");
        }
        contactRepository.delete(contact);
    }

    private void apply(ContactRequest request, Contact contact) {
        contact.setFirstName(request.getFirstName());
        contact.setLastName(request.getLastName());
        contact.setDesignation(request.getDesignation());
        contact.setEmail(request.getEmail());
        contact.setPhone(request.getPhone());
    }
}
