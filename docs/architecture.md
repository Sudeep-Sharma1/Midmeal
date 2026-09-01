# ArogyaGraph AI — Clean Architectural Blueprint

This document details the modular layer separation implemented across ArogyaGraph AI.

```
arogyagraph-ai/
├── .env.example
├── backend/
│   └── app/
│       ├── main.py                 # FastAPI Application Server
│       ├── core/                   # Settings, SQLite Database, Security
│       ├── models/                 # 20 SQLAlchemy ORM Entities
│       ├── schemas/                # Pydantic Schemas & DTOs
│       ├── services/               # Clinical, User, Food, and Progress Business Logic
│       ├── api/                    # API v1 Router & Endpoints
│       ├── ml/                     # PyTorch Heterogeneous GNN Base Architecture
│       ├── graph/                  # Clinical Knowledge Graph Schema & Message Passing
│       ├── recommendation/         # Meal Sequencer & Temporal Planner
│       └── optimization/           # SBR Engine & Latent Cosine Replacement
├── frontend/
│   ├── index.html                  # Semantic HTML5 Clinical Dashboard UI
│   └── assets/
│       ├── css/                    # Glassmorphism Design System, Components, Layout
│       └── js/                     # Modules: State Store, API Client, Pages, Canvas Graph
├── data/                           # Relational SQLite DB & IFCT Datasets
├── models/                         # PyTorch Trained Weights (.pt)
├── scripts/                        # Database Init & Seeding Scripts
├── tests/                          # Automated Pytest Suite
└── docs/                           # Documentation & Specifications
```
