# Car Wash Booking System — Project Structure

## Directory Overview

```
carwash-booking/
│
├── README.md                          # Project overview and setup instructions
├── PRD.md                             # Product requirements document
├── PROJECT_STRUCTURE.md               # This file
├── docker-compose.yml                 # Docker services (API + DB + frontend)
├── .env.example                       # Environment variable template
├── .gitignore
│
├── backend/                           # FastAPI backend
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── alembic.ini                    # Alembic migration config
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI app entry point, CORS, lifespan events
│   │   ├── config.py                  # Settings (env vars, database URL, email config)
│   │   ├── database.py                # SQLAlchemy engine, session factory
│   │   │
│   │   ├── models/                    # SQLAlchemy ORM models
│   │   │   ├── __init__.py
│   │   │   ├── booking.py             # Booking model (unified: online + walk-in)
│   │   │   ├── service.py             # Service types (e.g. Basic Wash, Full Detail)
│   │   │   ├── time_slot.py           # Available time slots / schedule config
│   │   │   └── admin_user.py          # Admin authentication model
│   │   │
│   │   ├── schemas/                   # Pydantic request/response schemas
│   │   │   ├── __init__.py
│   │   │   ├── booking.py             # BookingCreate, BookingUpdate, BookingResponse
│   │   │   ├── service.py             # ServiceCreate, ServiceResponse
│   │   │   ├── time_slot.py           # TimeSlotResponse, AvailabilityResponse
│   │   │   └── admin.py               # AdminLogin, TokenResponse
│   │   │
│   │   ├── routers/                   # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── bookings.py            # CRUD endpoints for bookings
│   │   │   │   # POST   /api/bookings              — create booking (customer)
│   │   │   │   # POST   /api/bookings/walk-in       — create walk-in (admin)
│   │   │   │   # GET    /api/bookings               — list bookings (admin, filterable)
│   │   │   │   # GET    /api/bookings/{id}          — get single booking
│   │   │   │   # PATCH  /api/bookings/{id}/status   — update status (admin)
│   │   │   │   # DELETE /api/bookings/{id}          — cancel booking (admin)
│   │   │   │
│   │   │   ├── services.py            # CRUD for service types (admin)
│   │   │   │   # GET    /api/services               — list services (public)
│   │   │   │   # POST   /api/services               — create service (admin)
│   │   │   │   # PUT    /api/services/{id}          — update service (admin)
│   │   │   │   # DELETE /api/services/{id}          — delete service (admin)
│   │   │   │
│   │   │   ├── availability.py        # Time slot availability
│   │   │   │   # GET    /api/availability?date=YYYY-MM-DD  — available slots for a date
│   │   │   │
│   │   │   ├── settings.py            # Business settings (admin)
│   │   │   │   # GET    /api/settings               — get current settings
│   │   │   │   # PUT    /api/settings               — update settings
│   │   │   │
│   │   │   ├── auth.py                # Admin authentication
│   │   │   │   # POST   /api/auth/login             — admin login → JWT token
│   │   │   │
│   │   │   └── queue.py               # Queue display data
│   │   │       # GET    /api/queue/today             — today's queue (public)
│   │   │       # WS     /ws/queue                    — WebSocket for live updates
│   │   │
│   │   ├── services/                  # Business logic layer
│   │   │   ├── __init__.py
│   │   │   ├── booking_service.py     # Booking creation, validation, number generation
│   │   │   ├── availability_service.py # Slot availability calculation (respects bay count)
│   │   │   ├── notification_service.py # WhatsApp (Fonnte) + optional email notifications
│   │   │   ├── whatsapp_service.py    # Fonnte API integration for WhatsApp messages
│   │   │   ├── queue_service.py       # Queue state management, WebSocket broadcasting
│   │   │   └── scheduler_service.py   # APScheduler setup for reminder emails
│   │   │
│   │   ├── websocket/                 # WebSocket management
│   │   │   ├── __init__.py
│   │   │   └── manager.py            # ConnectionManager — track connected display clients
│   │   │                              # Broadcast booking status changes to all displays
│   │   │
│   │   ├── utils/                     # Shared utilities
│   │   │   ├── __init__.py
│   │   │   ├── booking_number.py      # Generate sequential booking numbers (B001, W001)
│   │   │   ├── qr_code.py            # Generate QR code image for booking page URL
│   │   │   └── auth.py               # JWT token creation and verification
│   │   │
│   │   └── templates/                 # Notification message templates
│   │       ├── whatsapp_confirmation.txt  # WhatsApp booking confirmation message
│   │       ├── whatsapp_reminder.txt      # WhatsApp day-before reminder message
│   │       ├── email_confirmation.html    # Email fallback (optional)
│   │       └── email_reminder.html        # Email fallback (optional)
│   │
│   └── migrations/                    # Alembic database migrations
│       ├── env.py
│       └── versions/
│           └── 001_initial.py         # Initial schema migration
│
├── frontend/                          # React frontend (all three interfaces)
│   ├── Dockerfile
│   ├── package.json
│   ├── vite.config.ts                 # Vite build config
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   ├── index.html
│   │
│   └── src/
│       ├── main.tsx                   # App entry point with router
│       ├── App.tsx                    # Root component, route definitions
│       │
│       ├── api/                       # API client layer
│       │   ├── client.ts              # Axios/fetch instance with base URL
│       │   ├── bookings.ts            # Booking API calls
│       │   ├── services.ts            # Service API calls
│       │   ├── availability.ts        # Availability API calls
│       │   ├── auth.ts                # Login API call
│       │   └── settings.ts            # Settings API calls
│       │
│       ├── hooks/                     # Custom React hooks
│       │   ├── useWebSocket.ts        # WebSocket connection hook for queue display
│       │   └── useAuth.ts             # Admin authentication state
│       │
│       ├── pages/                     # Page-level components (one per route)
│       │   │
│       │   ├── customer/              # --- Customer-facing pages ---
│       │   │   ├── BookingPage.tsx     # Main booking form (date, time, service, details)
│       │   │   └── ConfirmationPage.tsx # Post-booking confirmation with booking number
│       │   │
│       │   ├── admin/                 # --- Admin dashboard pages ---
│       │   │   ├── LoginPage.tsx       # Admin login form
│       │   │   ├── DashboardPage.tsx   # Overview: today's bookings, quick stats
│       │   │   ├── BookingListPage.tsx # Full booking list with filters and status controls
│       │   │   ├── WalkInPage.tsx      # Quick walk-in registration form
│       │   │   ├── ServicesPage.tsx    # Manage service types (CRUD)
│       │   │   └── SettingsPage.tsx    # Business settings (hours, bays, off days)
│       │   │
│       │   └── display/               # --- Queue display board ---
│       │       └── QueueDisplayPage.tsx # Fullscreen TV display — the main feature
│       │                               # Shows: Now Serving, Waiting, Completed
│       │                               # Connected via WebSocket for live updates
│       │                               # High-contrast, large text, auto-updating
│       │
│       ├── components/                # Reusable UI components
│       │   ├── common/
│       │   │   ├── Button.tsx
│       │   │   ├── Input.tsx
│       │   │   ├── Select.tsx
│       │   │   ├── Modal.tsx
│       │   │   ├── StatusBadge.tsx     # Coloured badge for booking status
│       │   │   └── Loading.tsx
│       │   │
│       │   ├── booking/
│       │   │   ├── DatePicker.tsx      # Date selection for booking
│       │   │   ├── TimeSlotGrid.tsx    # Available time slots grid
│       │   │   ├── ServiceSelector.tsx # Service type selection cards
│       │   │   └── BookingCard.tsx     # Single booking display (used in admin list)
│       │   │
│       │   └── display/
│       │       ├── NowServingPanel.tsx  # Large panel showing currently active bookings
│       │       ├── WaitingList.tsx      # Queue of waiting bookings
│       │       └── CompletedList.tsx    # Recently completed bookings
│       │
│       ├── types/                     # TypeScript type definitions
│       │   ├── booking.ts             # Booking, BookingStatus, BookingSource
│       │   ├── service.ts             # Service type definitions
│       │   └── settings.ts            # Business settings types
│       │
│       ├── utils/                     # Frontend utilities
│       │   ├── formatters.ts          # Date/time formatting
│       │   └── constants.ts           # Status labels, colours, API base URL
│       │
│       └── styles/
│           └── globals.css            # Tailwind base + custom styles
│
└── scripts/                           # Helper scripts
    ├── seed.py                        # Seed database with sample services and settings
    └── generate_qr.py                # Generate QR code image for the booking URL
```

---

## Key Architecture Decisions

### Unified Booking Model

Walk-in and online bookings share the same database table and API. They are distinguished by a `source` field (`online` or `walk_in`). This keeps the queue display simple — it just shows all bookings for today regardless of source.

### Real-Time Queue Updates (WebSocket)

The queue display board connects to `/ws/queue` on the backend. When any booking status changes (via admin action), the backend broadcasts the updated queue state to all connected WebSocket clients. This gives instant updates on the TV screen without polling.

```
Admin clicks "In Progress"
        │
        ▼
Backend updates DB
        │
        ▼
Backend broadcasts via WebSocket
        │
        ▼
Queue Display receives update → re-renders instantly
```

### Three Frontend Interfaces, One App

All three interfaces (customer booking, admin dashboard, queue display) live in the same React app, differentiated by routes:

| Route | Interface | Purpose |
|-------|-----------|---------|
| `/` | Customer Booking | Public booking form |
| `/confirmation/:id` | Booking Confirmation | Post-booking screen |
| `/admin/login` | Admin Login | Staff authentication |
| `/admin/dashboard` | Admin Dashboard | Manage bookings |
| `/admin/bookings` | Booking List | Full list with filters |
| `/admin/walk-in` | Walk-in Registration | Quick add walk-in |
| `/admin/services` | Service Management | CRUD services |
| `/admin/settings` | Settings | Business configuration |
| `/display` | Queue Display Board | Fullscreen TV screen |

### Notification Strategy (WhatsApp via Fonnte)

WhatsApp is the primary notification channel — practical for the Malaysian car wash market where almost all customers use WhatsApp daily. Only **two messages** per booking:

1. **Confirmation** — sent immediately on booking creation via Fonnte API
2. **Reminder** — sent at a scheduled time the day before the appointment

Email is available as an optional fallback if the vendor configures SMTP settings. The scheduler (APScheduler) runs a daily job each morning to find tomorrow's bookings and send reminders via WhatsApp.

### Availability Calculation

Available time slots are calculated dynamically based on:

- Business operating hours (from settings)
- Number of bays (from settings) — determines concurrent capacity per slot
- Existing bookings for the selected date — slots are "full" when bookings reach bay count
- Service duration — each service has an estimated time that determines slot length

---

## API Endpoints Summary

### Public (No Auth)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/services` | List available services |
| `GET` | `/api/availability?date=YYYY-MM-DD` | Get available time slots |
| `POST` | `/api/bookings` | Create a new online booking |
| `GET` | `/api/bookings/{id}` | Get booking details (by UUID) |
| `GET` | `/api/queue/today` | Get today's queue (for display) |
| `WS` | `/ws/queue` | WebSocket for live queue updates |

### Admin (Auth Required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/auth/login` | Admin login → JWT |
| `GET` | `/api/bookings` | List all bookings (filterable) |
| `POST` | `/api/bookings/walk-in` | Create walk-in booking |
| `PATCH` | `/api/bookings/{id}/status` | Update booking status |
| `DELETE` | `/api/bookings/{id}` | Cancel a booking |
| `POST` | `/api/services` | Create service |
| `PUT` | `/api/services/{id}` | Update service |
| `DELETE` | `/api/services/{id}` | Delete service |
| `GET` | `/api/settings` | Get business settings |
| `PUT` | `/api/settings` | Update business settings |

---

## Database Schema Overview

### `bookings`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID | Primary key |
| booking_number | VARCHAR | Unique, human-readable (B001, W001) |
| customer_name | VARCHAR | Required |
| customer_phone | VARCHAR | Required |
| customer_email | VARCHAR | Optional for walk-ins |
| service_id | FK → services | Selected service |
| booking_date | DATE | Appointment date |
| time_slot | TIME | Start time |
| status | ENUM | waiting, in_progress, completed, cancelled |
| source | ENUM | online, walk_in |
| created_at | TIMESTAMP | Auto-set |
| updated_at | TIMESTAMP | Auto-updated on status change |

### `services`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID | Primary key |
| name | VARCHAR | e.g. "Basic Wash", "Full Detail" |
| description | TEXT | Optional |
| duration_minutes | INTEGER | Estimated service time |
| is_active | BOOLEAN | Soft delete / hide from customers |
| created_at | TIMESTAMP | Auto-set |

### `business_settings`

| Column | Type | Notes |
|--------|------|-------|
| id | INTEGER | Single row (settings singleton) |
| shop_name | VARCHAR | Business name |
| num_bays | INTEGER | Concurrent booking capacity |
| operating_hours | JSONB | Per-day open/close times |
| slot_interval_minutes | INTEGER | Time slot granularity (e.g. 30 min) |
| off_days | JSONB | List of dates or recurring day-of-week |

### `admin_users`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID | Primary key |
| username | VARCHAR | Unique |
| password_hash | VARCHAR | Bcrypt hashed |
| created_at | TIMESTAMP | Auto-set |

---

## Getting Started (Development)

```bash
# 1. Clone the repository
git clone https://github.com/your-repo/carwash-booking.git
cd carwash-booking

# 2. Copy environment variables
cp .env.example .env
# Edit .env with your database URL, email config, etc.

# 3. Start with Docker Compose
docker-compose up --build

# 4. Run database migrations
docker-compose exec backend alembic upgrade head

# 5. Seed sample data
docker-compose exec backend python scripts/seed.py

# Services will be available at:
# Customer booking:  http://localhost:5173/
# Admin dashboard:   http://localhost:5173/admin
# Queue display:     http://localhost:5173/display
# API docs (Swagger): http://localhost:8000/docs
```
