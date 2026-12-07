import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { LeadService } from '../../services/lead.service';
import { CompanyService } from '../../services/company.service';
import { ContactService } from '../../services/contact.service';
import { Lead, Company, Contact, LeadStatus } from '../../models';
import { MOCK_ACTIVITIES, MOCK_OPPORTUNITIES } from '../../mock-data';

@Component({
  selector: 'app-leads',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './leads.component.html',
  styleUrl: './leads.component.css'
})
export class LeadsComponent implements OnInit {
  leads: Lead[] = [];
  companies: Company[] = [];
  contacts: Contact[] = [];
  search = '';
  statusFilter = 'All';
  error = '';
  message = '';
  editing: Lead | null = null;
  form: Lead = this.emptyForm();
  sources = ['Website', 'Referral', 'Cold Call', 'Trade Show', 'Social Media', 'Email Campaign'];
  statuses: LeadStatus[] = ['NEW', 'CONTACTED', 'QUALIFIED', 'CONVERTED', 'LOST'];

  constructor(
    private leadService: LeadService,
    private companyService: CompanyService,
    private contactService: ContactService
  ) {}

  ngOnInit(): void {
    this.load();
    this.companyService.getAll().subscribe(list => { this.companies = list; });
    this.contactService.getAll().subscribe(list => { this.contacts = list; });
  }

  load(): void {
    this.leadService.getAll().subscribe(list => { this.leads = list; });
  }

  emptyForm(): Lead {
    return { leadId: '', leadSource: 'Website', companyId: '', contactId: '', assignedTo: '', createdDate: '', status: 'NEW', rating: 'WARM', notes: '' };
  }

  companyName(id: string): string {
    return this.companies.find(c => c.companyId === id)?.companyName ?? id;
  }

  contactsForCompany(companyId: string): Contact[] {
    return this.contacts.filter(c => c.companyId === companyId);
  }

  nextStatuses(lead: Lead): LeadStatus[] {
    return this.leadService.nextStatuses[lead.status] ?? [];
  }

  get filtered(): Lead[] {
    let list = this.leads;
    if (this.statusFilter !== 'All') {
      list = list.filter(l => l.status === this.statusFilter);
    }
    const q = this.search.trim().toLowerCase();
    if (!q) { return list; }
    return list.filter(l =>
      l.leadId.toLowerCase().includes(q) ||
      l.leadSource.toLowerCase().includes(q) ||
      l.assignedTo.toLowerCase().includes(q) ||
      l.status.toLowerCase().includes(q) ||
      (l.notes || '').toLowerCase().includes(q)
    );
  }

  startAdd(): void {
    this.editing = null;
    this.form = this.emptyForm();
    this.error = '';
  }

  startEdit(lead: Lead): void {
    this.editing = lead;
    this.form = { ...lead };
    this.error = '';
  }

  save(): void {
    this.error = '';
    this.message = '';
    if (!this.form.companyId) {
      this.error = 'Please pick a company for this lead.';
      return;
    }
    if (!this.form.assignedTo.trim()) {
      this.error = 'Assigned To (sales representative) is required.';
      return;
    }
    if (this.editing) {
      this.leadService.update(this.editing.leadId, this.form).subscribe(() => {
        this.message = 'Lead updated.';
        this.load();
        this.form = this.emptyForm();
        this.editing = null;
      });
    } else {
      if (!this.form.leadId.trim()) {
        this.form.leadId = 'LEAD-' + String(this.leads.length + 1).padStart(3, '0');
      }
      if (!this.form.createdDate) {
        this.form.createdDate = new Date().toISOString().slice(0, 10);
      }
      this.leadService.create(this.form).subscribe(() => {
        this.message = 'Lead added.';
        this.load();
        this.form = this.emptyForm();
      });
    }
  }

  changeStatus(lead: Lead, next: LeadStatus): void {
    this.leadService.updateStatus(lead.leadId, next).subscribe(() => {
      this.message = `Lead ${lead.leadId} status changed to ${next}.`;
      this.load();
    });
  }

  remove(lead: Lead): void {
    if (MOCK_ACTIVITIES.some(a => a.leadId === lead.leadId) ||
        MOCK_OPPORTUNITIES.some(o => o.leadId === lead.leadId)) {
      this.error = `Cannot delete ${lead.leadId}: activities or opportunities exist for this lead. Mark the lead LOST instead.`;
      return;
    }
    if (!confirm(`Delete lead ${lead.leadId}?`)) { return; }
    this.leadService.delete(lead.leadId).subscribe(() => {
      this.leads = this.leads.filter(l => l.leadId !== lead.leadId);
      this.message = 'Lead deleted.';
    });
  }
}
