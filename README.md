# PrimeTrade - Backend Developer Internship Evaluation Project

A production-grade Django REST backend with JWT authentication, role-based access control, task management, and a React frontend demonstration.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2+-green.svg)
![React](https://img.shields.io/badge/React-18.2-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Setup Instructions](#-setup-instructions)
- [API Documentation](#-api-documentation)
- [Environment Variables](#-environment-variables)
- [Admin Access](#-admin-access)
- [Security Features](#-security-features)
- [Scalability Notes](#-scalability-notes)
- [API Summary](#-api-summary)

---

## 🎯 Overview

PrimeTrade is a comprehensive backend-centric web application built for a backend developer internship evaluation. It demonstrates industry best practices for security, scalability, and maintainability using Django REST Framework.

### Key Highlights

- **Custom User Model** with email-based authentication
- **JWT Authentication** with access/refresh token mechanism
- **Role-Based Access Control** (USER/ADMIN)
- **RESTful API Design** with versioned endpoints
- **Interactive API Documentation** via Swagger UI
- **Centralized Error Handling** with consistent response format
- **Structured Logging** for debugging and monitoring
- **React Frontend** for API demonstration

---

## ✨ Features

### Authentication & Authorization
- User registration with email validation
- Secure login with JWT tokens
- Token refresh mechanism
- Role-based access control (USER/ADMIN)
- Password hashing using Django's PBKDF2 + SHA256

### Task Management
- Create, read, update, delete tasks
- User-scoped task filtering (users see only their tasks)
- Task status tracking (pending/completed)
- Timestamp tracking for all operations

### Admin Capabilities
- View all users in the system
- View all tasks across all users
- Admin-only endpoints with permission enforcement

### API Features
- Versioned API endpoints (/api/v1/)
- Swagger/OpenAPI documentation
- Consistent error response format
- Request/response logging
- Pagination support

---

## 🛠 Technology Stack

### Backend
| Technology | Purpose |
|------------|---------|
| Python 3.10+ | Programming Language |
| Django 4.2+ | Web Framework |
| Django REST Framework | API Development |
| SimpleJWT | JWT Authentication |
| drf-yasg | Swagger Documentation |
| SQLite/PostgreSQL | Database |
| python-dotenv | Environment Configuration |

### Frontend
| Technology | Purpose |
|------------|---------|
| React 18 | UI Library |
| Vite | Build Tool |
| Axios | HTTP Client |
| React Router | Routing |

---

## 📁 Project Structure

```
primetrade/
├── backend/
│   ├── manage.py                 # Django management script
│   ├── requirements.txt          # Python dependencies
│   ├── .env                      # Environment variables
│   ├── .env.example              # Environment template
│   │
│   ├── config/                   # Project configuration
│   │   ├── settings/
│   │   │   ├── base.py          # Base settings
│   │   │   ├── development.py   # Dev settings
│   │   │   └── production.py    # Prod settings
│   │   ├── urls.py              # Main URL routing
│   │   └── wsgi.py              # WSGI config
│   │
│   ├── apps/                     # Django applications
│   │   ├── authentication/       # User auth module
│   │   │   ├── models.py        # Custom User model
│   │   │   ├── serializers.py   # Auth serializers
│   │   │   ├── views.py         # Auth views
│   │   │   ├── permissions.py   # Role permissions
│   │   │   └── urls.py          # Auth URLs
│   │   │
│   │   └── tasks/               # Task management module
│   │       ├── models.py        # Task model
│   │       ├── serializers.py   # Task serializers
│   │       ├── views.py         # Task views
│   │       └── urls.py          # Task URLs
│   │
│   ├── api/                      # API versioning
│   │   └── v1/
│   │       └── urls.py          # v1 API routes
│   │
│   └── core/                     # Shared utilities
│       ├── exceptions.py        # Error handling
│       └── middleware.py        # Request logging
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── api/axios.js         # API client
│       ├── context/AuthContext.jsx
│       ├── components/
│       │   ├── ProtectedRoute.jsx
│       │   ├── TaskList.jsx
│       │   └── TaskForm.jsx
│       ├── pages/
│       │   ├── Login.jsx
│       │   ├── Register.jsx
│       │   └── Dashboard.jsx
│       └── styles/index.css
│
└── README.md
```

---

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10 or higher
- Node.js 18 or higher
- npm or yarn
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd primetrade
   ```

2. **Create and activate virtual environment**
   ```bash
   cd backend
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   # Copy the example file
   copy .env.example .env   # Windows
   cp .env.example .env     # macOS/Linux
   
   # Edit .env with your settings (defaults work for development)
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (admin)**
   ```bash
   python manage.py createsuperuser
   # Follow prompts to create admin account
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

   Backend will be available at: `http://127.0.0.1:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

   Frontend will be available at: `http://localhost:5173`

---

## 📚 API Documentation

### Interactive Documentation

Once the backend is running, access the API documentation:

| Documentation | URL |
|---------------|-----|
| Swagger UI | http://127.0.0.1:8000/swagger/ |
| ReDoc | http://127.0.0.1:8000/redoc/ |
| OpenAPI JSON | http://127.0.0.1:8000/swagger.json |

### Authentication

All authenticated endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <access_token>
```

To obtain tokens:
1. Register via `POST /api/v1/auth/register/`
2. Or login via `POST /api/v1/auth/login/`

---

## ⚙ Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Generated |
| `DEBUG` | Debug mode | True |
| `ALLOWED_HOSTS` | Allowed hostnames | localhost,127.0.0.1 |
| `DATABASE_ENGINE` | Database backend | sqlite3 |
| `DATABASE_NAME` | Database name | db.sqlite3 |
| `ACCESS_TOKEN_LIFETIME_MINUTES` | JWT access token lifetime | 15 |
| `REFRESH_TOKEN_LIFETIME_DAYS` | JWT refresh token lifetime | 7 |
| `CORS_ALLOWED_ORIGINS` | CORS origins | http://localhost:5173 |

### PostgreSQL Configuration (Optional)

To use PostgreSQL instead of SQLite:

```env
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=primetrade_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

---

## 👤 Admin Access

### Creating Admin User

1. **Via Command Line:**
   ```bash
   python manage.py createsuperuser
   ```

2. **Via Django Admin:**
   - Access `http://127.0.0.1:8000/admin/`
   - Login with superuser credentials
   - Create users with ADMIN role

### Admin Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/v1/admin/users/ | List all users |
| GET | /api/v1/admin/tasks/ | List all tasks |

These endpoints are protected and only accessible to users with ADMIN role.

---

## 🔒 Security Features

### Password Security
- Passwords hashed using PBKDF2 with SHA256
- Password validation enforced (length, complexity)

### JWT Security
- Short-lived access tokens (15 minutes default)
- Refresh tokens for obtaining new access tokens
- Token blacklisting on rotation

### API Security
- CORS protection configured
- Input validation via DRF serializers
- SQL injection prevention via Django ORM
- XSS protection headers in production

### Role-Based Access Control
- Custom permission classes
- Resource ownership validation
- Admin-only endpoint protection

---

## 📈 Scalability Notes

### Redis Caching (Future Enhancement)

```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}

# Cache user profiles, task counts, frequently accessed data
```

### Docker Deployment

```dockerfile
# Dockerfile example
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### Docker Compose

```yaml
version: '3.8'
services:
  web:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      - DATABASE_ENGINE=django.db.backends.postgresql
      
  db:
    image: postgres:14
    environment:
      POSTGRES_DB: primetrade_db
      
  redis:
    image: redis:7
```

### Load Balancing

- **Stateless JWT authentication** enables horizontal scaling
- Use **Nginx** or **HAProxy** as load balancer
- **PgBouncer** for database connection pooling
- **CDN** for static file serving

### Service Separation

- Authentication can be extracted as a microservice
- Task service can scale independently
- Use **message queues** (RabbitMQ, Redis) for async operations
- Implement **circuit breakers** for resilience

---

## 📋 API Summary

### Authentication Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /api/v1/auth/register/ | Register new user | Public |
| POST | /api/v1/auth/login/ | Login, get tokens | Public |
| GET | /api/v1/auth/me/ | Get current user | Required |
| POST | /api/v1/auth/token/refresh/ | Refresh token | Required |

### Task Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | /api/v1/tasks/ | List user's tasks | Required |
| POST | /api/v1/tasks/ | Create task | Required |
| GET | /api/v1/tasks/{id}/ | Get task | Owner |
| PUT | /api/v1/tasks/{id}/ | Update task | Owner |
| DELETE | /api/v1/tasks/{id}/ | Delete task | Owner |

### Admin Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | /api/v1/admin/users/ | List all users | Admin |
| GET | /api/v1/admin/tasks/ | List all tasks | Admin |

### Response Format

**Success Response:**
```json
{
  "success": true,
  "message": "Operation successful",
  "data": { ... }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable message",
    "details": { ... }
  }
}
```

---

## 📄 License

This project is created for educational and evaluation purposes.

---

## 👨‍💻 Author

Created as part of a Backend Developer Internship Evaluation.

---

## 🤝 Contributing

This is an evaluation project. For any questions or clarifications, please contact the repository maintainer.
