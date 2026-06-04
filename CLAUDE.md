# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a Flask-based personal expense tracking application. Currently in early development with the public landing page complete and authenticated features (user accounts, expense management) planned as future implementation steps.

## Tech Stack

- **Backend:** Flask 3.x with Jinja2 templates
- **Database:** SQLite (schema not yet implemented)
- **Frontend:** Vanilla HTML/CSS/JS with Google Fonts (DM Serif Display, DM Sans)
- **Testing:** pytest with pytest-flask plugin

## Common Commands

```bash
# Run the application (debug mode on port 5001)
python app.py

# Run tests
pytest

# Install dependencies
pip install -r requirements.txt
```

## Architecture

### Directory Structure
```
app.py              # Main Flask application with all routes
database/           # Database module (stub - requires implementation)
  └── db.py
static/
  ├── css/style.css # Single consolidated stylesheet with CSS variables
  └── js/main.js   # JavaScript (interactive features pending)
templates/          # Jinja2 templates (extends base.html)
  ├── base.html    # Base template with navbar/footer
  ├── landing.html # Landing page with hero and features
  ├── login.html
  ├── register.html
  ├── terms.html
  └── privacy.html
```

### Template Pattern
Templates use Jinja2 inheritance with `{% extends "base.html" %}`. Define content in blocks: `{% block title %}`, `{% block content %}`, `{% block head %}`, `{% block scripts %}`.

### Current Routes
| Route | Status |
|-------|--------|
| `/` | Landing page (complete) |
| `/terms` | Terms and Conditions (complete) |
| `/privacy` | Privacy Policy (complete) |
| `/register` | Template only (backend pending) |
| `/login` | Template only (backend pending) |
| `/logout` | Placeholder |
| `/profile` | Placeholder |
| `/expenses/add` | Placeholder |
| `/expenses/<id>/edit` | Placeholder |
| `/expenses/<id>/delete` | Placeholder |

### CSS Design System
Uses CSS variables for consistency:
- `--ink` (text), `--paper` (background), `--accent` (highlights)
- Responsive breakpoints at 900px and 600px
- DM Serif Display for headings, DM Sans for body text

## Development Notes

- Database setup (`database/db.py`) is a stub with comments indicating implementation needed
- Authentication routes exist as templates but lack backend implementation
- The landing page recently added a YouTube modal for the "See how it works" feature
- Debug mode is enabled when running via `python app.py`
