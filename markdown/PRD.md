# Car Wash Booking & Queue Management System — PRD

## 1. Overview

A web-based booking and queue management system for a car wash business. The system allows customers to book appointments online while also supporting walk-in registrations by staff. The centrepiece of the system is a **live queue display board** — similar to the order screens at Zus Coffee or McDonald's — that shows real-time booking status on a TV/monitor at the shop.

---

## 2. Problem Statement

The car wash vendor currently manages bookings manually (phone calls, WhatsApp messages, or pen-and-paper). This leads to:

- Double bookings and scheduling conflicts
- No visibility for waiting customers on how long they need to wait
- Difficulty managing peak-hour demand
- No record-keeping for business analytics

---

## 3. Goals

| Goal | Description |
|------|-------------|
| Simplify booking | Let customers self-serve via a mobile-friendly web form |
| Support walk-ins | Staff can register walk-in customers through an admin panel |
| Real-time visibility | A live queue board on a TV screen shows booking status to everyone in the shop |
| Reduce no-shows | Automated email reminders (booking confirmation + day-before reminder) |
| Easy access | Customers reach the booking page via shareable link, QR code, or WhatsApp |

---

## 4. User Roles

### 4.1 Customer (Guest)

- No account required — books using name, phone number, and email
- Can view available time slots and submit a booking
- Receives email confirmation after booking and a reminder email the day before the appointment

### 4.2 Staff / Vendor (Admin)

- Logs in to an admin dashboard with authentication
- Can view, create (walk-in), update, and cancel bookings
- Can update booking status (Waiting → In Progress → Completed)
- Can configure business settings (operating hours, number of bays, services offered)

### 4.3 Queue Display (Screen)

- A dedicated fullscreen page designed for a TV/monitor at the shop
- Shows real-time booking queue with statuses
- Auto-updates via WebSocket connection — no manual refresh needed
- Designed to be always-on during operating hours

---

## 5. Core Features

### 5.1 Customer Booking Page

- Mobile-friendly responsive web form
- Select date, time slot, and service type
- Enter name, phone number, and email
- Shows only available slots (respects bay/capacity limits)
- Generates a booking number upon submission (e.g. `B001` for online, `W001` for walk-in)
- Displays confirmation screen with booking number after submission

### 5.2 Admin Dashboard

- **Booking list** — View all bookings for today and future dates, filterable by status and date
- **Walk-in registration** — Quick form to add a walk-in customer to the queue instantly
- **Status management** — Update each booking's status through its lifecycle:
  - `Waiting` → `In Progress` → `Completed`
  - `Cancelled` (by admin only)
- **Settings panel**:
  - Operating hours (open/close time per day)
  - Number of bays (controls how many concurrent bookings per time slot)
  - Available services with estimated durations and descriptions
  - Break days / holidays

### 5.3 Live Queue Display Board

This is the **most important feature** requested by the client.

- Fullscreen web page optimised for TV/monitor display
- Shows today's bookings in real-time, organised by status:
  - **Now Serving** — bookings currently in progress (highlighted prominently)
  - **Waiting / Up Next** — upcoming bookings in queue order
  - **Completed** — recently finished (can auto-hide after a configurable time)
- Each entry shows: booking number, customer name (or partial), and service type
- Updates instantly when admin changes a booking's status (via WebSocket)
- Clean, high-contrast design readable from a distance
- Auto-advances — no interaction needed on the display device
- Optional: sound chime when a new number is called

### 5.4 Notifications (WhatsApp)

WhatsApp is the primary notification channel — it's the most practical choice for the Malaysian car wash market, where almost all customers use WhatsApp daily and may not check email regularly.

Only two messages per booking to avoid spam:

1. **Booking confirmation** — sent immediately after a booking is created, containing booking number, date, time, service type, and shop address
2. **Reminder** — sent the day before the appointment (e.g. at 8:00 AM), reminding the customer of their booking

WhatsApp provider: **Fonnte** (or similar Malaysian-friendly provider) — affordable (~RM30/month), REST API integration, works with a regular WhatsApp number without Meta's official approval process. Email is available as an optional fallback if configured.

### 5.5 Booking Access Methods

Customers can reach the booking page through:

- **Direct link** — e.g. `https://booking.kedaicarwash.com` (or free subdomain)
- **QR code** — auto-generated, printable, can be displayed at the shop counter or on flyers
- **WhatsApp share** — the vendor shares the booking link directly to customers via WhatsApp

All three methods point to the same booking page URL.

---

## 6. Booking Entity (Unified Model)

Walk-in and online bookings are treated as the **same entity** with a `source` field to distinguish them.

| Field | Type | Description |
|-------|------|-------------|
| `id` | UUID | Primary key |
| `booking_number` | String | Human-readable number (e.g. `B001`, `W001`) |
| `customer_name` | String | Customer's name |
| `customer_phone` | String | Phone number |
| `customer_email` | String (optional for walk-ins) | Email for notifications |
| `service_type` | FK → Service | Selected service |
| `booking_date` | Date | Appointment date |
| `time_slot` | Time | Appointment start time |
| `status` | Enum | `waiting`, `in_progress`, `completed`, `cancelled` |
| `source` | Enum | `online`, `walk_in` |
| `created_at` | Datetime | When the booking was created |
| `updated_at` | Datetime | Last status change |

---

## 7. Booking Status Lifecycle

```
┌──────────┐      ┌─────────────┐      ┌───────────┐
│ Waiting   │ ───► │ In Progress  │ ───► │ Completed  │
└──────────┘      └─────────────┘      └───────────┘
      │
      │
      ▼
┌───────────┐
│ Cancelled  │
└───────────┘
```

- **Waiting** — default status upon creation (both online and walk-in)
- **In Progress** — staff moves booking to this status when the car enters a bay
- **Completed** — service is done
- **Cancelled** — admin cancels the booking (customer didn't show, etc.)

---

## 8. Non-Functional Requirements

| Requirement | Detail |
|-------------|--------|
| **Performance** | Queue board must update within 1-2 seconds of a status change |
| **Availability** | System should be accessible during business operating hours with minimal downtime |
| **Mobile-first** | Customer booking page must work well on mobile browsers |
| **Display compatibility** | Queue board must render well on standard TVs (1080p) via any modern browser |
| **Security** | Admin dashboard requires authentication; customer booking does not |
| **Data privacy** | Customer data (name, phone, email) stored securely; no unnecessary data collection |
| **Scalability** | System should handle a single shop's volume comfortably (tens of bookings per day, not thousands) |

---

## 9. Out of Scope (For Now)

The following features are **not** included in the initial version but may be added later:

- Online payment (DuitNow, FPX, credit card)
- Customer accounts and login
- Multi-branch / multi-location support
- Email-only notification mode (WhatsApp is primary for now)
- Multi-branch / multi-location support
- Customer reviews or ratings
- Loyalty / rewards programme
- Detailed analytics and reporting dashboard
- Mobile app (native iOS/Android)

---

## 10. Success Metrics

| Metric | Target |
|--------|--------|
| Booking creation to queue board display | < 2 seconds |
| Customer booking completion rate | > 80% of started bookings |
| No-show rate reduction | Measurable improvement vs. manual process |
| Vendor adoption | Staff actively using admin panel for all bookings (walk-in + online) |

---

## 11. Tech Stack Summary

| Layer | Technology |
|-------|------------|
| Backend API | FastAPI (Python) |
| Database | PostgreSQL |
| ORM | SQLAlchemy + Alembic |
| Real-time | WebSocket (FastAPI native) |
| Frontend — Customer Booking | React (or HTML/CSS/JS) |
| Frontend — Queue Display | React (fullscreen SPA, WebSocket) |
| Frontend — Admin Dashboard | React |
| Notifications | Fonnte WhatsApp API (primary), email via SMTP (optional fallback) |
| Task Scheduler | APScheduler |
| Deployment | Docker + free-tier hosting (Railway / Render) |
