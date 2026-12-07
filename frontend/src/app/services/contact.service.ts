import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { ApiService } from './api.service';
import { Contact } from '../models';
import { MOCK_CONTACTS } from '../mock-data';

@Injectable({ providedIn: 'root' })
export class ContactService {
  constructor(private api: ApiService) {}

  getAll(): Observable<Contact[]> {
    return this.api.get<Contact[]>('/contacts').pipe(
      catchError(() => of([...MOCK_CONTACTS]))
    );
  }

  getById(id: string): Observable<Contact> {
    return this.api.get<Contact>(`/contacts/${id}`).pipe(
      catchError(() => of(MOCK_CONTACTS.find(x => x.contactId === id)!))
    );
  }

  create(item: Contact): Observable<Contact> {
    return this.api.post<Contact>('/contacts', item).pipe(
      catchError(() => of(item))
    );
  }

  update(id: string, item: Contact): Observable<Contact> {
    return this.api.put<Contact>(`/contacts/${id}`, item).pipe(
      catchError(() => of(item))
    );
  }

  delete(id: string): Observable<void> {
    return this.api.delete<void>(`/contacts/${id}`).pipe(
      catchError(() => of(undefined))
    );
  }

  // Validation mirrored from the backend: email and phone must be unique.
  isEmailUnique(email: string, excludeId?: string): boolean {
    return !MOCK_CONTACTS.some(c => c.email === email && c.contactId !== excludeId);
  }

  isPhoneUnique(phone: string, excludeId?: string): boolean {
    return !MOCK_CONTACTS.some(c => c.phone === phone && c.contactId !== excludeId);
  }
}
