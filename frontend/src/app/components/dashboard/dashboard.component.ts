import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { CompanyService } from '../../services/company.service';
import { ContactService } from '../../services/contact.service';
import { LeadService } from '../../services/lead.service';
import { ActivityService } from '../../services/activity.service';
import { OpportunityService } from '../../services/opportunity.service';
import { Company, Contact, Lead, Activity, Opportunity, LeadStatus, OpportunityStage } from '../../models';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.css'
})
export class DashboardComponent implements OnInit {
  totalCompanies = 0;
  totalContacts = 0;
  totalLeads = 0;
  totalOpportunities = 0;
  openPipeline = 0;
  wonValue = 0;
  dueActivities = 0;
  leadsByStatus: { status: string; count: number }[] = [];
  pipelineByStage: { stage: string; count: number; value: number }[] = [];
  recentLeads: Lead[] = [];
  dueList: Activity[] = [];
  leads: Lead[] = [];
  companies: Company[] = [];

  constructor(
    private companyService: CompanyService,
    private contactService: ContactService,
    private leadService: LeadService,
    private activityService: ActivityService,
    private opportunityService: OpportunityService
  ) {}

  ngOnInit(): void {
    this.companyService.getAll().subscribe(cs => { this.companies = cs; this.totalCompanies = cs.length; });
    this.contactService.getAll().subscribe(cs => { this.totalContacts = cs.length; });
    this.leadService.getAll().subscribe(leads => {
      this.leads = leads;
      this.totalLeads = leads.length;
      const statuses: LeadStatus[] = ['NEW', 'CONTACTED', 'QUALIFIED', 'CONVERTED', 'LOST'];
      this.leadsByStatus = statuses.map(s => ({
        status: s,
        count: leads.filter(l => l.status === s).length
      }));
      this.recentLeads = [...leads].sort((a, b) => b.createdDate.localeCompare(a.createdDate)).slice(0, 5);
    });
    this.activityService.getAll().subscribe(acts => {
      this.dueList = acts.filter(a => !a.completedDate);
      this.dueActivities = this.dueList.length;
    });
    this.opportunityService.getAll().subscribe(opps => {
      this.totalOpportunities = opps.length;
      const openStages: OpportunityStage[] = ['PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION'];
      this.openPipeline = opps.filter(o => openStages.includes(o.stage))
        .reduce((sum, o) => sum + o.estimatedValue, 0);
      this.wonValue = opps.filter(o => o.stage === 'CLOSED_WON')
        .reduce((sum, o) => sum + o.estimatedValue, 0);
      const stages: OpportunityStage[] = ['PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION', 'CLOSED_WON', 'CLOSED_LOST'];
      this.pipelineByStage = stages.map(s => ({
        stage: s,
        count: opps.filter(o => o.stage === s).length,
        value: opps.filter(o => o.stage === s).reduce((sum, o) => sum + o.estimatedValue, 0)
      }));
    });
  }

  companyName(id: string): string {
    return this.companies.find(c => c.companyId === id)?.companyName ?? id;
  }
}
