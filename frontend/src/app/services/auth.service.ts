import { Injectable } from '@angular/core';

// Simple demo login for the SalesCRM sales portal.
// Client-side demo check only: no server authentication.
// Demo accounts:
//   admin@salescrm.in / admin123  (Administrator)
//   agent@salescrm.in / agent123  (Agent)
@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly storageKey = 'salescrm_logged_in';
  private readonly userKey = 'salescrm_user';

  private readonly demoUsers: { email: string; password: string; name: string; role: string }[] = [
    { email: 'admin@salescrm.in', password: 'admin123', name: 'Admin', role: 'Administrator' },
    { email: 'agent@salescrm.in', password: 'agent123', name: 'Agent', role: 'Agent' }
  ];

  login(email: string, password: string): { ok: boolean; error?: string } {
    if (!email || !password) {
      return { ok: false, error: 'Email and password are required.' };
    }
    const user = this.demoUsers.find(u => u.email === email && u.password === password);
    if (!user) {
      return { ok: false, error: 'Invalid email or password. Use a demo account shown on the login page.' };
    }
    localStorage.setItem(this.storageKey, 'true');
    localStorage.setItem(this.userKey, JSON.stringify({ email: user.email, name: user.name, role: user.role }));
    return { ok: true };
  }

  logout(): void {
    localStorage.removeItem(this.storageKey);
    localStorage.removeItem(this.userKey);
  }

  isLoggedIn(): boolean {
    return localStorage.getItem(this.storageKey) === 'true';
  }

  currentUser(): { email: string; name: string; role: string } | null {
    const raw = localStorage.getItem(this.userKey);
    return raw ? JSON.parse(raw) : null;
  }
}
