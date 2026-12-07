import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { LeadService } from '../../services/lead.service';
import { CompanyService } from '../../services/company.service';
import { ContactService } from '../../services/contact.service';
import { ActivityService } from '../../services/activity.service';
import { OpportunityService } from '../../services/opportunity.service';
import { Lead, Company, Contact, Activity, Opportunity } from '../../models';

@Component({
  selector: 'app-lead-detail',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './lead-detail.component.html',
  styleUrl: './lead-detail.component.css'
})
export class LeadDetailComponent implements OnInit {
  lead: Lead | undefined;
  company: Company | undefined;
  contact: Contact | undefined;
  activities: Activity[] = [];
  opportunities: Opportunity[] = [];
  notFound = false;

  constructor(
    private route: ActivatedRoute,
    private leadService: LeadService,
    private companyService: CompanyService,
    private contactService: ContactService,
    private activityService: ActivityService,
    private opportunityService: OpportunityService
  ) {}

  ngOnInit(): void {
    const id = this.route.snapshot.paramMap.get('id') ?? '';
    this.leadService.getById(id).subscribe(lead => {
      if (!lead) {
        this.notFound = true;
        return;
      }
      this.lead = lead;
      this.companyService.getById(lead.companyId).subscribe(c => { this.company = c; });
      if (lead.contactId) {
        this.contactService.getById(lead.contactId).subscribe(c => { this.contact = c; });
      }
      this.activityService.getAll().subscribe(all => {
        this.activities = all.filter(a => a.leadId === lead.leadId);
      });
      this.opportunityService.getAll().subscribe(all => {
        this.opportunities = all.filter(o => o.leadId === lead.leadId);
      });
    });
  }
}
