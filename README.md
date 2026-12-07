# SalesCRM — Customer Relationship and Sales Lead Management System

**Project:** 3. Customer Relationship and Sales Lead Management System
**Course:** Web design and development (L&T EduTech) · Module: UX Design Process
**Deadline:** 7 Dec 2026, 11:59 PM · **Marks:** 40

A lightweight shared CRM for a sales team: maintain companies, contacts,
sales leads, follow-up activities and sales opportunities in one place.
Users assign a lead to a sales representative, record interactions, convert
qualified leads into opportunities, and monitor pipeline value and stage.
It replaces personal spreadsheets, where managers could not see lead
ownership, follow-up dates or the pipeline stage.

**Out of scope (as the brief requires):** email integration, telephony,
marketing automation and security. There is no user login or security
module — the demo login is client-side only.

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | Angular 17+, TypeScript, Router, Forms, HttpClient |
| Backend | Spring Boot 3.3.5, Java 17+, Maven, Spring Data JPA, Bean Validation |
| Database | MySQL 8 — 5 tables, PK/FK, UNIQUE + CHECK constraints |
| API | JSON over REST — 20 endpoints |
| Testing | JUnit 5 + Mockito (backend), Postman collection, demo logic tests |

## Project structure

```
crm-sales-lead-project/
├── README.md                          ← this file
├── CRM_Sales_Lead_Project_Report.pdf
├── database.sql                       ← MySQL schema + sample data
├── postman_collection.json            ← 20 endpoints, {{baseUrl}}=http://localhost:8080
├── source-code.zip                    ← backend + frontend + database.sql + README + Postman
├── index.html                         ← runnable standalone demo (same as demo/index.html)
├── api-database.html                  ← 20 endpoints + 5 database tables overview
├── .nojekyll                          ← lets GitHub Pages serve the demo as-is
├── backend/                           ← Spring Boot (Maven)
│   ├── pom.xml
│   └── src/main/java/com/salescrm/app/
│       ├── entity/        Company, Contact, Lead, Activity, Opportunity (+ enums)
│       ├── repository/    JpaRepository × 5
│       ├── service/       5 @Transactional services (business rules)
│       ├── controller/    5 controllers, 20 endpoints
│       ├── dto/           request DTOs with Bean Validation
│       └── exception/     ApiException, ErrorResponse, GlobalExceptionHandler
├── frontend/                          ← Angular 17 (see frontend/README.md)
│   └── src/app/  components (login, dashboard, companies, contacts,
│                  leads, lead-detail, activities, opportunities),
│                  services, models, mock-data (fallback when backend is down)
├── demo/                              ← runnable standalone demo, no install needed
│   ├── index.html         open in any browser — same screens/data as the Angular app
│   ├── setup.html         project setup: Angular + Spring Boot structure
│   └── api-database.html  20 endpoints + 5 database tables overview
├── diagrams/                          ← PNG + PDF: ER diagram, use case diagram
└── screenshots/                       ← 8 real screenshots of the working demo
```

## The 5 entities / tables

| Table | Key fields |
|---|---|
| `companies` | company_id PK, company_name UNIQUE, industry, website UNIQUE, city, phone UNIQUE, status |
| `contacts` | contact_id PK, company_id FK, first_name, last_name, designation, email UNIQUE, phone UNIQUE |
| `leads` | lead_id PK, lead_source, company_id FK, contact_id FK (optional), assigned_to, created_date, status, rating, notes |
| `activities` | activity_id PK, lead_id FK, activity_type, subject, due_date, completed_date, outcome, notes |
| `opportunities` | opportunity_id PK, lead_id FK, opportunity_name, estimated_value DECIMAL(12,2) > 0, expected_close_date, stage, probability 0–100 |

**Business rules enforced:** full CRUD for all five entities; a lead must
reference an existing company, and its contact (if given) must belong to
that company; a new lead always starts as NEW and moves
NEW → CONTACTED → QUALIFIED → CONVERTED / LOST; an opportunity can only be
created from a QUALIFIED or CONVERTED lead; estimated value must be greater
than zero and probability between 0 and 100; a completed activity must have
an outcome; deleting a company, contact or lead that has downstream records
is blocked — deactivate the company (INACTIVE) or mark the lead LOST instead
and retain history; no duplicate company name / website / phone or contact
email / phone.

## The 20 REST endpoints

```
GET    /api/companies (+ /{id})        POST   /api/companies
PUT    /api/companies/{id}             DELETE /api/companies/{id}
GET    /api/contacts (+ /{id})         POST   /api/contacts
PUT    /api/contacts/{id}              DELETE /api/contacts/{id}
GET    /api/leads (+ /{id})            POST   /api/leads
PUT    /api/leads/{id}                 DELETE /api/leads/{id}
GET    /api/activities (+ /{id})       POST   /api/activities
PUT    /api/activities/{id}            DELETE /api/activities/{id}
GET    /api/opportunities (+ /{id})    POST   /api/opportunities
PUT    /api/opportunities/{id}         DELETE /api/opportunities/{id}
```
(The GET entry for each resource covers both the list and get-by-id.)
List endpoints support `?search=`, `?page=` / `?size=` (default 10) and
`?status=` (leads) / `?stage=` (opportunities). Errors are JSON (404 / 400 / 409).

## Screens (8, role-based)

Login (simple demo login) · CRM dashboard (lead counts by status, pipeline
by stage, open pipeline value, due activities) · Company and contact
directory with search · Lead registration, assignment and detail ·
Activity timeline and due follow-up list · Opportunity board/list with
stage and close-date filters. Every list has search, filter and pagination.

**Demo accounts (demo + frontend mock mode):**
admin@salescrm.in / admin123 · agent@salescrm.in / agent123

## How to run

### 1. Database (MySQL 8)
```sql
mysql -u root -p < database.sql
-- creates crm_db, 5 tables, sample data:
-- 5 companies, 6 contacts, 6 leads, 5 activities, 5 opportunities
```

### 2. Backend
```bash
cd backend
# edit src/main/resources/application.properties if your MySQL user/password
# is not root / root
mvn spring-boot:run
# API at http://localhost:8080/api
```

### 3. Frontend
```bash
cd frontend
npm install
npm start
# app at http://localhost:4200
```
Without the backend running, the frontend falls back to built-in mock data
(see `frontend/README.md`).

### 4. Demo (no install at all)
Open `demo/index.html` (or the project-root `index.html`) in any browser.
It mirrors the Angular screens with the same data — Login, Dashboard,
Companies, Contacts, Leads, Activities, Opportunities.

To put the demo live on GitHub Pages: push this folder to a public
repository, then in the repository Settings → Pages choose
"Deploy from a branch", branch `main`, folder `/ (root)`, and save.
The site then serves the demo from `index.html`.

### 5. Postman
Import `postman_collection.json` into Postman, set `{{baseUrl}}` to
`http://localhost:8080`, run the 20 requests in order.

### 6. Tests
```bash
cd backend && mvn test   # JUnit/Mockito tests for the CRM services (15 tests)
```
Demo logic checks (lead status flow, qualified-lead rule, negative-value
rejection, delete guards, activity completion) were run in the browser
during development — see the report, section "Testing and Results".

## How to submit

The L&T EduTech upload accepts JPEG, PNG, PDF, MP4, MOV, XLS, XLSX, CSV
(max 150 MB) — it does **not** list ZIP and has no GitHub-link field.
So submit the **report PDF**
(`CRM_Sales_Lead_Project_Report.pdf`) as the main file. If the
marker asks for code, put the code on GitHub and paste the repository link
into the submission comment, or attach `source-code.zip` if the portal
accepts it — the ZIP in this folder contains the complete source.
No demo video is required by this brief.

## Honest build notes

- The Spring Boot code and the Angular code were **not compiled in the
  build environment** (no JDK/Maven install there, and the Angular build
  needs a large `npm install`). Both were written complete and
  cross-checked by review (matching imports, annotations, signatures,
  template bindings; JSON configs parse; Postman collection parses with
  20 requests; database.sql verified by inspection). Run `mvn test` and
  `npm start` on a machine with JDK 17+ / Node 20+ before presenting, and
  fix any toolchain differences if they appear.
- `backend/src/main/resources/data.sql` seeds an **empty** database on first
  run; on a restart against an already-seeded DB set
  `spring.sql.init.mode=never` (or drop/recreate the database).
- Change the placeholder MySQL credentials in `application.properties`
  (`root` / `root`) to your own before running.
- No passwords or secrets are committed anywhere in this project.
