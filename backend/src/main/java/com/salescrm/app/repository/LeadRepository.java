package com.salescrm.app.repository;

import com.salescrm.app.entity.Lead;
import com.salescrm.app.entity.LeadStatus;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface LeadRepository extends JpaRepository<Lead, Long> {

    boolean existsByCompanyCompanyId(Long companyId);

    boolean existsByContactContactId(Long contactId);

    Page<Lead> findByLeadStatus(LeadStatus status, Pageable pageable);

    @Query("SELECT lead FROM Lead lead WHERE "
            + "LOWER(lead.leadSource) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(lead.assignedTo) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(lead.notes) LIKE LOWER(CONCAT('%', :search, '%'))")
    Page<Lead> search(@Param("search") String search, Pageable pageable);
}
