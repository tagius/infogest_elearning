# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Streamlit-based e-learning application for the INFOGEST Protocol, which teaches users about the standardized in vitro digestion method. The app provides educational content, interactive calculations, a quiz system, and protocol guidance for food digestion research.

## Architecture

### Main Entry Point
- `main.py` - Configures the multi-page Streamlit navigation with organized sections:
  - **Get Started**: Introduction and fundamentals
  - **INFOGEST Protocol**: Step-by-step protocol guidance
  - **Evaluation**: Interactive quiz
  - **Tools**: Dashboard, file downloads, changelog

### Page Structure
All pages are located in `pages/` directory:

- `introduction.py` - Welcome page with project overview and INFOGEST background
- `fundamentals.py` - Core concepts and theory
- `first_steps.py` - Initial protocol steps
- `solution_prep.py` - Stock solution preparation guidance
- `sdf_prep.py` - Simulated digestive fluids preparation
- `quick_start.py` - Quick reference protocol guide
- `quiz.py` - Interactive quiz system using `utils/assets/quiz_data.json`
- `dashboard.py` - Interactive calculation tools with timer functionality
- `files.py` - File download resources
- `changelog.py` - Application updates and version history

### Key Features in dashboard.py

**Timer System:**
- Session state management for timer functionality
- Auto-refresh mechanism using `streamlit_autorefresh`
- Audio alerts with `utils/assets/Sencha.mp3`
- Pause/resume/reset controls with preset durations (2 min, 120 min)

**pH Adjustment Calculator:**
- Interactive dataframes for pH adjustment calculations
- Real-time calculations for acid/base volumes needed
- Multiple phase tracking (oral, gastric, intestinal)
- Dynamic recalculation based on food quantity changes

**HTML Integration:**
- Embeds custom HTML and Javascript content from `utils/infogest/index.html`
- CSS styling from `utils/infogest/design.css`
- Custom calculation interface within Streamlit tabs
- Modern 

### Assets and Resources
Located in `utils/assets/`:
- `quiz_data.json` - Comprehensive quiz questions with multiple question types
- `*.json` files for SDF concentration and volume data
- PDF protocols and reference materials
- Audio files for timer alerts
- Images for branding and educational content

### Data Structure
The quiz system supports multiple question types:
- `multiple-choice` - Single correct answer
- `multiple-select` - Multiple correct answers
- `numeric` - Numerical answers with tolerance

### Session State Management
Critical session state variables in dashboard.py:
- Timer states: `timer_running`, `remaining`, `alarm_active`, `paused`
- pH calculation data: `phdf` (dictionary of DataFrames), `sample_number`, `food`
- Volume calculations: `finalVolGastricPhase`

## Claude Code Agent Usage Guidelines

Which specialized subagent to use for which task (Python, UI/UX, scientific content, debugging, review, data) lives in the `agent-routing` skill (`.claude/skills/agent-routing/SKILL.md`) — it loads on demand instead of every session.

## Agent skills

### Issue tracker

Issues and PRDs are tracked as GitHub issues (`tagius/infogest_elearning`) via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles, each mapped to a label of the same name. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `CONTEXT.md` + `docs/adr/` at the repo root. See `docs/agents/domain.md`.
