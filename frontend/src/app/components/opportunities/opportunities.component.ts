import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { OpportunityService } from '../../services/opportunity.service';
import { LeadService } from '../../services/lead.service';
import { Opportunity, Lead, OpportunityStage } from '../../models';

@Component({
  selector: 'app-opportunities',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './opportunities.component.html',
  styleUrl: './opportunities.component.css'
})
export class OpportunitiesComponent implements OnInit {
  opportunities: Opportunity[] = [];
  leads: Lead[] = [];
  search = '';
  stageFilter = 'All';
  closeBefore = '';
  error = '';
  message = '';
  editing: Opportunity | null = null;
  form: Opportunity = this.emptyForm();
  stages: OpportunityStage[] = ['PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION', 'CLOSED_WON', 'CLOSED_LOST'];

  constructor(private opportunityService: OpportunityService, private leadService: LeadService) {}

  ngOnInit(): void {
    this.load();
    this.leadService.getAll().subscribe(list => { this.leads = list; });
  }

  load(): void {
    this.opportunityService.getAll().subscribe(list => { this.opportunities = list; });
  }

  emptyForm(): Opportunity {
    return { opportunityId: '', leadId: '', opportunityName: '', estimatedValue: 0, expectedCloseDate: '', stage: 'PROSPECTING', probability: 50 };
  }

  get qualifiedLeads(): Lead[] {
    return this.leads.filter(l => l.status === 'QUALIFIED' || l.status === 'CONVERTED');
  }

  get openPipeline(): number {
    return this.opportunities
      .filter(o => ['PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION'].includes(o.stage))
      .reduce((sum, o) => sum + o.estimatedValue, 0);
  }

  get wonValue(): number {
    return this.opportunities
      .filter(o => o.stage === 'CLOSED_WON')
      .reduce((sum, o) => sum + o.estimatedValue, 0);
  }

  get filtered(): Opportunity[] {
    let list = this.opportunities;
    if (this.stageFilter !== 'All') {
      list = list.filter(o => o.stage === this.stageFilter);
    }
    if (this.closeBefore) {
      list = list.filter(o => o.expectedCloseDate <= this.closeBefore);
    }
    const q = this.search.trim().toLowerCase();
    if (!q) { return list; }
    return list.filter(o =>
      o.opportunityName.toLowerCase().includes(q) ||
      o.opportunityId.toLowerCase().includes(q) ||
      o.stage.toLowerCase().includes(q)
    );
  }

  startAdd(): void {
    this.editing = null;
    this.form = this.emptyForm();
    this.error = '';
  }

  startEdit(opportunity: Opportunity): void {
    this.editing = opportunity;
    this.form = { ...opportunity };
    this.error = '';
  }

  save(): void {
    this.error = '';
    this.message = '';
    if (!this.form.leadId) {
      this.error = 'Please pick a lead. Only QUALIFIED or CONVERTED leads can be converted into opportunities.';
      return;
    }
    if (!this.form.opportunityName.trim() || !this.form.expectedCloseDate) {
      this.error = 'Opportunity name and expected close date are required.';
      return;
    }
    if (!this.opportunityService.isValueValid(this.form.estimatedValue)) {
      this.error = 'Estimated value must be greater than zero. A negative value is rejected.';
      return;
    }
    if (this.form.probability < 0 || this.form.probability > 100) {
      this.error = 'Probability must be between 0 and 100.';
      return;
    }
    if (this.editing) {
      this.opportunityService.update(this.editing.opportunityId, this.form).subscribe(() => {
        this.message = 'Opportunity updated.';
        this.load();
        this.form = this.emptyForm();
        this.editing = null;
      });
    } else {
      if (!this.form.opportunityId.trim()) {
        this.form.opportunityId = 'OPP-' + String(this.opportunities.length + 1).padStart(3, '0');
      }
      this.opportunityService.create(this.form).subscribe(() => {
        this.message = 'Opportunity added.';
        this.load();
        this.form = this.emptyForm();
      });
    }
  }

  remove(opportunity: Opportunity): void {
    if (!confirm(`Delete opportunity ${opportunity.opportunityName}?`)) { return; }
    this.opportunityService.delete(opportunity.opportunityId).subscribe(() => {
      this.opportunities = this.opportunities.filter(o => o.opportunityId !== opportunity.opportunityId);
      this.message = 'Opportunity deleted.';
    });
  }
}
