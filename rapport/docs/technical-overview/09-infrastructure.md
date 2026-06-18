# Infrastructure & Deployment

---

## Docker Compose Stack

The entire platform runs via a single `docker-compose.yml` at the project root.

### Services

| Service | Image | Port | Purpose |
|---|---|---|---|
| `backend` | Built from `cv-filter-back/Dockerfile` | 8081 | Spring Boot REST API |
| `frontend` | Built from `cv-filter-front/Dockerfile` | 4200 | Nginx serving Angular build + API proxy |
| `mongodb` | `mongo:8.0` | 27017 | Primary data store |
| `kc-postgres` | `postgres:16` | 5433 | Keycloak database |
| `keycloak` | `quay.io/keycloak/keycloak:26.6.0` | 8080 | IAM / JWT issuer |
| `alfresco-postgres` | `postgres:16` | — (internal) | Alfresco metadata DB |
| `alfresco` | Alfresco Community | 8080 (internal) | CV document repository |

### Persistent Volumes

| Volume | Used By |
|---|---|
| `kc_postgres_data` | Keycloak users, realms, clients |
| `mongo_data` | Candidates, audit logs |
| `alfresco_postgres_data` | Alfresco content metadata |
| `alfresco_data` | Alfresco stored files |

### Startup Order

```
mongodb         ← no deps
kc-postgres     ← no deps
alfresco-postgres ← no deps
keycloak        ← depends_on: kc-postgres
alfresco        ← depends_on: alfresco-postgres
backend         ← depends_on: mongodb, keycloak, alfresco
frontend        ← depends_on: backend
```

---

## Dockerfiles

### Backend — Multi-Stage Build

```dockerfile
# Stage 1: Build
FROM maven:3.9-eclipse-temurin-21 AS builder
WORKDIR /app
COPY pom.xml .
RUN mvn dependency:go-offline
COPY src ./src
RUN mvn package -DskipTests

# Stage 2: Runtime
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=builder /app/target/*.jar app.jar
EXPOSE 8081
ENTRYPOINT ["java", "-jar", "app.jar"]
```

Produces a small Alpine JRE image. Build dependencies are not included in the final image.

### Frontend — Multi-Stage Build

```dockerfile
# Stage 1: Build Angular app
FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json .
RUN npm ci
COPY . .
RUN npm run build

# Stage 2: Nginx
FROM nginx:1.27-alpine
COPY --from=builder /app/dist/cv-filter-front/browser /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 4200
```

---

## Nginx Configuration

```nginx
# cv-filter-front/nginx.conf

resolver 127.0.0.11 valid=10s ipv6=off;  # Docker embedded DNS

server {
    listen 4200;
    root /usr/share/nginx/html;
    index index.html;

    # Angular SPA — all unknown paths fall back to index.html
    location / {
        try_files $uri $uri/ /index.html;
    }

    # API proxy to Spring Boot backend
    location /api/ {
        set $upstream backend:8081;
        proxy_pass http://$upstream;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

**Critical:** The `set $upstream` variable pattern forces Nginx to re-resolve `backend` via Docker DNS on each request, instead of caching the IP at startup. Without this, 502 errors occur after the backend container is recreated (Docker assigns a new IP).

---

## Environment Variables

### Backend (`cv-filter-back`)

| Variable | Default | Description |
|---|---|---|
| `SPRING_PROFILES_ACTIVE` | `prod` | Spring profile |
| `MONGODB_URI` | `mongodb://mongodb:27017/cvdb` | MongoDB connection string |
| `KEYCLOAK_ISSUER_URI` | `http://keycloak:8080/realms/cv-realm` | JWT issuer |
| `KEYCLOAK_JWK_SET_URI` | `http://keycloak:8080/realms/cv-realm/protocol/openid-connect/certs` | JWKS endpoint |
| `KEYCLOAK_SERVER_URL` | `http://keycloak:8080` | Admin API base |
| `KEYCLOAK_ADMIN_USERNAME` | `admin` | Admin API credentials |
| `KEYCLOAK_ADMIN_PASSWORD` | `admin123` | Admin API credentials |
| `ALFRESCO_BASE_URL` | `http://alfresco:8080` | Alfresco REST API |
| `ALFRESCO_USERNAME` | `admin` | Alfresco credentials |
| `ALFRESCO_PASSWORD` | `admin` | Alfresco credentials |
| `ALFRESCO_FOLDER_ID` | `-shared-` | Target folder node in Alfresco |
| `OLLAMA_BASE_URL` | `http://host.docker.internal:11434` | Ollama API (runs on host) |
| `OLLAMA_EMBEDDING_MODEL` | `embeddinggemma` | Model name for embeddings |

### Keycloak

| Variable | Value |
|---|---|
| `KC_DB` | `postgres` |
| `KC_DB_URL` | `jdbc:postgresql://kc-postgres:5432/keycloak` |
| `KC_DB_USERNAME` | `keycloak` |
| `KC_DB_PASSWORD` | `keycloak` |
| `KEYCLOAK_ADMIN` | `admin` |
| `KEYCLOAK_ADMIN_PASSWORD` | `admin123` |

---

## Network Topology

All services communicate on a Docker Compose internal network (`default` bridge).

```
                Internal Docker Network
                ┌──────────────────────────────────┐
                │  backend:8081                    │
                │  mongodb:27017                   │
                │  keycloak:8080                   │
                │  kc-postgres:5432                │
                │  alfresco:8080                   │
                │  alfresco-postgres:5432          │
                └──────────────────────────────────┘
                         ↑
                  host.docker.internal
                         ↑
                  Ollama (runs on host, port 11434)
```

Ports exposed to host:
- `4200` → Nginx (Angular + API proxy)
- `8080` → Keycloak (for login redirects from browser)
- `27017` → MongoDB (dev access)
- `5433` → kc-postgres (dev access)

---

## Development vs Production

| Aspect | Development | Production |
|---|---|---|
| Start command | `docker compose up --build` | `docker compose up -d` |
| CORS | `http://localhost:4200` | Real domain |
| HTTPS | None | Required — add TLS to Nginx |
| Keycloak redirect URIs | `http://localhost:4200/*` | Real domain |
| Ollama | `host.docker.internal:11434` | Dedicated GPU server or containerized |
| MongoDB auth | None | Username/password required |
| Keycloak admin password | `admin123` | Strong random password |
| Log level | DEBUG | WARN or INFO |

---

## Useful Commands

```bash
# Start the full stack
docker compose up --build

# Start in background
docker compose up -d

# Rebuild only backend after code change
docker compose build backend && docker compose up -d backend

# View logs
docker compose logs -f backend
docker compose logs -f frontend

# Connect to MongoDB shell
docker compose exec mongodb mongosh cvdb

# Stop everything
docker compose down

# Stop and remove volumes (destructive — deletes all data)
docker compose down -v
```

---

## CI/CD

GitHub Actions workflows are located in `.github/workflows/`.

Typical pipeline:
1. Checkout code
2. Run Maven tests (`mvn test`)
3. Build Docker images
4. (Optional) Push to registry

---

Back to [Main Index](README.md)
