import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivityService } from '../../services/activity.service';
import { LeadService } from '../../services/lead.service';
import { Activity, Lead, ActivityType } from '../../models';

@Component({
  selector: 'app-activities',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './activities.component.html',
  styleUrl: './activities.component.css'
})
export class ActivitiesComponent implements OnInit {
  activities: Activity[] = [];
  leads: Lead[] = [];
  search = '';
  leadFilter = 'All';
  dueOnly = false;
  error = '';
  message = '';
  editing: Activity | null = null;
  form: Activity = this.emptyForm();
  types: ActivityType[] = ['CALL', 'MEETING', 'EMAIL', 'FOLLOW_UP', 'DEMO'];

  constructor(private activityService: ActivityService, private leadService: LeadService) {}

  ngOnInit(): void {
    this.load();
    this.leadService.getAll().subscribe(list => { this.leads = list; });
  }

  load(): void {
    this.activityService.getAll().subscribe(list => { this.activities = list; });
  }

  emptyForm(): Activity {
    return { activityId: '', leadId: '', activityType: 'CALL', subject: '', dueDate: '', completedDate: '', outcome: '', notes: '' };
  }

  get filtered(): Activity[] {
    let list = this.activities;
    if (this.leadFilter !== 'All') {
      list = list.filter(a => a.leadId === this.leadFilter);
    }
    if (this.dueOnly) {
      list = list.filter(a => !a.completedDate);
    }
    const q = this.search.trim().toLowerCase();
    if (!q) { return list; }
    return list.filter(a =>
      a.subject.toLowerCase().includes(q) ||
      (a.outcome || '').toLowerCase().includes(q) ||
      a.activityId.toLowerCase().includes(q)
    );
  }

  startAdd(): void {
    this.editing = null;
    this.form = this.emptyForm();
    this.error = '';
  }

  startEdit(activity: Activity): void {
    this.editing = activity;
    this.form = { ...activity };
    this.error = '';
  }

  save(): void {
    this.error = '';
    this.message = '';
    if (!this.form.leadId) {
      this.error = 'Please pick a lead for this activity.';
      return;
    }
    if (!this.form.subject.trim() || !this.form.dueDate) {
      this.error = 'Subject and due date are required.';
      return;
    }
    if (this.form.completedDate && !this.form.outcome.trim()) {
      this.error = 'An outcome is required when an activity is marked completed.';
      return;
    }
    if (this.editing) {
      this.activityService.update(this.editing.activityId, this.form).subscribe(() => {
        this.message = 'Activity updated.';
        this.load();
        this.form = this.emptyForm();
        this.editing = null;
      });
    } else {
      if (!this.form.activityId.trim()) {
        this.form.activityId = 'ACT-' + String(this.activities.length + 1).padStart(3, '0');
      }
      this.activityService.create(this.form).subscribe(() => {
        this.message = 'Activity added.';
        this.load();
        this.form = this.emptyForm();
      });
    }
  }

  complete(activity: Activity): void {
    const outcome = window.prompt('Outcome of this activity (e.g. Connected — wants a quotation):', '');
    if (outcome === null || !outcome.trim()) {
      this.error = 'An outcome is required when an activity is marked completed.';
      return;
    }
    this.activityService.markCompleted(activity.activityId, outcome.trim()).subscribe(() => {
      this.message = `Activity ${activity.activityId} marked completed.`;
      this.load();
    });
  }

  remove(activity: Activity): void {
    if (!confirm(`Delete activity ${activity.activityId}?`)) { return; }
    this.activityService.delete(activity.activityId).subscribe(() => {
      this.activities = this.activities.filter(a => a.activityId !== activity.activityId);
      this.message = 'Activity deleted.';
    });
  }
}
