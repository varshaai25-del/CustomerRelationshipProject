package com.salescrm.app.dto;

import jakarta.validation.constraints.*;
import com.salescrm.app.entity.LeadRating;
import com.salescrm.app.entity.LeadStatus;

import java.math.BigDecimal;
import java.time.LocalDate;

public class LeadRequest {

    @NotBlank(message = "leadSource is required")
    private String leadSource;

    @NotNull(message = "companyId is required")
    private Long companyId;

    private Long contactId;

    @NotBlank(message = "assignedTo is required")
    private String assignedTo;

    private LocalDate createdDate;

    private LeadStatus status;

    private LeadRating rating;

    private String notes;

    public String getLeadSource() {
        return leadSource;
    }

    public void setLeadSource(String leadSource) {
        this.leadSource = leadSource;
    }

    public Long getCompanyId() {
        return companyId;
    }

    public void setCompanyId(Long companyId) {
        this.companyId = companyId;
    }

    public Long getContactId() {
        return contactId;
    }

    public void setContactId(Long contactId) {
        this.contactId = contactId;
    }

    public String getAssignedTo() {
        return assignedTo;
    }

    public void setAssignedTo(String assignedTo) {
        this.assignedTo = assignedTo;
    }

    public LocalDate getCreatedDate() {
        return createdDate;
    }

    public void setCreatedDate(LocalDate createdDate) {
        this.createdDate = createdDate;
    }

    public LeadStatus getStatus() {
        return status;
    }

    public void setStatus(LeadStatus status) {
        this.status = status;
    }

    public LeadRating getRating() {
        return rating;
    }

    public void setRating(LeadRating rating) {
        this.rating = rating;
    }

    public String getNotes() {
        return notes;
    }

    public void setNotes(String notes) {
        this.notes = notes;
    }

}
