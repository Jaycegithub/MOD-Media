# MOD Media – January 2027 Website Development & SEO Planner

Google Sheet: https://docs.google.com/spreadsheets/d/1pSJ9KG1SRygZ3FqVwDAHxzk_NY2LAPut2AoxoLu68dM/edit (in toijayce@gmail.com's Drive).

- `tasks.py`: the 72 tasks with dates and times (Taipei), sessions, deliverables, dependencies and approvals.
- `build.py`: builds the 13-tab workbook. It generates every task's Claude execution prompt, converts each time to Texas (CST), and adds the formulas, dropdowns, conditional colors and charts. Run it from this folder with `python3 build.py`.
- The Google Sheet was made by uploading the .xlsx through Google Drive, which converts it. Change statuses in the Task Tracker tab; the other tabs update from it.
- One-time setting in the Sheet: File → Settings → Time zone → (GMT+08:00) Taipei. Without it, TODAY() follows US time.
