package com.salescrm.app.service;

import com.salescrm.app.dto.ActivityRequest;
import com.salescrm.app.entity.Activity;
import com.salescrm.app.entity.Lead;
import com.salescrm.app.exception.ApiException;
import com.salescrm.app.repository.ActivityRepository;
import com.salescrm.app.repository.LeadRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional
public class ActivityService {

    private final ActivityRepository activityRepository;
    private final LeadRepository leadRepository;

    public ActivityService(ActivityRepository activityRepository,
                           LeadRepository leadRepository) {
        this.activityRepository = activityRepository;
        this.leadRepository = leadRepository;
    }

    @Transactional(readOnly = true)
    public Page<Activity> list(String search, int page, int size) {
        Pageable pageable = PageRequest.of(page, size);
        if (search != null && !search.isBlank()) {
            return activityRepository.search(search.trim(), pageable);
        }
        return activityRepository.findAll(pageable);
    }

    @Transactional(readOnly = true)
    public Activity getById(Long id) {
        return activityRepository.findById(id)
                .orElseThrow(() -> ApiException.notFound("Activity not found with id: " + id));
    }

    public Activity create(ActivityRequest request) {
        validateCompleted(request);
        Lead lead = leadRepository.findById(request.getLeadId())
                .orElseThrow(() -> ApiException.notFound(
                        "Lead not found with id: " + request.getLeadId()));
        Activity activity = new Activity();
        activity.setLead(lead);
        apply(request, activity);
        return activityRepository.save(activity);
    }

    public Activity update(Long id, ActivityRequest request) {
        validateCompleted(request);
        Activity activity = getById(id);
        if (!activity.getLead().getLeadId().equals(request.getLeadId())) {
            Lead lead = leadRepository.findById(request.getLeadId())
                    .orElseThrow(() -> ApiException.notFound(
                            "Lead not found with id: " + request.getLeadId()));
            activity.setLead(lead);
        }
        apply(request, activity);
        return activityRepository.save(activity);
    }

    public Activity markCompleted(Long id, String outcome) {
        Activity activity = getById(id);
        if (outcome == null || outcome.isBlank()) {
            throw ApiException.badRequest(
                    "An outcome is required when an activity is marked completed.");
        }
        activity.setCompletedDate(java.time.LocalDate.now());
        activity.setOutcome(outcome);
        return activityRepository.save(activity);
    }

    public void delete(Long id) {
        Activity activity = getById(id);
        activityRepository.delete(activity);
    }

    private void validateCompleted(ActivityRequest request) {
        if (request.getCompletedDate() != null
                && (request.getOutcome() == null || request.getOutcome().isBlank())) {
            throw ApiException.badRequest(
                    "An outcome is required when an activity is marked completed.");
        }
    }

    private void apply(ActivityRequest request, Activity activity) {
        activity.setActivityType(request.getActivityType());
        activity.setSubject(request.getSubject());
        activity.setDueDate(request.getDueDate());
        activity.setCompletedDate(request.getCompletedDate());
        activity.setOutcome(request.getOutcome());
        activity.setNotes(request.getNotes());
    }
}
