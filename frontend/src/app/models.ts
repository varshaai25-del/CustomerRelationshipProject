// SalesCRM data models — matches the Spring Boot backend entities exactly.
// Entities: Company, Contact, Lead, Activity, Opportunity.

export type CompanyStatus = 'ACTIVE' | 'INACTIVE';
export type LeadStatus = 'NEW' | 'CONTACTED' | 'QUALIFIED' | 'CONVERTED' | 'LOST';
export type LeadRating = 'HOT' | 'WARM' | 'COLD';
export type ActivityType = 'CALL' | 'MEETING' | 'EMAIL' | 'FOLLOW_UP' | 'DEMO';
export type OpportunityStage = 'PROSPECTING' | 'QUALIFICATION' | 'PROPOSAL' | 'NEGOTIATION' | 'CLOSED_WON' | 'CLOSED_LOST';

export interface Company {
  companyId: string;
  companyName: string;
  industry: string;
  website: string;
  city: string;
  phone: string;
  status: CompanyStatus;
}

export interface Contact {
  contactId: string;
  companyId: string;
  firstName: string;
  lastName: string;
  designation: string;
  email: string;
  phone: string;
}

export interface Lead {
  leadId: string;
  leadSource: string;
  companyId: string;
  contactId: string;
  assignedTo: string;
  createdDate: string; // yyyy-MM-dd
  status: LeadStatus;
  rating: LeadRating;
  notes: string;
}

export interface Activity {
  activityId: string;
  leadId: string;
  activityType: ActivityType;
  subject: string;
  dueDate: string; // yyyy-MM-dd
  completedDate: string;
  outcome: string;
  notes: string;
}

export interface Opportunity {
  opportunityId: string;
  leadId: string;
  opportunityName: string;
  estimatedValue: number;
  expectedCloseDate: string; // yyyy-MM-dd
  stage: OpportunityStage;
  probability: number;
}
