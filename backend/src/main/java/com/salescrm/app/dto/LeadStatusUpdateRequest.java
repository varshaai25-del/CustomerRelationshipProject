package com.salescrm.app.dto;

import jakarta.validation.constraints.*;
import com.salescrm.app.entity.LeadStatus;

import java.math.BigDecimal;
import java.time.LocalDate;

public class LeadStatusUpdateRequest {

    @NotNull(message = "status is required")
    private LeadStatus status;

    public LeadStatus getStatus() {
        return status;
    }

    public void setStatus(LeadStatus status) {
        this.status = status;
    }

}
