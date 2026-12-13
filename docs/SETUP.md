# DisasterTriageNet Setup Guide

Welcome to the **DisasterTriageNet** setup guide. This document provides a step-by-step walkthrough to get the AI-powered emergency management system running on your local machine.

---

## Prerequisites

Ensure you have the following installed:

- **Python 3.11+**
- **Node.js 20+** & **npm 10+**
- **Git**

---

## 1. Backend Setup (Flask)

The backend handles ML-based triage scoring (LightGBM + SHAP), real-time coordination via WebSockets, and data management.

### Step 1.1: Environment Preparation

Navigate to the `backend` directory and set up a virtual environment.

```bash
cd backend
python -m venv venv
```

### Step 1.2: Activate Virtual Environment

- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```
- **Windows:**
  ```bash
  .\venv\Scripts\activate
  ```

### Step 1.3: Install Dependencies

Install the required Python packages.

```bash
pip install -r requirements.txt
```

### Step 1.4: Configuration (Environment Variables)

Create a `.env` file from the example template.

```bash
cp .env.example .env
```

Generate a secure secret key for JWT authentication and add it to your `.env` file:

```bash
python -c "import secrets; print(f'JWT_SECRET={secrets.token_hex(32)}')"
```

### Step 1.5: Database Initialization

Initialize the SQLite database and seed it with default data (hospitals, admin accounts, and an initial incident). The `data/` directory and database file are created automatically.

```bash
# Run a fresh installation (WARNING: This deletes all existing data)
python scripts/setup.py --fresh
```

### Step 1.6: Start the Backend Server

Run the Flask server with `eventlet` support.

```bash
python app.py
```

The backend will be available at `http://localhost:5001`.
OpenAPI/Swagger docs are available at `http://localhost:5001/docs`.

---

## 2. Frontend Setup (React + Vite)

The frontend is a high-end "Command Center" dashboard for real-time monitoring and management.

### Step 2.1: Install Dependencies

Navigate to the `rescue-dashboard` directory and install npm packages.

```bash
cd ../rescue-dashboard
npm install
```

### Step 2.2: Start Development Server

Launch the Vite development server.

```bash
npm run dev
```

The dashboard will be available at `http://localhost:5173`.

---

## 3. Running the Simulation

To see the system in action with live data, run the emergency simulator. This generates waves of dummy victims and feeds them into the system.

1.  Open a new terminal.
2.  Navigate to the `backend` folder.
3.  Activate the virtual environment.
4.  Run the simulator:
    ```bash
    python scripts/simulator.py
    ```

The simulator authenticates using the responder account, sends waves of 3-8 victims in parallel, and runs a deterioration phase every 3 waves that triggers re-optimization.

---

## 4. Running Tests

```bash
cd backend
pytest -v --tb=short
```

Key test files:
- `tests/test_ml_model.py` - ML inference tests
- `tests/test_auth.py` - Authentication and RBAC tests
- `tests/test_clustering.py` - DBSCAN clustering tests
- `tests/test_validators.py` - Input validation tests
- `tests/test_task_queue.py` - Async task queue tests
- `tests/test_benchmark.py` - Performance benchmark scenarios

---

## Default Credentials

After seeding the database, you can log in with these default accounts:

| Role             | Email                    | Password       |
| :--------------- | :----------------------- | :------------- |
| **System Admin** | `admin@disaster.net`     | `admin123`     |
| **Responder**    | `simulator@disaster.net` | `simulator123` |

---

## Project Structure

```
DisasterTriageNet/
├── backend/              # Flask API, ML Models, and Database
│   ├── app.py           # Main Flask entry (port 5001)
│   ├── config.py        # DB_PATH, DEFAULT_INCIDENT_ID
│   ├── requirements.txt # Python dependencies
│   ├── data/            # SQLite database (auto-created)
│   ├── api/             # Marshmallow schemas
│   ├── auth/            # JWT, login, register, profile
│   ├── core/            # ML model & DBSCAN clustering
│   ├── lib/             # Shared modules (db, dispatch, rate limiter, RBAC, etc.)
│   ├── routes/          # Feature-specific API endpoints
│   ├── migrations/      # Schema migrations (001-009)
│   ├── scripts/         # Setup, simulator, benchmark
│   └── tests/           # Pytest suite
└── rescue-dashboard/    # React 19 Frontend
    ├── src/
    │   ├── App.jsx      # Main app, WebSocket handlers, state
    │   ├── config.js    # API_BASE, WS_BASE, severity colors
    │   ├── socket.js    # Shared Socket.io client
    │   ├── components/  # MapView, AmbulancePanel, VictimCard, etc.
    │   └── pages/       # Dashboard, hospitals, incidents, settings
```

---

## Troubleshooting

- **Port Conflicts**: Ensure ports `5001` (Backend) and `5173` (Frontend) are available.
- **Database Errors**: If you encounter schema issues, run `python scripts/setup.py --fresh` to reset the database.
- **Socket connection failed**: If the dashboard doesn't update, verify that the backend is running and your browser allows connections to `localhost`.
- **JWT_SECRET missing**: Create a `.env` file and generate a secure key with `python -c "import secrets; print(f'JWT_SECRET={secrets.token_hex(32)}')"`.
- **Eventlet issues**: If you see monkey-patching errors, ensure `eventlet.monkey_patch()` is the first import in `app.py` (it is).
- **LightGBM warnings**: Silence informational LightGBM output by setting `LIGHTGBM_LOG_LEVEL=WARNING`.
