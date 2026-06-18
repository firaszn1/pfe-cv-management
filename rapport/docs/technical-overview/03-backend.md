# Backend Architecture

**Framework:** Spring Boot 4.0.5 · **Language:** Java 21 · **Build:** Maven

---

## Package Structure

```
com.st2i.cvfilter/
├── config/          # Security, Keycloak, Alfresco, properties
├── controller/      # 10 REST controllers
├── service/         # 14 business-logic services
├── model/           # MongoDB @Document entities
├── repository/      # Spring Data MongoDB interfaces
├── dto/             # Request/response DTOs
└── exception/       # Custom exceptions + global handler
```

---

## Controllers

### CandidateController — `/api`

Primary CRUD and workflow operations for candidates.

| Method | Path | Role | Description |
|---|---|---|---|
| `POST` | `/api/hr/candidates/upload` | HR, ADMIN | Upload a CV file (multipart) |
| `GET` | `/api/hr/candidates` | HR, ADMIN | List all candidates (paginated) |
| `GET` | `/api/hr/candidates/{id}` | HR, ADMIN | Get single candidate |
| `PUT` | `/api/hr/candidates/{id}` | HR, ADMIN | Update candidate fields |
| `DELETE` | `/api/admin/candidates/{id}` | ADMIN | Delete candidate |
| `PUT` | `/api/hr/candidates/{id}/status` | HR, ADMIN | Update pipeline status |
| `PUT` | `/api/hr/candidates/{id}/shortlist` | HR, ADMIN | Toggle shortlist flag |
| `GET` | `/api/hr/candidates/{id}/cv/view` | HR, ADMIN | Stream CV for in-browser viewing |
| `GET` | `/api/hr/candidates/{id}/cv/download` | HR, ADMIN | Download CV file |
| `GET` | `/api/hr/candidates/{id}/export` | HR, ADMIN | Export candidate as PDF |
| `GET` | `/api/hr/candidates/shortlisted` | HR, ADMIN | List shortlisted candidates |
| `GET` | `/api/hr/candidates/shortlist/export` | HR, ADMIN | Export shortlisted as PDF |
| `GET` | `/api/hr/dashboard/stats` | HR, ADMIN | Aggregated statistics |
| `POST` | `/api/hr/candidates/filter` | HR, ADMIN | Structured filter search |
| `POST` | `/api/hr/candidates/smart-search` | HR, ADMIN | Vector/AI-powered search |

### ChatController — `/api/chat`

| Method | Path | Role | Description |
|---|---|---|---|
| `POST` | `/api/chat` | HR, ADMIN | Conversational search / HR assistant |

### AdvancedAiController — `/api`

| Method | Path | Role | Description |
|---|---|---|---|
| `POST` | `/api/job-match` | HR, ADMIN | Match candidates to a job description |
| `POST` | `/api/hr/candidates/compare` | HR, ADMIN | Compare 2+ candidates |
| `POST` | `/api/interview-kit/{candidateId}` | HR, ADMIN | Generate interview questions |
| `POST` | `/api/admin/embeddings/regenerate` | ADMIN | Recompute all embeddings |

### AdminUserController — `/api/admin/users`

| Method | Path | Role | Description |
|---|---|---|---|
| `GET` | `/api/admin/users` | ADMIN | List all Keycloak users |
| `GET` | `/api/admin/users/pending` | ADMIN | List pending registrations |
| `POST` | `/api/admin/users` | ADMIN | Create a new user |
| `PUT` | `/api/admin/users/{id}` | ADMIN | Update user fields |
| `PUT` | `/api/admin/users/{id}/approve` | ADMIN | Approve pending user (assign HR role, enable) |
| `DELETE` | `/api/admin/users/{id}/reject` | ADMIN | Reject pending (delete from Keycloak) |
| `DELETE` | `/api/admin/users/{id}` | ADMIN | Delete user |
| `PUT` | `/api/admin/users/{id}/enabled` | ADMIN | Enable/disable user |
| `PUT` | `/api/admin/users/{id}/roles` | ADMIN | Assign roles |

### AuditLogController — `/api/admin/audit-logs`

| Method | Path | Role | Description |
|---|---|---|---|
| `GET` | `/api/admin/audit-logs` | ADMIN | Paginated audit log with filters |

### RegistrationController — `/api`

| Method | Path | Role | Description |
|---|---|---|---|
| `POST` | `/api/auth/register-request` | PUBLIC | Submit registration request |

### MaintenanceController — `/api/admin`

| Method | Path | Role | Description |
|---|---|---|---|
| `GET` | `/api/admin/diagnostics` | ADMIN | System health overview |
| `POST` | `/api/admin/maintenance/verify-alfresco` | ADMIN | Batch-verify all Alfresco document refs |

### DebugCvController — `/api/debug`

| Method | Path | Role | Description |
|---|---|---|---|
| `GET/POST` | `/api/debug/**` | PUBLIC | CV text extraction debugging |

### TestController — `/api`

| Method | Path | Role | Description |
|---|---|---|---|
| `GET` | `/api/public/hello` | PUBLIC | Connectivity check |
| `GET` | `/api/hr/hello` | HR | HR role check |
| `GET` | `/api/admin/hello` | ADMIN | ADMIN role check |

---

## Services

### CandidateService
Core orchestrator for the CV lifecycle:
- Validates file type and size (PDF/DOCX, max 10 MB)
- Delegates text extraction → parsing → embedding → Alfresco upload
- Handles pagination, filtering, and search delegation
- Triggers audit log entries for all state changes

### CvTextExtractorService
- **PDF:** Uses PDFBox `PDFTextStripper` for full-text extraction
- **DOCX:** Uses Apache POI `XWPFWordExtractor`
- Returns plain string; caller stores it in `extractedText`

### CandidateParserService
Transforms raw extracted text into structured `Candidate` fields:
- **Name:** Heuristic pattern matching on first non-empty lines
- **Email:** Regex `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`
- **Phone:** Regex covering international formats
- **Skills:** Keyword lookup against 45+ known technologies
- **Languages:** Keyword lookup (English, French, Arabic, German, Spanish, etc.)
- **Experience years:** Date-span parsing from experience section (`MM/YYYY – MM/YYYY`)
- **Seniority:** Keyword matching (`junior`, `senior`, `lead`, `architect`, etc.)
- **Sections:** Header detection for Education, Experience, Projects, Certifications

Known skills database includes: Java, Spring Boot, Spring Security, Angular, React, MongoDB, MySQL, SQL, JavaScript, TypeScript, HTML, CSS, Python, Docker, Kubernetes, AWS, Azure, Git, REST APIs, Microservices, Node.js, Express, Laravel, Symfony, Bootstrap, Tailwind, Jenkins, GitLab, GitHub, and more (45+ total).

### CandidateScoringService
Multi-factor weighted scoring (see [AI Features](07-ai-features.md) for full formula):
- Weights: Skills 40%, Title 20%, Seniority 20%, Experience 15%, Semantic 5%
- Applies penalty multipliers for disqualifying mismatches

### CandidateCompareService
- Accepts 2+ candidate IDs
- Returns side-by-side comparison with skill overlap, seniority/experience diffs, and strength highlights

### CandidateExportService
- Generates PDF reports for individual candidates or shortlisted groups using a report builder
- Returns byte array for HTTP streaming

### ChatService
- Maintains conversation state in `Map<conversationId, ConversationState>`
- Intent recognition: `search`, `filter`, `compare`, `interview_kit`, `summary`
- Dispatches to appropriate service based on intent, formats response with action suggestions

### JobMatchService
- Parses a free-text job description to extract required skills, seniority, and experience
- Ranks all candidates using `CandidateScoringService`
- Returns ranked list with score breakdown and match explanation

### InterviewKitService
Generates structured question sets:
- **Technical:** Language/framework-specific questions, depth scaled to seniority
- **Project:** Scenario questions from `projectEntries`
- **HR:** Communication, motivation, culture fit
- **Clarification:** Follows up on CV gaps, short tenures, missing dates

### OllamaEmbeddingService
- Calls `POST /api/embed` on Ollama (configurable base URL)
- Sends first 600 characters of `extractedText`
- Stores result in `candidate.embedding` as `List<Double>`
- Used for cosine similarity in semantic search

### AlfrescoService
- Authenticates with Alfresco via Basic Auth
- Uploads original CV file to a configured folder node
- Stores returned `nodeId` and file URL in candidate record
- Provides `verifyDocument(nodeId)` for maintenance checks

### KeycloakAdminService
- Uses Keycloak Admin REST API (not Keycloak SDK)
- Operations: create user, list users, enable/disable, assign roles, delete user
- Reads credentials from `KeycloakAdminProperties`

### AuditLogService
- Writes `AuditLog` documents to MongoDB on every significant action
- Used as a cross-cutting concern: called from service layer, not controllers

### MaintenanceService
- Aggregates system diagnostics: candidate count, embedding coverage, Alfresco consistency
- Batch operations: recompute embeddings, re-verify Alfresco references

---

## Configuration Classes

### SecurityConfig
```java
@EnableMethodSecurity
@EnableWebSecurity
public class SecurityConfig {
    // OAuth2 Resource Server — validates Keycloak JWTs
    // CORS: allows http://localhost:4200
    // Public paths: /api/auth/register-request, /api/debug/**, /api/public/**
    // All others: authenticated
}
```

### KeycloakRoleConverter
- Implements `Converter<Jwt, Collection<GrantedAuthority>>`
- Reads `realm_access.roles` claim from JWT
- Maps to `ROLE_HR`, `ROLE_ADMIN` Spring authorities

### AlfrescoProperties / KeycloakAdminProperties
- `@ConfigurationProperties` beans
- All values can be overridden via environment variables (see [Infrastructure](09-infrastructure.md))

---

## Error Handling

| Exception | HTTP Status | When |
|---|---|---|
| `ResourceNotFoundException` | 404 | Candidate or user not found |
| `AlfrescoStorageException` | 502 | Alfresco upload/retrieval failure |
| `MethodArgumentNotValidException` | 400 | Bean validation failure |
| Uncaught exceptions | 500 | Handled by `GlobalExceptionHandler` |

Standard error response shape:
```json
{
  "timestamp": "2026-05-01T10:00:00",
  "status": 404,
  "error": "Not Found",
  "message": "Candidate not found: abc123",
  "path": "/api/hr/candidates/abc123"
}
```

---

Back to [Main Index](README.md)
