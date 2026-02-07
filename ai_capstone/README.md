# End-to-End AI Capstone – Authenticated Command Executor

## Overview
This project demonstrates a complete end-to-end AI system that authenticates
a user using computer vision, accepts text-based commands, and executes real
system actions through a modular pipeline.

The focus of this project is not complex models, but clean system design,
modularity, and reproducibility.

---

## System Architecture

The system follows a strict sequential pipeline:

1. Face Authentication (Vision Check)
2. Command Input (Text)
3. Rule-Based Dialog Parsing
4. Action Execution
5. CLI Feedback

Each component is implemented as an independent module.

---

## Why Face Detection (Not Recognition)

Face detection is used instead of face recognition to:
- Keep authentication fast and reliable
- Avoid unnecessary dataset collection
- Reduce complexity while still demonstrating vision-based access control

The goal is to verify user presence, not identity matching.

---

## Why Rule-Based Dialog (Not NLP/LLMs)

A rule-based dialog system was intentionally chosen because:
- It is transparent and easy to debug
- It avoids black-box behavior
- It demonstrates clear decision logic

This makes the system suitable for interns and beginners to extend.

---

## Modularity and Reusability

Each module is isolated and reusable:
- `face_auth.py` can be replaced with face recognition later
- `rule_engine.py` can be extended with more commands
- `actions.py` can be reused in other automation projects
- The CLI can be replaced with a GUI without changing core logic

---

## Setup Instructions

### Requirements
- Python 3.10+
- Webcam

Install dependencies:
```bash
pip install -r requirements.txt
