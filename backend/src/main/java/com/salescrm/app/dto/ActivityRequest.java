package com.salescrm.app.dto;

import jakarta.validation.constraints.*;
import com.salescrm.app.entity.ActivityType;

import java.math.BigDecimal;
import java.time.LocalDate;

public class ActivityRequest {

    @NotNull(message = "leadId is required")
    private Long leadId;

    @NotNull(message = "activityType is required")
    private ActivityType activityType;

    @NotBlank(message = "subject is required")
    private String subject;

    @NotNull(message = "dueDate is required")
    private LocalDate dueDate;

    private LocalDate completedDate;

    private String outcome;

    private String notes;

    public Long getLeadId() {
        return leadId;
    }

    public void setLeadId(Long leadId) {
        this.leadId = leadId;
    }

    public ActivityType getActivityType() {
        return activityType;
    }

    public void setActivityType(ActivityType activityType) {
        this.activityType = activityType;
    }

    public String getSubject() {
        return subject;
    }

    public void setSubject(String subject) {
        this.subject = subject;
    }

    public LocalDate getDueDate() {
        return dueDate;
    }

    public void setDueDate(LocalDate dueDate) {
        this.dueDate = dueDate;
    }

    public LocalDate getCompletedDate() {
        return completedDate;
    }

    public void setCompletedDate(LocalDate completedDate) {
        this.completedDate = completedDate;
    }

    public String getOutcome() {
        return outcome;
    }

    public void setOutcome(String outcome) {
        this.outcome = outcome;
    }

    public String getNotes() {
        return notes;
    }

    public void setNotes(String notes) {
        this.notes = notes;
    }

}
