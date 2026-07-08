# PawPal+ (Module 2 Project)

You are building **PawPal+**, a Streamlit app that helps a pet owner plan care tasks for their pet.

## Scenario

A busy pet owner needs help staying consistent with pet care. They want an assistant that can:

- Track pet care tasks (walks, feeding, meds, enrichment, grooming, etc.)
- Consider constraints (time available, priority, owner preferences)
- Produce a daily plan and explain why it chose that plan

Your job is to design the system first (UML), then implement the logic in Python, then connect it to the Streamlit UI.

## What you will build

Your final app should:

- Let a user enter basic owner + pet info
- Let a user add/edit tasks (duration + priority at minimum)
- Generate a daily schedule/plan based on constraints and priorities
- Display the plan clearly (and ideally explain the reasoning)
- Include tests for the most important scheduling behaviors

## Getting started

### Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Suggested workflow

1. Read the scenario carefully and identify requirements and edge cases.
2. Draft a UML diagram (classes, attributes, methods, relationships).
3. Convert UML into Python class stubs (no logic yet).
4. Implement scheduling logic in small increments.
5. Add tests to verify key behaviors.
6. Connect your logic to the Streamlit UI in `app.py`.
7. Refine UML so it matches what you actually built.

## 🖥️ Sample Output

Paste a sample of your app's CLI or Streamlit output here so a reader can see what a generated plan looks like:

✓ Owner created: Sarah Johnson (sarah.j@email.com) - 0 pet(s)

✓ Pet 1 created: Max (Golden Retriever) - Owner: Sarah Johnson (0 tasks)
✓ Pet 2 created: Luna (Siamese Cat) - Owner: Sarah Johnson (0 tasks)

Adding tasks for Max the Golden Retriever:
  ✓ Morning Walk (walking) - 07:00 AM [Very High] (pending)
  ✓ Breakfast (feeding) - 08:00 AM [Critical] (pending)
  ✓ Afternoon Walk (walking) - 02:30 PM [High] (pending)
  ✓ Dinner (feeding) - 06:00 PM [Critical] (pending)

Adding tasks for Luna the Siamese Cat:
  ✓ Morning Meal (feeding) - 07:30 AM [Critical] (pending)
  ✓ Brushing (grooming) - 11:00 AM [Medium] (pending)
  ✓ Evening Meal (feeding) - 07:00 PM [Critical] (pending)


============================================================
📅 TODAY'S PET CARE SCHEDULE
============================================================
Date: Tuesday, July 07, 2026

Owner: Sarah Johnson
Contact: sarah.j@email.com
Total Tasks Today: 7
  • Pending: 7
  • Completed: 0
  • High Priority: 5

--- Max the Golden Retriever ---
Total Tasks: 4 | Total Time: 90 min
Status: Pending=4, Completed=0
  🔴 07:00 AM-07:30 AM | Morning Walk (30min) - walking
  🔴 08:00 AM-08:15 AM | Breakfast (15min) - feeding
  🟡 02:30 PM-03:00 PM | Afternoon Walk (30min) - walking
  🔴 06:00 PM-06:15 PM | Dinner (15min) - feeding

--- Luna the Siamese Cat ---
Total Tasks: 3 | Total Time: 40 min
Status: Pending=3, Completed=0
  🔴 07:30 AM-07:40 AM | Morning Meal (10min) - feeding
  🟢 11:00 AM-11:20 AM | Brushing (20min) - grooming
  🔴 07:00 PM-07:10 PM | Evening Meal (10min) - feeding

============================================================
📊 SYSTEM STATISTICS
============================================================
Total Owners: 1
Total Pets: 2
Total Tasks: 7
High Priority Tasks: 5
Total Daily Time Required: 130 minutes

```
# e.g.:
# Daily plan for Biscuit (Golden Retriever):
#   08:00 — Morning walk (30 min) [priority: high]
#   09:00 — Feeding (10 min) [priority: high]
#   ...
```

## 🧪 Testing PawPal+

Run the automated test suite with:

```bash
python -m pytest
```

These tests cover the core PawPal+ behaviors, including task creation, daily schedule ordering, conflict detection for same-time tasks, and recurring task progression.

Sample test output:

```text
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.1.1, pluggy-4.14.0
rootdir: C:\Users\gigil\OneDrive\code path\ai110-module2show-pawpal-starter-main
plugins: anyio-4.14.0
collected 20 items

tests\test_pawpal.py ....................                                [100%]

============================= 20 passed in 0.15s ==============================
```

Confidence Level: ★★★★★ (5/5 stars)

## 📐 Smarter Scheduling

The scheduler now includes a few lightweight features that make the pet-care plan more useful for the owner.

| Feature | Method(s) | Notes |
|---------|-----------|-------|
| Sorting behavior | `Scheduler.sort_by_time()` | Orders tasks by their scheduled time so the daily plan is easier to read. |
| Filtering behavior | `Scheduler.filter_tasks()` | Lets the app focus on tasks by completion status or by pet name. |
| Conflict detection | `Scheduler.detect_conflicts()` | Checks whether two tasks share the same scheduled time and returns a warning instead of crashing. |
| Recurring tasks | `Scheduler.mark_task_complete()` | When a daily or weekly task is completed, the scheduler creates the next pending occurrence using `timedelta`. |

## 📸 Demo Walkthrough

Describe your app in numbered steps so a reader can follow along without watching a video:

1. <!-- Describe this step -->
2. <!-- Describe this step -->
3. <!-- Describe this step -->
4. <!-- Describe this step -->
5. <!-- Add more steps as needed -->

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or link to a demo video here -->
