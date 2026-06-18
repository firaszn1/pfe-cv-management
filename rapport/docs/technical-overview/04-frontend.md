# Frontend Architecture

**Framework:** Angular 20.3.0 · **Style:** Standalone Components · **Language:** TypeScript 5.9.2

---

## Project Structure

```
cv-filter-front/src/app/
├── app.ts                    # Root component (nav bar, theme toggle, logout)
├── app.routes.ts             # Route definitions
├── app.config.ts             # App-level providers (HTTP client, Keycloak)
├── keycloak.ts               # Keycloak initialization (realm, client, redirects)
├── pages/
│   ├── dashboard/            # Analytics overview
│   ├── upload/               # CV upload form
│   ├── candidates/           # Search, filter, rank, AI mode
│   ├── edit-candidate/       # Full candidate profile editor
│   ├── register/             # Public self-registration
│   ├── admin-users/          # User management (ADMIN)
│   ├── admin-audit-logs/     # Audit trail viewer (ADMIN)
│   └── admin-diagnostics/    # System health (ADMIN)
├── components/
│   └── smart-hr-assistant/   # AI chatbot (FAB overlay)
├── services/
│   ├── candidate.service.ts
│   ├── chat.service.ts
│   ├── auth.service.ts
│   ├── admin-user.service.ts
│   ├── toast.service.ts
│   └── alert.service.ts
├── guards/
│   └── auth.guard.ts
└── interceptors/
    └── auth.interceptor.ts
```

---

## Pages / Components

### DashboardComponent (`/dashboard`)

**Purpose:** Analytics at a glance.

Displays:
- Total candidate count
- Seniority breakdown (Junior / Mid / Senior)
- Top skills distribution
- Recent uploads

Data source: `GET /api/hr/dashboard/stats`

---

### UploadComponent (`/upload`)

**Purpose:** HR uploads new CVs.

Features:
- Drag-and-drop or file picker
- Client-side validation: PDF/DOCX only, max 10 MB
- Upload progress indicator
- Success/error toast notifications

Data flow: `POST /api/hr/candidates/upload` (multipart form data)

---

### CandidatesComponent (`/candidates`)

**Purpose:** The main search and ranking interface. The most feature-rich page.

**Modes:**
1. **Browse mode** — paginated list with column filters (skill, seniority, status)
2. **AI Quick Search** — natural language input (e.g., "senior Angular developer") → ranked results with score breakdown
3. **Job Description Mode** — paste full job description → AI extracts requirements → ranked candidates with match explanations

**Per-result actions:** view profile, view CV, shortlist, update status

Data sources:
- `POST /api/hr/candidates/filter` — structured filter
- `POST /api/hr/candidates/smart-search` — AI search
- `POST /api/job-match` — JD matching

---

### EditCandidateComponent (`/candidates/edit/:id`)

**Purpose:** View and edit a parsed candidate profile.

Features:
- All parsed fields editable (name, email, skills, education, experience, etc.)
- Inline CV viewer (PDF rendered in browser via streaming endpoint)
- CV download button
- Shortlist toggle
- Status dropdown (NEW → HIRED pipeline)
- Compare button (select multiple candidates)
- Generate interview kit button

Data sources:
- `GET /api/hr/candidates/{id}`
- `PUT /api/hr/candidates/{id}`
- `GET /api/hr/candidates/{id}/cv/view`
- `GET /api/hr/candidates/{id}/cv/download`
- `POST /api/hr/candidates/compare`
- `POST /api/interview-kit/{id}`

---

### RegisterComponent (`/register`)

**Purpose:** Public self-registration form (no auth required).

Flow:
1. User fills in username, email, first/last name
2. `POST /api/auth/register-request` → creates disabled Keycloak user with no roles
3. Admin sees request in `/admin/users` as "pending"
4. Admin approves → user gets `HR` role and is enabled

---

### AdminUsersComponent (`/admin/users`) — ADMIN only

**Purpose:** Full user lifecycle management.

Features:
- List all users with role badges
- Pending registrations tab with approve/reject actions
- Create new user (admin-initiated)
- Edit user fields
- Enable/disable account
- Assign/revoke roles
- Delete user

Data sources: `AdminUserService` → Keycloak Admin REST API via backend proxy

---

### AdminAuditLogsComponent (`/admin/audit-logs`) — ADMIN only

**Purpose:** Compliance and activity trail.

Filters:
- Actor username (free text)
- Action type (dropdown: CV_UPLOADED, CANDIDATE_DELETED, etc.)
- Target type (CANDIDATE / USER / AI)
- Keyword

Displays paginated table with timestamp, actor, action, target, and details.

Data source: `GET /api/admin/audit-logs`

---

### AdminDiagnosticsComponent (`/admin/diagnostics`) — ADMIN only

**Purpose:** System health and maintenance.

Features:
- Candidate count, embedding coverage %, Alfresco sync status
- Document state breakdown (ACTIVE / MISSING / UNVERIFIED)
- "Verify Alfresco References" button — triggers batch check
- "Regenerate All Embeddings" button — recomputes vectors

Data sources: `GET /api/admin/diagnostics`, `POST /api/admin/maintenance/verify-alfresco`, `POST /api/admin/embeddings/regenerate`

---

### SmartHrAssistantComponent (FAB overlay)

**Purpose:** Floating chatbot available on all pages.

Features:
- FAB (floating action button) in bottom-right corner
- Expandable panel with conversation history
- Typed message input
- Backend intent recognition (search, filter, compare, summary, interview_kit)
- Suggested action buttons in responses (e.g., "View candidate", "Generate kit")
- Optional candidate context: chat about the currently viewed candidate

Data source: `POST /api/chat`

---

## Services

### CandidateService

HTTP service wrapping all candidate-related endpoints. Methods:
- `uploadCv(file: File)` → `Observable<Candidate>`
- `getCandidates(page, size, sort)` → `Observable<Page<Candidate>>`
- `getCandidate(id)` → `Observable<Candidate>`
- `updateCandidate(id, dto)` → `Observable<Candidate>`
- `deleteCandidate(id)` → `Observable<void>`
- `setStatus(id, status)` → `Observable<Candidate>`
- `toggleShortlist(id)` → `Observable<Candidate>`
- `viewCv(id)` → streaming URL (opened in iframe)
- `downloadCv(id)` → triggers browser download
- `filterCandidates(filterDto)` → `Observable<Candidate[]>`
- `smartSearch(query)` → `Observable<ScoredCandidate[]>`
- `getDashboardStats()` → `Observable<DashboardStats>`
- `compareCandidates(ids)` → `Observable<ComparisonResult>`
- `matchJob(description)` → `Observable<ScoredCandidate[]>`
- `getInterviewKit(id)` → `Observable<InterviewKit>`
- `exportCandidate(id)` → triggers PDF download
- `exportShortlist()` → triggers PDF download

### ChatService

- `sendMessage(message, conversationId?, candidateContext?)` → `Observable<ChatResponse>`

### AuthService

- Wraps `keycloak.js` instance
- `getToken()` → current Bearer token string
- `getUsername()` → logged-in username
- `getRoles()` → `string[]` (realm roles)
- `isAdmin()` → `boolean`
- `logout()` → redirect to Keycloak logout

### AdminUserService

HTTP service for all admin user management endpoints:
- `getAllUsers()`, `getPendingUsers()`, `createUser(dto)`, `updateUser(id, dto)`
- `approveUser(id)`, `rejectUser(id)`, `deleteUser(id)`
- `setEnabled(id, enabled)`, `setRoles(id, roles)`
- `getAuditLogs(filters, page)` → `Observable<Page<AuditLog>>`

### ToastService

Client-side notification queue — shows success/error/info toasts.

### AlertService

Programmatic modal dialogs for confirmations (delete user, reject registration, etc.).

---

## Routing

```typescript
// app.routes.ts
[
  { path: '',               component: DashboardComponent,       canActivate: [authGuard] },
  { path: 'dashboard',      component: DashboardComponent,       canActivate: [authGuard] },
  { path: 'upload',         component: UploadComponent,          canActivate: [authGuard] },
  { path: 'candidates',     component: CandidatesComponent,      canActivate: [authGuard] },
  { path: 'candidates/edit/:id', component: EditCandidateComponent, canActivate: [authGuard] },
  { path: 'admin/users',    component: AdminUsersComponent,      canActivate: [authGuard] },
  { path: 'admin/audit-logs', component: AdminAuditLogsComponent, canActivate: [authGuard] },
  { path: 'admin/diagnostics', component: AdminDiagnosticsComponent, canActivate: [authGuard] },
  { path: 'register',       component: RegisterComponent }       // no guard — public
]
```

---

## Authentication Flow

```
App Bootstrap
    ↓
keycloak.ts: Keycloak.init({ onLoad: 'login-required', realm: 'cv-realm', clientId: 'cv-frontend' })
    ↓ (unauthenticated)
Redirect → Keycloak Login Page (port 8080)
    ↓ (authenticated)
Keycloak returns Authorization Code → exchanged for JWT
    ↓
Angular app boots with token in Keycloak.js
    ↓
Every HTTP request: AuthInterceptor attaches Bearer token
    ↓ (token near expiry)
Keycloak.js silent refresh (iframe) → new token
    ↓
Spring Boot validates JWT against Keycloak JWKS endpoint
```

---

## Auth Guard

```typescript
export const authGuard: CanActivateFn = () => {
  const keycloak = inject(KeycloakService);
  if (keycloak.isLoggedIn()) return true;
  keycloak.login();
  return false;
};
```

---

## Nginx Configuration (Production)

```nginx
resolver 127.0.0.11 valid=10s ipv6=off;  # Docker DNS — forces dynamic re-resolution

server {
  listen 4200;
  root /usr/share/nginx/html;
  index index.html;

  location / {
    try_files $uri $uri/ /index.html;   # Angular SPA fallback
  }

  location /api/ {
    set $upstream backend:8081;
    proxy_pass http://$upstream;         # variable prevents startup DNS caching
  }
}
```

> The `set $upstream` + variable pattern is required in Docker Compose because nginx caches upstream IPs at startup. Without this, nginx will proxy to a stale IP after the backend container is recreated.

---

Back to [Main Index](README.md)
