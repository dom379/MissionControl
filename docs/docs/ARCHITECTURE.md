# Mission Control Architecture

**Version:** 0.1.0 Alpha

---

# Purpose

Mission Control is a desktop-first project operating system designed around one principle:

> Projects contain tasks. Tasks drive execution.

Unlike traditional task managers, Mission Control is project-centric and supports both digital task management and physical task execution through receipt printing.

---

# Core Principles

## Local First

Mission Control should function completely without an internet connection.

Cloud synchronization will be an enhancement, not a requirement.

---

## Project First

Everything belongs to a project.

Example:

Silver Creek
    ├── Tasks
    ├── Files
    ├── Contacts
    ├── Meetings
    └── Notes

---

## Separation of Concerns

Each layer has one responsibility.

UI
↓
Displays information.

Services
↓
Business logic.

Models
↓
Represent application data.

Database
↓
Stores data.

Printers
↓
Receipt generation and printing.

---

# Folder Structure

MissionControl/

app/
    ui/
    models/
    services/
    database/
    printers/
    widgets/
    utils/

assets/

data/

docs/

tests/

---

# UI Layer

Responsible for:

- Windows
- Views
- Buttons
- Layout
- Navigation

The UI never talks directly to SQLite.

---

# Service Layer

Responsible for:

- Creating tasks
- Updating tasks
- Searching tasks
- Completing tasks
- Business rules

The UI only communicates with services.

---

# Models

Models describe objects.

Examples:

Task

Project

Meeting

Contact

Receipt

Models contain data only.

---

# Database

SQLite will be used for Version 1.

The database layer is responsible for:

- Creating tables
- Queries
- Updates
- Transactions

No UI code should exist here.

---

# Receipt Printing

Receipt printing will be isolated inside:

app/printers

This allows future support for:

- Epson TM-T88V
- PDF export
- Preview mode
- Additional printer models

without affecting the rest of the application.

---

# Development Workflow

Every feature follows this order:

1. Design
2. Build
3. Test
4. Commit

Main should always remain stable.

---

# Naming Standards

Classes

PascalCase

Examples:

Task

Project

Dashboard

Sidebar

Methods

snake_case

Examples:

create_task()

print_receipt()

load_dashboard()

Variables

snake_case

Examples:

task_list

project_name

due_date

Constants

UPPER_CASE

Examples:

DATABASE_FILE

APP_VERSION

---

# Long-Term Modules

Dashboard

Projects

Tasks

Calendar

Receipts

Reports

Settings

Meeting Notes

AI Assistant

Mobile Sync

---

# Current Sprint

Sprint 1

✅ Application Shell

✅ Sidebar

✅ Dashboard

⬜ Database

⬜ Task Model

⬜ Task Service

⬜ Add Task

⬜ Task List

⬜ Receipt Printing