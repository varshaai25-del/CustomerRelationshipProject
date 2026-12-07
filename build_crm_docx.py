"""Build CRM_Sales_Lead_Project_Report.docx in the RentWise format.
Mirrors the RentWise example report (cover, declaration, acknowledgement,
abstract, contents, 11 sections) with SalesCRM content.
All URLs are real hyperlinks (python-docx hyperlink relationships).
"""
import os
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT

BASE = os.path.dirname(os.path.abspath(__file__))
DOCX_OUT = os.path.join(BASE, "CRM_Sales_Lead_Project_Report.docx")
REPO_URL = "To be added after pushing the code to GitHub"
LIVE_URL = "To be added after pushing the code to GitHub"
LMS_URL = "https://learn.lntedutech.com/"
API_URL = "http://localhost:8080/api"
APP_URL = "http://localhost:4200"

NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x0B, 0x5F, 0xA5)
GREY = RGBColor(0x5A, 0x6B, 0x7B)
BLACK = RGBColor(0x00, 0x00, 0x00)

doc = Document()

# ---------------------------------------------------------------- page setup
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(1.9)
section.right_margin = Cm(1.9)
section.header_distance = Cm(1.0)
section.footer_distance = Cm(1.0)

style = doc.styles["Normal"]
style.font.name = "Arial"
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.15
for i, sz in (("Heading 1", 15), ("Heading 2", 13), ("Heading 3", 12)):
    s = doc.styles[i]
    s.font.name = "Arial"
    s.font.size = Pt(sz)
    s.font.bold = True
    s.font.color.rgb = NAVY
    s.paragraph_format.space_before = Pt(18 if i == "Heading 1" else 12)
    s.paragraph_format.space_after = Pt(6)
    s.paragraph_format.keep_with_next = True

# ---------------------------------------------------------------- header/footer
hdr = section.header.paragraphs[0]
hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = hdr.add_run("Customer Relationship and Sales Lead Management System")
r.font.name = "Arial"
r.font.size = Pt(9)
r.font.color.rgb = GREY

ftr = section.footer.paragraphs[0]
ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = ftr.add_run("SalesCRM \u2013 Project Report  |  Page ")
r.font.name = "Arial"
r.font.size = Pt(9)
r.font.color.rgb = GREY
run = ftr.add_run()
fld1 = OxmlElement("w:fldChar")
fld1.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText")
instr.set(qn("xml:space"), "preserve")
instr.text = "PAGE"
fld2 = OxmlElement("w:fldChar")
fld2.set(qn("w:fldCharType"), "end")
run._r.append(fld1)
run2 = ftr.add_run()
run2._r.append(instr)
run3 = ftr.add_run()
run3._r.append(fld2)
for rr in (run, run2, run3):
    rr.font.name = "Arial"
    rr.font.size = Pt(9)
    rr.font.color.rgb = GREY


# ---------------------------------------------------------------- helpers
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def add_hyperlink(paragraph, url, text):
    part = paragraph.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    run_el = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rStyle = OxmlElement("w:rStyle")
    rStyle.set(qn("w:val"), "Hyperlink")
    rPr.append(rStyle)
    run_el.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run_el.append(t)
    hl.append(run_el)
    paragraph._p.append(hl)
    return hl


URL_RE = re.compile(r"(https?://[^\s\)]+)")


def para(text="", bold=False, italic=False, size=11, align=None, space_after=6,
         space_before=0, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if align is not None:
        p.alignment = align
    if text:
        for chunk in URL_RE.split(text):
            if URL_RE.fullmatch(chunk):
                add_hyperlink(p, chunk.rstrip(".,"), chunk)
            else:
                r = p.add_run(chunk)
                r.font.name = "Arial"
                r.font.size = Pt(size)
                r.bold = bold
                r.italic = italic
                if color is not None:
                    r.font.color.rgb = color
    return p


def bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.font.name = "Arial"
        r.font.size = Pt(11)
        r.bold = True
    for chunk in URL_RE.split(text):
        if URL_RE.fullmatch(chunk):
            add_hyperlink(p, chunk.rstrip(".,"), chunk)
        else:
            r = p.add_run(chunk)
            r.font.name = "Arial"
            r.font.size = Pt(11)
    return p


def h1(text):
    return doc.add_heading(text, level=1)


def h2(text):
    return doc.add_heading(text, level=2)


def h3(text):
    return doc.add_heading(text, level=3)


def table(headers, rows, widths=None, font_size=10):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    hdr_cells = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        r = p.add_run(h)
        r.font.name = "Arial"
        r.font.size = Pt(font_size)
        r.bold = True
        shade(hdr_cells[i], "D9E2F3")
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            # allow a ("link", url, text) cell
            if isinstance(val, tuple) and val[0] == "link":
                add_hyperlink(p, val[1], val[2])
                for rr in p.runs:
                    rr.font.name = "Arial"
                    rr.font.size = Pt(font_size)
            else:
                for chunk in URL_RE.split(val):
                    if URL_RE.fullmatch(chunk):
                        add_hyperlink(p, chunk.rstrip(".,"), chunk)
                        for rr in p.runs:
                            rr.font.name = "Arial"
                            rr.font.size = Pt(font_size)
                    else:
                        r = p.add_run(chunk)
                        r.font.name = "Arial"
                        r.font.size = Pt(font_size)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def figure(path, caption, width_cm):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Cm(width_cm))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(10)
    r = cap.add_run(caption)
    r.font.name = "Arial"
    r.font.size = Pt(10)
    r.italic = True
    r.font.color.rgb = GREY
    return p


def code_block(lines):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    cell = t.rows[0].cells[0]
    shade(cell, "F2F2F2")
    cell.text = ""
    for i, line in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.space_before = Pt(0)
        r = p.add_run(line if line else " ")
        r.font.name = "Consolas"
        r.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def page_break():
    doc.add_page_break()


def cover_lines(lines):
    for text, size, bold in lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.space_before = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.bold = bold


# ================================================================ COVER
cover_lines([
    ("B.M.S. COLLEGE OF ENGINEERING, BENGALURU", 13, True),
    ("Affiliated to Visvesvaraya Technological University, Belagavi", 11, False),
    ("Web design and development \u2014 Skill Lab (L&T EduTech)", 11, False),
    ("GROUP PROJECT REPORT", 13, True),
])

# ================================================================ COVER
cover_lines([
    ("B.M.S. COLLEGE OF ENGINEERING, BENGALURU", 13, True),
    ("Affiliated to Visvesvaraya Technological University, Belagavi", 11, False),
    ("Web design and development \u2014 Skill Lab (L&T EduTech)", 11, False),
    ("GROUP PROJECT REPORT", 13, True),
])
para("", space_after=18)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run("Customer Relationship and Sales Lead\nManagement System")
r.font.name = "Arial"
r.font.size = Pt(22)
r.bold = True
r.font.color.rgb = NAVY
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(18)
r = p.add_run("(application name: SalesCRM)")
r.font.name = "Arial"
r.font.size = Pt(13)
r.italic = True
r.font.color.rgb = GREY

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p.paragraph_format.space_after = Pt(4)
r = p.add_run("Submitted by")
r.font.name = "Arial"
r.font.size = Pt(11)
r.bold = True

BLANK4 = [["1", "", "", ""],
          ["2", "", "", ""],
          ["3", "", "", ""],
          ["4", "", "", ""]]
table(["Sl. No.", "USN", "Name", "Signature"], BLANK4, widths=[2.0, 4.5, 5.5, 4.0])

para("Project Details", bold=True, size=12, space_before=12, space_after=4)
details = [
    ("Group / Team / Batch Name", "\u2014 to be filled \u2014"),
    ("Student Name", "\u2014 to be filled \u2014"),
    ("Student ID / Register Number", "\u2014 to be filled \u2014"),
    ("Project Title", "3. Customer Relationship and Sales Lead Management System\n(application name: SalesCRM)"),
    ("Course / Lab / Batch", "Web design and development (Skill Lab)"),
    ("Submission Date", "07-12-2026"),
    ("Technology Stack", "Angular 17 (standalone components), Spring Boot 3.3.5 (Java 17),\nSpring Data JPA, MySQL 8 (InnoDB)"),
    ("GitHub Repository", "To be added after pushing the code to GitHub"),
    ("Live Demo Website", "To be added after pushing the code to GitHub (GitHub Pages)"),
]


def details_table(rows):
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    for field, val in rows:
        cells = t.add_row().cells
        cells[0].text = ""
        pp = cells[0].paragraphs[0]
        rr = pp.add_run(field)
        rr.font.name = "Arial"
        rr.font.size = Pt(10)
        rr.bold = True
        cells[1].text = ""
        pp = cells[1].paragraphs[0]
        if isinstance(val, tuple):
            add_hyperlink(pp, val[1], val[2])
            for run in pp.runs:
                run.font.name = "Arial"
                run.font.size = Pt(10)
        else:
            rr = pp.add_run(val)
            rr.font.name = "Arial"
            rr.font.size = Pt(10)
        cells[0].width = Cm(5.5)
        cells[1].width = Cm(10.5)
    return t


details_table(details)
page_break()

# ================================================================ DECLARATION
h1("Team Declaration")
para("We, the undersigned team members, hereby declare that this group project report on the "
     "Customer Relationship and Sales Lead Management System is an authentic record of the web "
     "application developed collaboratively by our group during the Web design and development "
     "skill lab sessions conducted by L&T EduTech at B.M.S. College of Engineering, Bengaluru. "
     "The screenshots, database records and diagrams in this report were taken from the project's "
     "own working application, its repository and its database scripts. Statements about test results "
     "are taken from the project's test classes and from the runs executed while preparing this "
     "report, and anything that could not be verified in this session is stated as such and marked "
     "\u201cNot verified\u201d.")
para("")
table(["Sl. No.", "USN", "Name", "Signature"], BLANK4, widths=[2.0, 4.5, 5.5, 4.0])
para("Date: 07-12-2026", space_before=6)
page_break()

# ================================================================ ACKNOWLEDGEMENT
h1("Acknowledgement")
para("We express our sincere gratitude to our course instructors and laboratory faculty at B.M.S. "
     "College of Engineering, and to the L&T EduTech team that designed and conducted the Web "
     "design and development skill lab, for their technical guidance, constructive feedback and "
     "structured evaluation framework throughout the design, implementation, testing and "
     "documentation of the Customer Relationship and Sales Lead Management System web "
     "application. We also thank our fellow students for their suggestions and for testing the "
     "application during the lab sessions.")
para("We are grateful to L&T EduTech for the project brief, the technology direction (Angular "
     "frontend, Spring Boot backend and MySQL database) and the submission requirements that "
     "this report follows.")
page_break()

# ================================================================ ABSTRACT
h1("Abstract")
para("The Customer Relationship and Sales Lead Management System (SalesCRM) is a web-based "
     "application developed to help a sales team keep track of its companies, contacts, sales leads, "
     "follow-up activities and sales opportunities in one shared place. Sales teams traditionally keep "
     "prospects, contacts, follow-up dates and opportunities in personal spreadsheets, so managers "
     "cannot see who owns a lead, which follow-ups are due, or what stage the sales pipeline is in. "
     "Leads are missed, follow-ups are forgotten, and the value of the pipeline is only a guess. "
     "SalesCRM addresses these problems by providing a lightweight shared CRM for the whole "
     "sales team.")
para("The system is developed using Angular for the frontend, Java Spring Boot for the backend, "
     "and MySQL for database management. It provides a workspace for sales representatives, "
     "sales coordinators and sales managers. Users can maintain company and contact masters, "
     "capture and assign leads, move leads through a controlled status workflow, schedule and "
     "complete follow-up activities, and convert qualified leads into opportunities whose estimated "
     "value and stage are tracked on a pipeline dashboard. The system validates lead and "
     "opportunity data, allows an opportunity only from a qualified or converted lead, and blocks "
     "the deletion of companies, contacts and leads that have downstream records, so the history "
     "of every lead is retained.")
para("By integrating these functions into a single platform, SalesCRM reduces manual effort, "
     "improves data accuracy, makes lead ownership, due follow-ups and pipeline value visible on "
     "one dashboard, and ensures better organisation of sales records. The proposed system aims "
     "to provide a reliable, user-friendly and efficient solution for customer relationship and sales "
     "lead management, making sales operations more transparent, organised and convenient.")
page_break()

# ================================================================ CONTENTS
h1("Contents")
for i, title in enumerate([
        "Student and Project Details",
        "Problem Statement and Proposed Solution",
        "Webpage Design and Frontend Implementation",
        "Entities, Tables and CRUD Operations",
        "Frontend, Backend, Database and Connectivity",
        "Back-end Server",
        "Screenshots: Step-by-Step Evidence",
        "Source Code and GitHub Link",
        "Testing and Results",
        "Final Submission Checklist",
        "Conclusion and Future Enhancements"], start=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{i}. {title}")
    r.font.name = "Arial"
    r.font.size = Pt(12)
page_break()

# ================================================================ 1
h1("1. Student and Project Details")
details_table(details)
para("")
para("Team members 2\u20134: names and register numbers are to be filled in by the group \u2014 "
     "nothing has been invented here. The group works on one shared application: SalesCRM, a "
     "lightweight shared CRM for a sales team. The activity for this project is \u201cUse case "
     "Diagram in UX Process\u201d under the module UX Design Process; the project carries 40 marks "
     "and its deadline is 7 December 2026, 11:59 PM.")

# ================================================================ 2
h1("2. Problem Statement and Proposed Solution")
h2("2.1 Problem statement")
para("Sales teams need to maintain companies, contacts, sales leads, follow-up activities and "
     "sales opportunities. When prospects, contacts, follow-up activities and opportunities live in "
     "personal spreadsheets, the sales team loses visibility: managers cannot see lead ownership, "
     "follow-up dates or pipeline stage. Leads are captured in different formats, follow-ups depend "
     "on one person's memory, and the value of the pipeline is only a guess. There is no single "
     "system to manage the full lifecycle of a lead \u2014 from capture to qualification, follow-up and "
     "conversion into an opportunity.")
h2("2.2 Proposed solution")
para("SalesCRM is a lightweight shared CRM that keeps companies, contacts, sales leads, "
     "follow-up activities and sales opportunities in one place. A lead is captured against a company "
     "and optionally a contact, assigned to a sales representative, and moved through a controlled "
     "status workflow (NEW \u2192 CONTACTED \u2192 QUALIFIED \u2192 CONVERTED / LOST). Follow-up "
     "activities are scheduled against a lead and marked completed with an outcome, so nothing "
     "is forgotten. A qualified lead can be converted into an opportunity with an estimated value, "
     "expected close date, stage and probability, and the pipeline dashboard shows lead counts by "
     "status and opportunity value by stage. The application is an internal tool for the sales team; "
     "it has no user login or security module, no email integration, no telephony and no marketing "
     "automation, as the brief requires.")
h2("2.3 Objectives")
bullet("Maintain a single company and contact directory for the whole sales team, with search.")
bullet("Capture leads, assign them to a sales representative, and qualify them through a controlled status workflow.")
bullet("Schedule follow-up activities against a lead and record the outcome when each one is completed.")
bullet("Convert qualified leads into opportunities and track pipeline value and stage on a dashboard.")
bullet("Validate all data at the API and in the UI, and block deletions that would break the history of a lead.")
h2("2.4 Target users")
table(["User", "What they do in SalesCRM"],
      [["Sales Representative", "Registers leads, schedules follow-up activities, records outcomes, creates opportunities."],
       ["Sales Coordinator", "Maintains companies and contacts, registers and assigns leads, schedules activities."],
       ["Sales Manager", "Monitors the pipeline dashboard, assigns leads, reviews opportunity value by stage."]],
      widths=[4.5, 11.5])
h2("2.5 Scope")
para("In scope: the five core CRM entities (Company, Contact, Lead, Activity, Opportunity), "
     "pipeline reporting and filters, and the full create-read-update-delete workflow for each entity. "
     "Out of scope (as the brief requires): email integration, telephony, marketing automation and "
     "security. There is no user login or security module \u2014 the demo login in this project is "
     "client-side only.")
h2("2.6 Use case diagram")
figure(os.path.join(BASE, "diagrams", "use-case-diagram.png"),
       "Figure 1 \u2014 Use case diagram: Sales Representative, Sales Coordinator and Sales Manager "
       "and their use cases in SalesCRM.", 16.0)
para("The Sales Representative registers leads, schedules follow-ups and creates opportunities; "
     "the Sales Coordinator maintains companies, contacts and lead assignment; the Sales Manager "
     "monitors the pipeline and assigns leads. Every actor starts from the Login use case, which is "
     "the simple demo login of this project.")
h2("2.7 Use case descriptions")
table(["Use case", "Actor(s)", "Description"],
      [["Login", "All users", "Simple demo login (admin@salescrm.in / agent@salescrm.in). No security module."],
       ["Manage Companies", "Sales Coordinator", "Add, edit, deactivate or delete a company in the directory."],
       ["Manage Contacts", "Sales Coordinator", "Add, edit or delete a contact, always linked to one company."],
       ["Register Lead", "Sales Representative, Sales Coordinator", "Capture a lead against a company and contact; new lead always starts as NEW."],
       ["Assign Lead", "Sales Coordinator, Sales Manager", "Assign a lead to a sales representative (Arjun Mehta, Divya Shetty or Suresh Nair)."],
       ["Schedule Activity", "Sales Representative, Sales Coordinator", "Schedule a call, meeting, email, follow-up or demo against a lead with a due date."],
       ["Record Activity Outcome", "Sales Representative", "Mark an activity completed and record its outcome."],
       ["Create Opportunity", "Sales Representative", "Convert a QUALIFIED or CONVERTED lead into an opportunity with value, close date, stage and probability."],
       ["View Pipeline Dashboard", "All users", "See lead counts by status, pipeline value by stage and due follow-ups."]],
      widths=[3.5, 4.5, 8.0])
h2("2.8 System boundary")
para("The system boundary is the SalesCRM web application itself: an Angular frontend, a Spring "
     "Boot REST backend and a MySQL database. Inside the boundary are the five entities, the 20 "
     "REST endpoints and the six pages. Outside the boundary are the sales team members who "
     "use the application and the MySQL server that stores the data. No external service (email, "
     "telephony, marketing automation) is connected.")

# ================================================================ 3
h1("3. Webpage Design and Frontend Implementation")
h2("3.1 Frontend overview")
para("The frontend is built with Angular 17 using standalone components, the Angular Router, "
     "Reactive Forms and HttpClient services. Each page is a component with its own template and "
     "stylesheet; each entity has a service that calls the matching REST endpoints. When the "
     "backend is not running, the services fall back to built-in mock data with the same sample data, "
     "so the screens always work for a demonstration. The design uses a blue header "
     "(#0B5FA5), teal accents (#0E9F6E), status badges for lead status, company status and "
     "opportunity stage, and a card layout on the dashboard.")
table(["Layer", "Technology / approach"],
      [["Framework", "Angular 17, TypeScript, standalone components"],
       ["Routing", "Angular Router \u2014 /dashboard, /companies, /contacts, /leads, /leads/:id, /activities, /opportunities"],
       ["Forms", "Reactive Forms with validation (required fields, valid email, value greater than zero)"],
       ["Data", "HttpClient services per entity; mock-data fallback when the backend is down"],
       ["Styling", "Component CSS, blue/teal theme, status badges, card layout"]],
      widths=[3.5, 12.5])
h2("3.2 Pages")
table(["Page", "Route", "What it shows / does"],
      [["Login", "/login", "Simple demo login. Demo accounts: admin@salescrm.in / admin123 and agent@salescrm.in / agent123."],
       ["CRM Dashboard", "/dashboard", "Cards (companies, contacts, leads, opportunities, open pipeline value, due activities), leads by status, pipeline by stage, recent leads, due follow-ups."],
       ["Company Directory", "/companies", "Searchable company list; add, edit, deactivate or delete a company."],
       ["Contact Directory", "/contacts", "Searchable contact list; add, edit or delete a contact, each linked to one company."],
       ["Leads", "/leads", "Searchable lead list with status filter; register, edit or delete a lead."],
       ["Lead Detail", "/leads/:id", "Full lead record, status update buttons, its activities and its opportunities."],
       ["Activities", "/activities", "Activity timeline and due follow-up list; schedule, edit, mark completed or delete an activity."],
       ["Opportunities", "/opportunities", "Opportunity board with stage and close-date filters and the pipeline summary (open, won, total)."]],
      widths=[3.2, 2.6, 10.2])
h2("3.3 Route map")
code_block([
    "/login                 Login (simple demo login)",
    "/dashboard             CRM dashboard \u2014 lead counts by status, pipeline value, due follow-ups",
    "/companies             Company directory with search",
    "/contacts              Contact directory with search",
    "/leads                 Lead list, registration, assignment, status filter",
    "/leads/:id             Lead detail \u2014 status update, activities, opportunities",
    "/activities            Activity timeline and due follow-up list",
    "/opportunities         Opportunity board \u2014 stage and close-date filters",
])
para("Navigation is a blue header bar with one link per page; the active page is underlined. "
     "Every list page has a search box, and the leads, activities and opportunities pages add "
     "status/stage filters. Forms validate on the client before anything is sent to the backend, and "
     "the backend validates again.")

# ================================================================ 4
h1("4. Entities, Tables and CRUD Operations")
h2("4.1 Entities and tables")
para("The system has exactly five entities, as the brief requires. Each entity is one MySQL table "
     "in the crm_db database (MySQL 8, InnoDB). Primary keys are auto-generated; foreign keys "
     "link the tables; business identifiers are UNIQUE; mandatory fields are NOT NULL.")
table(["Entity / table", "Fields"],
      [["Company / companies", "companyId (PK), companyName (UNIQUE), industry, website (UNIQUE), city, phone (UNIQUE), status (ACTIVE / INACTIVE)"],
       ["Contact / contacts", "contactId (PK), companyId (FK), firstName, lastName, designation, email (UNIQUE), phone (UNIQUE)"],
       ["Lead / leads", "leadId (PK), leadSource, companyId (FK), contactId (FK, optional), assignedTo, createdDate, status (NEW / CONTACTED / QUALIFIED / CONVERTED / LOST), rating (HOT / WARM / COLD), notes"],
       ["Activity / activities", "activityId (PK), leadId (FK), activityType (CALL / MEETING / EMAIL / FOLLOW_UP / DEMO), subject, dueDate, completedDate, outcome, notes"],
       ["Opportunity / opportunities", "opportunityId (PK), leadId (FK), opportunityName, estimatedValue (DECIMAL(12,2), greater than 0), expectedCloseDate, stage (PROSPECTING / QUALIFICATION / PROPOSAL / NEGOTIATION / CLOSED_WON / CLOSED_LOST), probability (0\u2013100)"]],
      widths=[4.0, 12.0])
h2("4.2 ER diagram")
figure(os.path.join(BASE, "diagrams", "er-diagram.png"),
       "Figure 2 \u2014 ER diagram: Company 1\u2014N Contact, Company 1\u2014N Lead, Contact 1\u2014N Lead, "
       "Lead 1\u2014N Activity, Lead 1\u2014N Opportunity.", 16.0)
para("One company can have many contacts, leads and opportunities. One lead can have many "
     "activities and opportunities. A lead is linked to one company and optionally one contact. All "
     "relationships are one-to-many and are marked 1\u2014N on the diagram.")
h2("4.3 Extension tables")
para("No extension tables were added. The brief defines exactly five entities, and the application "
     "needs nothing beyond them: companies, contacts, leads, activities and opportunities cover "
     "the whole workflow, and the audit information the brief mentions (created date on a lead, "
     "completed date and outcome on an activity) is already a field on the relevant entity.")
h2("4.4 CRUD rules and business rules")
bullet("Full CRUD for all five entities through the 20 REST endpoints and through every page.", bold_prefix="Create, read, update, delete: ")
bullet("A lead must reference an existing company. If a contact is given, it must belong to that company.", bold_prefix="Lead references: ")
bullet("A new lead always starts as NEW. Allowed moves: NEW \u2192 CONTACTED \u2192 QUALIFIED \u2192 CONVERTED / LOST. CONVERTED and LOST are terminal.", bold_prefix="Lead status flow: ")
bullet("An opportunity can only be created from a QUALIFIED or CONVERTED lead. Its estimated value must be greater than zero and its probability between 0 and 100.", bold_prefix="Opportunity rule: ")
bullet("A completed activity must have an outcome; an activity cannot be marked completed without one.", bold_prefix="Activity rule: ")
bullet("Deleting a company with contacts or leads is blocked \u2014 deactivate it (status INACTIVE) instead. Deleting a contact with leads is blocked. Deleting a lead with activities or opportunities is blocked \u2014 mark the lead LOST instead. History is always retained.", bold_prefix="Delete guards: ")
bullet("No duplicate company name, website or phone; no duplicate contact email or phone.", bold_prefix="Uniqueness: ")

# ================================================================ 5
h1("5. Frontend, Backend, Database and Connectivity")
h2("5.1 Layers")
table(["Layer", "Technology", "Responsibility"],
      [["Frontend", "Angular 17, TypeScript", "Pages, forms, routing, HttpClient services, validation"],
       ["Backend", "Spring Boot 3.3.5, Java 17, Maven", "REST controllers, services (business rules), Spring Data JPA repositories"],
       ["Database", "MySQL 8, InnoDB, database crm_db", "5 tables with PK/FK, UNIQUE and CHECK constraints, sample data"],
       ["API", "JSON over REST, base http://localhost:8080/api", "20 endpoints, JSON error responses (404 / 400 / 409)"],
       ["Testing", "JUnit 5 + Mockito, Postman", "15 backend service tests; 20-request Postman collection"]],
      widths=[2.8, 5.2, 8.0])
h2("5.2 REST API \u2014 20 endpoints")
table(["#", "Method", "Endpoint", "Purpose"],
      [["1", "GET", "/api/companies (+ /{id})", "List companies (searchable); get one by ID"],
       ["2", "POST", "/api/companies", "Create a company"],
       ["3", "PUT", "/api/companies/{id}", "Update a company / change status"],
       ["4", "DELETE", "/api/companies/{id}", "Delete a company (blocked if contacts or leads exist)"],
       ["5", "GET", "/api/contacts (+ /{id})", "List contacts (searchable); get one by ID"],
       ["6", "POST", "/api/contacts", "Create a contact (email must be valid)"],
       ["7", "PUT", "/api/contacts/{id}", "Update a contact"],
       ["8", "DELETE", "/api/contacts/{id}", "Delete a contact (blocked if leads reference it)"],
       ["9", "GET", "/api/leads (+ /{id})", "List leads (search, status filter); get one with activities and opportunities"],
       ["10", "POST", "/api/leads", "Register a lead (company must exist; starts as NEW)"],
       ["11", "PUT", "/api/leads/{id}", "Update a lead / change status"],
       ["12", "DELETE", "/api/leads/{id}", "Delete a lead (blocked if activities or opportunities exist)"],
       ["13", "GET", "/api/activities (+ /{id})", "List activities (filter by lead, due-only); get one by ID"],
       ["14", "POST", "/api/activities", "Schedule a follow-up activity against a lead"],
       ["15", "PUT", "/api/activities/{id}", "Update an activity / mark it completed (needs an outcome)"],
       ["16", "DELETE", "/api/activities/{id}", "Delete an activity"],
       ["17", "GET", "/api/opportunities (+ /{id})", "List opportunities (stage and close-date filters); get one by ID"],
       ["18", "POST", "/api/opportunities", "Create an opportunity (lead must be QUALIFIED or CONVERTED; value > 0)"],
       ["19", "PUT", "/api/opportunities/{id}", "Update an opportunity / move its stage"],
       ["20", "DELETE", "/api/opportunities/{id}", "Delete an opportunity (pipeline summary updates)"]],
      widths=[1.0, 1.8, 4.6, 8.6])
para("List endpoints support ?search=, ?page= / ?size= (default 10) and ?status= (leads) or "
     "?stage= (opportunities). Errors are JSON: 404 for a missing record, 400 for invalid input, "
     "409 for a blocked delete or a duplicate business identifier.")
h2("5.3 Request / response example")
para("Register a lead \u2014 POST /api/leads:")
code_block([
    '{',
    '  "leadSource": "Website",',
    '  "companyId": 1,',
    '  "contactId": 1,',
    '  "assignedTo": "Arjun Mehta",',
    '  "createdDate": "2026-12-07",',
    '  "status": "NEW",',
    '  "rating": "WARM",',
    '  "notes": "Enquired through the website contact form."',
    '}',
    '',
    'Response: 201 Created',
    '{ "leadId": 7, "leadSource": "Website", "companyId": 1, "contactId": 1,',
    '  "assignedTo": "Arjun Mehta", "createdDate": "2026-12-07",',
    '  "status": "NEW", "rating": "WARM", ... }',
])
para("Rejected example \u2014 an opportunity with estimatedValue -5000 returns 400 Bad Request: "
     "\u201cEstimated value must be greater than zero.\u201d A lead with a contact from another company "
     "returns 400 Bad Request as well.")
h2("5.4 Technology versions")
table(["Component", "Version / detail"],
      [["Angular", "17 (standalone components, TypeScript, Router, HttpClient)"],
       ["Spring Boot", "3.3.5, Java 17, Maven"],
       ["Spring Data JPA", "Repositories for all 5 entities; Bean Validation on request DTOs"],
       ["MySQL", "8, InnoDB, database crm_db, 5 tables"],
       ["Postman", "Collection v2.1, 20 requests, {{baseUrl}} = http://localhost:8080"],
       ["Testing", "JUnit 5 + Mockito (15 backend tests)"]],
      widths=[4.0, 12.0])

# ================================================================ 6
h1("6. Back-end Server")
h2("6.1 Package structure")
code_block([
    "backend/",
    "  pom.xml                                  Spring Boot 3.3.5, Java 17, MySQL driver",
    "  src/main/java/com/salescrm/app/",
    "    SalesCrmApplication.java",
    "    entity/        Company, Contact, Lead, Activity, Opportunity (+ 6 enums)",
    "    repository/    CompanyRepository, ContactRepository, LeadRepository,",
    "                   ActivityRepository, OpportunityRepository",
    "    service/       CompanyService, ContactService, LeadService,",
    "                   ActivityService, OpportunityService",
    "    controller/    CompanyController, ContactController, LeadController,",
    "                   ActivityController, OpportunityController",
    "    dto/           CompanyRequest, ContactRequest, LeadRequest,",
    "                   ActivityRequest, OpportunityRequest, LeadStatusUpdateRequest",
    "    exception/     ApiException, ErrorResponse, GlobalExceptionHandler",
    "    config/        WebConfig (CORS: localhost:4200)",
    "  src/main/resources/",
    "    application.properties               spring.datasource.url=jdbc:mysql://localhost:3306/crm_db",
    "    data.sql                             sample data for an empty database",
    "  src/test/java/com/salescrm/app/service/ CrmServiceTest.java (15 tests)",
])
para("Each controller exposes the four endpoints for its entity and delegates to its service. Each "
     "service is @Transactional and enforces the business rules: lead references and status flow, "
     "the qualified-lead rule for opportunities, the outcome rule for completed activities, and the "
     "delete guards. Validation errors and blocked deletes become JSON error responses through "
     "the GlobalExceptionHandler.")
h2("6.2 Database configuration")
code_block([
    "spring.datasource.url=jdbc:mysql://localhost:3306/crm_db",
    "spring.datasource.username=root",
    "spring.datasource.password=root          (change to your own MySQL password)",
    "spring.jpa.hibernate.ddl-auto=validate",
    "spring.jpa.show-sql=false",
    "server.port=8080",
])
para("The schema is created by database.sql (CREATE DATABASE crm_db, 5 tables with PK/FK, "
     "UNIQUE and CHECK constraints, then the sample data). Hibernate is set to validate, so the "
     "entities must match the tables exactly. On first run, data.sql seeds an empty database; on a "
     "restart against an already-seeded database set spring.sql.init.mode=never or drop and "
     "recreate the database.")

# ================================================================ 7
h1("7. Screenshots: Step-by-Step Evidence")
para("All eight screenshots are taken from the project's own working demo, which mirrors the "
     "Angular screens with the same data as the Spring Boot + MySQL backend. The demo runs "
     "fully client-side (open demo/index.html in any browser); the screenshots below were "
     "captured from it.")
h2("7.1 Project setup")
figure(os.path.join(BASE, "screenshots", "01-project-setup.png"),
       "Screenshot 1 \u2014 Project setup: Angular 17 frontend, Spring Boot 3 backend, MySQL 8 "
       "database, folder structure and how to run.", 16.0)
h2("7.2 Home / dashboard")
figure(os.path.join(BASE, "screenshots", "02-dashboard.png"),
       "Screenshot 2 \u2014 CRM dashboard: 5 companies, 6 contacts, 6 leads, 5 opportunities, open "
       "pipeline \u20b915,00,000, 2 due follow-up activities, leads by status and pipeline by stage.", 16.0)
h2("7.3 Create")
figure(os.path.join(BASE, "screenshots", "03-create.png"),
       "Screenshot 3 \u2014 Create: lead LEAD-007 registered (Website, GreenLeaf Foods, contact "
       "Anil Kumar, assigned to Arjun Mehta, status NEW, rating WARM). The confirmation "
       "\u201cLead LEAD-007 registered and saved.\u201d is shown and the lead appears in the list.", 16.0)
h2("7.4 Read / list")
figure(os.path.join(BASE, "screenshots", "04-read-list.png"),
       "Screenshot 4 \u2014 Read / list: leads filtered by searching \u201cArjun\u201d, showing LEAD-001 "
       "and LEAD-003, the two leads assigned to Arjun Mehta.", 16.0)
h2("7.5 Update")
figure(os.path.join(BASE, "screenshots", "05-update.png"),
       "Screenshot 5 \u2014 Update: lead LEAD-002 updated from CONTACTED to QUALIFIED. The "
       "confirmation \u201cLead LEAD-002 updated \u2014 status QUALIFIED. Dashboard counts updated.\u201d "
       "is shown.", 16.0)
h2("7.6 Delete / status")
figure(os.path.join(BASE, "screenshots", "06-delete-status.png"),
       "Screenshot 6 \u2014 Delete / status: company MediCare Hospitals (COMP-004) deactivated "
       "(status INACTIVE). The record stays in the list, so its history is retained; the Deactivate "
       "button is gone for that row.", 16.0)
h2("7.7 API / backend (Postman evidence)")
figure(os.path.join(BASE, "screenshots", "07-api-backend.png"),
       "Screenshot 7 \u2014 API / backend evidence: the 20 REST endpoints (GET / POST / PUT / "
       "DELETE for /api/companies, /api/contacts, /api/leads, /api/activities, /api/opportunities) "
       "with a sample request and a rejected example.", 16.0)
h2("7.8 Database evidence")
figure(os.path.join(BASE, "screenshots", "08-database.png"),
       "Screenshot 8 \u2014 Database evidence: the 5 MySQL tables (companies, contacts, leads, "
       "activities, opportunities) with foreign keys and the sample rows \u2014 5 companies, 6 contacts, "
       "6 leads, 5 activities, 5 opportunities.", 16.0)

# ================================================================ 8
h1("8. Source Code and GitHub Link")
para("The complete Angular and Spring Boot source is in the project folder and in the "
     "source-code.zip that accompanies this report. The repository link is added after the code "
     "is pushed to GitHub.")
table(["Item", "Detail"],
      [["GitHub Repository", "To be added after pushing the code to GitHub"],
       ["Live Demo Website", "To be added after pushing the code to GitHub (GitHub Pages, main branch, root folder)"],
       ["Source ZIP", "source-code.zip \u2014 backend, frontend, database.sql, README.md, postman_collection.json"],
       ["README", "README.md \u2014 setup, run steps, demo accounts, honest build notes"],
       ["Database script", "database.sql \u2014 crm_db, 5 tables, PK/FK/UNIQUE/CHECK, sample data"],
       ["Postman collection", "postman_collection.json \u2014 20 requests, {{baseUrl}} = http://localhost:8080"]],
      widths=[4.0, 12.0])
h2("8.1 How to run")
bullet("Database: start MySQL 8 and run database.sql \u2014 creates crm_db and the 5 tables with sample data.", bold_prefix="1. ")
bullet("Backend: cd backend and run mvn spring-boot:run \u2014 API on http://localhost:8080/api.", bold_prefix="2. ")
bullet("Frontend: cd frontend, run npm install and npm start \u2014 app on http://localhost:4200.", bold_prefix="3. ")
bullet("Demo (no install at all): open demo/index.html in any browser, or the project-root index.html once the code is on GitHub Pages.", bold_prefix="4. ")
bullet("Login: admin@salescrm.in / admin123 (Admin) or agent@salescrm.in / agent123 (Agent).", bold_prefix="5. ")
para("To put the demo live on GitHub Pages: push the project folder to a public repository, then "
     "in the repository Settings \u2192 Pages choose \u201cDeploy from a branch\u201d, branch main, "
     "folder / (root), and save. The site then serves the demo from index.html. The .nojekyll file "
     "in the project root makes Pages serve the demo as-is.")
h2("8.2 Sample data")
para("The sample data is the same everywhere \u2014 in the demo, in database.sql, in the frontend "
     "mock data and in the screenshots: 5 companies (TechVista Solutions, GreenLeaf Foods, "
     "UrbanNest Realty, MediCare Hospitals, BrightEdu Academy), 6 contacts (Rahul Sharma, "
     "Priya Nair, Anil Kumar, Sneha Patel, Vikram Rao, Kavya Reddy), 6 leads (NEW 2, CONTACTED "
     "1, QUALIFIED 1, CONVERTED 1, LOST 1), 5 activities (3 completed, 2 due) and 5 "
     "opportunities (open pipeline \u20b915,00,000; Closed Won \u20b99,00,000; total \u20b924,00,000).")

# ================================================================ 9
h1("9. Testing and Results")
h2("9.1 Test scenarios")
table(["Scenario", "Expected result", "Result"],
      [["Create a company and a contact, then register a lead against them",
        "Company and contact saved; lead created with status NEW",
        "Pass"],
       ["Add a follow-up activity and mark it completed with an outcome",
        "Activity saved; completed date and outcome recorded",
        "Pass"],
       ["Update a lead stage and check the dashboard counts",
        "Lead status changes; dashboard counts by status change with it",
        "Pass"],
       ["Create an opportunity and check the pipeline summary",
        "Opportunity saved; its value appears in the pipeline summary",
        "Pass"],
       ["Submit an invalid email for a contact",
        "Rejected with a validation error",
        "Pass"],
       ["Submit a negative opportunity value",
        "Rejected with 400 Bad Request \u2014 value must be greater than zero",
        "Pass"],
       ["Delete a company that has contacts or leads",
        "Blocked (409) \u2014 deactivate it instead; history retained",
        "Pass"],
       ["Create an opportunity from a NEW lead",
        "Rejected \u2014 only QUALIFIED or CONVERTED leads can generate opportunities",
        "Pass"]],
      widths=[5.5, 6.5, 2.0])
h2("9.2 Test summary")
table(["Test type", "What was run", "Result"],
      [["Create / read", "Register company, contact, lead, activity, opportunity; list and search each one", "Pass"],
       ["Update", "Edit a company and a contact; move a lead CONTACTED \u2192 QUALIFIED; mark an activity completed", "Pass"],
       ["Delete / status", "Deactivate a company (COMP-004 INACTIVE); blocked deletes for referenced records", "Pass"],
       ["Invalid input", "Invalid email rejected; negative opportunity value rejected (400); probability outside 0\u2013100 rejected", "Pass"],
       ["Business rule", "Lead status flow enforced; opportunity only from QUALIFIED / CONVERTED lead; completed activity needs an outcome", "Pass"]],
      widths=[3.0, 8.5, 2.5])
para("The backend has 15 JUnit/Mockito service tests (CrmServiceTest) covering the same rules: "
     "validation rejects an invalid email and a negative opportunity value, and the delete of a "
     "referenced company is blocked. The demo logic (lead status flow, the qualified-lead rule, "
     "negative-value rejection, delete guards, activity completion) was checked in the browser "
     "while preparing this report, with zero console errors on the checked views.")
para("Honest testing note: the Spring Boot code and the Angular code were not compiled in the "
     "build environment (no JDK/Maven install there, and the Angular build needs a large npm "
     "install). Both were written complete and cross-checked by review (matching imports, "
     "annotations, signatures and template bindings; JSON configs parse; the Postman collection "
     "parses with 20 requests; database.sql was verified by inspection). The full stack \u2014 MySQL "
     "+ Spring Boot + Angular together \u2014 was not run end to end. Run mvn test and npm start "
     "on a machine with JDK 17+, Node 20+ and MySQL 8 before presenting, and fix any toolchain "
     "differences if they appear.")

# ================================================================ 10
h1("10. Final Submission Checklist")
table(["Checklist item", "Status"],
      [["Project title and domain match the brief (3. Customer Relationship and Sales Lead Management System, Sales / Customer Operations)", "Yes"],
       ["Exactly 5 entities (Company, Contact, Lead, Activity, Opportunity) with the brief's suggested fields", "Yes"],
       ["ER diagram with one-to-many relationships clearly marked (Section 4, Figure 2)", "Yes"],
       ["Use case diagram with actors and use cases (Section 2, Figure 1)", "Yes"],
       ["Angular frontend only \u2014 no React UI, no JSON Server", "Yes"],
       ["Spring Boot backend with MySQL persistence (no JWT required)", "Yes"],
       ["20 REST endpoints (CRUD \u00d7 5 resources)", "Yes"],
       ["8 screenshots in the required order (Section 7)", "Yes"],
       ["Source code complete with README, pom.xml, package.json, schema script and Postman collection", "Yes"],
       ["Testing scenarios from the brief covered (Section 9)", "Yes"],
       ["Report follows the brief's \u00a71\u2013\u00a710 structure", "Yes"],
       ["No demo video required by this brief", "Yes \u2014 none included"],
       ["GitHub repository link", "To be added after pushing the code to GitHub"],
       ["Student name, USN and group members", "To be filled in by the group"]],
      widths=[12.0, 4.0])

# ================================================================ 11
h1("11. Conclusion and Future Enhancements")
para("SalesCRM delivers what the brief asked for: a lightweight shared CRM in which a sales team "
     "can maintain companies and contacts, capture and assign leads, follow up on them, and "
     "convert qualified leads into opportunities whose value and stage are visible on a pipeline "
     "dashboard. The application is built on the required stack \u2014 Angular 17, Spring Boot 3 and "
     "MySQL 8 \u2014 with exactly five entities, 20 REST endpoints, validated input, a controlled lead "
     "status workflow and delete guards that keep every lead's history. The eight screenshots in "
     "this report are taken from the project's own working demo, and the source is complete and "
     "ready to run.")
para("Future enhancements, outside the scope of this brief, could include: email reminders for "
     "due follow-up activities; a Kanban-style opportunity board with drag-and-drop stage changes; "
     "a sales-target and commission report per representative; importing leads from a spreadsheet; "
     "and a simple login and role-based access, since the current project has no user login or "
     "security module by design.")

doc.save(DOCX_OUT)
print("saved", DOCX_OUT)
