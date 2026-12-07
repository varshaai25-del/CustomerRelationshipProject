package com.salescrm.app.repository;

import com.salescrm.app.entity.Opportunity;
import com.salescrm.app.entity.OpportunityStage;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface OpportunityRepository extends JpaRepository<Opportunity, Long> {

    boolean existsByLeadLeadId(Long leadId);

    Page<Opportunity> findByStage(OpportunityStage stage, Pageable pageable);

    @Query("SELECT opportunity FROM Opportunity opportunity WHERE "
            + "LOWER(opportunity.opportunityName) LIKE LOWER(CONCAT('%', :search, '%'))")
    Page<Opportunity> search(@Param("search") String search, Pageable pageable);
}
