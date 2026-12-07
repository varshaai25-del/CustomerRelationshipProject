package com.salescrm.app.service;

import com.salescrm.app.dto.CompanyRequest;
import com.salescrm.app.entity.Company;
import com.salescrm.app.entity.CompanyStatus;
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
public class CompanyService {

    private final CompanyRepository companyRepository;
    private final ContactRepository contactRepository;
    private final LeadRepository leadRepository;

    public CompanyService(CompanyRepository companyRepository,
                          ContactRepository contactRepository,
                          LeadRepository leadRepository) {
        this.companyRepository = companyRepository;
        this.contactRepository = contactRepository;
        this.leadRepository = leadRepository;
    }

    @Transactional(readOnly = true)
    public Page<Company> list(String search, int page, int size) {
        Pageable pageable = PageRequest.of(page, size);
        if (search != null && !search.isBlank()) {
            return companyRepository.search(search.trim(), pageable);
        }
        return companyRepository.findAll(pageable);
    }

    @Transactional(readOnly = true)
    public Company getById(Long id) {
        return companyRepository.findById(id)
                .orElseThrow(() -> ApiException.notFound("Company not found with id: " + id));
    }

    public Company create(CompanyRequest request) {
        if (companyRepository.existsByCompanyName(request.getCompanyName())) {
            throw ApiException.conflict(
                    "Company name already exists: " + request.getCompanyName());
        }
        if (request.getWebsite() != null && !request.getWebsite().isBlank()
                && companyRepository.existsByWebsite(request.getWebsite())) {
            throw ApiException.conflict(
                    "Company website already exists: " + request.getWebsite());
        }
        if (companyRepository.existsByPhone(request.getPhone())) {
            throw ApiException.conflict(
                    "Company phone already exists: " + request.getPhone());
        }
        Company company = new Company();
        apply(request, company);
        if (company.getStatus() == null) {
            company.setStatus(CompanyStatus.ACTIVE);
        }
        return companyRepository.save(company);
    }

    public Company update(Long id, CompanyRequest request) {
        Company company = getById(id);
        if (!company.getCompanyName().equals(request.getCompanyName())
                && companyRepository.existsByCompanyName(request.getCompanyName())) {
            throw ApiException.conflict(
                    "Company name already exists: " + request.getCompanyName());
        }
        if (request.getWebsite() != null && !request.getWebsite().isBlank()
                && !request.getWebsite().equals(company.getWebsite())
                && companyRepository.existsByWebsite(request.getWebsite())) {
            throw ApiException.conflict(
                    "Company website already exists: " + request.getWebsite());
        }
        if (!company.getPhone().equals(request.getPhone())
                && companyRepository.existsByPhone(request.getPhone())) {
            throw ApiException.conflict(
                    "Company phone already exists: " + request.getPhone());
        }
        apply(request, company);
        return companyRepository.save(company);
    }

    public void delete(Long id) {
        Company company = getById(id);
        if (contactRepository.existsByCompanyCompanyId(id)
                || leadRepository.existsByCompanyCompanyId(id)) {
            throw ApiException.badRequest(
                    "Cannot delete company " + company.getCompanyName()
                            + " because contacts or leads exist for this company. "
                            + "Deactivate the company (status INACTIVE) instead and retain history.");
        }
        companyRepository.delete(company);
    }

    private void apply(CompanyRequest request, Company company) {
        company.setCompanyName(request.getCompanyName());
        company.setIndustry(request.getIndustry());
        company.setWebsite(request.getWebsite());
        company.setCity(request.getCity());
        company.setPhone(request.getPhone());
        if (request.getStatus() != null) {
            company.setStatus(request.getStatus());
        }
    }
}
