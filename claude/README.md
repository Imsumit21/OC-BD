# Claude Skills — Enterprise Atlas Commercial PY-9 (Quillfern Systems)

Place `claude/`, `Evals/`, and the `<5 GB` PY-9 slice bundle folders (with `>5 GB` services split into `-part1/` and `-part2/`; see `Evals/UNIVERSE_MAP.md`) as siblings in one workspace.
Run once from the workspace root:
```sh
python3 claude/install.py
```
This installs project-local relative symlinks under `.claude/` for all five PY-9 skills (`/injection`, `/prompt`, `/hardness`, `/oe`, `/rubric`) and `CLAUDE.md`. Reload the Claude project if skills are not yet discovered.

## Summary of PY-9 Skills

- **`/injection`** (`injection-static-v2`): Static audit of optional `01_Universe_Inject.sql` via `hg_injection_lint.py` + slice record checks (`slice_services` blocks Linear/GCal in `S1–S2`, retired services, and `S1–S4` `corey.combs2@quillfern.com`; enforces UTC slice cutoff).
- **`/prompt`** (`prompt-source-checks-v2`, Opus 5.5): 9-field PY-9 assignment gate (`hg_assignment.py`), absolute dates, Persona ACL hard gate, Quillfern quirks & 36 base contradictions (`known_base_issues.md`), Unique Ground Truth (`ugt-fork-v1` / `ugt-boundary-v1`), dataset similarity, and Phase 5 `P1–P4` Deep Recheck.
- **`/hardness`** (`py9-dual-precheck-v1`): Requires **both** Pre-check runs (`1× Fable 5.2` slot `fable` + `1× GPT 6.2 Astra` slot `astra` at `max` effort). Both models must fail substantively (`score >= 3`); `Score = min(Fable 5.2 score, GPT 6.2 Astra score)`.
- **`/oe`** (`oracle-events-v3`): Audits Completeness, Accuracy, and **Horizon (`A–F` OE Time Buckets)** across `normal` (`2–4 h`), `medium` (`4–15 h`), and `long` (`20–50 h`), plus Phase 5 `O1–O3` Deep Recheck.
- **`/rubric`** (`py9-rubric-qc-v3`, Opus 5.5): Evaluation-only (`AUDIT`) rubric review enforcing **Option A 1-Layer `depends_on`** (`w=0` existence-only parents + self-contained `"Parent A and <1 property>"` children at criticality weights `5` Critical / `3` Important / `1` Minor, guarded negative/ordering children, `<= 2` derived-fact surface cap) and the **V3 Rubric QC Bar** (Zero-Tolerance Criteria + `10%`/`20%` Moderate/Minor caps), plus `R1–R7` Deep Recheck and `hg_rubric_ledger.py` (`FULL`/`DELTA`).

See [`../Evals/README.md`](../Evals/README.md) and [`../Evals/UNIVERSE_MAP.md`](../Evals/UNIVERSE_MAP.md) for full details.
