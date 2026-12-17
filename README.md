    # IronPulse Gym, Fitness Studio & Membership CRM

    > Full-Stack Fitness Club CRM — Leads, Subscriptions, PT Sessions, Biometric Check-ins & Renewals

    ![Stack](https://img.shields.io/badge/Stack-React%20%2B%20FastAPI%20%2B%20SQLite-0f172a?style=flat-square)
    ![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Tailwind%20CSS-2563eb?style=flat-square)
    ![License](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)

    ## Architecture Overview

    ```mermaid
    flowchart LR
        UI["React 18 + Vite + Tailwind Dashboard"] -->|REST JSON| API["FastAPI + SQLAlchemy Backend"]
        API --> DB["Persistent Database / Seed Engine"]
        API --> DOCKER[Docker Compose Deployment]
    ```

    ## Core Modules Included

    - **Active Memberships** (`/api/members`): Manage Member records with real-time search, creation modal, status workflows, and deletion.
- **Walk-in & Trial Leads** (`/api/leads`): Manage Lead records with real-time search, creation modal, status workflows, and deletion.
- **Personal Training** (`/api/trainers`): Manage PT Session records with real-time search, creation modal, status workflows, and deletion.
- **Biometric Check-ins** (`/api/checkins`): Manage Check-In records with real-time search, creation modal, status workflows, and deletion.

    ## REST API Reference

    | Methods | Endpoint | Description |
    | --- | --- | --- |
    | `GET` | `/health` | Service health check |
    | `GET` | `/api/dashboard` | Real-time KPI & record count summary |
    | `GET / POST / DELETE` | `/api/members` | Full CRUD for Active Memberships |
| `GET / POST / DELETE` | `/api/leads` | Full CRUD for Walk-in & Trial Leads |
| `GET / POST / DELETE` | `/api/trainers` | Full CRUD for Personal Training |
| `GET / POST / DELETE` | `/api/checkins` | Full CRUD for Biometric Check-ins |

    ## Quick Start

    ### 1. Run Backend API
    ```bash
    cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8006
    ```

    ### 2. Run React Frontend
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

    ### 3. Run with Docker Compose
    ```bash
    docker compose up --build
    ```

    ## Project Structure

    ```text
    gym-fitness-club-crm/
    ├── backend/          # FastAPI + SQLAlchemy REST API, models, seed data & tests
    ├── frontend/         # React 18 + Vite + Tailwind CSS + Recharts Dashboard

    ├── docker-compose.yml
    └── README.md
    ```

    ## Author

    Built by **Shyamkumar Pandey** ([@shyampandey1104](https://github.com/shyampandey1104)).
