# Data Models

All primary data is stored in MongoDB. The two top-level collections are `candidates` and `audit_logs`.

---

## Candidate Document

**Collection:** `candidates`

### Top-Level Fields

| Field | Type | Description |
|---|---|---|
| `id` | String | MongoDB ObjectId (auto-generated) |
| `fullName` | String | Extracted from CV |
| `email` | String | Extracted via regex; used for uniqueness check |
| `phone` | String | Extracted via regex |
| `address` | String | Extracted from CV text |
| `skills` | `List<String>` | Matched against 45+ known technologies |
| `languages` | `List<String>` | Spoken languages (English, French, Arabic, etc.) |
| `yearsOfExperience` | Double | Calculated from date spans in experience section |
| `seniorityLevel` | String | `Junior` / `Mid` / `Senior` (keyword-inferred) |
| `currentJobTitle` | String | Most recent job title |
| `highestDegree` | String | Highest educational qualification |
| `linkedinUrl` | String | Extracted from CV or manually set |
| `githubUrl` | String | Extracted from CV or manually set |
| `portfolioUrl` | String | Extracted from CV or manually set |
| `educationEntries` | `List<EducationEntry>` | Parsed education blocks |
| `experienceEntries` | `List<ExperienceEntry>` | Parsed work experience blocks |
| `projectEntries` | `List<ProjectEntry>` | Parsed project blocks |
| `certifications` | `List<String>` | Professional certifications |
| `cvFileName` | String | Original uploaded file name |
| `contentType` | String | `application/pdf` or DOCX MIME type |
| `alfrescoNodeId` | String | Node ID in Alfresco repository |
| `alfrescoFileUrl` | String | Direct URL to file in Alfresco |
| `documentState` | String | `ACTIVE` / `MISSING` / `LEGACY_MISSING` / `UNVERIFIED` |
| `extractedText` | String | Full raw CV text (used for parsing + embedding input) |
| `status` | String | Candidate pipeline status (see below) |
| `shortlisted` | Boolean | HR shortlist flag |
| `parsingWarnings` | `List<String>` | Issues found during extraction (missing email, etc.) |
| `embedding` | `List<Double>` | Vector from Ollama (up to 600 chars of extractedText) |
| `createdAt` | LocalDateTime | Upload timestamp |

### Candidate Status Values

```
NEW → NEEDS_REVIEW → REVIEWED → SHORTLISTED → INTERVIEW → REJECTED / HIRED
```

### Document State Values

| State | Meaning |
|---|---|
| `ACTIVE` | File confirmed present in Alfresco |
| `MISSING` | Alfresco node ID exists but file not found |
| `LEGACY_MISSING` | Candidate predates Alfresco integration |
| `UNVERIFIED` | Not yet checked against Alfresco |

### Embedded Sub-Documents

**EducationEntry**

| Field | Type |
|---|---|
| `degree` | String |
| `institution` | String |
| `fieldOfStudy` | String |
| `startDate` | String |
| `endDate` | String |

**ExperienceEntry**

| Field | Type |
|---|---|
| `jobTitle` | String |
| `company` | String |
| `startDate` | String |
| `endDate` | String |
| `description` | String |

**ProjectEntry**

| Field | Type |
|---|---|
| `title` | String |
| `description` | String |
| `technologiesUsed` | `List<String>` |

---

## AuditLog Document

**Collection:** `audit_logs`

| Field | Type | Description |
|---|---|---|
| `id` | String | MongoDB ObjectId |
| `actorUsername` | String | Keycloak username of the person who acted |
| `actorRole` | String | `HR` or `ADMIN` |
| `action` | String | Action code (see list below) |
| `targetType` | String | `CANDIDATE` / `USER` / `AI` / `SYSTEM` |
| `targetId` | String | ID of the affected candidate or user |
| `targetName` | String | Display name (candidate full name or username) |
| `timestamp` | LocalDateTime | When the action occurred |
| `details` | String | Free-text context or error message |

### Tracked Actions

| Action Code | Trigger |
|---|---|
| `CV_UPLOADED` | New CV added |
| `CV_VIEWED` | CV opened for viewing |
| `CV_DOWNLOADED` | CV downloaded |
| `CANDIDATE_DELETED` | Candidate record removed |
| `CANDIDATE_EDITED` | Profile fields updated |
| `CANDIDATE_SHORTLISTED` | Shortlist flag toggled |
| `AI_SEARCH` | Smart search / chat query executed |
| `JOB_MATCH_RUN` | Job description analyzed and ranked |
| `CANDIDATE_COMPARED` | Comparison between multiple candidates |
| `HR_USER_CREATED` | New HR user added by admin |
| `HR_USER_APPROVED` | Pending registration approved |
| `HR_USER_REJECTED` | Pending registration rejected |
| `HR_USER_DELETED` | User removed from Keycloak |
| `ALFRESCO_UPLOAD_FAILED` | Document archival failure |
| `EMBEDDING_REGENERATED` | Embedding vector recomputed |

---

## MongoDB Indexes

| Collection | Indexed Fields | Reason |
|---|---|---|
| `candidates` | `_id` | Default |
| `candidates` | `email` | Uniqueness check on upload |
| `candidates` | `seniorityLevel`, `skills`, `shortlisted` | Filtering performance |
| `audit_logs` | `_id` | Default |
| `audit_logs` | `actorUsername`, `action`, `targetType` | Filter queries in admin view |

---

## Repository Interfaces

### CandidateRepository

```java
findById(String id)
findByEmail(String email)
findBySeniorityLevelIgnoreCase(String level)
findBySkillsContainingIgnoreCase(String skill)
findByShortlistedTrue()
findAll(Pageable pageable)
```

### AuditLogRepository

```java
findAll(Pageable pageable)
findByActorUsernameContainingIgnoreCase(String username, Pageable pageable)
findByActionContainingIgnoreCase(String action, Pageable pageable)
findByTargetTypeContainingIgnoreCase(String type, Pageable pageable)
```

---

Back to [Main Index](README.md)
