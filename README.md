# SkillTrack-Pro

SkillTrack-Pro is a Flask-based career management dashboard designed to help students organize and track their career progress in one place.

It allows users to manage:

- Skills
- Projects
- Internship Applications
- Career Notes
- Resume Progress Score

The platform combines authentication, database storage, CRUD functionality and a modern user interface to create a centralized productivity system for career development.

---

# Problem Statement

Students often manage skills, projects, internship applications and career goals across scattered platforms such as notes, spreadsheets or memory, making it difficult to stay organized and track progress.

SkillTrack-Pro solves this problem by providing a centralized career dashboard where students can monitor and manage their professional growth.

---

# Features

✅ User Authentication  
✅ Secure Password Hashing  
✅ Skill Tracking System  
✅ Project Tracker  
✅ Internship Application Tracker  
✅ Career Notes Section  
✅ Resume Progress Score  
✅ SQLite Database Integration  
✅ Flash Notifications  
✅ Modern UI with Animations  
✅ CRUD Operations  

---

# Tech Stack

## Backend
- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## Frontend
- HTML
- CSS

---

# How It Works

## 1. User Authentication

Users can:

- Register
- Login
- Logout

Passwords are hashed before storage to improve security.

---

## 2. Skill Tracker

Users can:

- Add skills
- View skills
- Delete skills

Examples:

- Python
- SQL
- Flask

---

## 3. Project Tracker

Users can manage project progress.

Example:

- Weather App — Completed
- SkillTrack-Pro — In Progress

---

## 4. Internship Tracker

Users can track internship applications and status.

Examples:

- BlackRock — Applied
- Deloitte — Interview

---

## 5. Career Notes

Users can save:

- learning goals
- reminders
- career tasks

Examples:

- Learn SQL Joins
- Apply to 5 internships

---

## 6. Resume Score

SkillTrack-Pro calculates a career readiness score using:

- skills
- projects
- internships
- notes

This helps users visualize progress and stay motivated.

---

# Project Structure

```text
SkillTrack-Pro/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── LICENSE
│
├── templates/
│   ├── login.html
│   └── dashboard.html
│
└── static/
    └── style.css
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/samoff04/SkillTrack-Pro.git
```

## Open Project

```bash
cd SkillTrack-Pro
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

# Application Screens

The application includes:

- Login / Register Page
- Dashboard
- Skill Tracker
- Project Tracker
- Internship Tracker
- Career Notes
- Resume Score Section
- Animated Notifications

---

# Concepts Used

This project demonstrates:

- Flask Routing
- Templates (Jinja2)
- Authentication
- Sessions
- Password Hashing
- SQLAlchemy ORM
- SQLite Database
- CRUD Operations
- Flash Messages
- UI Styling and Animations

---

# Future Improvements

Potential upgrades:

- Email Verification
- Profile System
- Charts and Analytics
- Dark Mode
- PostgreSQL Integration
- Cloud Deployment
- Mobile Responsive Design
