# Rapport Audit — Fixes Applied

Audit date: 2026-05-25  
Constraint enforced throughout: **the system has two actors only — HR User and Administrator. There is no "Candidate" system user. Job applicants' CVs are data records (MongoDB documents), not platform users.**

---

## Fix 1 — Candidate actor removed from global use case diagram (chap02.tex)

**File:** `chapters/chap02.tex`  
**Location:** Global Use Case Diagram placeholder text (Figure 2.1)

**Problem:** The placeholder text listed "Candidate (Public)" as an actor with the use case "Register".

**Fix:** Changed actor to "HR Staff (Unauthenticated)" and use case to "Request Platform Access". The `/register` endpoint lets a future HR employee request a platform account — it is not used by job applicants.

---

## Fix 2 — Candidate actor and section title removed from Sprint 1 (chap03.tex)

**File:** `chapters/chap03.tex`  
**Locations:**
- Sprint 1 backlog table: section header "US-01 — Candidate Self-Registration"
- Sprint 1 use case diagram placeholder (Figure 3.1)
- Detailed use case table (Table 3.2), field "Actor"

**Problem:** All three locations named "Candidate (Public)" as the actor performing the registration use case.

**Fix:**
- Section header renamed to "US-01 — HR Staff Account Request"
- UC diagram placeholder updated: actor is now "HR Staff (Unauthenticated)", UC is "Request Platform Access"
- Table 3.2 Actor field changed from "Candidate (Public)" to "HR Staff (Unauthenticated)"

---

## Fix 3 — PostgreSQL description corrected (chap02.tex)

**File:** `chapters/chap02.tex`  
**Location:** Software Environment section, PostgreSQL bullet

**Problem:** The text said PostgreSQL persists "user accounts, candidate profiles, audit logs, and recruitment pipeline states". This is factually wrong. MongoDB stores candidates and audit logs. PostgreSQL is only used for Keycloak internal tables and Alfresco metadata.

**Fix:** Updated description to "PostgreSQL stores the internal metadata for Keycloak (user realm data) and Alfresco. All candidate profiles, audit logs, and recruitment data are stored in MongoDB."

---

## Fix 4 — Table style standardized in chap04.tex

**File:** `chapters/chap04.tex`  
**Problem:** All tables in Chapter 4 used `booktabs` style (`\toprule`, `\midrule`, `\bottomrule`) without borders or gray headers. Chapters 2 and 3 (as edited) use bordered tables with `\rowcolor{gray!20}` header rows and `\hline` separators.

**Fix:** Converted all 8 tables in chap04.tex to the bordered style with gray header rows to match the rest of the report.

---

## Fix 5 — Table style standardized in chap03.tex (Sprint 2 tables)

**File:** `chapters/chap03.tex`  
**Problem:** Tables 3.5, 3.6, and 3.7 (Sprint 2 section) still used `booktabs` style, while Tables 3.1–3.4 (Sprint 1, user-edited) used the bordered style.

**Fix:** Converted Tables 3.5, 3.6, and 3.7 to the bordered style with gray headers.

---

## No change needed — main.latex

`\usepackage{float}` is already present (line 24). The abstract and general introduction do not mention candidate self-registration. No fix required.

---

## No change needed — chap01.tex

The Security & RBAC feature row correctly reads "Keycloak OAuth2/OIDC with HR and ADMIN roles." No candidate reference present.

---

## No change needed — conclusion.tex

The "Candidate portal" item is framed as a **future improvement** (a planned feature for a future version). This is architecturally valid — the current system is HR/ADMIN only, and the conclusion correctly presents the portal as out-of-scope for this project.

---

## Summary of remaining TODOs (not errors, just placeholders)

- All `% TODO: \includegraphics{...}` lines in chap03 and chap04 mark places where real screenshots should be inserted.
- Cover page fields `[Student Full Name]`, `[Academic Supervisor Name]`, `[Company Supervisor Name]` need to be filled.
- The Gantt chart placeholder in chap02 (Figure 2.2) should be replaced with a real image.
