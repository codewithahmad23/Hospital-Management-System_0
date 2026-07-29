# 🏥 Hospital Management System — Django REST API

A production-style **Hospital Management System backend** built with **Django 6** and **Django REST Framework**, featuring JWT authentication, role-based access control (RBAC), and a modular multi-app architecture covering patients, doctors, appointments, prescriptions, lab reports, and billing.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django)
![DRF](https://img.shields.io/badge/DRF-3.17-red?logo=django)
![JWT](https://img.shields.io/badge/Auth-SimpleJWT-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Overview

This project simulates a real-world hospital's backend operations — patient registration, doctor scheduling, appointment booking, medical records, prescriptions with lab tests, and invoice generation — all exposed as a secure, role-aware REST API.

The system is designed around **four user roles** (`Admin`, `Doctor`, `Patient`, `Receptionist`), each with distinct permissions enforced at the object and view level using custom DRF permission classes.

---

## ✨ Key Features

### 🔐 Authentication & Authorization
- **JWT-based authentication** via `djangorestframework-simplejwt` (access + refresh tokens)
- **Token blacklisting on logout / password change** using `rest_framework_simplejwt.token_blacklist`
- **Custom `AbstractUser` model** with role field (`ADMIN`, `DOCTOR`, `PATIENT`, `RECEPTIONIST`), phone number, profile picture, and gender fields
- **Custom `BasePermission` classes** per app (`IsOwner`, `IsDoctor`, `IsPatient`, `IsAdmin`) enforcing row-level access control
- **Dynamic permission resolution** via `get_permissions()` overrides based on the action (`create`, `update`, `destroy`, etc.)

### 👤 Patient Management
- Patient profile with medical info (blood group, weight, height) and emergency contact details
- Medical records linked to patients with doctor/admin-only write access
- Secure patient document uploads (PDF/JPG/PNG) with server-side file-type validation

### 📅 Appointment System
- Doctor profiles with specialization, experience, and consultation fee
- **Weekly doctor schedules** with automatic **overlap detection** (`clean()` validation prevents conflicting time slots)
- Appointment booking with built-in business-rule validation:
  - Blocks past-dated / past-time bookings
  - Verifies doctor availability against their schedule
  - Prevents **double booking** for the same patient, doctor, date, and time
  - Enforces `unique_together` constraint at the database level

### 💊 Prescriptions & Lab Reports
- Doctors issue prescriptions linked to appointments
- Structured **medicine** entries (dosage, frequency, duration) with field-level validation
- **Lab test** ordering and **lab report** uploads with role-scoped querysets (doctor sees their own, patient sees their own, admin sees all)

### 🧾 Billing & Invoicing
- Invoice generation per appointment with a **one-invoice-per-appointment** database constraint
- Configurable **fee structures** per doctor (new consultation vs. follow-up) via `TextChoices`
- Status tracking: `Pending → Generated → Paid`
- Role-based invoice visibility (Doctor / Patient / Receptionist)

### ⚙️ Engineering Practices
- **Modular app architecture** — each domain (`account`, `patient`, `appointment`, `Prescription_Lab_Reports`, `Billing_PDF`) is a self-contained Django app with its own models, serializers, views, urls, and permissions
- **Model-level validation** via overridden `clean()` + `full_clean()` in `save()` — ensures data integrity even on direct ORM writes, not just through serializers
- **ViewSets + DRF Routers** for clean, RESTful, auto-generated URL patterns
- **Custom serializers** for context-specific use cases (e.g. separate `CreateAppointmentsSerializer` vs `AppointmentStatusSerializer` vs `AppointmentSerializer`)
- Media handling for profile pictures, patient documents, and lab report files

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.13 |
| Framework | Django 6.0 |
| API Layer | Django REST Framework 3.17 |
| Authentication | djangorestframework-simplejwt (JWT + Token Blacklist) |
| Database | SQLite (dev) |
| Media/Images | Pillow |
| Phone Validation | django-phonenumber-field + phonenumbers |
| Environment | Python venv |

---

## 📂 Project Structure

```
Hospital_management_system/
│
├── Hospital_management_system/     # Project settings, root URLconf, WSGI/ASGI
├── account/                        # Custom User model, auth, profile management
├── patient/                        # Patient info, medical records, documents
├── appointment/                    # Doctor profiles, schedules, appointment booking
├── Prescription_Lab_Reports/       # Prescriptions, medicines, lab tests & reports
├── Billing_PDF/                    # Invoices & fee structures
├── templates/                      # Base + account templates
├── manage.py
└── db.sqlite3
```

Each app follows a consistent internal layout:
```
app_name/
├── models.py         # Domain models with clean() validation
├── serializers.py     # DRF serializers
├── views.py           # ViewSets / APIViews
├── permissions.py     # Custom role-based permission classes
├── urls.py             # Router-based URL registration
└── migrations/
```

---

## 🔗 Core API Endpoints

| Module | Base Path | Description |
|---|---|---|
| Auth | `/api/token/`, `/api/token/refresh/` | JWT obtain & refresh |
| Account | `/api/account/` | Register, login, logout, change-password, profile |
| Patient | `/api/patient/` | Patient info, medical records, documents |
| Appointment | `/api/patient/` | Doctor profile, doctor schedule, appointments |
| Prescriptions & Lab | `/api/Prescription_and_lab_reports/` | Prescriptions, medicines, lab tests/reports |
| Billing | `/api/Bill/` | Invoices |
| Admin Panel | `/admin/` | Django admin |

> Full endpoint list is auto-generated via DRF's `DefaultRouter` for each ViewSet.

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/hospital-management-system.git
cd hospital-management-system/Hospital_management_system
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
```

### 3. Apply migrations
```bash
python manage.py migrate
```

### 4. Create a superuser
```bash
python manage.py createsuperuser
```

### 5. Run the development server
```bash
python manage.py runserver
```

API will be available at `http://127.0.0.1:8000/`

---

## 🧪 Example Authentication Flow

```http
POST /api/account/register/
POST /api/token/            # returns access & refresh tokens
GET  /api/account/profile/  # requires Authorization: Bearer <access_token>
POST /api/account/logout/   # blacklists the refresh token
```

---

## 📈 Roadmap

- [ ] PDF invoice generation & auto-download
- [ ] Email/SMS notifications for appointment confirmation
- [ ] Doctor availability calendar (frontend integration)
- [ ] Unit & integration test coverage
- [ ] Dockerized deployment + PostgreSQL for production

---

## 👨‍💻 Author

**Your Name**
Django Backend Developer
📧 your.email@example.com | 🔗 [LinkedIn](https://linkedin.com/in/your-profile) | 💻 [GitHub](https://github.com/your-username)

---

## 📄 License

This project is licensed under the MIT License — feel free to use it for learning or portfolio purposes.
