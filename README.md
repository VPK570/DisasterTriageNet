# DisasterTriageNet

[![CI](https://github.com/VPK570/DisasterTriageNet/actions/workflows/ci.yml/badge.svg)](https://github.com/VPK570/DisasterTriageNet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![React 19](https://img.shields.io/badge/react-19-61dafb.svg)](https://react.dev/)

DisasterTriageNet is an AI-powered emergency management system designed to optimize disaster response. It combines real-time victim health telemetry, machine learning-based triage scoring (LightGBM + SHAP), geospatial clustering (severity/temporal-weighted DBSCAN), and severity-weighted ambulance dispatch with re-optimization on deterioration.

---

## Architecture

![System architecture](./system_flow.png)

Victim vitals enter through the REST API, are scored by the LightGBM model, and flow into severity-weighted dispatch and DBSCAN hotspot detection. Vitals updates trigger re-scoring and dispatch re-optimization, with all state pushed to the dashboard over WebSockets.

---

## Getting Started

For complete instructions on setting up your development environment, initializing the database, and running the real-time simulation, see:

**[Setup Guide](./docs/SETUP.md)**

---

## Key Features

- **AI Triage Scoring**: Predicts medical severity (Low to Critical) using a LightGBM model with confidence calibration.
- **SHAP Explainability**: Feature-level explanations for every triage prediction.
- **Geospatial Hotspots**: Dynamic DBSCAN clustering with severity and temporal weighting to identify major incident zones.
- **Real-Time Coordination**: Instant dashboard updates via Socket.io for victim ingestion, ambulance status, and hospital bed changes.
- **Incident Management**: Multi-incident support to manage separate disaster episodes.
- **Vitals Monitoring**: Track vitals over time with re-scoring and automatic re-optimization on deterioration.
- **Cluster-Proportional Allocation**: Distribute ambulances across victim clusters proportional to severity mass.
- **ETA Estimator**: Real-time calculation of ambulance/hospital distances using Haversine.
- **Field QR Access**: Generates unique QR codes for victims for scanning by field responders.
- **Ambulance Fleet Management**: Real-time ambulance tracking with severity-weighted dispatch and re-optimization.
- **Interactive Map View**: Leaflet-based map with victim markers, cluster visualizations, heatmap, and route planning.
- **Route Optimization**: Greedy prize-collecting nearest-neighbour routing for responders.
- **Incident Timeline**: Chronological timeline of status changes.
- **Benchmark Suite**: Scenarios A-C with ablation studies validating re-optimization impact.

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | React 19, Vite 7, Leaflet, Recharts, Tailwind CSS 4, Socket.io-client, shadcn/ui (Radix) |
| Backend | Python 3.11+, Flask, Flask-SocketIO, Flask-Smorest (OpenAPI), SQLite, Scikit-learn, LightGBM, SHAP |
| Communication | WebSockets (real-time), REST API (state management) |
| Security | JWT (HS256), Bcrypt password hashing, Role-Based Access Control, Rate limiting |
| CI | GitHub Actions (pytest, flake8, npm build) |

---

## Project Structure

```
DisasterTriageNet/
├── backend/
│   ├── app.py                 # Main Flask app (port 5001)
│   ├── config.py              # Environment configuration
│   ├── requirements.txt       # Python dependencies
│   ├── data/                  # SQLite database location
│   ├── api/
│   │   └── schemas.py         # Marshmallow request/response schemas
│   ├── auth/
│   │   ├── jwt_handler.py     # JWT sign/decode
│   │   ├── login.py           # POST /api/auth/login
│   │   ├── register.py        # POST /api/auth/register
│   │   └── profile.py         # GET /api/auth/profile
│   ├── core/
│   │   ├── ml_model.py        # LightGBM inference + SHAP
│   │   ├── clustering.py      # Severity/temporal-weighted DBSCAN
│   │   └── triage_model.txt   # Trained LightGBM model
│   ├── lib/                   # Shared modules
│   │   ├── db.py              # SQLite connection factory (WAL, busy_timeout)
│   │   ├── dispatch_service.py  # Severity-weighted assignment + reoptimization
│   │   ├── hospital_service.py  # Hospital matching + Haversine
│   │   ├── extensions.py     # Flask-SocketIO, Flask-Smorest, TaskQueue instances
│   │   ├── logging_config.py # Logging setup
│   │   ├── rate_limiter.py   # Sliding window rate limiter
│   │   ├── responses.py      # JSON response helpers
│   │   ├── role_guard.py     # JWT auth + RBAC decorators
│   │   ├── task_queue.py     # In-memory async task queue (debouncing, retries)
│   │   ├── user_model.py     # User CRUD
│   │   └── validators.py     # Input validators
│   ├── routes/
│   │   ├── core_routes.py    # Main API endpoints (ingest, victims, clusters, etc.)
│   │   ├── victim_routes.py  # QR code generation, victim portal
│   │   ├── admin_routes.py   # Admin system endpoint
│   │   └── responder_routes.py # Route optimization, dashboard
│   ├── migrations/            # SQLite schema migrations (001-009)
│   ├── scripts/
│   │   ├── setup.py          # DB seeding (--fresh flag)
│   │   ├── simulator.py      # Load testing simulator
│   │   └── benchmark.py      # Performance benchmarks
│   ├── tests/                 # Pytest suite
│   └── triage_model.txt      # Trained LightGBM model file
├── rescue-dashboard/          # React 19 frontend
│   ├── src/
│   │   ├── App.jsx           # Main app with routing, state, WebSocket handlers
│   │   ├── config.js         # API_BASE, WS_BASE, severity colors
│   │   ├── socket.js         # Shared Socket.io client
│   │   ├── index.css         # Tailwind + design tokens
│   │   ├── design-tokens.css # Design system tokens
│   │   ├── components/
│   │   │   ├── MapView.jsx          # Leaflet map (victims, clusters, route, heatmap)
│   │   │   ├── AmbulancePanel.jsx   # Fleet management UI
│   │   │   ├── IncidentTimeline.jsx # Incident timeline
│   │   │   ├── VictimCard.jsx       # Victim detail card
│   │   │   ├── layout/              # MainLayout shell
│   │   │   ├── ui/                  # shadcn/ui primitives
│   │   │   └── simulation/          # Simulation controls
│   │   └── pages/
│   │       ├── dashboard/    # Dashboard, Victims, Hospitals, Ambulances, etc.
│   │       └── login/        # Login + Registration
│   └── ...config files (vite, tailwind, postcss, eslint)
└── docs/
    ├── SETUP.md              # Dev setup guide
    ├── AGENTS.md             # Agent instructions (graphify)
    └── litreview_patents.md  # Patent survey
```

---

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register` | Public | Create account (victim/responder/admin) |
| POST | `/api/auth/login` | Public | Login, get JWT |
| GET | `/api/auth/profile` | Auth | Get user profile |
| POST | `/api/ingest` | Responder/Admin | Ingest victim vitals, get ML triage |
| POST | `/api/explain` | Responder/Admin | SHAP explanation for triage |
| GET | `/api/victims` | Public | List victims (paginated, filterable) |
| GET | `/api/victims/<id>/qr` | Public | Generate QR code for victim |
| PATCH | `/api/victims/<id>/discharge` | Responder/Admin | Discharge victim, free hospital bed |
| POST | `/api/victims/<id>/vitals` | Responder/Admin | Update vitals, re-score, trigger re-opt |
| GET | `/api/victims/<id>/history` | Auth | Full vitals + re-optimization history |
| POST | `/api/assign/<victim_id>` | Responder/Admin | Assign victim to nearest ambulance |
| POST | `/api/assign/batch` | Responder/Admin | Batch assign multiple victims |
| GET | `/api/ambulances` | Auth | List ambulances with status |
| PATCH | `/api/ambulances/<id>/status` | Responder/Admin | Update ambulance status |
| POST | `/api/responder/route` | Responder/Admin | Prize-collecting route optimization |
| GET | `/api/hospitals` | Auth | List hospitals with ETA |
| POST | `/api/hospitals/<id>/replenish` | Admin | Replenish hospital beds |
| GET | `/api/clusters` | Auth | Get DBSCAN hotspots |
| GET | `/api/incidents` | Auth | List incidents |
| POST | `/api/incidents` | Admin | Create new incident |
| POST | `/api/incidents/<id>/allocate` | Responder/Admin | Cluster-proportional ambulance allocation |
| GET | `/api/incidents/<id>/timeline` | Auth | Get incident timeline |
| GET | `/api/admin/system` | Admin | Admin system info |
| GET | `/api/responder/dashboard` | Responder/Admin | Responder dashboard |

OpenAPI/Swagger docs available at `http://localhost:5001/docs`.

---

## Database Migrations

| # | Purpose |
|---|---------|
| 001 | Core tables (victims, hospitals, clusters, incidents, users, schema_version) |
| 002 | Add incident_id foreign key to victims |
| 003 | Add ambulances table |
| 004 | Add discharged_at timestamp to victims |
| 005 | Add ML confidence score to victims |
| 006 | Performance indexes on victims table |
| 007 | Create vitals_history table |
| 008 | Add cluster_label column to victims |
| 009 | Create cluster_allocation_log + reopt_events tables |

---

## Default Credentials

| Role | Email | Password |
|------|-------|----------|
| System Admin | admin@disaster.net | admin123 |
| Responder | simulator@disaster.net | simulator123 |

---

## Benchmark Results (10 runs)

| Scenario | Metric | BASELINE_1 | BASELINE_2 | SYSTEM |
|----------|--------|------------|------------|--------|
| A | Critical Mean Wait | 101.5s | 88.6s | **88.6s** |
| A | Critical Response Rate | 100% | 100% | 100% |
| B | Reopt Events | 0 | 0 | **38.7** |
| B | Victims Worsened | 0 | 0 | 20.0 |
| C | Critical Response Rate | 33.3% | 33.3% | 33.3% |

Key result: **12.7% faster critical assignment** than the distance-greedy baseline (88.6s vs 101.5s). The system ties the strongest baseline on wait time while logging **38.7 re-optimization events** in deterioration scenarios where both baselines log zero.

---

## Author

**Krishna VP** — B.Tech, School of Electronics Engineering (SENSE), VIT Vellore.

- GitHub: [@VPK570](https://github.com/VPK570)
- Email: krishna.vp2025@vitsudent.ac.in

---

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.
