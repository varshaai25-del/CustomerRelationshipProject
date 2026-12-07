package com.salescrm.app.dto;

import jakarta.validation.constraints.*;
import com.salescrm.app.entity.CompanyStatus;

import java.math.BigDecimal;
import java.time.LocalDate;

public class CompanyRequest {

    @NotBlank(message = "companyName is required")
    private String companyName;

    @NotBlank(message = "industry is required")
    private String industry;

    private String website;

    @NotBlank(message = "city is required")
    private String city;

    @NotBlank(message = "phone is required")
    @Pattern(regexp = "^[0-9]{10}$", message = "phone must be a 10-digit number")
    private String phone;

    private CompanyStatus status;

    public String getCompanyName() {
        return companyName;
    }

    public void setCompanyName(String companyName) {
        this.companyName = companyName;
    }

    public String getIndustry() {
        return industry;
    }

    public void setIndustry(String industry) {
        this.industry = industry;
    }

    public String getWebsite() {
        return website;
    }

    public void setWebsite(String website) {
        this.website = website;
    }

    public String getCity() {
        return city;
    }

    public void setCity(String city) {
        this.city = city;
    }

    public String getPhone() {
        return phone;
    }

    public void setPhone(String phone) {
        this.phone = phone;
    }

    public CompanyStatus getStatus() {
        return status;
    }

    public void setStatus(CompanyStatus status) {
        this.status = status;
    }

}
