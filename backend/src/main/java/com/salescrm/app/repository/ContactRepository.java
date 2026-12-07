package com.salescrm.app.repository;

import com.salescrm.app.entity.Contact;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface ContactRepository extends JpaRepository<Contact, Long> {

    boolean existsByEmail(String email);

    boolean existsByPhone(String phone);

    boolean existsByCompanyCompanyId(Long companyId);

    @Query("SELECT contact FROM Contact contact WHERE "
            + "LOWER(contact.firstName) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(contact.lastName) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(contact.email) LIKE LOWER(CONCAT('%', :search, '%')) OR LOWER(contact.designation) LIKE LOWER(CONCAT('%', :search, '%'))")
    Page<Contact> search(@Param("search") String search, Pageable pageable);
}
