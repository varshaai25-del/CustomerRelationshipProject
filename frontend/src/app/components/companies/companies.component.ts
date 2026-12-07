import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CompanyService } from '../../services/company.service';
import { Company } from '../../models';
import { MOCK_CONTACTS, MOCK_LEADS } from '../../mock-data';

@Component({
  selector: 'app-companies',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './companies.component.html',
  styleUrl: './companies.component.css'
})
export class CompaniesComponent implements OnInit {
  companies: Company[] = [];
  search = '';
  error = '';
  message = '';
  editing: Company | null = null;
  form: Company = this.emptyForm();

  constructor(private companyService: CompanyService) {}

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.companyService.getAll().subscribe(list => { this.companies = list; });
  }

  emptyForm(): Company {
    return { companyId: '', companyName: '', industry: '', website: '', city: '', phone: '', status: 'ACTIVE' };
  }

  get filtered(): Company[] {
    const q = this.search.trim().toLowerCase();
    if (!q) { return this.companies; }
    return this.companies.filter(c =>
      c.companyName.toLowerCase().includes(q) ||
      c.industry.toLowerCase().includes(q) ||
      c.city.toLowerCase().includes(q) ||
      c.companyId.toLowerCase().includes(q) ||
      c.phone.includes(q)
    );
  }

  startAdd(): void {
    this.editing = null;
    this.form = this.emptyForm();
    this.error = '';
  }

  startEdit(company: Company): void {
    this.editing = company;
    this.form = { ...company };
    this.error = '';
  }

  save(): void {
    this.error = '';
    this.message = '';
    if (!this.form.companyName.trim() || !this.form.city.trim() || !this.form.phone.trim()) {
      this.error = 'Company name, city and phone are required.';
      return;
    }
    if (!this.companyService.isNameUnique(this.form.companyName, this.form.companyId || undefined)) {
      this.error = 'This company name is already registered.';
      return;
    }
    if (!this.companyService.isPhoneUnique(this.form.phone, this.form.companyId || undefined)) {
      this.error = 'This phone number is already registered to another company.';
      return;
    }
    if (this.editing) {
      this.companyService.update(this.editing.companyId, this.form).subscribe(() => {
        this.message = 'Company updated.';
        this.load();
        this.form = this.emptyForm();
        this.editing = null;
      });
    } else {
      if (!this.form.companyId.trim()) {
        this.form.companyId = 'COMP-' + String(this.companies.length + 1).padStart(3, '0');
      }
      this.companyService.create(this.form).subscribe(() => {
        this.message = 'Company added.';
        this.load();
        this.form = this.emptyForm();
      });
    }
  }

  deactivate(company: Company): void {
    if (!confirm(`Deactivate company ${company.companyName}? Its history is retained.`)) { return; }
    this.companyService.update(company.companyId, { ...company, status: 'INACTIVE' }).subscribe(() => {
      this.message = `Company ${company.companyName} deactivated (status INACTIVE) — history retained.`;
      this.load();
    });
  }

  remove(company: Company): void {
    if (MOCK_CONTACTS.some(c => c.companyId === company.companyId) ||
        MOCK_LEADS.some(l => l.companyId === company.companyId)) {
      this.error = `Cannot delete ${company.companyName}: contacts or leads exist for this company. Deactivate it (status INACTIVE) instead.`;
      return;
    }
    if (!confirm(`Delete company ${company.companyName}?`)) { return; }
    this.companyService.delete(company.companyId).subscribe(() => {
      this.companies = this.companies.filter(c => c.companyId !== company.companyId);
      this.message = 'Company deleted.';
    });
  }
}
