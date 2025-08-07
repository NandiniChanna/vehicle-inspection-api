Vehicle Damage Inspection System

A modular Flask + MySQL backend system that simulates a vehicle damage inspection workflow.  
This project was built for the **Junior Backend Engineer assignment at Inspektlabs**.

---

Tech Stack

- Python 3.8+
- Flask (REST API)
- MySQL
- SQLAlchemy ORM
- JWT Authentication
- bcrypt for password hashing
- Logging (per request + errors)
- curl / Postman for API testing

---

Local Setup Instructions

1. Clone the Repo

```bash
git clone https://github.com/your-username/vehicle-inspection-api.git
cd vehicle-inspection-api

2. Create Virtual Environment
bash
Copy
Edit
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
bash
Copy
Edit
pip install -r requirements.txt

4. Start MySQL and Create Database
sql
Copy
Edit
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

5. Configure Database in config.py
Make sure this is set in config.py:

python
Copy
Edit
SQLALCHEMY_DATABASE_URI = 'mysql+mysqlconnector://inspection_user:securepass123@localhost/inspection_db'

6. Run the Application
bash
Copy
Edit
python run.py
The app will run at:
http://127.0.0.1:5000

Authentication
Register - POST /signup
json
Copy
Edit
{
  "username": "testuser",
  "password": "testpass"
}
Login - POST /login
json
Copy
Edit
{
  "username": "testuser",
  "password": "testpass"
}
Response:

json
Copy
Edit
{
  "access_token": "your-jwt-token"
}
Include this in all protected routes:

makefile
Copy
Edit
Authorization: Bearer your-jwt-token
Protected Inspection APIs
Create Inspection - POST /inspection
json
Copy
Edit
{
  "vehicle_number": "DL01AB1234",
  "damage_report": "Broken headlight",
  "image_url": "https://example.com/image.jpg"
}
Image URL must end in .jpg, .jpeg, or .png

Get Inspection by ID - GET /inspection/<id>
Returns inspection details if owned by the logged-in user.

Update Inspection Status - PATCH /inspection/<id>
json
Copy
Edit
{
  "status": "reviewed"
}
Allowed statuses:

pending

reviewed

completed

Filter Inspections by Status - GET /inspection?status=pending
Returns all inspections for the user filtered by status.
Omitting the status param returns all.

Logging
All API requests and errors are logged in:

bash
Copy
Edit
app/logs/api.log
Includes timestamps and user context.

