# API Reference

**Base URL:** `http://localhost:8081` (direct) or `http://localhost:4200/api` (via Nginx proxy)

All endpoints except those marked PUBLIC require a valid Bearer JWT in the `Authorization` header.

---

## Authentication

```http
Authorization: Bearer <keycloak_jwt_token>
```

Tokens are issued by Keycloak at `http://localhost:8080/realms/cv-realm`.

---

## Candidate Management

### Upload CV

```http
POST /api/hr/candidates/upload
Roles: HR, ADMIN
Content-Type: multipart/form-data

Form fields:
  file: (binary) PDF or DOCX, max 10 MB
```

Response `201 Created`:
```json
{
  "id": "664abc123",
  "fullName": "John Doe",
  "email": "john.doe@example.com",
  "skills": ["Java", "Spring Boot", "Docker"],
  "seniorityLevel": "Senior",
  "yearsOfExperience": 7.5,
  "status": "NEW",
  "createdAt": "2026-05-01T10:00:00"
}
```

---

### List Candidates

```http
GET /api/hr/candidates?page=0&size=10&sort=createdAt,desc
Roles: HR, ADMIN
```

Response `200 OK`:
```json
{
  "content": [...],
  "totalElements": 142,
  "totalPages": 15,
  "number": 0,
  "size": 10
}
```

---

### Get Candidate

```http
GET /api/hr/candidates/{id}
Roles: HR, ADMIN
```

---

### Update Candidate

```http
PUT /api/hr/candidates/{id}
Roles: HR, ADMIN
Content-Type: application/json

{
  "fullName": "John Doe",
  "email": "john@example.com",
  "skills": ["Java", "Kotlin"],
  "seniorityLevel": "Senior",
  "yearsOfExperience": 8
}
```

---

### Delete Candidate

```http
DELETE /api/admin/candidates/{id}
Roles: ADMIN only
```

Response `204 No Content`

---

### Update Status

```http
PUT /api/hr/candidates/{id}/status
Roles: HR, ADMIN
Content-Type: application/json

{ "status": "SHORTLISTED" }
```

Valid values: `NEW`, `NEEDS_REVIEW`, `REVIEWED`, `SHORTLISTED`, `INTERVIEW`, `REJECTED`, `HIRED`

---

### Toggle Shortlist

```http
PUT /api/hr/candidates/{id}/shortlist
Roles: HR, ADMIN
```

Returns updated candidate with `shortlisted` toggled.

---

### View CV (inline)

```http
GET /api/hr/candidates/{id}/cv/view
Roles: HR, ADMIN
```

Response: binary stream with `Content-Type: application/pdf` or DOCX MIME type.  
Use in an `<iframe>` or browser tab.

---

### Download CV

```http
GET /api/hr/candidates/{id}/cv/download
Roles: HR, ADMIN
```

Response: binary stream with `Content-Disposition: attachment; filename="<original_filename>"`

---

### Export Candidate as PDF

```http
GET /api/hr/candidates/{id}/export
Roles: HR, ADMIN
```

Response: generated PDF report.

---

### Export Shortlisted Candidates

```http
GET /api/hr/candidates/shortlist/export
Roles: HR, ADMIN
```

Response: PDF report of all shortlisted candidates.

---

### Dashboard Statistics

```http
GET /api/hr/dashboard/stats
Roles: HR, ADMIN
```

Response `200 OK`:
```json
{
  "totalCandidates": 142,
  "bySeniority": { "Junior": 45, "Mid": 67, "Senior": 30 },
  "topSkills": [
    { "skill": "Java", "count": 89 },
    { "skill": "Angular", "count": 54 }
  ],
  "recentUploads": [...]
}
```

---

## Search

### Structured Filter

```http
POST /api/hr/candidates/filter
Roles: HR, ADMIN
Content-Type: application/json

{
  "skill": "Java",
  "seniorityLevel": "Senior",
  "status": "SHORTLISTED",
  "minExperience": 5,
  "language": "English"
}
```

All fields optional. Returns `Candidate[]`.

---

### Smart Search (AI)

```http
POST /api/hr/candidates/smart-search
Roles: HR, ADMIN
Content-Type: application/json

{ "query": "senior Angular developer with experience in Docker and CI/CD" }
```

Response `200 OK`:
```json
[
  {
    "candidate": { ... },
    "globalScore": 87.3,
    "skillsScore": 90.0,
    "seniorityScore": 100.0,
    "experienceScore": 75.0,
    "semanticScore": 68.2,
    "matchedSkills": ["Angular", "Docker"],
    "matchReasons": ["Skills match: 90%", "Seniority: Senior (exact match)"]
  }
]
```

---

### Job Description Matching

```http
POST /api/job-match
Roles: HR, ADMIN
Content-Type: application/json

{
  "jobDescription": "We are looking for a Senior Java Engineer with 5+ years of experience in Spring Boot, Docker, and Kubernetes..."
}
```

Response: same shape as smart search — ranked `ScoredCandidate[]`.

---

### Candidate Comparison

```http
POST /api/hr/candidates/compare
Roles: HR, ADMIN
Content-Type: application/json

{ "candidateIds": ["id1", "id2", "id3"] }
```

Response:
```json
{
  "candidates": [...],
  "skillOverlap": ["Java", "Git"],
  "uniqueSkills": { "id1": ["Kafka"], "id2": ["React"] },
  "experienceComparison": { "id1": 8, "id2": 5 },
  "strengths": { "id1": ["More experience", "Senior"], "id2": ["Broader frontend"] }
}
```

---

## AI Features

### Interview Kit

```http
POST /api/interview-kit/{candidateId}
Roles: HR, ADMIN
```

Response:
```json
{
  "candidateName": "John Doe",
  "technicalQuestions": [...],
  "projectQuestions": [...],
  "hrQuestions": [...],
  "clarificationQuestions": [...]
}
```

---

### Chat (HR Assistant)

```http
POST /api/chat
Roles: HR, ADMIN
Content-Type: application/json

{
  "message": "Find me all senior Java developers with Kafka experience",
  "conversationId": "uuid-optional",
  "candidateContext": "candidate-id-optional"
}
```

Response:
```json
{
  "reply": "I found 3 senior Java developers with Kafka experience...",
  "candidates": [...],
  "conversationId": "uuid",
  "suggestedActions": [
    { "label": "View profile", "candidateId": "abc123" },
    { "label": "Generate interview kit", "candidateId": "abc123" }
  ]
}
```

---

## Admin — Users

### List All Users

```http
GET /api/admin/users
Roles: ADMIN
```

### List Pending Registrations

```http
GET /api/admin/users/pending
Roles: ADMIN
```

### Create User

```http
POST /api/admin/users
Roles: ADMIN
Content-Type: application/json

{
  "username": "jane.hr",
  "email": "jane@company.com",
  "firstName": "Jane",
  "lastName": "Smith",
  "roles": ["HR"],
  "enabled": true
}
```

### Update User

```http
PUT /api/admin/users/{id}
Roles: ADMIN
```

### Approve Pending User

```http
PUT /api/admin/users/{id}/approve
Roles: ADMIN
```

Sets user enabled = true, assigns `HR` role.

### Reject Pending User

```http
DELETE /api/admin/users/{id}/reject
Roles: ADMIN
```

Deletes the user from Keycloak.

### Delete User

```http
DELETE /api/admin/users/{id}
Roles: ADMIN
```

### Enable / Disable User

```http
PUT /api/admin/users/{id}/enabled
Roles: ADMIN
Content-Type: application/json

{ "enabled": false }
```

### Assign Roles

```http
PUT /api/admin/users/{id}/roles
Roles: ADMIN
Content-Type: application/json

{ "roles": ["HR"] }
```

---

## Admin — Audit Logs

```http
GET /api/admin/audit-logs?page=0&size=20&actor=john&action=CV_UPLOADED&targetType=CANDIDATE&keyword=doe
Roles: ADMIN
```

Response: paginated `AuditLog[]`

---

## Admin — System

### Diagnostics

```http
GET /api/admin/diagnostics
Roles: ADMIN
```

### Verify Alfresco References

```http
POST /api/admin/maintenance/verify-alfresco
Roles: ADMIN
```

Batch-checks all candidate Alfresco node IDs and updates `documentState`.

### Regenerate All Embeddings

```http
POST /api/admin/embeddings/regenerate
Roles: ADMIN
```

Recomputes Ollama vectors for all candidates.

---

## Public

### Registration Request

```http
POST /api/auth/register-request
No auth required
Content-Type: application/json

{
  "username": "new.hr",
  "email": "new@company.com",
  "firstName": "New",
  "lastName": "User"
}
```

### Health Checks

```http
GET /api/public/hello    # Always 200
GET /api/hr/hello        # 200 if HR or ADMIN token
GET /api/admin/hello     # 200 if ADMIN token
```

---

## Error Responses

All errors follow this shape:

```json
{
  "timestamp": "2026-05-01T10:00:00",
  "status": 404,
  "error": "Not Found",
  "message": "Candidate not found: abc123",
  "path": "/api/hr/candidates/abc123"
}
```

| Status | Meaning |
|---|---|
| 400 | Validation error (file too large, invalid field) |
| 401 | Missing or invalid Bearer token |
| 403 | Valid token but insufficient role |
| 404 | Resource not found |
| 502 | Alfresco or Ollama unreachable |
| 500 | Unhandled server error |

---

Back to [Main Index](README.md)
