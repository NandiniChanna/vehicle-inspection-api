# Vehicle Damage Inspection System

A modular Flask + MySQL backend system that simulates a complete vehicle damage inspection workflow.  
This project was developed as part of the **Junior Backend Engineer assignment at Inspektlabs**.

---

## Tech Stack

- Python 3.8+
- Flask (REST API framework)
- MySQL
- SQLAlchemy (ORM)
- JWT for authentication
- bcrypt for password hashing
- Logging (API request and error logging)
- curl / Postman (for API testing)

---

## Local Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/vehicle-inspection-api.git
cd vehicle-inspection-api
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up MySQL and Create the Database

Start your MySQL server and run the following:

```sql
CREATE DATABASE inspection_db;

CREATE USER 'inspection_user'@'localhost' IDENTIFIED BY 'securepass123';
GRANT ALL PRIVILEGES ON inspection_db.* TO 'inspection_user'@'localhost';
FLUSH PRIVILEGES;

USE inspection_db;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) UNIQUE,
  password_hash VARCHAR(255)
);

CREATE TABLE inspections (
  id INT AUTO_INCREMENT PRIMARY KEY,
  vehicle_number VARCHAR(20),
  inspected_by INT,
  damage_report TEXT,
  status ENUM('pending', 'reviewed', 'completed') DEFAULT 'pending',
  image_url TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (inspected_by) REFERENCES users(id)
);
```

### 5. Configure the Database

In `config.py`, make sure the following is set:

```python
SQLALCHEMY_DATABASE_URI = 'mysql+mysqlconnector://inspection_user:securepass123@localhost/inspection_db'
```

### 6. Run the Application

```bash
python run.py
```

The application will be available at:  
http://127.0.0.1:5000

---

## Authentication

### Register

**POST** `/signup`

```json
{
  "username": "testuser",
  "password": "testpass"
}
```

### Login

**POST** `/login`

```json
{
  "username": "testuser",
  "password": "testpass"
}
```

**Response:**

```json
{
  "access_token": "your-jwt-token"
}
```

Use this token in the `Authorization` header for all protected routes:

```
Authorization: Bearer your-jwt-token
```

---

## Inspection APIs (Protected)

### Create Inspection

**POST** `/inspection`

```json
{
  "vehicle_number": "DL01AB1234",
  "damage_report": "Broken headlight",
  "image_url": "https://example.com/image.jpg"
}
```

> Note: The `image_url` must end in `.jpg`, `.jpeg`, or `.png`.

---

### Get Inspection by ID

**GET** `/inspection/<id>`

Returns inspection details if owned by the logged-in user.

---

### Update Inspection Status

**PATCH** `/inspection/<id>`

```json
{
  "status": "reviewed"
}
```

Allowed statuses:
- pending
- reviewed
- completed

---

### Filter Inspections by Status

**GET** `/inspection?status=pending`

Returns all inspections for the logged-in user filtered by status.  
Omitting the `status` parameter returns all inspections.

---

## Logging

All API requests and errors are logged in:

```
app/logs/api.log
```

Includes timestamps and user context for better debugging and auditability.
