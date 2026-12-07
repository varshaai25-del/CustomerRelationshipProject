"""Diagrams for SalesCRM — same blue/teal style as InsurePro's diagrams.
ER diagram (Chen-style boxes, 1-N marked) and use case diagram."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch, Circle, FancyArrowPatch
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DIAG = os.path.join(BASE, "diagrams")
os.makedirs(DIAG, exist_ok=True)
BLUE = "#0B5FA5"
TEAL = "#0E9F6E"
DARK = "#1F3864"
GREY = "#5A6B7B"
LIGHT = "#F2F8FC"

# ---------------------------------------------------------------- ER diagram
fig, ax = plt.subplots(figsize=(15, 9.5))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis("off")
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

ax.text(7, 9.6, "SalesCRM \u2014 Customer Relationship and Sales Lead Management System",
        ha="center", va="center", fontsize=18, fontweight="bold", color=BLUE)
ax.text(7, 9.15, "Entity Relationship Diagram  \u2022  One-to-many relationships marked 1\u2014N",
        ha="center", va="center", fontsize=13, color=GREY)


def entity(x, y, w, h, title, attrs):
    """x,y = top-left corner in data coords; attrs = list of (text, kind)."""
    box = FancyBboxPatch((x, y - h), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.12",
                         facecolor="white", edgecolor=BLUE, linewidth=2, zorder=3)
    ax.add_patch(box)
    hdr = FancyBboxPatch((x, y - 0.55), w, 0.55,
                         boxstyle="round,pad=0.02,rounding_size=0.12",
                         facecolor=BLUE, edgecolor=BLUE, linewidth=2, zorder=4)
    ax.add_patch(hdr)
    ax.add_patch(plt.Rectangle((x, y - 0.55), w, 0.28, facecolor=BLUE,
                               edgecolor="none", zorder=4))
    ax.text(x + w / 2, y - 0.28, title, ha="center", va="center",
            fontsize=13, fontweight="bold", color="white", zorder=5)
    yy = y - 0.55
    for text, kind in attrs:
        yy -= 0.34
        wt = "bold" if kind == "pk" else "normal"
        col = DARK if kind != "fk" else BLUE
        ax.text(x + 0.18, yy, text, ha="left", va="center",
                fontsize=11, color=col, fontweight=wt, zorder=5)


def link(x1, y1, x2, y2, label1, label2):
    ax.plot([x1, x2], [y1, y2], color=GREY, lw=1.6, zorder=1)
    ax.text(x1, y1, label1, ha="center", va="center", fontsize=11,
            fontweight="bold", color=TEAL, zorder=5,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.text(x2, y2, label2, ha="center", va="center", fontsize=11,
            fontweight="bold", color=TEAL, zorder=5,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))


# Company — left top
entity(0.3, 8.6, 3.6, 3.35, "COMPANY", [
    ("companyId  PK", "pk"),
    ("companyName  UNIQUE", "normal"),
    ("industry", "normal"),
    ("website  UNIQUE", "normal"),
    ("city", "normal"),
    ("phone  UNIQUE", "normal"),
    ("status  (ACTIVE / INACTIVE)", "normal"),
])
# Contact — left bottom
entity(0.3, 4.3, 3.6, 3.35, "CONTACT", [
    ("contactId  PK", "pk"),
    ("companyId  FK", "fk"),
    ("firstName", "normal"),
    ("lastName", "normal"),
    ("designation", "normal"),
    ("email  UNIQUE", "normal"),
    ("phone  UNIQUE", "normal"),
])
# Lead — centre
entity(5.2, 8.6, 3.6, 3.9, "LEAD", [
    ("leadId  PK", "pk"),
    ("leadSource", "normal"),
    ("companyId  FK", "fk"),
    ("contactId  FK (optional)", "fk"),
    ("assignedTo", "normal"),
    ("createdDate", "normal"),
    ("status  (NEW..LOST)", "normal"),
    ("rating  (HOT / WARM / COLD)", "normal"),
    ("notes", "normal"),
])
# Activity — right top
entity(10.1, 8.6, 3.6, 3.35, "ACTIVITY", [
    ("activityId  PK", "pk"),
    ("leadId  FK", "fk"),
    ("activityType", "normal"),
    ("subject", "normal"),
    ("dueDate", "normal"),
    ("completedDate", "normal"),
    ("outcome", "normal"),
])
# Opportunity — right bottom
entity(10.1, 4.3, 3.6, 3.35, "OPPORTUNITY", [
    ("opportunityId  PK", "pk"),
    ("leadId  FK", "fk"),
    ("opportunityName", "normal"),
    ("estimatedValue  DECIMAL(12,2)", "normal"),
    ("expectedCloseDate", "normal"),
    ("stage", "normal"),
    ("probability  (0\u2013100)", "normal"),
])

# Relationships (1 at the parent end, N at the child end)
link(3.9, 7.6, 5.2, 7.6, "1", "N")        # Company 1-N Lead
link(2.1, 5.25, 2.1, 4.3, "1", "N")        # Company 1-N Contact (vertical)
link(3.9, 3.4, 5.2, 5.9, "1", "N")         # Contact 1-N Lead (contact is optional on a lead)
link(8.8, 7.6, 10.1, 7.6, "1", "N")       # Lead 1-N Activity
link(8.8, 5.5, 10.1, 3.4, "1", "N")       # Lead 1-N Opportunity

ax.text(7, 0.75, "One company can have many contacts, leads and opportunities.  "
                 "One lead can have many activities and opportunities.  "
                 "A lead is linked to one company and optionally one contact.",
        ha="center", va="center", fontsize=11, style="italic", color=GREY)
ax.text(7, 0.35, "All tables use MySQL InnoDB with auto-generated primary keys, "
                 "foreign keys, UNIQUE business identifiers and NOT NULL mandatory fields.",
        ha="center", va="center", fontsize=11, style="italic", color=GREY)

plt.tight_layout()
plt.savefig(os.path.join(DIAG, "er-diagram.png"), dpi=200, bbox_inches="tight")
plt.savefig(os.path.join(DIAG, "er-diagram.pdf"), bbox_inches="tight")
print("saved er-diagram")
plt.close()

# ------------------------------------------------------- Use case diagram
fig, ax = plt.subplots(figsize=(15, 9.5))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis("off")
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

ax.text(7, 9.65, "SalesCRM \u2014 Customer Relationship and Sales Lead Management System",
        ha="center", va="center", fontsize=19, fontweight="bold", color=BLUE)
ax.text(7, 9.2, "Use Case Diagram  \u2022  Actors and their use cases",
        ha="center", va="center", fontsize=13, color=GREY)

box = FancyBboxPatch((3.6, 2.3), 6.8, 6.3,
                     boxstyle="round,pad=0.12,rounding_size=0.25",
                     facecolor=LIGHT, edgecolor=BLUE, linewidth=2.2)
ax.add_patch(box)
ax.text(7.0, 8.35, "SalesCRM System", ha="center", va="center",
        fontsize=14, fontweight="bold", color=BLUE)

use_cases = {
    "login":       (5.5, 7.75, ["Login"]),
    "companies":   (5.5, 6.55, ["Manage", "Companies"]),
    "contacts":    (5.5, 5.35, ["Manage", "Contacts"]),
    "register":    (5.5, 4.15, ["Register", "Lead"]),
    "assign":      (5.5, 2.95, ["Assign Lead"]),
    "activity":    (8.5, 7.15, ["Schedule", "Activity"]),
    "outcome":     (8.5, 5.95, ["Record Activity", "Outcome"]),
    "opportunity": (8.5, 4.75, ["Create", "Opportunity"]),
    "pipeline":    (8.5, 3.55, ["View Pipeline", "Dashboard"]),
}
for key, (x, y, lines) in use_cases.items():
    ax.add_patch(Ellipse((x, y), 2.65, 0.9, facecolor="white",
                         edgecolor=BLUE, linewidth=1.8, zorder=3))
    ax.text(x, y, "\n".join(lines), ha="center", va="center",
            fontsize=11.5, color=DARK, zorder=4)


def actor(x, y, label):
    ax.add_patch(Circle((x, y + 0.55), 0.28, facecolor="white",
                        edgecolor=DARK, linewidth=2, zorder=4))
    ax.plot([x, x], [y + 0.27, y - 0.55], color=DARK, lw=2, zorder=4)
    ax.plot([x - 0.45, x + 0.45], [y + 0.05, y + 0.05], color=DARK, lw=2, zorder=4)
    ax.plot([x, x - 0.4], [y - 0.55, y - 1.25], color=DARK, lw=2, zorder=4)
    ax.plot([x, x + 0.4], [y - 0.55, y - 1.25], color=DARK, lw=2, zorder=4)
    ax.text(x, y - 1.55, label, ha="center", va="top", fontsize=12,
            fontweight="bold", color=DARK, zorder=4)


actor(1.5, 7.3, "Sales\nRepresentative")
actor(1.5, 3.9, "Sales\nCoordinator")
actor(12.5, 7.3, "Sales\nManager")


def link2(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=GREY, lw=1.4, zorder=2)


# Sales Representative (left, top) -> login, register, activity, outcome, opportunity, pipeline
for k in ("login", "register", "activity", "outcome", "opportunity", "pipeline"):
    x, y, _ = use_cases[k]
    link2(2.0, 7.3, x - 1.35, y)
# Sales Coordinator (left, bottom) -> login, companies, contacts, register, assign, activity, pipeline
for k in ("login", "companies", "contacts", "register", "assign", "activity", "pipeline"):
    x, y, _ = use_cases[k]
    link2(2.0, 3.9, x - 1.35, y)
# Sales Manager (right, top) -> login, pipeline, opportunity, assign
for k in ("login", "pipeline", "opportunity", "assign"):
    x, y, _ = use_cases[k]
    link2(12.0, 7.3, x + 1.35, y)

ax.text(7, 0.9, "The Sales Representative registers leads, schedules follow-ups and creates opportunities; "
                 "the Sales Coordinator maintains companies, contacts and lead assignment; "
                 "the Sales Manager monitors the pipeline and assigns leads.",
        ha="center", va="center", fontsize=10.5, style="italic", color=GREY)

plt.tight_layout()
plt.savefig(os.path.join(DIAG, "use-case-diagram.png"), dpi=200, bbox_inches="tight")
plt.savefig(os.path.join(DIAG, "use-case-diagram.pdf"), bbox_inches="tight")
print("saved use-case-diagram")
