# Vibe Meta-Orchestrator

Autonomous Meta-Agent scaffold for **full-cycle Vibe Coding**.

Vision: A Meta-Agent receives only an idea or a desired outcome. It then autonomously:
- Recognizes or confirms the need
- Creates the PRD
- Designs the process and team composition
- Spawns and directs Subagents (modeled after a human development team)
- Produces acceptance, compliance and other protocols
- Drives the system to a successful, documented finish

If the Meta-Agent does not know the right team shape, it delegates that question to a chatbot/research step.

## Core Idea
```
Idea / Goal
    ↓
Meta-Agent (orchestrator + invariant keeper)
    ↓
Team Composer (optional chatbot consultation)
    ↓
Dynamic Subagent Team (Planner, Architect, Coder, Reviewer, Compliance, …)
    ↓
Artifacts: PRD, code, protocols, acceptance report
```

## Quick Start
```bash
pip install -r requirements.txt
python meta_agent/main.py --goal "Build a minimal invoice generator for German craftsmen"
```

## Layout
- `AGENTS.md` – Instructions for the Meta-Agent and all Subagents
- `meta_agent/` – Orchestrator
- `team_composer/` – Determines human-like team structure
- `subagents/` – Role definitions and prompts
- `protocols/` – Templates for PRD, acceptance, compliance
- `examples/` – Sample runs

This is a scaffold. It is designed to be extended with real LLM calls, tool use and (optionally) topological Holonomy checks from the Invaria project.
