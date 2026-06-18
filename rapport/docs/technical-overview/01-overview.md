# Project Overview

## What Is This Project?

**PFE CV Management** is a full-stack Applicant Tracking System (ATS) built as an end-of-study internship project (Projet de Fin d'Études). It automates the CV collection, parsing, scoring, and candidate management workflow for HR teams.

The platform combines traditional structured search with AI-powered features: vector embeddings for semantic similarity, natural language queries, job description matching, candidate comparison, and automated interview kit generation — all integrated with enterprise-grade identity management and document storage.

---

## Core Goals

| Goal | Implementation |
|---|---|
| Automate CV data extraction | PDFBox + Apache POI parsing pipeline |
| Enable smart candidate search | AI scoring + Ollama vector embeddings |
| Secure multi-role access | Keycloak OAuth2 / JWT |
| Persist original CV documents | Alfresco Content Repository |
| Provide a full audit trail | MongoDB audit_logs collection |
| Conversational HR assistant | Intent-based chat with candidate context |

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      Browser / Client                   │
│                   Angular 20 SPA (port 4200)            │
└───────────────────────┬─────────────────────────────────┘
                        │ HTTP / Bearer JWT
                        ▼
┌─────────────────────────────────────────────────────────┐
│                    Nginx Reverse Proxy                   │
│         Static assets + /api proxy → backend:8081       │
└────────────┬──────────────────────────────┬─────────────┘
             │                              │
             ▼                              ▼
┌──────────────────────┐      ┌──────────────────────────┐
│  Spring Boot Backend  │      │      Keycloak 26.6        │
│  Java 21 (port 8081)  │◄────►│   IAM / JWT Issuer        │
│  REST API + Services  │      │   (port 8080)             │
└──────┬───────┬────────┘      └──────────────────────────┘
       │       │
       ▼       ▼
┌──────────┐ ┌───────────────────┐ ┌──────────────────┐
│ MongoDB   │ │ Alfresco Content  │ │  Ollama (local)  │
│ (data)    │ │ Repository (docs) │ │  Embeddings      │
└──────────┘ └───────────────────┘ └──────────────────┘
```

---

## Application Layers

| Layer | Technology | Role |
|---|---|---|
| Presentation | Angular 20 + Nginx | SPA served as static build; Nginx proxies API calls |
| API | Spring Boot 4 REST controllers | HTTP endpoints, request validation, auth enforcement |
| Business Logic | Spring Boot services | CV parsing, scoring, AI features, document management |
| Data | MongoDB 8 | Primary store for candidates and audit logs |
| Identity | Keycloak 26.6 + PostgreSQL 16 | Authentication, JWT issuance, user management |
| Document Store | Alfresco + PostgreSQL | Original CV file archive |
| AI/ML | Ollama (`embeddinggemma`) | Vector embeddings for semantic search |

---

## User Roles

| Role | Access |
|---|---|
| **Public** | Self-register only (`/register`) |
| **HR** | Upload CVs, search, rank, export, use AI features |
| **ADMIN** | Everything HR can do + user management, audit logs, system diagnostics |

---

## CV Lifecycle (End-to-End)

```
Upload (PDF/DOCX)
    ↓
Text Extraction (PDFBox / Apache POI)
    ↓
Structured Parsing (regex + keyword matching)
    ↓
Validation & Warning Generation
    ↓
MongoDB Storage
    ↓
Vector Embedding (Ollama)
    ↓
Alfresco Archive (original file)
    ↓
Audit Log Entry
```

---

## Related Documents

- [Technology Stack](02-tech-stack.md)
- [Backend Architecture](03-backend.md)
- [Frontend Architecture](04-frontend.md)
- [Data Models](05-data-models.md)
- [API Reference](06-api-reference.md)
- [AI Features](07-ai-features.md)
- [Security & Auth](08-security.md)
- [Infrastructure & Deployment](09-infrastructure.md)
