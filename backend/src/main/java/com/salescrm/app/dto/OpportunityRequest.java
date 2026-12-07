package com.salescrm.app.dto;

import jakarta.validation.constraints.*;
import com.salescrm.app.entity.OpportunityStage;

import java.math.BigDecimal;
import java.time.LocalDate;

public class OpportunityRequest {

    @NotNull(message = "leadId is required")
    private Long leadId;

    @NotBlank(message = "opportunityName is required")
    private String opportunityName;

    @NotNull(message = "estimatedValue is required")
    @Positive(message = "estimatedValue must be greater than zero")
    private BigDecimal estimatedValue;

    @NotNull(message = "expectedCloseDate is required")
    private LocalDate expectedCloseDate;

    private OpportunityStage stage;

    @NotNull(message = "probability is required")
    @Min(value = 0, message = "probability must be between 0 and 100")
    @Max(value = 100, message = "probability must be between 0 and 100")
    private Integer probability;

    public Long getLeadId() {
        return leadId;
    }

    public void setLeadId(Long leadId) {
        this.leadId = leadId;
    }

    public String getOpportunityName() {
        return opportunityName;
    }

    public void setOpportunityName(String opportunityName) {
        this.opportunityName = opportunityName;
    }

    public BigDecimal getEstimatedValue() {
        return estimatedValue;
    }

    public void setEstimatedValue(BigDecimal estimatedValue) {
        this.estimatedValue = estimatedValue;
    }

    public LocalDate getExpectedCloseDate() {
        return expectedCloseDate;
    }

    public void setExpectedCloseDate(LocalDate expectedCloseDate) {
        this.expectedCloseDate = expectedCloseDate;
    }

    public OpportunityStage getStage() {
        return stage;
    }

    public void setStage(OpportunityStage stage) {
        this.stage = stage;
    }

    public Integer getProbability() {
        return probability;
    }

    public void setProbability(Integer probability) {
        this.probability = probability;
    }

}
