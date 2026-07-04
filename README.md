# SkillTrack

SkillTrack is a Flask-based career management dashboard that helps students organize and track their career journey in one centralized platform. Instead of managing skills, projects, internship applications, career notes, and resume progress across multiple apps, SkillTrack brings everything together with AI-powered career insights.

---

## Problem Statement

Students often manage their career development using scattered notes, spreadsheets, and multiple platforms, making it difficult to stay organized and monitor progress.

SkillTrack solves this problem by providing a single dashboard where users can:

- Track technical skills
- Manage personal projects
- Organize internship applications
- Save career notes
- Monitor resume readiness
- Receive AI-generated career guidance

---

## Features

- Secure user authentication (Register/Login/Logout)
- Password hashing for secure authentication
- Skill Tracker
- Project Tracker
- Internship Application Pipeline (Kanban-style)
- Career Notes
- Resume Readiness Score with animated circular gauge
- Progress Breakdown Chart
- AI Career Insights (Claude API with automatic rule-based fallback)
- Light/Dark theme toggle
- Auto-generated user avatar
- Flash notifications
- Per-user data isolation
- Environment variables managed using `.env`

---

## Overview

![Dashboard](docs/image.png)
---
![Internship Pipeline](docs/image-1.png)
---
![AI Career Insights](docs/image-2.png)

---

## Tech Stack

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- python-dotenv
- Anthropic API (Optional)

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript

---

## Project Structure

```text
SkillTrack/
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── docs/
├── templates/
│   ├── login.html
│   └── dashboard.html
│
└── static/
    └── style.css
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/samoff04/SkillTrack.git
cd SkillTrack
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

```bash
cp .env.example .env
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## How It Works

### Skill Tracker

Add, view, and delete technical skills such as Python, SQL, and Flask.

### Project Tracker

Manage personal projects along with their current status, such as *Completed*, *In Progress*, or *Planned*.

### Internship Pipeline

Track internship applications across four stages:

- Applied
- Interviewing
- Offer
- Rejected

### Career Notes

Store learning goals, reminders, interview preparation notes, and career tasks in one place.

### Resume Readiness Score

Automatically calculates a resume readiness score based on your skills, projects, internship applications, and career notes. The score is displayed through an animated circular gauge along with a visual breakdown chart.

### AI Career Insights

Optionally enter a target role and click **Analyze**. SkillTrack sends your recorded skills, projects, and internship history to Claude AI to generate:

- Strengths
- Skill gaps
- Career recommendations
- Suggested next steps

If an API key is not configured or the API request fails, SkillTrack automatically switches to a built-in rule-based analysis, ensuring the feature continues to work without interruption.

---

## Author

Samarth Varshney