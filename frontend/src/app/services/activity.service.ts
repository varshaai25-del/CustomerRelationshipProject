import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { ApiService } from './api.service';
import { Activity } from '../models';
import { MOCK_ACTIVITIES } from '../mock-data';

@Injectable({ providedIn: 'root' })
export class ActivityService {
  constructor(private api: ApiService) {}

  getAll(): Observable<Activity[]> {
    return this.api.get<Activity[]>('/activities').pipe(
      catchError(() => of([...MOCK_ACTIVITIES]))
    );
  }

  getById(id: string): Observable<Activity> {
    return this.api.get<Activity>(`/activities/${id}`).pipe(
      catchError(() => of(MOCK_ACTIVITIES.find(x => x.activityId === id)!))
    );
  }

  create(item: Activity): Observable<Activity> {
    return this.api.post<Activity>('/activities', item).pipe(
      catchError(() => of(item))
    );
  }

  update(id: string, item: Activity): Observable<Activity> {
    return this.api.put<Activity>(`/activities/${id}`, item).pipe(
      catchError(() => of(item))
    );
  }

  delete(id: string): Observable<void> {
    return this.api.delete<void>(`/activities/${id}`).pipe(
      catchError(() => of(undefined))
    );
  }

  markCompleted(id: string, outcome: string): Observable<Activity> {
    const activity = MOCK_ACTIVITIES.find(a => a.activityId === id);
    const updated: Activity = activity
      ? { ...activity, completedDate: new Date().toISOString().slice(0, 10), outcome }
      : { activityId: id, leadId: '', activityType: 'CALL', subject: '', dueDate: '', completedDate: '', outcome, notes: '' };
    return this.api.put<Activity>(`/activities/${id}/complete`, { outcome }).pipe(
      catchError(() => of(updated))
    );
  }
}
