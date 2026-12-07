package com.salescrm.app.repository;

import com.salescrm.app.entity.Activity;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface ActivityRepository extends JpaRepository<Activity, Long> {

    boolean existsByLeadLeadId(Long leadId);

    @Query("SELECT activity FROM Activity activity WHERE "
            + "LOWER(activity.subject) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(activity.outcome) LIKE LOWER(CONCAT('%', :search, '%'))")
    Page<Activity> search(@Param("search") String search, Pageable pageable);
}
