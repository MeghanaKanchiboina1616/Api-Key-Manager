# Rate-Limited API Key Manager

## Overview

Rate-Limited API Key Manager is a backend service built using FastAPI and SQLAlchemy that provides secure API key generation, token lifecycle management, and API usage tracking.

The system acts as a lightweight API Gateway that helps organizations protect backend services from abuse by monitoring and controlling client access through API keys.

This project demonstrates backend engineering concepts such as:

* API Key Authentication
* Usage Tracking & Auditing
* Relational Database Design
* Service Layer Architecture
* SQLAlchemy ORM
* Datetime Filtering
* Dependency Injection
* Secure Token Generation

---

# Business Problem

Organizations expose APIs to external clients and partners.

Without proper controls:

* Clients may accidentally overload systems.
* Malicious users may abuse APIs.
* Administrators cannot track API usage.
* Access revocation becomes difficult.

This project solves these challenges by providing:

* Secure API key generation
* API key activation/deactivation
* Request logging
* Usage analytics
* Date-based usage filtering

---

# Key Features

## API Key Generation

Authorized users can generate secure API access tokens.

Example:

```text
7a8b3c9d2e1f4g6h8i0j1k2l3m4n5p6q
```

Features:

* Cryptographically secure generation
* Unique token storage
* Automatic timestamp tracking

---

## API Key Deactivation

Administrators can instantly disable API access.

Example:

```text
Active Key
      ↓
Deactivate
      ↓
Inactive Key
```

Any request made with an inactive key is automatically rejected.

---

## API Usage Tracking

Every incoming request is logged with:

* API Key
* Endpoint Accessed
* Request Timestamp

Example:

```text
API Key: abc123
Endpoint: /users
Timestamp: 2026-08-01 10:30:00 UTC
```

---

## Daily Usage Analytics

Administrators can view usage statistics.

Example:

```json
{
    "api_key": "abc123",
    "requests_last_24_hours": 124
}
```

This enables monitoring and future rate-limiting implementation.

---

# Technology Stack

| Layer              | Technology          |
| ------------------ | ------------------- |
| Backend Framework  | FastAPI             |
| ORM                | SQLAlchemy          |
| Database           | SQLite / PostgreSQL |
| Validation         | Pydantic            |
| Authentication     | API Key Headers     |
| Testing            | Pytest              |
| API Documentation  | Swagger UI          |
| Package Management | pip / uv            |

---

# System Architecture

```text
Client Request
       ↓
FastAPI Route
       ↓
Authentication Dependency
       ↓
Service Layer
       ↓
SQLAlchemy ORM
       ↓
Database
       ↓
Response
```

---

# Project Structure

```text
rate_limited_api_manager/

├── app/
│
├── main.py
├── database.py
│
├── models/
│   ├── api_key.py
│   └── usage_log.py
│
├── schemas/
│   ├── api_key_schema.py
│   └── usage_log_schema.py
│
├── services/
│   ├── api_key_service.py
│   └── usage_service.py
│
├── routes/
│   ├── api_key_routes.py
│   └── usage_routes.py
│
├── dependencies/
│   └── auth.py
│
├── tests/
│   ├── test_api_keys.py
│   └── test_usage_logs.py
│
└── README.md
```

---

# Database Design

## API Keys Table

Stores authentication credentials.

| Column     | Type     |
| ---------- | -------- |
| id         | Integer  |
| key        | String   |
| is_active  | Boolean  |
| created_at | DateTime |

---

## Usage Logs Table

Stores API request history.

| Column     | Type     |
| ---------- | -------- |
| id         | Integer  |
| api_key_id | Integer  |
| endpoint   | String   |
| timestamp  | DateTime |

---

# Database Relationship

```text
APIKey
   │
   │ One-To-Many
   ▼
UsageLog
```

One API key can generate multiple usage records.

Foreign Key:

```python
api_key_id = ForeignKey("api_keys.id")
```

Benefits:

* Referential integrity
* Easier analytics
* Historical auditing
* Efficient joins

---

# Security Design

## API Key Authentication

Clients authenticate using request headers.

Example:

```http
x-api-key: abc123xyz
```

Before executing protected endpoints:

1. API key is validated.
2. Active status is checked.
3. Unauthorized requests are rejected.

Example Error:

```json
{
    "detail": "Invalid or inactive API key"
}
```

---

# Secure Token Generation

API keys are generated using:

```python
secrets.token_hex(16)
```

Why?

* Cryptographically secure
* Resistant to prediction attacks
* Industry-standard approach

This is preferred over:

```python
random.randint()
```

for authentication systems.

---

# Usage Tracking & Auditing

Every API request generates a log entry.

Stored Information:

```text
API Key
Endpoint
Timestamp
```

Example:

```text
Key: abc123
Endpoint: /orders
Time: 2026-08-01 15:42 UTC
```

Benefits:

* Auditing
* Monitoring
* Abuse detection
* Analytics

---

# Datetime Filtering

One of the core requirements is counting requests within a specific time range.

Example:

```python
last_24_hours = datetime.utcnow() - timedelta(days=1)
```

Usage Query:

```python
UsageLog.timestamp >= last_24_hours
```

This allows administrators to answer:

```text
How many requests did this API key make today?
```

Example Response:

```json
{
    "requests_last_24_hours": 250
}
```

---

# API Endpoints

## Generate API Key

### POST /api-keys/generate

Creates a new API key.

Response:

```json
{
    "id": 1,
    "key": "generated_token",
    "is_active": true
}
```

---

## Deactivate API Key

### PUT /api-keys/deactivate/{id}

Disables an API key.

Response:

```json
{
    "id": 1,
    "is_active": false
}
```

---

## Log API Usage

### POST /usage/log

Records API activity.

Request:

```http
x-api-key: generated_token
```

Query:

```text
endpoint=/users
```

Response:

```json
{
    "message": "Usage logged successfully"
}
```

---

## Get Usage Count

### GET /usage/today-count

Returns request statistics for the last 24 hours.

Response:

```json
{
    "api_key": "generated_token",
    "requests_last_24_hours": 42
}
```

---

# Validation Strategy

The application uses multiple validation layers.

## Layer 1 — Pydantic Validation

Validates incoming API data.

Examples:

* Required fields
* Type validation
* Request structure validation

---

## Layer 2 — Database Constraints

Database enforces:

```python
unique=True
```

for API keys.

Benefits:

* Prevent duplicates
* Protect data integrity
* Support concurrent operations

---

# Testing

Unit tests are implemented using Pytest.

Example:

```bash
pytest
```

Coverage includes:

* API key generation
* API key deactivation
* Usage logging
* Authentication validation
* Request counting

---

# Running the Application

## Clone Repository

```bash
git clone <repository-url>
cd rate_limited_api_manager
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install fastapi uvicorn sqlalchemy pydantic pytest httpx
```

---

## Start Application

```bash
uvicorn app.main:app --reload
```

---

## Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Future Enhancements

## Real Rate Limiting

Current implementation:

```text
Tracks usage
```

Future implementation:

```text
Enforces request limits
```

Possible algorithms:

* Fixed Window
* Sliding Window
* Token Bucket
* Leaky Bucket

---

## Redis Integration

Store counters in Redis for:

* Faster lookups
* Distributed systems support
* Real-time rate limiting

---

## API Key Expiration

Add:

```text
expires_at
```

column to automatically invalidate keys.

---

## Role-Based Access Control

Support:

* Admin
* Client
* Read-only Users

---

## PostgreSQL Migration

Upgrade from SQLite to PostgreSQL for:

* Better scalability
* Advanced indexing
* Production deployment

---

## CI/CD Pipeline

Implement:

* GitHub Actions
* Automated Testing
* Deployment Workflows

---

# Learning Outcomes

This project demonstrates:

* FastAPI Development
* SQLAlchemy ORM
* Relational Database Modeling
* Foreign Key Relationships
* Dependency Injection
* API Key Authentication
* Secure Token Generation
* Usage Analytics
* Datetime Filtering
* Backend Service Architecture
* REST API Design
* Testing Best Practices

---

# Author
**Meghana Kanchiboina**
**B.Tech CSE (AI & ML)**

Developed as a backend engineering project to demonstrate API security, request tracking, relational database design, and usage analytics using FastAPI and SQLAlchemy.
