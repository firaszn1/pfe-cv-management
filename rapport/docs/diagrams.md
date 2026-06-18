# PFE CV Management — All Diagrams

All diagrams are written in PlantUML and correspond exactly to the figures
referenced in chapters 2, 3, and 4 of the report.

---

## Chapter 2 — Sprint 0: Project Preparation

### Figure 2.1 — Global Use Case Diagram

```plantuml
@startuml Figure_2_1_Global_Use_Case
left to right direction
skinparam actorStyle awesome
skinparam packageStyle rectangle

actor "HR Staff\n(Unauthenticated)" as Public
actor "HR User" as HR
actor "Administrator" as Admin

rectangle "CV Filter Management Platform" {

  package "Public Access" {
    usecase "Request Platform Access" as UC_REQ
  }

  package "Authentication" {
    usecase "Login via Keycloak" as UC_LOGIN
  }

  package "CV Management" {
    usecase "Upload CV" as UC_UPLOAD
    usecase "Browse Candidates" as UC_BROWSE
    usecase "Filter Candidates" as UC_FILTER
    usecase "View / Edit Profile" as UC_EDIT
    usecase "View CV in Browser" as UC_VIEW
    usecase "Download CV" as UC_DL
    usecase "Shortlist Candidate" as UC_SHORT
    usecase "Update Pipeline Status" as UC_STATUS
    usecase "View Dashboard" as UC_DASH
    usecase "Export PDF Report" as UC_EXPORT
  }

  package "AI Features" {
    usecase "AI Quick Search" as UC_SEARCH
    usecase "Job Description Matching" as UC_JD
    usecase "Compare Candidates" as UC_COMPARE
    usecase "Generate Interview Kit" as UC_KIT
    usecase "HR Chat Assistant" as UC_CHAT
  }

  package "Administration" {
    usecase "Approve Account Request" as UC_APPROVE
    usecase "Reject Account Request" as UC_REJECT
    usecase "Manage Users\n(create / edit / enable / delete)" as UC_USERS
    usecase "View Audit Log" as UC_AUDIT
    usecase "System Diagnostics" as UC_DIAG
  }
}

Public  --> UC_REQ

HR --> UC_LOGIN
HR --> UC_UPLOAD
HR --> UC_BROWSE
HR --> UC_FILTER
HR --> UC_EDIT
HR --> UC_VIEW
HR --> UC_DL
HR --> UC_SHORT
HR --> UC_STATUS
HR --> UC_DASH
HR --> UC_EXPORT
HR --> UC_SEARCH
HR --> UC_JD
HR --> UC_COMPARE
HR --> UC_KIT
HR --> UC_CHAT

Admin --> UC_LOGIN
Admin --> UC_UPLOAD
Admin --> UC_BROWSE
Admin --> UC_FILTER
Admin --> UC_EDIT
Admin --> UC_VIEW
Admin --> UC_DL
Admin --> UC_SHORT
Admin --> UC_STATUS
Admin --> UC_DASH
Admin --> UC_EXPORT
Admin --> UC_SEARCH
Admin --> UC_JD
Admin --> UC_COMPARE
Admin --> UC_KIT
Admin --> UC_CHAT
Admin --> UC_APPROVE
Admin --> UC_REJECT
Admin --> UC_USERS
Admin --> UC_AUDIT
Admin --> UC_DIAG

@enduml
```

---

### Figure 2.3 — System Architecture Diagram

```plantuml
@startuml Figure_2_3_System_Architecture
!theme plain
skinparam linetype ortho
skinparam nodesep 60
skinparam ranksep 50

rectangle "Presentation Layer" #e8f0fe {
  [Angular 20 SPA\n(Browser · port 4200)] as Angular
}

rectangle "API Gateway Layer" #e8f0fe {
  [Nginx\nReverse Proxy] as Nginx
}

rectangle "Business Logic Layer" #e8f0fe {
  [Spring Boot 4\nJava 21 (port 8081)] as Spring
}

rectangle "Data & External Services Layer" #e8f0fe {
  database "MongoDB 8\nCandidates & Logs" as Mongo
  database "PostgreSQL 16\nKeycloak Metadata" as PG
  [Keycloak 26.6\nIAM / JWT] as KC
  [Alfresco CE\nDocument Store] as ALF
  [Ollama\nAI Inference] as Ollama
}

Angular --> Nginx   : HTTP / JWT
Nginx   --> Spring  : /api
Spring  --> Mongo   : read / write
Spring  --> PG      : metadata
Spring  --> KC      : JWKS
Spring  --> ALF     : CMIS REST
Spring  --> Ollama  : embed API
Nginx   ..> KC      : token verify

@enduml
```

---

## Chapter 3 — Release 1: Authentication and CV Management

### Figure 3.1 — Sprint 1 Use Case Diagram

```plantuml
@startuml Figure_3_1_Sprint1_Use_Case
left to right direction
skinparam actorStyle awesome
skinparam packageStyle rectangle

actor "HR Staff\n(Unauthenticated)" as Public
actor "Any User" as AnyUser
actor "Administrator" as Admin

rectangle "Sprint 1 — Authentication & Infrastructure" {

  package "Account Request" {
    usecase "Request Platform Access" as UC_REQ
  }

  package "Authentication" {
    usecase "Login via Keycloak\n(OAuth2 / PKCE)" as UC_LOGIN
  }

  package "Registration Approval" {
    usecase "Approve Account Request\n(assign HR role + enable)" as UC_APPROVE
    usecase "Reject Account Request\n(delete from Keycloak)" as UC_REJECT
  }

  package "User Management" {
    usecase "Create User" as UC_CREATE
    usecase "Edit User" as UC_EDIT
    usecase "Enable / Disable User" as UC_ENABLE
    usecase "Assign Roles" as UC_ROLES
    usecase "Delete User" as UC_DEL
  }
}

Public   --> UC_REQ
AnyUser  --> UC_LOGIN
Admin    --> UC_APPROVE
Admin    --> UC_REJECT
Admin    --> UC_CREATE
Admin    --> UC_EDIT
Admin    --> UC_ENABLE
Admin    --> UC_ROLES
Admin    --> UC_DEL

@enduml
```

---

### Figure 3.2 — Authentication Sequence Diagram (OAuth2 PKCE)

```plantuml
@startuml Figure_3_2_Auth_Sequence
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

actor "User" as User
participant "Browser / Angular\n(port 4200)" as Angular
participant "Keycloak\n(port 8080)" as KC
participant "Spring Boot\n(port 8081)" as Spring

User -> Angular : Access protected route
Angular -> Angular : AuthGuard:\nkeycloak.isLoggedIn() == false
Angular -> KC : Redirect to Keycloak Login\n[realm=cv-realm, client=cv-frontend, PKCE]
User -> KC : Submit credentials
KC -> KC : Validate credentials
KC --> Angular : Authorization Code (redirect callback)
Angular -> KC : POST /token\n[code + PKCE code_verifier]
KC --> Angular : Access Token (JWT) + Refresh Token
Angular -> Angular : keycloak.js stores token

note over Angular
  AuthInterceptor: attaches
  "Authorization: Bearer <JWT>"
  to every outgoing HTTP request.
  Calls keycloak.updateToken(30)
  to refresh before expiry.
end note

Angular -> Spring : HTTP request + Authorization: Bearer <JWT>
Spring -> KC : GET /realms/cv-realm/protocol/openid-connect/certs\n(JWKS endpoint)
KC --> Spring : RSA public keys
Spring -> Spring : Validate JWT signature\nKeycloakRoleConverter:\nrealm_access.roles → ROLE_HR / ROLE_ADMIN
Spring --> Angular : 200 OK — protected resource

@enduml
```

---

### Figure 3.3 — Class Diagram: Authentication Layer

```plantuml
@startuml Figure_3_3_Class_Auth
skinparam classAttributeIconSize 0

class SecurityConfig {
  +filterChain(HttpSecurity) : SecurityFilterChain
  +corsConfigurationSource() : CorsConfigurationSource
  --
  ' OAuth2 Resource Server
  ' CSRF disabled (stateless API)
  ' Public: /api/auth/register-request
  '         /api/public/**, /api/debug/**
}

class KeycloakRoleConverter {
  +convert(jwt : Jwt) : Collection<GrantedAuthority>
  --
  ' Reads realm_access.roles from JWT
  ' Maps "HR" → ROLE_HR
  '      "ADMIN" → ROLE_ADMIN
}

class RegistrationController {
  -keycloakAdminService : KeycloakAdminService
  +registerRequest(dto : RegisterRequestDTO) : ResponseEntity
  --
  ' POST /api/auth/register-request (PUBLIC)
}

class KeycloakAdminService {
  -adminProperties : KeycloakAdminProperties
  +createUser(dto : RegisterRequestDTO) : void
  +approveUser(id : String) : void
  +rejectUser(id : String) : void
  +getAllUsers() : List<UserDTO>
  +getPendingUsers() : List<UserDTO>
  +updateUser(id : String, dto : UserDTO) : void
  +setEnabled(id : String, enabled : boolean) : void
  +assignRoles(id : String, roles : List<String>) : void
  +deleteUser(id : String) : void
}

class RegisterRequestDTO {
  +username : String
  +email : String
  +firstName : String
  +lastName : String
}

class UserDTO {
  +id : String
  +username : String
  +email : String
  +firstName : String
  +lastName : String
  +enabled : Boolean
  +roles : List<String>
}

SecurityConfig      ..>  KeycloakRoleConverter   : uses
RegistrationController --> KeycloakAdminService   : delegates
KeycloakAdminService ..>  RegisterRequestDTO      : consumes
KeycloakAdminService ..>  UserDTO                 : produces

@enduml
```

---

### Figure 3.6 — Sprint 2 Use Case Diagram

```plantuml
@startuml Figure_3_6_Sprint2_Use_Case
left to right direction
skinparam actorStyle awesome
skinparam packageStyle rectangle

actor "HR User" as HR
actor "Administrator" as Admin

rectangle "Sprint 2 — CV Upload & Candidate Management" {

  package "CV Ingestion" {
    usecase "Upload CV\n(PDF / DOCX ≤ 10 MB)" as UC_UPLOAD
  }

  package "Candidate Profile" {
    usecase "View Parsed Profile" as UC_VIEW_P
    usecase "Edit Candidate Profile" as UC_EDIT
    usecase "View CV in Browser" as UC_VIEW_CV
    usecase "Download CV" as UC_DL
  }

  package "Candidate List" {
    usecase "Browse Candidates\n(paginated)" as UC_BROWSE
    usecase "Filter Candidates\n(skill / seniority / status)" as UC_FILTER
  }

  package "Pipeline Management" {
    usecase "Shortlist Candidate" as UC_SHORT
    usecase "Update Pipeline Status\n(NEW→HIRED / REJECTED)" as UC_STATUS
  }

  package "Analytics" {
    usecase "View Recruitment Dashboard" as UC_DASH
  }
}

HR    --> UC_UPLOAD
HR    --> UC_VIEW_P
HR    --> UC_EDIT
HR    --> UC_VIEW_CV
HR    --> UC_DL
HR    --> UC_BROWSE
HR    --> UC_FILTER
HR    --> UC_SHORT
HR    --> UC_STATUS
HR    --> UC_DASH

Admin --> UC_UPLOAD
Admin --> UC_VIEW_P
Admin --> UC_EDIT
Admin --> UC_VIEW_CV
Admin --> UC_DL
Admin --> UC_BROWSE
Admin --> UC_FILTER
Admin --> UC_SHORT
Admin --> UC_STATUS
Admin --> UC_DASH

@enduml
```

---

### Figure 3.8 — Class Diagram: Candidate Entity

```plantuml
@startuml Figure_3_8_Class_Candidate
skinparam classAttributeIconSize 0

class Candidate {
  +id : String
  +fullName : String
  +email : String
  +phone : String
  +address : String
  +skills : List<String>
  +languages : List<String>
  +yearsOfExperience : Double
  +seniorityLevel : String
  +currentJobTitle : String
  +highestDegree : String
  +linkedinUrl : String
  +githubUrl : String
  +portfolioUrl : String
  +cvFileName : String
  +contentType : String
  +alfrescoNodeId : String
  +alfrescoFileUrl : String
  +documentState : String
  +extractedText : String
  +status : String
  +shortlisted : Boolean
  +parsingWarnings : List<String>
  +embedding : List<Double>
  +createdAt : LocalDateTime
}

class EducationEntry {
  +degree : String
  +institution : String
  +fieldOfStudy : String
  +startDate : String
  +endDate : String
}

class ExperienceEntry {
  +jobTitle : String
  +company : String
  +startDate : String
  +endDate : String
  +description : String
}

class ProjectEntry {
  +title : String
  +description : String
  +technologiesUsed : List<String>
}

Candidate "1" *-- "0..*" EducationEntry  : educationEntries
Candidate "1" *-- "0..*" ExperienceEntry : experienceEntries
Candidate "1" *-- "0..*" ProjectEntry    : projectEntries

note bottom of Candidate
  status values:
  NEW → NEEDS_REVIEW → REVIEWED
  → SHORTLISTED → INTERVIEW
  → HIRED | REJECTED

  documentState values:
  ACTIVE | MISSING
  LEGACY_MISSING | UNVERIFIED
end note

@enduml
```

---

## Chapter 4 — Release 2: AI Features and Administration

### Figure 4.1 — Sprint 3 Use Case Diagram

```plantuml
@startuml Figure_4_1_Sprint3_Use_Case
left to right direction
skinparam actorStyle awesome
skinparam packageStyle rectangle

actor "HR User" as HR
actor "Administrator" as Admin
actor "System\n(automated)" as Sys

rectangle "Sprint 3 — AI Search & Scoring" {

  package "AI-Powered Search" {
    usecase "AI Quick Search\n(natural language query)" as UC_SEARCH
    usecase "Job Description Matching\n(paste JD → ranked candidates)" as UC_JD
  }

  package "Candidate Analysis" {
    usecase "Compare Candidates\n(side-by-side)" as UC_COMPARE
  }

  package "Embedding Management" {
    usecase "Generate Vector Embedding\n(on upload)" as UC_EMBED_AUTO
    usecase "Regenerate All Embeddings\n(admin batch)" as UC_EMBED_BATCH
  }
}

HR    --> UC_SEARCH
HR    --> UC_JD
HR    --> UC_COMPARE
Admin --> UC_SEARCH
Admin --> UC_JD
Admin --> UC_COMPARE
Admin --> UC_EMBED_BATCH
Sys   --> UC_EMBED_AUTO

@enduml
```

---

### Figure 4.2 — AI Quick Search Sequence Diagram

```plantuml
@startuml Figure_4_2_AI_Search_Sequence
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

actor "HR User" as HR
participant "CandidatesComponent\n(Angular)" as UI
participant "Spring Boot\nCandidateService" as BE
participant "CandidateScoringService" as Scorer
participant "OllamaEmbeddingService" as Embed
participant "Ollama\n(port 11434)" as Ollama
database "MongoDB" as Mongo

HR -> UI : Type natural-language query\n"senior Java developer with Docker"
UI -> BE : POST /api/hr/candidates/smart-search\n{ query }

BE -> BE : Extract skills from query text\n(45+ keyword list)
BE -> BE : Extract seniority hint\n(junior / mid / senior keyword)

BE -> Embed : embed(queryText)
Embed -> Ollama : POST /api/embed\n{ model: embeddinggemma, input: query }
Ollama --> Embed : queryEmbedding : List<Double>
Embed --> BE : queryEmbedding

BE -> Mongo : findAll()
Mongo --> BE : candidates[]

loop For each candidate
  BE -> Scorer : score(candidate, requirements)
  note right
    skills    × 0.40
    title     × 0.20
    seniority × 0.20
    experience× 0.15
    semantic  × 0.05
    + penalty multipliers
  end note
  Scorer --> BE : ScoredCandidate\n(globalScore + breakdown)
end

BE -> BE : Sort by globalScore DESC
BE --> UI : ScoredCandidate[] with matchReasons
UI --> HR : Ranked results with\nper-criterion score cards

@enduml
```

---

### Figure 4.3 — Class Diagram: AI Services

```plantuml
@startuml Figure_4_3_Class_AI_Services
skinparam classAttributeIconSize 0

class CandidateScoringService {
  +score(candidate : Candidate, req : SearchRequirements) : ScoredCandidate
  -computeSkillsScore(candidate, req) : double
  -computeTitleScore(candidate, req) : double
  -computeSeniorityScore(candidate, req) : double
  -computeExperienceScore(candidate, req) : double
  -computeSemanticScore(candidateEmb, queryEmb) : double
  -applyPenalties(score, candidate, req) : double
}

class OllamaEmbeddingService {
  -ollamaBaseUrl : String
  -embeddingModel : String
  +embed(text : String) : List<Double>
  +embedCandidate(candidate : Candidate) : void
  +regenerateAll(candidates : List<Candidate>) : void
}

class JobMatchService {
  -scoringService : CandidateScoringService
  +matchJob(jobDescription : String) : List<ScoredCandidate>
  -extractRequirements(jd : String) : SearchRequirements
}

class CandidateCompareService {
  +compare(candidateIds : List<String>) : ComparisonResult
  -computeSkillOverlap(candidates) : List<String>
  -computeUniqueSkills(candidates) : Map<String, List<String>>
  -computeStrengths(candidates) : Map<String, List<String>>
}

class ScoredCandidate {
  +candidate : Candidate
  +globalScore : double
  +skillsScore : double
  +titleScore : double
  +seniorityScore : double
  +experienceScore : double
  +semanticScore : double
  +matchedSkills : List<String>
  +matchReasons : List<String>
}

class SearchRequirements {
  +requiredSkills : List<String>
  +requiredSeniority : String
  +requiredYears : double
  +roleTitle : String
  +queryEmbedding : List<Double>
}

class ComparisonResult {
  +candidates : List<Candidate>
  +skillOverlap : List<String>
  +uniqueSkills : Map<String, List<String>>
  +seniorityComparison : Map<String, Object>
  +experienceComparison : Map<String, Object>
  +strengths : Map<String, List<String>>
}

JobMatchService         --> CandidateScoringService : uses
CandidateScoringService ..>  ScoredCandidate        : produces
CandidateScoringService ..>  SearchRequirements      : consumes
JobMatchService         ..>  SearchRequirements      : creates
CandidateCompareService ..>  ComparisonResult        : produces

@enduml
```

---

### Figure 4.7 — Sprint 4 Use Case Diagram

```plantuml
@startuml Figure_4_7_Sprint4_Use_Case
left to right direction
skinparam actorStyle awesome
skinparam packageStyle rectangle

actor "HR User" as HR
actor "Administrator" as Admin

rectangle "Sprint 4 — Advanced Features & Administration" {

  package "HR Advanced Tools" {
    usecase "Generate Interview Kit\n(technical / HR / clarification)" as UC_KIT
    usecase "Use HR Chat Assistant\n(search / compare / summary via chat)" as UC_CHAT
    usecase "Export PDF Report\n(single candidate or shortlist)" as UC_EXPORT
  }

  package "Administration" {
    usecase "View Audit Log\n(filtered by actor / action / keyword)" as UC_AUDIT
    usecase "View System Diagnostics\n(embedding coverage, Alfresco sync)" as UC_DIAG
    usecase "Verify Alfresco References\n(batch document check)" as UC_VERIFY
    usecase "Regenerate All Embeddings\n(batch recompute)" as UC_REGEN
  }
}

HR    --> UC_KIT
HR    --> UC_CHAT
HR    --> UC_EXPORT
Admin --> UC_KIT
Admin --> UC_CHAT
Admin --> UC_EXPORT
Admin --> UC_AUDIT
Admin --> UC_DIAG
Admin --> UC_VERIFY
Admin --> UC_REGEN

@enduml
```

---

### Figure 4.8 — Chat Assistant Sequence Diagram

```plantuml
@startuml Figure_4_8_Chat_Sequence
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

actor "HR User" as HR
participant "SmartHrAssistantComponent\n(Angular FAB overlay)" as UI
participant "ChatController\nPOST /api/chat" as Ctrl
participant "ChatService" as Chat
participant "Target Service" as Target

HR -> UI : Type message in chat panel\ne.g. "find senior Java developers"
UI -> Ctrl : POST /api/chat\n{ message, conversationId, candidateContext? }

Ctrl -> Chat : processMessage(message, state)

Chat -> Chat : Intent recognition\n(keyword + pattern matching)

alt intent = "search"  (find / show / who / candidates with)
  Chat -> Target : CandidateService.smartSearch(query)
else intent = "filter"  (filter / only / list all)
  Chat -> Target : CandidateService.filter(criteria)
else intent = "compare"  (compare / versus / vs)
  Chat -> Target : CandidateCompareService.compare(ids)
else intent = "interview_kit"  (interview / questions for / prepare)
  Chat -> Target : InterviewKitService.generate(candidateId)
else intent = "summary"  (summary / overview / tell me about)
  Chat -> Target : CandidateService.getOne(id)
end

Target --> Chat : result
Chat -> Chat : Format natural-language response
Chat -> Chat : Attach suggested action buttons\n("View CV" · "Compare" · "Generate Kit")
Chat -> Chat : Update ConversationState\n(lastIntent, lastCandidates)
Chat --> Ctrl : ChatResponse
Ctrl --> UI : ChatResponse
UI --> HR : Display response + action buttons\nin chat panel

@enduml
```

---

### Figure 4.9 — Class Diagram: Sprint 4 Services

```plantuml
@startuml Figure_4_9_Class_Sprint4_Services
skinparam classAttributeIconSize 0

class ChatService {
  -conversationStates : Map<String, ConversationState>
  +processMessage(msg : String, convId : String, ctx : Candidate) : ChatResponse
  -recognizeIntent(message : String) : String
  -formatResponse(result : Object, intent : String) : ChatResponse
}

class ConversationState {
  +conversationId : String
  +lastIntent : String
  +lastCandidates : List<Candidate>
  +currentCandidate : Candidate
}

class InterviewKitService {
  +generate(candidateId : String) : InterviewKit
  -buildTechnicalQuestions(skills, seniority) : List<String>
  -buildProjectQuestions(projects) : List<String>
  -buildHrQuestions() : List<String>
  -buildClarificationQuestions(candidate) : List<String>
}

class InterviewKit {
  +candidateName : String
  +technicalQuestions : List<String>
  +projectQuestions : List<String>
  +hrQuestions : List<String>
  +clarificationQuestions : List<String>
}

class AuditLogService {
  -auditLogRepository : AuditLogRepository
  +log(actor, role, action, targetType, targetId, targetName, details) : void
}

class AuditLog {
  +id : String
  +actorUsername : String
  +actorRole : String
  +action : String
  +targetType : String
  +targetId : String
  +targetName : String
  +timestamp : LocalDateTime
  +details : String
}

interface AuditLogRepository {
  +findAll(pageable) : Page<AuditLog>
  +findByActorUsernameContainingIgnoreCase(name, pageable)
  +findByActionContainingIgnoreCase(action, pageable)
  +findByTargetTypeContainingIgnoreCase(type, pageable)
}

class MaintenanceService {
  +getDiagnostics() : DiagnosticsDTO
  +verifyAlfrescoReferences() : void
  +regenerateMissingEmbeddings() : void
}

class DiagnosticsDTO {
  +totalCandidates : long
  +embeddingCoverage : double
  +documentStateBreakdown : Map<String, Long>
}

ChatService       "1" *-- "0..*" ConversationState  : conversationStates
InterviewKitService ..>  InterviewKit               : produces
AuditLogService   --> AuditLogRepository            : uses
AuditLogService   ..>  AuditLog                     : creates
MaintenanceService ..>  DiagnosticsDTO               : produces

@enduml
```
