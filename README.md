# Patient Management System

A command-line patient management application developed with Python and MySQL. The system allows authorised users to register, search, update, view and delete patient records through a structured terminal interface.

This project was created as an academic software development exercise to demonstrate object-oriented programming, database integration, authentication and CRUD operations.

## Features

- User registration and login
- Password hashing with bcrypt
- Add new patient records
- Search for a patient using their unique ID
- Update patient information
- View all registered patients
- Delete patient records with confirmation
- MySQL database integration
- Parameterised SQL queries
- Input validation for dates and phone numbers
- Command-line interface

## Technologies Used

- Python 3
- MySQL
- MySQL Connector/Python
- bcrypt
- python-dotenv
- Object-Oriented Programming (OOP)
- SQL

## Project Structure

```text
python-patient-management-system/
|-- main.py
|-- patient.py
|-- user.py
|-- database.py
|-- patient_db.sql
|-- requirements.txt
|-- .env.example
|-- .gitignore
`-- README.md
```

## Application Structure

The project separates its responsibilities across three main classes:

- `Database`: establishes the MySQL connection, creates the required database tables and executes SQL queries.
- `User`: manages user registration, authentication and password verification.
- `Patient`: manages the creation, retrieval, updating and deletion of patient records.

The `main.py` file provides the command-line interface and connects the different components.

## Database Schema

The system uses two MySQL tables:

### User

| Field | Type | Description |
|---|---|---|
| `userID` | Integer | Unique user identifier |
| `username` | Varchar | Unique username |
| `password` | Varchar | Hashed password |

### Patient

| Field | Type | Description |
|---|---|---|
| `patientID` | Integer | Unique patient identifier |
| `name` | Varchar | Patient name |
| `DoB` | Date | Date of birth |
| `phone` | Varchar | Phone number |
| `email` | Varchar | Optional email address |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/FeliceParrino/python-patient-management-system.git
cd python-patient-management-system
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Make sure MySQL is installed and running. Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Update `.env` with your local MySQL credentials:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=patient_db
```

The application creates the database and its tables automatically. Alternatively, the schema can be created manually using `patient_db.sql`.

## Running the Application

```bash
python main.py
```

Register a user account, log in and select an operation from the dashboard.

## Security and Privacy

- Database credentials are stored in environment variables and are not committed to the repository.
- Passwords are hashed with bcrypt before being stored.
- SQL queries use parameters to reduce the risk of SQL injection.
- The repository does not contain real patient information.

## Limitations

This is an academic prototype and is not intended for use in a real healthcare environment. It has not been designed or certified to process real medical data and would require additional security, privacy, auditing, access-control and regulatory safeguards before any production use.

## Future Improvements

- Role-based access control
- Improved email and phone validation
- Automated unit and integration tests
- Audit logging
- Search by name or date of birth
- Graphical or web-based interface
- Secure password reset
- Encrypted storage for sensitive information

## Author

Felice Parrino

Computer Science student based in London, UK.

## Copyright

Copyright (c) 2026 Felice Parrino. All rights reserved.

The source code is publicly visible for portfolio and evaluation purposes. No permission is granted to copy, redistribute, modify or use it commercially without prior written authorisation.
