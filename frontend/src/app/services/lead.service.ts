import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { ApiService } from './api.service';
import { Lead, LeadStatus } from '../models';
import { MOCK_LEADS } from '../mock-data';

@Injectable({ providedIn: 'root' })
export class LeadService {
  constructor(private api: ApiService) {}

  getAll(): Observable<Lead[]> {
    return this.api.get<Lead[]>('/leads').pipe(
      catchError(() => of([...MOCK_LEADS]))
    );
  }

  getById(id: string): Observable<Lead> {
    return this.api.get<Lead>(`/leads/${id}`).pipe(
      catchError(() => of(MOCK_LEADS.find(x => x.leadId === id)!))
    );
  }

  create(item: Lead): Observable<Lead> {
    return this.api.post<Lead>('/leads', item).pipe(
      catchError(() => of(item))
    );
  }

  update(id: string, item: Lead): Observable<Lead> {
    return this.api.put<Lead>(`/leads/${id}`, item).pipe(
      catchError(() => of(item))
    );
  }

  delete(id: string): Observable<void> {
    return this.api.delete<void>(`/leads/${id}`).pipe(
      catchError(() => of(undefined))
    );
  }

  // Lead status workflow:
  //   NEW -> CONTACTED -> QUALIFIED -> CONVERTED / LOST
  readonly nextStatuses: Record<LeadStatus, LeadStatus[]> = {
    NEW: ['CONTACTED'],
    CONTACTED: ['QUALIFIED'],
    QUALIFIED: ['CONVERTED', 'LOST'],
    CONVERTED: [],
    LOST: []
  };

  updateStatus(id: string, status: LeadStatus): Observable<Lead> {
    const lead = MOCK_LEADS.find(l => l.leadId === id);
    const updated: Lead = lead ? { ...lead, status } : { leadId: id, leadSource: '', companyId: '', contactId: '', assignedTo: '', createdDate: '', status, rating: 'WARM', notes: '' };
    return this.api.put<Lead>(`/leads/${id}/status`, { status }).pipe(
      catchError(() => of(updated))
    );
  }
}
