# SalesCRM frontend (Angular 17)

Angular 17 frontend for the Customer Relationship and Sales Lead Management
System. Standalone components, Router with a login guard, reactive forms
(template-driven forms with ngModel in the list pages), and a central
HttpClient service (`ApiService`) with one typed service per resource.

## Pages

- `/login` — simple demo login (admin@salescrm.in / admin123,
  agent@salescrm.in / agent123)
- `/dashboard` — companies, contacts, leads by status, opportunity pipeline
  by stage, open pipeline value, due follow-up activities
- `/companies` — company directory with search, add, edit, deactivate, delete
- `/contacts` — contact directory with search, add, edit, delete
- `/leads` — lead registration, assignment, status filter and workflow
  (NEW → CONTACTED → QUALIFIED → CONVERTED / LOST)
- `/leads/:id` — lead detail with its activities and opportunities
- `/activities` — activity timeline, due-only filter, mark completed with outcome
- `/opportunities` — opportunity board with stage and close-date filters and
  the pipeline summary

## Run

```bash
npm install
npm start        # app at http://localhost:4200, API at http://localhost:8080/api
```

If the backend is not running, every service falls back to the built-in
sample data in `src/app/mock-data.ts`, so the screens still work.
