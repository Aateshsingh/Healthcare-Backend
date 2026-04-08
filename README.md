# Healthcare Backend API

This backend is built using Django, Django REST Framework, PostgreSQL, and JWT for authentication.

## Pre-requisites

You must have PostgreSQL running.
Create a database in your PostgreSQL server for this project.

```bash
# Example if using psql:
CREATE DATABASE healthcare;
CREATE USER healthcare_user WITH PASSWORD 'password123';
ALTER ROLE healthcare_user SET client_encoding TO 'utf8';
ALTER ROLE healthcare_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE healthcare_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE healthcare TO healthcare_user;
```

## Setup Instructions

1. **Environment Variables**: Open `.env` and fill out your PostgreSQL credentials.
   ```
   DB_NAME=healthcare
   DB_USER=healthcare_user
   DB_PASSWORD=password123
   DB_HOST=127.0.0.1
   DB_PORT=5432
   ```

2. **Activate Virtual Environment**:
   ```bash
   source venv/bin/activate
   ```

3. **Install Dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```
   *(To generate a requirements.txt file, run `pip freeze > requirements.txt`)*

4. **Run Migrations**:
   ```bash
   python manage.py makemigrations api
   python manage.py migrate
   ```

5. **Start Server**:
   ```bash
   python manage.py runserver
   ```

## Testing the API (Postman / cURL)

### 1. Authentication

**Register:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
     -H "Content-Type: application/json" \
     -d '{"name": "John Doe", "email": "john@example.com", "password": "securepassword"}'
```

**Login:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
     -H "Content-Type: application/json" \
     -d '{"email": "john@example.com", "password": "securepassword"}'
```
*Note: This will return an `access` and `refresh` token. Use the `access` token as a Bearer token for other endpoints.*

### 2. Patients

**Add Patient:**
```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
     -H "Authorization: Bearer <your_access_token>" \
     -H "Content-Type: application/json" \
     -d '{"name": "Jane Patient", "contact": "1234567890"}'
```

**Get Patients:**
```bash
curl -X GET http://127.0.0.1:8000/api/patients/ \
     -H "Authorization: Bearer <your_access_token>"
```

### 3. Doctors

**Add Doctor:**
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
     -H "Authorization: Bearer <your_access_token>" \
     -H "Content-Type: application/json" \
     -d '{"name": "Dr. Smith", "specialization": "Cardiology"}'
```

### 4. Mappings

**Assign Doctor to Patient:**
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
     -H "Authorization: Bearer <your_access_token>" \
     -H "Content-Type: application/json" \
     -d '{"patient": 1, "doctor": 1}'
```

**Get a Patient's Doctors:**
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/1/ \
     -H "Authorization: Bearer <your_access_token>"
```

**Delete a Mapping:**
```bash
curl -X DELETE http://127.0.0.1:8000/api/mappings/1/ \
     -H "Authorization: Bearer <your_access_token>"
```
