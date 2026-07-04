# SkillTrack

SkillTrack is a Flask-based career management dashboard that helps students organize and track their career progress in one centralized place — skills, projects, internship applications, career notes, resume readiness score, and AI-powered career insights — instead of scattering them across notes, spreadsheets, or memory.

## Problem Statement

Students often manage skills, projects, internship applications, and career goals across scattered platforms, making it difficult to stay organized and track progress. SkillTrack solves this by providing a single dashboard to monitor, manage, and get intelligent feedback on professional growth.

## Features

User authentication (register/login/logout) with secure password hashing · skill tracker · project tracker · internship application pipeline (Kanban-style, grouped by Applied/Interviewing/Offer/Rejected) · career notes · animated resume readiness score (circular gauge) · animated progress breakdown chart · AI career insights (strengths, gaps, next steps via Claude, with automatic rule-based fallback if no API key is set) · light/dark theme toggle persisted per browser · auto-generated user avatar · flash notifications · per-user data isolation on all delete actions · secrets kept out of source code via `.env`.

## Overview

![alt text](docs/image.png)
![alt text](docs/image-1.png)
![alt text](docs/image-2.png)

## Tech Stack

**Backend:** Python, Flask, Flask-SQLAlchemy, SQLite, python-dotenv, Anthropic API (optional)
**Frontend:** HTML, CSS (custom properties for theming, no framework), vanilla JavaScript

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
└── static/
    └── style.css
```

## Installation

```bash
git clone https://github.com/samoff04/SkillTrack.git
cd SkillTrack
pip install -r requirements.txt
cp .env.example .env
```

Run the app:

```bash
python app.py
```

Then open `http://127.0.0.1:5000`.

## How It Works

**Skill Tracker** — add, view, and delete skills (e.g. Python, SQL, Flask).
**Project Tracker** — track projects with a custom status (e.g. Weather App — Completed).
**Internship Pipeline** — applications grouped into four columns (Applied, Interviewing, Offer, Rejected) so the state of a job search is visible at a glance.
**Career Notes** — save learning goals, reminders, and tasks (e.g. "Apply to 5 internships").
**Resume Readiness Score** — calculated from skills, projects, internships, and notes, shown as an animated gauge with a breakdown chart of contributing factors.
**AI Career Insights** — enter an optional target role and click Analyze; SkillTrack sends your logged skills, projects, and internships to Claude and returns strengths, gaps, and next steps. If no API key is configured or the call fails, it automatically falls back to a built-in rule-based analysis — the feature never breaks the app.


## Author

Samarth Varshney