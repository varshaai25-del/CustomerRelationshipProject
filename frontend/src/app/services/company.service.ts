import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { ApiService } from './api.service';
import { Company } from '../models';
import { MOCK_COMPANIES } from '../mock-data';

@Injectable({ providedIn: 'root' })
export class CompanyService {
  constructor(private api: ApiService) {}

  getAll(): Observable<Company[]> {
    return this.api.get<Company[]>('/companies').pipe(
      catchError(() => of([...MOCK_COMPANIES]))
    );
  }

  getById(id: string): Observable<Company> {
    return this.api.get<Company>(`/companies/${id}`).pipe(
      catchError(() => of(MOCK_COMPANIES.find(x => x.companyId === id)!))
    );
  }

  create(item: Company): Observable<Company> {
    return this.api.post<Company>('/companies', item).pipe(
      catchError(() => of(item))
    );
  }

  update(id: string, item: Company): Observable<Company> {
    return this.api.put<Company>(`/companies/${id}`, item).pipe(
      catchError(() => of(item))
    );
  }

  delete(id: string): Observable<void> {
    return this.api.delete<void>(`/companies/${id}`).pipe(
      catchError(() => of(undefined))
    );
  }

  // Validation mirrored from the backend: company name and phone must be unique.
  isNameUnique(name: string, excludeId?: string): boolean {
    return !MOCK_COMPANIES.some(c => c.companyName === name && c.companyId !== excludeId);
  }

  isPhoneUnique(phone: string, excludeId?: string): boolean {
    return !MOCK_COMPANIES.some(c => c.phone === phone && c.companyId !== excludeId);
  }
}
