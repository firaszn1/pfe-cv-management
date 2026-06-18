# AI Features

This document covers all AI and ML-driven capabilities in the platform: CV parsing heuristics, the scoring algorithm, vector embeddings, job description matching, candidate comparison, interview kit generation, and the conversational assistant.

---

## 1. CV Text Extraction

Before any AI features run, the raw text must be extracted from the uploaded binary file.

| Format | Library | Notes |
|---|---|---|
| PDF | Apache PDFBox 3.0.3 | `PDFTextStripper` extracts text layer; layout-aware |
| DOCX | Apache POI 5.4.1 | `XWPFWordExtractor` reads paragraph content |

The result is stored in `candidate.extractedText` and used as input to all downstream AI features.

---

## 2. Structured CV Parsing (NLP Heuristics)

`CandidateParserService` converts raw text into structured data using a combination of regex patterns, keyword lists, and section-header detection.

### 2.1 Field Extraction Rules

| Field | Technique |
|---|---|
| **Email** | Regex: `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}` |
| **Phone** | Regex: international formats (`+XX XX XX XX XX`, `0X XX XX XX XX`, etc.) |
| **Full Name** | Heuristic: first non-empty line that matches `[A-Z][a-z]+ [A-Z][a-z]+` pattern |
| **LinkedIn / GitHub / Portfolio** | URL pattern matching for known domains |
| **Skills** | Keyword lookup against 45+ technology list (case-insensitive) |
| **Languages** | Keyword lookup (English, French, Arabic, German, Spanish, Italian, etc.) |
| **Seniority** | Keyword matching: `junior`/`débutant` → Junior; `senior`/`lead`/`architect` → Senior; else → Mid |
| **Current Job Title** | First job title in the parsed experience section |
| **Highest Degree** | Keyword matching: `PhD`/`Doctorat`, `Master`/`M.Sc`, `Bachelor`/`Licence`, `Engineer`/`Ingénieur` |
| **Years of Experience** | Date-span parsing from experience lines (`MM/YYYY – MM/YYYY` or `YYYY – YYYY`) |

### 2.2 Known Skills (45+)

```
Java, Spring Boot, Spring Security, Spring MVC, Angular, React, Vue.js,
MongoDB, MySQL, PostgreSQL, SQL, Redis, JavaScript, TypeScript, HTML, CSS,
Python, Django, Flask, Docker, Kubernetes, AWS, Azure, GCP, Git, REST APIs,
Microservices, Node.js, Express, Laravel, Symfony, Bootstrap, Tailwind,
Jenkins, GitLab, GitHub, Linux, Bash, Hibernate, JPA, Maven, Gradle,
GraphQL, Kafka, RabbitMQ, Elasticsearch, Android, Swift, Flutter
```

### 2.3 Section Detection

Section headers are identified by keywords such as:

| Section | Detected Headers |
|---|---|
| Education | `education`, `formation`, `diplôme`, `études`, `academic` |
| Experience | `experience`, `expérience`, `work history`, `employment`, `professional` |
| Projects | `projects`, `projets`, `personal projects`, `side projects` |
| Certifications | `certifications`, `certificates`, `licences`, `credentials` |
| Skills | `skills`, `compétences`, `technologies`, `technical skills` |

Sub-entries within each section are parsed into structured objects (`EducationEntry`, `ExperienceEntry`, `ProjectEntry`).

### 2.4 Parsing Warnings

If critical fields are missing after parsing, warnings are added to `candidate.parsingWarnings`:
- `"Email not found"`
- `"Phone number not found"`
- `"No skills detected"`
- `"Could not determine years of experience"`

---

## 3. Vector Embeddings (Semantic Representation)

**Service:** `OllamaEmbeddingService`  
**Model:** `embeddinggemma` (configurable via `OLLAMA_EMBEDDING_MODEL`)  
**API:** `POST http://ollama:11434/api/embed`

### How It Works

1. Takes first 600 characters of `candidate.extractedText` (avoids token limits)
2. Sends to Ollama embedding endpoint
3. Receives a `List<Double>` vector
4. Stored in `candidate.embedding`

### When Embeddings Are Generated

- Automatically after every new CV upload (step 6 of the CV pipeline)
- Manually via admin "Regenerate All Embeddings" batch operation
- On-demand when embedding is missing

### Usage in Search

Cosine similarity between query embedding and candidate embeddings contributes 5% of the total match score (see §4). It captures semantic similarity that keyword matching misses — e.g., "DevOps engineer" matching "infrastructure automation specialist."

---

## 4. Scoring Algorithm

**Service:** `CandidateScoringService`

Used by both smart search and job description matching.

### 4.1 Weight Distribution

| Factor | Weight | Calculation |
|---|---|---|
| **Skills Match** | 40% | `matched_required_skills / total_required_skills × 100` |
| **Title Match** | 20% | String similarity between `currentJobTitle` and target role |
| **Seniority Match** | 20% | `100` if levels match, `0` if they don't |
| **Experience Match** | 15% | `clamp(candidate_years / required_years × 100, 0, 100)` |
| **Semantic Match** | 5% | Cosine similarity between candidate and query embeddings |

```
global_score = (skills × 0.40) + (title × 0.20) + (seniority × 0.20)
             + (experience × 0.15) + (semantic × 0.05)
```

### 4.2 Penalty Multipliers

Applied after the weighted sum to handle disqualifying mismatches:

| Condition | Penalty |
|---|---|
| Required skills specified AND skills_match < 50% | `× 0.65` |
| Required seniority specified AND seniority_match = 0 | `× 0.55` |

### 4.3 Output

Each result in a ranked list includes:
- `globalScore` (0–100)
- `skillsScore`, `titleScore`, `seniorityScore`, `experienceScore`, `semanticScore`
- `matchedSkills` — list of skills found in both candidate and requirements
- `matchReasons` — human-readable explanation strings

---

## 5. Quick Search (Natural Language)

**Service:** `CandidateService.smartSearch()` + `CandidateScoringService`

User types a free-text query like: `"senior Java developer with Spring Boot and Docker"`

Processing:
1. Extract skills from query text using the same 45+ keyword list
2. Extract seniority hint from query (`senior`, `junior`, etc.)
3. Score all candidates against extracted requirements
4. Return ranked list

This bypasses the job description parser and goes straight to scoring, making it fast for quick lookups.

---

## 6. Job Description Matching

**Service:** `JobMatchService`

User pastes a full job description. The service:
1. Extracts required skills (keyword matching against full JD text)
2. Extracts required seniority (`senior`, `junior`, etc.)
3. Extracts required years of experience (number patterns near "years of experience")
4. Extracts role title (first line or title-like phrase)
5. Passes requirements to `CandidateScoringService` for full scoring
6. Returns all candidates ranked by `globalScore` with match explanations

---

## 7. Candidate Comparison

**Service:** `CandidateCompareService`

Accepts a list of 2+ candidate IDs. Returns:

```json
{
  "candidates": [...],
  "skillOverlap": ["Java", "Docker"],
  "uniqueSkills": {
    "candidateA_id": ["Spring Boot", "Kafka"],
    "candidateB_id": ["React", "AWS"]
  },
  "seniorityComparison": { ... },
  "experienceComparison": { ... },
  "strengths": {
    "candidateA_id": ["More years of experience", "Senior-level"],
    "candidateB_id": ["Broader frontend skills"]
  }
}
```

---

## 8. Interview Kit Generation

**Service:** `InterviewKitService`

Given a candidate ID, generates a structured set of interview questions tailored to their profile.

### Question Categories

| Category | Source | Scaling |
|---|---|---|
| **Technical** | Candidate's skills list | Depth scales with seniority (Junior → concept questions, Senior → architecture questions) |
| **Project** | `projectEntries` | Questions about specific projects they listed |
| **HR** | Fixed pool | Motivation, communication style, team fit |
| **Clarification** | CV gaps, short tenures | Follow-up questions on anomalies |

### Output Shape

```json
{
  "candidateName": "...",
  "technicalQuestions": ["Explain how Spring Security OAuth2 resource server validates JWTs", ...],
  "projectQuestions": ["Walk me through your CV Management System architecture", ...],
  "hrQuestions": ["How do you handle disagreements in a team?", ...],
  "clarificationQuestions": ["There is a 6-month gap between 2024/01 and 2024/07 — could you explain?", ...]
}
```

---

## 9. Conversational HR Assistant (Chat)

**Service:** `ChatService`  
**Component:** `SmartHrAssistantComponent` (floating chatbot)

### Architecture

```
User Message
    ↓
Intent Recognition (keyword + pattern matching)
    ↓
Dispatch to service based on intent
    ↓
Format result as natural language response
    ↓
Attach suggested action buttons
```

### Supported Intents

| Intent | Trigger Keywords | Action |
|---|---|---|
| `search` | "find", "show", "who", "candidates with" | Smart search |
| `filter` | "filter", "only", "list all" | Structured filter |
| `compare` | "compare", "versus", "vs" | Candidate comparison |
| `interview_kit` | "interview", "questions for", "prepare" | Interview kit generation |
| `summary` | "summary", "overview", "tell me about" | Profile summary |

### Conversation State

Each conversation has a `ConversationState` object (stored in-memory `Map<conversationId, ConversationState>`):
- Last intent
- Last set of candidates returned
- Current candidate in context (when chatting on EditCandidatePage)

### Suggested Actions

Responses include clickable action buttons that link to:
- "View CV" → opens CV viewer
- "Compare with..." → opens comparison with another candidate
- "Generate interview kit" → calls `InterviewKitService`

---

## Limitations & Constraints

| Constraint | Value |
|---|---|
| Embedding input truncation | 600 characters of `extractedText` |
| Ollama dependency | Must be running locally or accessible at `OLLAMA_BASE_URL` |
| Skill detection method | Keyword matching only — no NLP/ML model for parsing |
| Semantic weight | Only 5% of score — semantic match supplements, does not replace keyword matching |
| Conversation persistence | In-memory only — lost on backend restart |

---

Back to [Main Index](README.md)
