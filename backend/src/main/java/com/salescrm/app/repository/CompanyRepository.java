package com.salescrm.app.repository;

import com.salescrm.app.entity.Company;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface CompanyRepository extends JpaRepository<Company, Long> {

    boolean existsByCompanyName(String companyName);

    boolean existsByWebsite(String website);

    boolean existsByPhone(String phone);

    @Query("SELECT company FROM Company company WHERE "
            + "LOWER(company.companyName) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(company.website) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(company.city) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(company.phone) LIKE LOWER(CONCAT('%', :search, '%'))")
    Page<Company> search(@Param("search") String search, Pageable pageable);
}
