import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ContactService } from '../../services/contact.service';
import { CompanyService } from '../../services/company.service';
import { Contact, Company } from '../../models';
import { MOCK_LEADS } from '../../mock-data';

@Component({
  selector: 'app-contacts',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './contacts.component.html',
  styleUrl: './contacts.component.css'
})
export class ContactsComponent implements OnInit {
  contacts: Contact[] = [];
  companies: Company[] = [];
  search = '';
  error = '';
  message = '';
  editing: Contact | null = null;
  form: Contact = this.emptyForm();

  constructor(private contactService: ContactService, private companyService: CompanyService) {}

  ngOnInit(): void {
    this.load();
    this.companyService.getAll().subscribe(list => { this.companies = list; });
  }

  load(): void {
    this.contactService.getAll().subscribe(list => { this.contacts = list; });
  }

  emptyForm(): Contact {
    return { contactId: '', companyId: '', firstName: '', lastName: '', designation: '', email: '', phone: '' };
  }

  companyName(id: string): string {
    return this.companies.find(c => c.companyId === id)?.companyName ?? id;
  }

  get filtered(): Contact[] {
    const q = this.search.trim().toLowerCase();
    if (!q) { return this.contacts; }
    return this.contacts.filter(c =>
      (c.firstName + ' ' + c.lastName).toLowerCase().includes(q) ||
      c.email.toLowerCase().includes(q) ||
      c.designation.toLowerCase().includes(q) ||
      c.contactId.toLowerCase().includes(q) ||
      c.phone.includes(q)
    );
  }

  startAdd(): void {
    this.editing = null;
    this.form = this.emptyForm();
    this.error = '';
  }

  startEdit(contact: Contact): void {
    this.editing = contact;
    this.form = { ...contact };
    this.error = '';
  }

  save(): void {
    this.error = '';
    this.message = '';
    if (!this.form.firstName.trim() || !this.form.lastName.trim() || !this.form.email.trim() || !this.form.phone.trim()) {
      this.error = 'First name, last name, email and phone are required.';
      return;
    }
    if (!this.form.companyId) {
      this.error = 'Please pick a company for this contact.';
      return;
    }
    if (!this.contactService.isEmailUnique(this.form.email, this.form.contactId || undefined)) {
      this.error = 'This email is already registered to another contact.';
      return;
    }
    if (!this.contactService.isPhoneUnique(this.form.phone, this.form.contactId || undefined)) {
      this.error = 'This phone number is already registered to another contact.';
      return;
    }
    if (this.editing) {
      this.contactService.update(this.editing.contactId, this.form).subscribe(() => {
        this.message = 'Contact updated.';
        this.load();
        this.form = this.emptyForm();
        this.editing = null;
      });
    } else {
      if (!this.form.contactId.trim()) {
        this.form.contactId = 'CONT-' + String(this.contacts.length + 1).padStart(3, '0');
      }
      this.contactService.create(this.form).subscribe(() => {
        this.message = 'Contact added.';
        this.load();
        this.form = this.emptyForm();
      });
    }
  }

  remove(contact: Contact): void {
    if (MOCK_LEADS.some(l => l.contactId === contact.contactId)) {
      this.error = `Cannot delete ${contact.firstName} ${contact.lastName}: leads exist for this contact. Keep the contact so the lead history is retained.`;
      return;
    }
    if (!confirm(`Delete contact ${contact.firstName} ${contact.lastName}?`)) { return; }
    this.contactService.delete(contact.contactId).subscribe(() => {
      this.contacts = this.contacts.filter(c => c.contactId !== contact.contactId);
      this.message = 'Contact deleted.';
    });
  }
}
