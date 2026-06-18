# Security & Authentication

---

## Overview

The platform uses **OAuth2 / OpenID Connect** for authentication and authorization, with **Keycloak 26.6** as the identity provider. The backend acts as an OAuth2 Resource Server validating JWTs on every request. The frontend uses `keycloak.js` as the OIDC client.

---

## Architecture

```
Browser (Angular)
    │
    │ 1. Unauthenticated → Keycloak redirect
    ▼
Keycloak Login Page (port 8080)
    │
    │ 2. Authorization Code flow → JWT
    ▼
Angular App (keycloak.js holds token)
    │
    │ 3. Bearer JWT on every HTTP request
    ▼
Nginx → Spring Boot (port 8081)
    │
    │ 4. JWT validated against Keycloak JWKS
    ▼
    Spring Security grants access based on roles
```

---

## Keycloak Configuration

| Setting | Value |
|---|---|
| Realm | `cv-realm` |
| Frontend Client ID | `cv-frontend` |
| Grant Type | Authorization Code + PKCE |
| Token Endpoint | `http://localhost:8080/realms/cv-realm/protocol/openid-connect/token` |
| JWKS URI | `http://localhost:8080/realms/cv-realm/protocol/openid-connect/certs` |
| Issuer URI | `http://localhost:8080/realms/cv-realm` |

### Roles (Realm-Level)

| Role | Description |
|---|---|
| `HR` | Can upload CVs, search, use AI features, export |
| `ADMIN` | Full access including user management, audit logs, system maintenance |

### Keycloak Custom Theme

A custom login page is provided at `keycloak/themes/cv-smartmatch/`. It adds:
- Branded UI with the platform logo and color scheme
- Link to self-registration page (`/register` in the Angular app)

---

## Backend — Spring Security

### OAuth2 Resource Server

The backend validates every JWT against Keycloak's JWKS endpoint. No session storage — the application is fully stateless.

```yaml
spring:
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: ${KEYCLOAK_ISSUER_URI}
          jwk-set-uri: ${KEYCLOAK_JWK_SET_URI}
```

### SecurityConfig Highlights

```java
@EnableMethodSecurity          // enables @PreAuthorize on methods
@EnableWebSecurity
public class SecurityConfig {

    http
      .csrf(AbstractHttpConfigurer::disable)    // stateless API — no CSRF needed
      .cors(cors -> cors.configurationSource(corsConfigurationSource()))
      .authorizeHttpRequests(auth -> auth
          .requestMatchers("/api/auth/register-request").permitAll()
          .requestMatchers("/api/public/**").permitAll()
          .requestMatchers("/api/debug/**").permitAll()
          .anyRequest().authenticated()
      )
      .oauth2ResourceServer(oauth2 -> oauth2
          .jwt(jwt -> jwt.jwtAuthenticationConverter(jwtAuthConverter))
      );
}
```

### Role Extraction — KeycloakRoleConverter

```java
// JWT claim structure from Keycloak:
// { "realm_access": { "roles": ["HR", "ADMIN", "offline_access", ...] } }

public class KeycloakRoleConverter implements Converter<Jwt, Collection<GrantedAuthority>> {
    public Collection<GrantedAuthority> convert(Jwt jwt) {
        Map<String, Object> realmAccess = jwt.getClaim("realm_access");
        List<String> roles = (List<String>) realmAccess.get("roles");
        return roles.stream()
            .map(role -> new SimpleGrantedAuthority("ROLE_" + role))
            .collect(Collectors.toList());
    }
}
```

This maps Keycloak roles to Spring `GrantedAuthority` objects prefixed with `ROLE_`, enabling `@PreAuthorize("hasRole('HR')")` on controller methods.

### Method-Level Authorization

```java
@PreAuthorize("hasAnyRole('HR', 'ADMIN')")
public ResponseEntity<?> uploadCandidate(...) { ... }

@PreAuthorize("hasRole('ADMIN')")
public ResponseEntity<?> deleteCandidate(...) { ... }
```

### CORS Configuration

```java
CorsConfiguration config = new CorsConfiguration();
config.setAllowedOrigins(List.of("http://localhost:4200"));
config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE", "OPTIONS"));
config.setAllowedHeaders(List.of("*"));
config.setAllowCredentials(true);
```

> For production, replace `localhost:4200` with the actual deployed domain.

---

## Frontend — Keycloak.js

### Initialization (`keycloak.ts`)

```typescript
const keycloak = new Keycloak({
  url: 'http://localhost:8080',
  realm: 'cv-realm',
  clientId: 'cv-frontend'
});

await keycloak.init({
  onLoad: 'login-required',     // redirect to login if not authenticated
  checkLoginIframe: false
});
```

`login-required` means the Angular app never renders without a valid session.

### Auth Interceptor

Attaches the current token to every outgoing HTTP request:

```typescript
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const token = keycloak.token;
  if (token) {
    req = req.clone({
      setHeaders: { Authorization: `Bearer ${token}` }
    });
  }
  return next(req);
};
```

Also handles token expiry: `keycloak.updateToken(30)` is called before each request to refresh if the token has less than 30 seconds remaining.

### Auth Guard

```typescript
export const authGuard: CanActivateFn = () => {
  if (keycloak.authenticated) return true;
  keycloak.login();
  return false;
};
```

Applied to all routes except `/register`.

### Role-Based UI

The root `AppComponent` reads roles from the JWT to conditionally render:
- Admin nav links (`/admin/users`, `/admin/audit-logs`, `/admin/diagnostics`) — shown only if `ADMIN` role present
- Upload button — shown for HR and ADMIN

---

## User Registration Flow

```
1. New user visits /register (public route)
2. Submits form → POST /api/auth/register-request
3. Backend calls Keycloak Admin API:
   → Create user (enabled: false, no roles)
4. Admin logs in, navigates to /admin/users → Pending tab
5. Admin clicks "Approve":
   → PUT /api/admin/users/{id}/approve
   → Backend: setEnabled(true) + assignRole(HR)
6. User can now log in with HR role
   OR
5. Admin clicks "Reject":
   → DELETE /api/admin/users/{id}/reject
   → Backend: deleteUser(id) from Keycloak
```

---

## Keycloak Admin API (Backend)

`KeycloakAdminService` calls the Keycloak Admin REST API directly (no Keycloak SDK):

- Authenticates with admin credentials via `/realms/master/protocol/openid-connect/token`
- Uses the returned admin token on subsequent calls to `/admin/realms/cv-realm/users`

Credentials configured via `KeycloakAdminProperties`:
```yaml
keycloak-admin:
  server-url: ${KEYCLOAK_SERVER_URL:http://keycloak:8080}
  realm: cv-realm
  username: ${KEYCLOAK_ADMIN_USERNAME:admin}
  password: ${KEYCLOAK_ADMIN_PASSWORD:admin123}
```

---

## Security Checklist for Production

| Item | Status | Action |
|---|---|---|
| HTTPS on all services | Not configured | Add TLS to Nginx, Keycloak, Alfresco |
| CORS restricted to real domain | localhost only | Update `allowedOrigins` in `SecurityConfig` |
| Strong Keycloak admin password | Default `admin123` | Change before deployment |
| Strong MongoDB credentials | No auth configured | Add `MONGODB_USERNAME`/`MONGODB_PASSWORD` |
| Strong Alfresco credentials | Default `admin/admin` | Change before deployment |
| JWT short expiry + refresh | Keycloak default | Review token lifetimes in Keycloak realm settings |
| Brute-force protection | Keycloak built-in | Enable in Keycloak realm → Security Defenses |

---

Back to [Main Index](README.md)
