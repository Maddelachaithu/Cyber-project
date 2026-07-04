# Cyber Security Learning & Attack Simulation Platform
## B.Tech Cyber Security Final Year Capstone Project

[![Python Version](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Node Version](https://img.shields.io/badge/Node-20.x-green.svg)](https://nodejs.org/)
[![Flask Version](https://img.shields.io/badge/Flask-3.0.x-lightgrey.svg)](https://flask.palletsprojects.com/)
[![React Version](https://img.shields.io/badge/React-19.0-cyan.svg)](https://react.dev/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

---

## 📌 Project Overview
The **Cyber Security Learning & Attack Simulation Platform** is a state-of-the-art, full-stack interactive academy designed for B.Tech engineering students to master cybersecurity concepts through theoretical courses, automated quizzes, gamified Capture The Flag (CTF) challenges, and sandbox practice labs. 

Featuring interactive, client-side sandbox environments for practicing SQL Injection, Reflected Cross-Site Scripting (XSS), and Command Injection, the platform integrates robust Role-Based Access Controls (RBAC), security audit trails, dynamic badge achievements, and official graduate certification.

---

## 🚀 Key Features

### 1. Student Portal
* **Interactive Dashboard**: Track learning progress metrics, aggregate score, and active lab statuses at a glance.
* **Structured Syllabus & Lesson Modules**: Progress-tracked security theory organized by domains with responsive quizzes.
* **Hands-on Practice Labs**: Interactive, client-side browser simulation sandboxes with visual feedback for vulnerabilities.
* **CTF Arena**: Real-time Capture the Flag platform requiring students to run local queries and submit flags.
* **Leaderboards**: Competitive ranking display reflecting academic scores and flags earned.
* **Credential Generator**: High-fidelity dynamic PDF-like certificate generation upon completion of syllabus course tracks.
* **Badge Rewards**: Gamified badges and credentials awarded dynamically for achieving academic milestones.

### 2. Admin Command Center
* **Security Audit Trail**: Real-time logging of administrative events and authentication transactions.
* **Dynamic Content Builder**: Manage courses, lessons, quizzes, lab environments, and CTF bounties.
* **User Management Dashboard**: Add, edit, approve, delete, or suspend student/instructor credentials.
* **Notification Broadcast**: Push platform-wide system announcements and target individual accounts.
* **System Metrics Reports**: Exporter interface for analytic CSV/JSON reports on student performance.

---

## 🛠 Technology Stack

### Front-End Portal
* **Framework**: React 19 (TypeScript)
* **Build System**: Vite 6
* **Styling**: Tailwind CSS (Modern Slate Theme)
* **Animations**: Framer Motion
* **Icons**: Lucide React

### Backend Orchestration
* **Python Server**: Flask 3.0 (SQLAlchemy ORM + Flask-Login + Flask-WTF)
* **Full-Stack Proxy**: Node/Express JS (API proxies and dev hosting)
* **AI Core**: Google Gemini 3.5 Flash Model (via `@google/genai` SDK)
* **Relational Database**: MySQL 8.0 (Schema initialization via `seed.sql`)

---

## 📂 Repository Folder Structure

```text
├── app.py                  # Flask Application Factory Entry Point
├── server.ts               # Express Server & Vite Dev/Prod Proxy
├── config.py               # 12-Factor App Environment Variables Config
├── database.py             # Database Instantiation & Role Seeder
├── requirements.txt        # Python Backend Dependencies
├── package.json            # Node JS Front-End Dependencies
├── vite.config.ts          # Vite Asset Configuration
├── tsconfig.json           # TypeScript Configurations
├── seed.sql                # Initial Schema and Seed Data for MySQL
├── Dockerfile              # Flask Production Dockerfile
├── Dockerfile.node         # Express/React Production Dockerfile
├── docker-compose.yml      # Container Orchestration Specification
├── .dockerignore           # Exclusions from Docker build contexts
├── models/                 # SQLAlchemy Database Object Schema Models
│   ├── user.py, role.py, course.py, lab.py, ctf.py, certificate.py, badge.py, ...
├── routes/                 # Blueprint API Route Controllers
│   ├── auth.py, dashboard.py, labs.py, ctf.py, admin.py
├── templates/              # Jinja2 HTML Layout Templates for Admin/Fallback
├── static/                 # Static Assets (JS Scripts, Stylesheets)
└── src/                    # Client React App source code files
    ├── main.tsx            # React App Entry Point
    ├── App.tsx             # Main React Single Page App UI Routing
    ├── index.css           # Global Tailwind CSS Imports
    ├── data.ts             # Static Course/Lab Configurations
    └── types.ts            # Shareable TypeScript Type Declarations
```

---

## ⚙️ Local Installation & Setup

### Prerequisites
* **Python 3.11+** installed.
* **Node.js 20+** and npm installed.
* **MySQL 8.0** local server running.

### 1. Database Setup
1. Log in to your local MySQL console:
   ```bash
   mysql -u root -p
   ```
2. Create the target database:
   ```sql
   CREATE DATABASE cyber_security_platform;
   ```
3. Load the pre-configured schema structure and dummy data:
   ```bash
   mysql -u root -p cyber_security_platform < seed.sql
   ```

### 2. Environment Configurations
Create a `.env` file in the root directory:
```env
FLASK_ENV=development
SECRET_KEY=cyber_security_final_year_project_secret_key_19283
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_HOST=localhost
DB_PORT=3306
DB_NAME=cyber_security_platform
DATABASE_URL=mysql+pymysql://root:your_mysql_password_here@localhost:3306/cyber_security_platform
GEMINI_API_KEY=AIzaSy...your_gemini_api_key_here
```

### 3. Backend Setup & Run
```bash
# Install Python packages
pip install -r requirements.txt

# Start Flask backend application
python app.py
```
Flask runs on `http://localhost:5000`.

### 4. Frontend Setup & Run
```bash
# Install node packages
npm install

# Start Vite dev server with proxy
npm run dev
```
The client dashboard launches on `http://localhost:3000`.

---

## 🐳 Docker Production Deployment

To package and run the entire ecosystem (React + Flask + MySQL) inside secure containers, follow these steps:

### 1. Build and Run Container Services
Make sure your `.env` contains your valid `GEMINI_API_KEY`, then execute:
```bash
docker-compose up --build -d
```

### 2. Verify Port Maps
* **Express & React SPA**: `http://localhost:3000`
* **Flask Server APIs**: `http://localhost:5000`
* **MySQL Database Service**: `localhost:3306`

### 3. Check Container Health
```bash
docker-compose ps
```

---

## 🎓 Future Roadmap
1. **AI Cybersecurity Virtual Tutor**: Add real-time LLM-driven speech-enabled chats answering student queries.
2. **Kubernetes Orchestration**: Deployment using Helm charts to scale separate lab simulations.
3. **Hardware Network Honeypots**: Connect active physical Raspberry Pi honeypots into logs telemetry.

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

**Developed for B.Tech Cyber Security Final Year Project Submission.**  
*Academic Mentor: Cyber Security Engineering Department*
