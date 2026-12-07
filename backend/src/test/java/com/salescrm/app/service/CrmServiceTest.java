package com.salescrm.app.service;

import com.salescrm.app.dto.ActivityRequest;
import com.salescrm.app.dto.CompanyRequest;
import com.salescrm.app.dto.ContactRequest;
import com.salescrm.app.dto.LeadRequest;
import com.salescrm.app.dto.OpportunityRequest;
import com.salescrm.app.entity.Activity;
import com.salescrm.app.entity.ActivityType;
import com.salescrm.app.entity.Company;
import com.salescrm.app.entity.CompanyStatus;
import com.salescrm.app.entity.Contact;
import com.salescrm.app.entity.Lead;
import com.salescrm.app.entity.LeadRating;
import com.salescrm.app.entity.LeadStatus;
import com.salescrm.app.entity.Opportunity;
import com.salescrm.app.entity.OpportunityStage;
import com.salescrm.app.exception.ApiException;
import com.salescrm.app.repository.ActivityRepository;
import com.salescrm.app.repository.CompanyRepository;
import com.salescrm.app.repository.ContactRepository;
import com.salescrm.app.repository.LeadRepository;
import com.salescrm.app.repository.OpportunityRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.http.HttpStatus;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

/**
 * Unit tests for the CRM rules: referenced records must exist, lead status
 * flow, opportunity value and qualified-lead rules, activity completion
 * outcome, and the delete guards on company, contact and lead.
 */
@ExtendWith(MockitoExtension.class)
class CrmServiceTest {

    @Mock
    private CompanyRepository companyRepository;

    @Mock
    private ContactRepository contactRepository;

    @Mock
    private LeadRepository leadRepository;

    @Mock
    private ActivityRepository activityRepository;

    @Mock
    private OpportunityRepository opportunityRepository;

    private CompanyService companyService;
    private ContactService contactService;
    private LeadService leadService;
    private ActivityService activityService;
    private OpportunityService opportunityService;

    private Company company;
    private Contact contact;
    private Lead qualifiedLead;
    private Lead newLead;

    @BeforeEach
    void setUp() {
        companyService = new CompanyService(companyRepository, contactRepository, leadRepository);
        contactService = new ContactService(contactRepository, companyRepository, leadRepository);
        leadService = new LeadService(leadRepository, companyRepository, contactRepository,
                activityRepository, opportunityRepository);
        activityService = new ActivityService(activityRepository, leadRepository);
        opportunityService = new OpportunityService(opportunityRepository, leadRepository);

        company = new Company();
        company.setCompanyId(1L);
        company.setCompanyName("TechVista Solutions");
        company.setIndustry("IT Services");
        company.setWebsite("www.techvista.in");
        company.setCity("Bengaluru");
        company.setPhone("9845011101");
        company.setStatus(CompanyStatus.ACTIVE);

        contact = new Contact();
        contact.setContactId(1L);
        contact.setCompany(company);
        contact.setFirstName("Rahul");
        contact.setLastName("Sharma");
        contact.setDesignation("Sales Head");
        contact.setEmail("rahul.sharma@techvista.in");
        contact.setPhone("9845011102");

        qualifiedLead = new Lead();
        qualifiedLead.setLeadId(3L);
        qualifiedLead.setLeadSource("Trade Show");
        qualifiedLead.setCompany(company);
        qualifiedLead.setContact(contact);
        qualifiedLead.setAssignedTo("Arjun Mehta");
        qualifiedLead.setCreatedDate(LocalDate.of(2026, 11, 15));
        qualifiedLead.setStatus(LeadStatus.QUALIFIED);
        qualifiedLead.setRating(LeadRating.HOT);

        newLead = new Lead();
        newLead.setLeadId(1L);
        newLead.setLeadSource("Website");
        newLead.setCompany(company);
        newLead.setContact(contact);
        newLead.setAssignedTo("Arjun Mehta");
        newLead.setCreatedDate(LocalDate.of(2026, 11, 3));
        newLead.setStatus(LeadStatus.NEW);
        newLead.setRating(LeadRating.HOT);
    }

    // ---------------------------------------------------------- company
    @Test
    void createCompany_duplicateName_isConflict() {
        when(companyRepository.existsByCompanyName("TechVista Solutions")).thenReturn(true);
        CompanyRequest req = new CompanyRequest();
        req.setCompanyName("TechVista Solutions");
        req.setIndustry("IT Services");
        req.setCity("Bengaluru");
        req.setPhone("9845011101");
        ApiException ex = assertThrows(ApiException.class,
                () -> companyService.create(req));
        assertEquals(HttpStatus.CONFLICT, ex.getStatus());
        verify(companyRepository, never()).save(any());
    }

    @Test
    void deleteCompany_withContacts_isBlocked() {
        when(companyRepository.findById(1L)).thenReturn(Optional.of(company));
        when(contactRepository.existsByCompanyCompanyId(1L)).thenReturn(true);
        ApiException ex = assertThrows(ApiException.class,
                () -> companyService.delete(1L));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        assertTrue(ex.getMessage().contains("Deactivate"));
        verify(companyRepository, never()).delete(any());
    }

    // ---------------------------------------------------------- contact
    @Test
    void createContact_unknownCompany_isNotFound() {
        when(contactRepository.existsByEmail("x@example.com")).thenReturn(false);
        when(contactRepository.existsByPhone("9845000000")).thenReturn(false);
        when(companyRepository.findById(99L)).thenReturn(Optional.empty());
        ContactRequest req = new ContactRequest();
        req.setCompanyId(99L);
        req.setFirstName("Test");
        req.setLastName("User");
        req.setEmail("x@example.com");
        req.setPhone("9845000000");
        ApiException ex = assertThrows(ApiException.class,
                () -> contactService.create(req));
        assertEquals(HttpStatus.NOT_FOUND, ex.getStatus());
    }

    @Test
    void createContact_duplicateEmail_isConflict() {
        when(contactRepository.existsByEmail("rahul.sharma@techvista.in")).thenReturn(true);
        ContactRequest req = new ContactRequest();
        req.setCompanyId(1L);
        req.setFirstName("Rahul");
        req.setLastName("Sharma");
        req.setEmail("rahul.sharma@techvista.in");
        req.setPhone("9845000000");
        ApiException ex = assertThrows(ApiException.class,
                () -> contactService.create(req));
        assertEquals(HttpStatus.CONFLICT, ex.getStatus());
    }

    @Test
    void deleteContact_withLeads_isBlocked() {
        when(contactRepository.findById(1L)).thenReturn(Optional.of(contact));
        when(leadRepository.existsByContactContactId(1L)).thenReturn(true);
        ApiException ex = assertThrows(ApiException.class,
                () -> contactService.delete(1L));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        verify(contactRepository, never()).delete(any());
    }

    // ---------------------------------------------------------- lead
    @Test
    void createLead_newLeadAlwaysStartsNew() {
        when(companyRepository.findById(1L)).thenReturn(Optional.of(company));
        when(contactRepository.findById(1L)).thenReturn(Optional.of(contact));
        when(leadRepository.save(any(Lead.class))).thenAnswer(i -> i.getArgument(0));
        LeadRequest req = new LeadRequest();
        req.setLeadSource("Website");
        req.setCompanyId(1L);
        req.setContactId(1L);
        req.setAssignedTo("Arjun Mehta");
        req.setStatus(LeadStatus.CONVERTED);
        Lead saved = leadService.create(req);
        assertEquals(LeadStatus.NEW, saved.getStatus());
    }

    @Test
    void createLead_contactFromAnotherCompany_isRejected() {
        Company other = new Company();
        other.setCompanyId(2L);
        other.setCompanyName("GreenLeaf Foods");
        when(companyRepository.findById(2L)).thenReturn(Optional.of(other));
        when(contactRepository.findById(1L)).thenReturn(Optional.of(contact));
        LeadRequest req = new LeadRequest();
        req.setLeadSource("Website");
        req.setCompanyId(2L);
        req.setContactId(1L);
        req.setAssignedTo("Arjun Mehta");
        ApiException ex = assertThrows(ApiException.class,
                () -> leadService.create(req));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        assertTrue(ex.getMessage().contains("does not belong"));
    }

    @Test
    void updateLead_invalidTransition_isRejected() {
        when(leadRepository.findById(1L)).thenReturn(Optional.of(newLead));
        when(companyRepository.findById(1L)).thenReturn(Optional.of(company));
        when(contactRepository.findById(1L)).thenReturn(Optional.of(contact));
        LeadRequest req = new LeadRequest();
        req.setLeadSource("Website");
        req.setCompanyId(1L);
        req.setContactId(1L);
        req.setAssignedTo("Arjun Mehta");
        req.setStatus(LeadStatus.CONVERTED);
        ApiException ex = assertThrows(ApiException.class,
                () -> leadService.update(1L, req));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
    }

    @Test
    void updateLead_validTransition_isAllowed() {
        when(leadRepository.findById(1L)).thenReturn(Optional.of(newLead));
        when(companyRepository.findById(1L)).thenReturn(Optional.of(company));
        when(contactRepository.findById(1L)).thenReturn(Optional.of(contact));
        when(leadRepository.save(any(Lead.class))).thenAnswer(i -> i.getArgument(0));
        LeadRequest req = new LeadRequest();
        req.setLeadSource("Website");
        req.setCompanyId(1L);
        req.setContactId(1L);
        req.setAssignedTo("Arjun Mehta");
        req.setStatus(LeadStatus.CONTACTED);
        Lead saved = leadService.update(1L, req);
        assertEquals(LeadStatus.CONTACTED, saved.getStatus());
    }

    @Test
    void deleteLead_withActivities_isBlocked() {
        when(leadRepository.findById(3L)).thenReturn(Optional.of(qualifiedLead));
        when(activityRepository.existsByLeadLeadId(3L)).thenReturn(true);
        ApiException ex = assertThrows(ApiException.class,
                () -> leadService.delete(3L));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        assertTrue(ex.getMessage().contains("LOST"));
        verify(leadRepository, never()).delete(any());
    }

    // ---------------------------------------------------------- activity
    @Test
    void createActivity_completedWithoutOutcome_isRejected() {
        ActivityRequest req = new ActivityRequest();
        req.setLeadId(1L);
        req.setActivityType(ActivityType.CALL);
        req.setSubject("Introductory call");
        req.setDueDate(LocalDate.of(2026, 11, 5));
        req.setCompletedDate(LocalDate.of(2026, 11, 5));
        ApiException ex = assertThrows(ApiException.class,
                () -> activityService.create(req));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        verify(activityRepository, never()).save(any());
    }

    @Test
    void markCompleted_withoutOutcome_isRejected() {
        Activity activity = new Activity();
        activity.setActivityId(3L);
        activity.setLead(qualifiedLead);
        activity.setActivityType(ActivityType.CALL);
        activity.setSubject("Follow-up on budget approval");
        activity.setDueDate(LocalDate.of(2026, 11, 18));
        when(activityRepository.findById(3L)).thenReturn(Optional.of(activity));
        ApiException ex = assertThrows(ApiException.class,
                () -> activityService.markCompleted(3L, "  "));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
    }

    // ---------------------------------------------------------- opportunity
    @Test
    void createOpportunity_negativeValue_isRejected() {
        OpportunityRequest req = new OpportunityRequest();
        req.setLeadId(3L);
        req.setOpportunityName("Bad Deal");
        req.setEstimatedValue(new BigDecimal("-5000"));
        req.setExpectedCloseDate(LocalDate.of(2027, 1, 15));
        req.setProbability(50);
        ApiException ex = assertThrows(ApiException.class,
                () -> opportunityService.create(req));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        verify(opportunityRepository, never()).save(any());
    }

    @Test
    void createOpportunity_newLead_isRejected() {
        when(leadRepository.findById(1L)).thenReturn(Optional.of(newLead));
        OpportunityRequest req = new OpportunityRequest();
        req.setLeadId(1L);
        req.setOpportunityName("Too Early Deal");
        req.setEstimatedValue(new BigDecimal("250000"));
        req.setExpectedCloseDate(LocalDate.of(2027, 2, 15));
        req.setProbability(25);
        ApiException ex = assertThrows(ApiException.class,
                () -> opportunityService.create(req));
        assertEquals(HttpStatus.BAD_REQUEST, ex.getStatus());
        assertTrue(ex.getMessage().contains("QUALIFIED"));
    }

    @Test
    void createOpportunity_qualifiedLead_isAllowed() {
        when(leadRepository.findById(3L)).thenReturn(Optional.of(qualifiedLead));
        when(opportunityRepository.save(any(Opportunity.class)))
                .thenAnswer(i -> i.getArgument(0));
        OpportunityRequest req = new OpportunityRequest();
        req.setLeadId(3L);
        req.setOpportunityName("UrbanNest CRM Rollout");
        req.setEstimatedValue(new BigDecimal("420000"));
        req.setExpectedCloseDate(LocalDate.of(2027, 1, 15));
        req.setStage(OpportunityStage.PROPOSAL);
        req.setProbability(60);
        Opportunity saved = opportunityService.create(req);
        assertEquals(OpportunityStage.PROPOSAL, saved.getStage());
        assertEquals(new BigDecimal("420000"), saved.getEstimatedValue());
    }
}
