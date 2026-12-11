# AccuKnox Assignment: M Rakshita

## Problem Statement 1

| File | Task | How to run |
|---|---|---|
| task1_books.py | Fetch books from the Open Library API, store them in SQLite, and display them | `python task1_books.py` |
| task2_scores.py | Fetch student scores from a JSON API, calculate the average, draw a bar chart | `python task2_scores.py` |
| task3_users.py | Read users from `users.csv` and insert them into SQLite | `python task3_users.py` |

Requirements: Python 3, `requests`, `matplotlib`

## Assumptions
- Task 1: used the Open Library search API (`q=python`, limit 20). Only the first author is stored. A missing author is saved as "Unknown", a missing year is left empty. The pair (title, author) must be unique, so re-running does not create duplicates.
- Task 2: no public student-scores API exists, so I hosted `scores.json` in my own GitHub repo and fetch it with `requests`. The expected format is a list of objects with `name` and `score`. The chart is saved as `scores.png`., Data source: https://github.com/rakshita277/scores.json
- Task 3: `users.csv` has the columns `name,email`. A row is valid only if the email contains `@`. Invalid rows are skipped and reported. The email must be unique, so duplicates are ignored.
- If an API call fails or a file is missing, the script prints a message and exits.

## Testing
I ran each script twice and checked that the number of database rows did not change. I also tested the failure case by using a wrong URL and a wrong file name.

## Problem Statement 1: Tasks 4 and 5

**Task 4: most complex Python code**
- Resume Screening AI Agent: [resume-screening-agent](https://github.com/rakshita277/resume-screening-agent)
- Main logic: `src/scorer.py`; LLM step: `src/llm_reasoning.py`

**Task 5: most complex database code**
- Aurelia Jewellery: [aurelia-jewellery](https://github.com/rakshita277/aurelia-jewellery)
- Schema: `server/db.js`; queries: `server/services/`

- **Assignment answers:** [M Rakshita - AccuKnox Assignment (PDF)](M%20Rakshita%20-%20AccuKnox%20Assignment.pdf)

**Live demo (Aurelia Jewellery):** [aurelia-jewellery-1-w4sw.onrender.com](https://aurelia-jewellery-1-w4sw.onrender.com/)
