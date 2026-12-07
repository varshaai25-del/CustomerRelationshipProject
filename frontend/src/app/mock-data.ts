// Canonical sample data for SalesCRM (used as demo fallback when the
// backend at http://localhost:8080/api is not reachable).
import { Company, Contact, Lead, Activity, Opportunity } from './models';

export const MOCK_COMPANIES: Company[] = [
  { companyId: 'COMP-001', companyName: 'TechVista Solutions', industry: 'IT Services', website: 'www.techvista.in', city: 'Bengaluru', phone: '9845011101', status: 'ACTIVE' },
  { companyId: 'COMP-002', companyName: 'GreenLeaf Foods', industry: 'Food Processing', website: 'www.greenleaf.in', city: 'Mysuru', phone: '9845022202', status: 'ACTIVE' },
  { companyId: 'COMP-003', companyName: 'UrbanNest Realty', industry: 'Real Estate', website: 'www.urbannest.in', city: 'Bengaluru', phone: '9845033303', status: 'ACTIVE' },
  { companyId: 'COMP-004', companyName: 'MediCare Hospitals', industry: 'Healthcare', website: 'www.medicare.in', city: 'Chennai', phone: '9845044404', status: 'ACTIVE' },
  { companyId: 'COMP-005', companyName: 'BrightEdu Academy', industry: 'Education', website: 'www.brightedu.in', city: 'Hyderabad', phone: '9845055505', status: 'INACTIVE' }
];

export const MOCK_CONTACTS: Contact[] = [
  { contactId: 'CONT-001', companyId: 'COMP-001', firstName: 'Rahul', lastName: 'Sharma', designation: 'Sales Head', email: 'rahul.sharma@techvista.in', phone: '9845011102' },
  { contactId: 'CONT-002', companyId: 'COMP-001', firstName: 'Priya', lastName: 'Nair', designation: 'Purchase Manager', email: 'priya.nair@techvista.in', phone: '9845011103' },
  { contactId: 'CONT-003', companyId: 'COMP-002', firstName: 'Anil', lastName: 'Kumar', designation: 'Operations Manager', email: 'anil.kumar@greenleaf.in', phone: '9845022203' },
  { contactId: 'CONT-004', companyId: 'COMP-003', firstName: 'Sneha', lastName: 'Patel', designation: 'Director', email: 'sneha.patel@urbannest.in', phone: '9845033304' },
  { contactId: 'CONT-005', companyId: 'COMP-004', firstName: 'Vikram', lastName: 'Rao', designation: 'Procurement Lead', email: 'vikram.rao@medicare.in', phone: '9845044405' },
  { contactId: 'CONT-006', companyId: 'COMP-005', firstName: 'Kavya', lastName: 'Reddy', designation: 'Admin Officer', email: 'kavya.reddy@brightedu.in', phone: '9845055506' }
];

export const MOCK_LEADS: Lead[] = [
  { leadId: 'LEAD-001', leadSource: 'Website', companyId: 'COMP-001', contactId: 'CONT-001', assignedTo: 'Arjun Mehta', createdDate: '2026-11-03', status: 'NEW', rating: 'HOT', notes: 'Enquired about the enterprise CRM plan through the website.' },
  { leadId: 'LEAD-002', leadSource: 'Referral', companyId: 'COMP-002', contactId: 'CONT-003', assignedTo: 'Divya Shetty', createdDate: '2026-11-10', status: 'CONTACTED', rating: 'WARM', notes: 'Referred by an existing customer; needs a demo next week.' },
  { leadId: 'LEAD-003', leadSource: 'Trade Show', companyId: 'COMP-003', contactId: 'CONT-004', assignedTo: 'Arjun Mehta', createdDate: '2026-11-15', status: 'QUALIFIED', rating: 'HOT', notes: 'Met at the Bengaluru business expo; budget approved.' },
  { leadId: 'LEAD-004', leadSource: 'Cold Call', companyId: 'COMP-004', contactId: 'CONT-005', assignedTo: 'Suresh Nair', createdDate: '2026-11-20', status: 'CONVERTED', rating: 'HOT', notes: 'Converted to an opportunity after the product demo.' },
  { leadId: 'LEAD-005', leadSource: 'Social Media', companyId: 'COMP-005', contactId: 'CONT-006', assignedTo: 'Divya Shetty', createdDate: '2026-11-25', status: 'LOST', rating: 'COLD', notes: 'No response after three follow-ups; marked lost.' },
  { leadId: 'LEAD-006', leadSource: 'Email Campaign', companyId: 'COMP-001', contactId: 'CONT-002', assignedTo: 'Suresh Nair', createdDate: '2026-12-01', status: 'NEW', rating: 'WARM', notes: 'Downloaded the product brochure; awaiting first call.' }
];

export const MOCK_ACTIVITIES: Activity[] = [
  { activityId: 'ACT-001', leadId: 'LEAD-001', activityType: 'CALL', subject: 'Introductory call with Rahul Sharma', dueDate: '2026-11-05', completedDate: '2026-11-05', outcome: 'Connected - interested, asked for pricing.', notes: '' },
  { activityId: 'ACT-002', leadId: 'LEAD-002', activityType: 'MEETING', subject: 'Product demo at GreenLeaf office', dueDate: '2026-11-12', completedDate: '2026-11-12', outcome: 'Demo completed - wants a quotation.', notes: '' },
  { activityId: 'ACT-003', leadId: 'LEAD-003', activityType: 'CALL', subject: 'Follow-up on budget approval', dueDate: '2026-11-18', completedDate: '', outcome: '', notes: 'Call before 4 PM.' },
  { activityId: 'ACT-004', leadId: 'LEAD-004', activityType: 'MEETING', subject: 'Contract discussion with MediCare', dueDate: '2026-11-25', completedDate: '2026-11-25', outcome: 'Terms agreed - opportunity created.', notes: '' },
  { activityId: 'ACT-005', leadId: 'LEAD-006', activityType: 'EMAIL', subject: 'Send brochure and pricing sheet', dueDate: '2026-12-03', completedDate: '', outcome: '', notes: 'Attach the enterprise plan sheet.' }
];

export const MOCK_OPPORTUNITIES: Opportunity[] = [
  { opportunityId: 'OPP-001', leadId: 'LEAD-003', opportunityName: 'UrbanNest CRM Rollout', estimatedValue: 420000, expectedCloseDate: '2027-01-15', stage: 'PROPOSAL', probability: 60 },
  { opportunityId: 'OPP-002', leadId: 'LEAD-004', opportunityName: 'MediCare Annual Licence', estimatedValue: 650000, expectedCloseDate: '2027-02-01', stage: 'NEGOTIATION', probability: 80 },
  { opportunityId: 'OPP-003', leadId: 'LEAD-002', opportunityName: 'GreenLeaf Starter Pack', estimatedValue: 180000, expectedCloseDate: '2027-01-31', stage: 'QUALIFICATION', probability: 40 },
  { opportunityId: 'OPP-004', leadId: 'LEAD-001', opportunityName: 'TechVista Enterprise Plan', estimatedValue: 250000, expectedCloseDate: '2027-02-15', stage: 'PROSPECTING', probability: 25 },
  { opportunityId: 'OPP-005', leadId: 'LEAD-004', opportunityName: 'MediCare Support Contract', estimatedValue: 900000, expectedCloseDate: '2026-12-20', stage: 'CLOSED_WON', probability: 100 }
];
