# PFE CV Management — Technical Documentation

**Project:** CV Filter Management Platform (ATS)  
**Type:** End-of-study internship project (Projet de Fin d'Études)  
**Stack:** Spring Boot 4 · Angular 20 · Keycloak 26.6 · MongoDB 8 · Alfresco · Ollama  
**Architecture:** Full-stack monorepo with Docker Compose orchestration

---

## Documents

| # | Document | What it covers |
|---|---|---|
| 1 | [Project Overview](01-overview.md) | Goals, high-level architecture diagram, user roles, CV lifecycle end-to-end |
| 2 | [Technology Stack](02-tech-stack.md) | Every library, framework, and tool with versions and rationale |
| 3 | [Backend Architecture](03-backend.md) | All 10 controllers, 14 services, repositories, configuration classes, error handling |
| 4 | [Frontend Architecture](04-frontend.md) | All 9 components, 6 services, routing, auth flow, Nginx config |
| 5 | [Data Models](05-data-models.md) | MongoDB collections, all fields, sub-documents, indexes, repository interfaces |
| 6 | [API Reference](06-api-reference.md) | Every REST endpoint with method, path, roles, request/response shapes |
| 7 | [AI Features](07-ai-features.md) | CV parsing heuristics, scoring algorithm, vector embeddings, job matching, chat assistant |
| 8 | [Security & Auth](08-security.md) | Keycloak setup, OAuth2 flow, Spring Security config, RBAC, registration flow |
| 9 | [Infrastructure & Deployment](09-infrastructure.md) | Docker Compose stack, Dockerfiles, Nginx, environment variables, dev vs prod |

---

## Quick Reference

### Start the Platform

```bash
docker compose up --build
```

| URL | Service |
|---|---|
| `http://localhost:4200` | Angular frontend |
| `http://localhost:8080` | Keycloak admin console |
| `http://localhost:8081` | Spring Boot API (direct) |

### Roles

| Role | Can do |
|---|---|
| `HR` | Upload CVs, search, rank, AI features, export |
| `ADMIN` | Everything + user management, audit logs, system maintenance |
| Public | Self-register at `/register` |

### Key Tech Decisions at a Glance

| Decision | Why |
|---|---|
| MongoDB for candidates | Schema-flexible — CV fields vary widely |
| Keycloak for auth | Full OIDC provider, avoids writing auth from scratch |
| Alfresco for documents | Enterprise content repo with versioning and access control |
| Ollama for embeddings | Local inference — no external API cost |
| Nginx variable upstream | Prevents stale IP caching when Docker recreates backend container |

---

## Source Layout

```
pfe-cv-management/
├── cv-filter-back/cvfilterback/   # Spring Boot backend
├── cv-filter-front/               # Angular 20 frontend
├── keycloak/                      # Custom Keycloak theme
├── alfresco-keystore/             # Alfresco encryption keys
├── docker-compose.yml             # Full-stack orchestration
├── docs/
│   ├── technical-overview/        # This documentation folder
│   └── ...
└── README.md                      # Project-level readme
```
