package com.salescrm.app.service;

import com.salescrm.app.dto.OpportunityRequest;
import com.salescrm.app.entity.Lead;
import com.salescrm.app.entity.LeadStatus;
import com.salescrm.app.entity.Opportunity;
import com.salescrm.app.entity.OpportunityStage;
import com.salescrm.app.exception.ApiException;
import com.salescrm.app.repository.LeadRepository;
import com.salescrm.app.repository.OpportunityRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;

@Service
@Transactional
public class OpportunityService {

    private final OpportunityRepository opportunityRepository;
    private final LeadRepository leadRepository;

    public OpportunityService(OpportunityRepository opportunityRepository,
                              LeadRepository leadRepository) {
        this.opportunityRepository = opportunityRepository;
        this.leadRepository = leadRepository;
    }

    @Transactional(readOnly = true)
    public Page<Opportunity> list(String search, int page, int size, String stage) {
        Pageable pageable = PageRequest.of(page, size);
        OpportunityStage opportunityStage = parseStage(stage);
        boolean hasSearch = search != null && !search.isBlank();
        if (hasSearch) {
            return opportunityRepository.search(search.trim(), pageable);
        }
        if (opportunityStage != null) {
            return opportunityRepository.findByStage(opportunityStage, pageable);
        }
        return opportunityRepository.findAll(pageable);
    }

    @Transactional(readOnly = true)
    public Opportunity getById(Long id) {
        return opportunityRepository.findById(id)
                .orElseThrow(() -> ApiException.notFound("Opportunity not found with id: " + id));
    }

    public Opportunity create(OpportunityRequest request) {
        if (request.getEstimatedValue() == null
                || request.getEstimatedValue().compareTo(BigDecimal.ZERO) <= 0) {
            throw ApiException.badRequest(
                    "estimatedValue must be greater than zero.");
        }
        Lead lead = leadRepository.findById(request.getLeadId())
                .orElseThrow(() -> ApiException.notFound(
                        "Lead not found with id: " + request.getLeadId()));
        if (lead.getStatus() != LeadStatus.QUALIFIED
                && lead.getStatus() != LeadStatus.CONVERTED) {
            throw ApiException.badRequest(
                    "An opportunity can only be created from a QUALIFIED or CONVERTED lead. "
                            + "Lead " + lead.getLeadId() + " is " + lead.getStatus() + ".");
        }
        Opportunity opportunity = new Opportunity();
        opportunity.setLead(lead);
        apply(request, opportunity);
        if (opportunity.getStage() == null) {
            opportunity.setStage(OpportunityStage.PROSPECTING);
        }
        return opportunityRepository.save(opportunity);
    }

    public Opportunity update(Long id, OpportunityRequest request) {
        if (request.getEstimatedValue() == null
                || request.getEstimatedValue().compareTo(BigDecimal.ZERO) <= 0) {
            throw ApiException.badRequest(
                    "estimatedValue must be greater than zero.");
        }
        Opportunity opportunity = getById(id);
        if (!opportunity.getLead().getLeadId().equals(request.getLeadId())) {
            Lead lead = leadRepository.findById(request.getLeadId())
                    .orElseThrow(() -> ApiException.notFound(
                            "Lead not found with id: " + request.getLeadId()));
            opportunity.setLead(lead);
        }
        apply(request, opportunity);
        return opportunityRepository.save(opportunity);
    }

    public void delete(Long id) {
        Opportunity opportunity = getById(id);
        opportunityRepository.delete(opportunity);
    }

    private void apply(OpportunityRequest request, Opportunity opportunity) {
        opportunity.setOpportunityName(request.getOpportunityName());
        opportunity.setEstimatedValue(request.getEstimatedValue());
        opportunity.setExpectedCloseDate(request.getExpectedCloseDate());
        if (request.getStage() != null) {
            opportunity.setStage(request.getStage());
        }
        opportunity.setProbability(request.getProbability());
    }

    private OpportunityStage parseStage(String stage) {
        if (stage == null || stage.isBlank()) {
            return null;
        }
        try {
            return OpportunityStage.valueOf(stage.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw ApiException.badRequest("Unknown opportunity stage: " + stage);
        }
    }
}
