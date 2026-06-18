# Technology Stack

## Backend

| Technology | Version | Purpose |
|---|---|---|
| **Java** | 21 (LTS) | Runtime language |
| **Spring Boot** | 4.0.5 | Application framework |
| **Spring Web** | — | REST controllers, MVC |
| **Spring Security** | — | OAuth2 resource server, method-level authorization |
| **Spring Data MongoDB** | — | Repository abstraction for MongoDB |
| **Spring Validation** | — | Bean validation (`@Valid`, `@NotBlank`, etc.) |
| **Project Reactor** | — | Async/reactive operations |
| **Apache PDFBox** | 3.0.3 | Extract text from PDF files |
| **Apache POI** | 5.4.1 | Extract text from DOCX files |
| **Lombok** | — | Boilerplate reduction (`@Data`, `@Builder`, etc.) |
| **Maven** | — | Build and dependency management |

## Frontend

| Technology | Version | Purpose |
|---|---|---|
| **Angular** | 20.3.0 | SPA framework (standalone components) |
| **TypeScript** | 5.9.2 | Typed JavaScript |
| **RxJS** | 7.8.0 | Reactive programming, HTTP observables |
| **Keycloak.js** | 26.2.3 | OIDC client for browser-side auth |
| **Express** | 5.1.0 | SSR support (Angular Universal) |
| **Karma / Jasmine** | 6.4 / 5.9 | Unit test runner / assertion framework |
| **Angular CLI** | 20.3.23 | Build toolchain |

## Databases

| Database | Version | Used By |
|---|---|---|
| **MongoDB** | 8.0 | Primary data store (candidates, audit logs, embeddings) |
| **PostgreSQL** | 16 | Keycloak (IAM data) |
| **PostgreSQL** | 16 | Alfresco (content metadata) |

## External Services

| Service | Version | Role |
|---|---|---|
| **Keycloak** | 26.6.0 | Identity & Access Management, JWT issuance, realm configuration |
| **Alfresco Community** | — | Enterprise-grade document/content repository (CV archive) |
| **Ollama** | — | Local LLM runtime; provides embedding API |
| **embeddinggemma** | — | Embedding model used via Ollama for vector generation |

## Infrastructure

| Technology | Version | Role |
|---|---|---|
| **Docker** | — | Container runtime |
| **Docker Compose** | — | Multi-container orchestration |
| **Nginx** | 1.27 | Reverse proxy, static asset serving, Angular build host |

## Build & CI/CD

| Tool | Purpose |
|---|---|
| **Maven** | Backend build, dependency resolution |
| **Angular CLI / npm** | Frontend build |
| **Multi-stage Dockerfile** | Separate build and runtime images (smaller final images) |
| **GitHub Actions** | CI pipeline (`.github/workflows/`) |

## File Format Support

| Format | Library | Notes |
|---|---|---|
| PDF | Apache PDFBox 3.0.3 | Text layer extraction |
| DOCX | Apache POI 5.4.1 | Word XML parsing |
| Max size | — | 10 MB enforced by Spring multipart config |

---

## Why These Choices?

| Decision | Rationale |
|---|---|
| Spring Boot 4 | Latest GA release, Java 21 virtual threads support, familiar Spring ecosystem |
| Angular 20 (standalone) | Modern Angular without NgModules; simpler component boundaries |
| MongoDB | Schema-flexible for CV data (varied fields per candidate); native array/subdocument support |
| Keycloak | Full OIDC/OAuth2 provider; avoids building auth from scratch; realm/role management UI |
| Alfresco | Dedicated content repo with versioning, access control, and REST CMIS API |
| Ollama (local) | No external API costs; model runs on developer or server GPU/CPU |
| Docker Compose | Single-command full-stack startup for development and deployment |

---

Back to [Main Index](README.md)
