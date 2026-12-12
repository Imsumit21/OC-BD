# Task folder

`/create-goal <label>` copies this folder to `Task_Authoring/tasks/<label>/`. The numbered files are
the ones that go into the task builder; `Working_Files/` holds what the pipeline produces.

| File | What it is | Who writes it |
|---|---|---|
| `00_Assignment.md` | The assignment, pasted from the task builder | You (paste) |
| `01_Universe_Inject.sql`, `01_Changelog.md` | Seeded data and its changelog | Pipeline drafts and checks; you run it in the Explorer |
| `02_Reference_Files/`, `03_Error_Async_Config.txt` | Optional attachments and friction config | You |
| `04_Prompt.txt` | The prompt | **You, by hand, or the `draft` form (O02)** |
| `05_Human_Time.md` | The Human Time step's three fields: OE time buckets, the low end and the high end | **You, by hand, or the `draft` form (O02)** (pipeline does the arithmetic check) |
| `06_PreCheck_Trajectories/`, `07_Baseline_Trajectories/` | Downloaded run files | You (download) |
| `08_Oracle_Events.md` | Oracle Events | **You, by hand, or the `draft` form (O02)** |
| `09_Rubrics.json` | Rubrics, copied from View Rubrics JSON | **You, by hand, or typed from the `draft` form (O02)** |
| `10_Verifier_Results.md` | Verifier output | You (paste); pipeline analyses |
| `11_AllFail_Audit.md` | The all-fail justifications | **`/create-allfail`, drafted (O03)** |
| `portal_reports/`, `pass_screens/` | Eval Portal reports and pass screens | You (save) |
