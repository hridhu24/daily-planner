
# Daily Planner

A personal productivity and life-management application designed to help
organize daily activities, build consistent habits, track progress, and
maintain a balanced lifestyle.

## Project Overview

Daily Planner is a single-owner application being developed for personal
use. It combines daily planning, habit tracking, task management, water
tracking, goals, and progress visualization in one place.

## Initial Release Scope (P0)

The initial release focuses on:

- Habit tracking
- Tasks and Top 3 daily priorities
- Water tracking
- Weekly calendar view
- Basic goals
- Dashboard with visual progress
- XP and reward ledger

### Planned for Later Releases

- Journal
- Wallet
- Gallery
- Vision board
- Orchard and additional reward screens
- Additional calendar views

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React + TypeScript |
| Backend | Python + FastAPI |
| Database | MySQL |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| API | REST + JSON |

## Architecture

The application follows a modular monolith architecture.

- The frontend communicates with the backend through REST APIs.
- The backend handles validation, business logic, and persistence.
- The backend owns database access.
- The frontend does not connect directly to MySQL.

API base path: `/api/v1`

## Project Structure

```text
daily-planner/
├── frontend/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── repositories/
│   ├── migrations/
│   └── tests/
├── docs/
├── .env.example
├── .gitignore
└── README.md
```

## Product Configuration

- Application timezone: Asia/Kolkata
- Week starts on: Monday
- Initial deployment: Local/private
- Application ownership: Single owner
- Public user registration: Not included in the initial release

## Security and Privacy

This repository may be public, but the running application and its
personal data are intended to remain private.

- Never commit `.env` files or credentials.
- Never commit personal planner data or database backups.
- Never commit API keys, passwords, or generated secrets.
- Use `.env.example` for placeholder configuration.
- Add private authentication and HTTPS before exposing a hosted
  application containing personal information.

## Development Status

Project planning and initial technical design have been reviewed.

Database design approval is complete.

Repository setup is currently in progress.

Application implementation has not yet been completed.

## Documentation

Project specifications, API design, database design, and other approved
technical documents will be maintained in the `docs/` directory.

## Development Approach

Development will proceed incrementally:

1. Repository and environment setup
2. Backend foundation
3. Database integration
4. Backend features and API implementation
5. Frontend implementation
6. Integration and testing
7. Release preparation

Each feature should have documented acceptance criteria and appropriate
tests before being considered complete.

## Licence

No open-source licence has been selected yet.
