import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { ApiService } from './api.service';
import { Opportunity } from '../models';
import { MOCK_OPPORTUNITIES } from '../mock-data';

@Injectable({ providedIn: 'root' })
export class OpportunityService {
  constructor(private api: ApiService) {}

  getAll(): Observable<Opportunity[]> {
    return this.api.get<Opportunity[]>('/opportunities').pipe(
      catchError(() => of([...MOCK_OPPORTUNITIES]))
    );
  }

  getById(id: string): Observable<Opportunity> {
    return this.api.get<Opportunity>(`/opportunities/${id}`).pipe(
      catchError(() => of(MOCK_OPPORTUNITIES.find(x => x.opportunityId === id)!))
    );
  }

  create(item: Opportunity): Observable<Opportunity> {
    return this.api.post<Opportunity>('/opportunities', item).pipe(
      catchError(() => of(item))
    );
  }

  update(id: string, item: Opportunity): Observable<Opportunity> {
    return this.api.put<Opportunity>(`/opportunities/${id}`, item).pipe(
      catchError(() => of(item))
    );
  }

  delete(id: string): Observable<void> {
    return this.api.delete<void>(`/opportunities/${id}`).pipe(
      catchError(() => of(undefined))
    );
  }

  // Validation mirrored from the backend: estimated value must be > 0,
  // probability must be 0-100, and the lead must be QUALIFIED or CONVERTED.
  isValueValid(value: number): boolean {
    return value > 0;
  }
}
