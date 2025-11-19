# Architecture

This document provides a high-level overview of the BankWeb application architecture.

## System Diagram

```
+-----------------+      +-----------------+      +-----------------+
|   Frontend      |      |   Backend       |      |   ML Service    |
| (React/Vite)    | <--> | (Node/Express)  | <--> | (Python/FastAPI)|
+-----------------+      +-----------------+      +-----------------+
       |                      |                      |
       |                      |                      |
+-----------------+      +-----------------+      +-----------------+
|   User Browser  |      |   Docker        |      |   FAISS Index   |
+-----------------+      +-----------------+      +-----------------+
```

## Components

### 1. Frontend

-   **Framework:** React with Vite and TypeScript.
-   **Styling:** Tailwind CSS.
-   **3D Scene:** Three.js.
-   **Responsibilities:**
    -   Renders the user interface.
    -   Handles user interactions.
    -   Communicates with the backend API.
    -   Manages language switching and RTL/LTR layouts.

### 2. Backend

-   **Framework:** Node.js with Express and TypeScript.
-   **Responsibilities:**
    -   Provides a REST API for the frontend.
    -   Serves mock banking data.
    -   Proxies requests to the ML service.
    -   Handles authentication and authorization (mocked).

### 3. ML Service

-   **Framework:** Python with FastAPI.
-   **Responsibilities:**
    -   Provides a REST API for machine learning tasks.
    -   Performs speech-to-text (STT).
    -   Performs text-to-speech (TTS).
    -   Handles natural language understanding (NLU) using a local language model and a RAG pipeline.
    -   Searches a FAISS vector index for relevant information.

## Containerization

The entire application is containerized using Docker and orchestrated with Docker Compose. This ensures a consistent and reproducible environment for development and deployment.
