# AMPERES · Research and Atlas handoff

12 December 2026 UTC · [Review I-0059](../iterations/I-0059.md) · Research baseline `694a3e2b5334998a87de539aeb516db9066414a9`. The Atlas and retrospective review were prepared after that commit. Use the revision containing this handoff to reproduce them. The private ZIP is a snapshot of the application, data and selected research notes.

**Current decision.** Keep the research question and the 2.16 W service. Obtain compatible observations before ranking devices. The first three stages are accepted. R03 is blocked, R04 cannot begin and I-0058 is still a draft. No laboratory work, external requests or model training were performed for this review.

## Choose a starting point

| If you need to… | Open |
|---|---|
| Understand the decision and what could reverse it | [Full browser review](../atlas/research.html) or [editable Markdown](ATLAS_RESEARCH_REVIEW.md) |
| Compare four research paths on paper | [Seven-section printable comparison](../atlas/review.html) |
| Explore the data and test assumptions | [Atlas](../atlas/index.html) and [walkthroughs, equations and limitations](../atlas/README.md) |
| Check a lead for comparable measurements | [Condition inventory](REFERENCE_CONDITIONS.csv), [data request drafts](REFERENCE_EVIDENCE_HANDOFF.md) and [trace contract](TRACE_VALIDATION_DRAFT.md) |
| Inspect the source of a figure | [Shon trial register](../sources/S-0222.md), [Wang and additional checks](../sources/S-0223.md), [candidate literature](CANDIDATE_EVIDENCE.md) |
| Find the experimental and scientific constraints | [Hypotheses](../HYPOTHESIS.md), [benchmark](BENCHMARK.md), [roadmap](../ROADMAP.md) and [status](../STATUS.md) |
| Reproduce the app and audit its inputs | [Data provenance](../atlas/data/README.md), [rest sources](../atlas/data/rest/README.md), [integration review](../atlas/INTEGRATIONS.md) and [verification scope](../atlas/VERIFICATION.md) |

Extract the ZIP completely and open `AMPERES-Atlas/atlas/index.html`. Chrome and Edge were tested. The browser does not need a server. Select **Evidence map → Full research review**. External publications require internet access. If the browser displays Markdown as text, use a Markdown reader or the HTML review.

## What changed in this revision

| Previous interpretation or gap | Revision | Record |
|---|---|---|
| DHFL supplement inaccessible | Retrieved via the public PMC versioned archive. Tables S1–2 and figures S9–12 now have trial boundaries. | [S-0222](../sources/S-0222.md) |
| Whole-device fit unresolved for every DHFL trial | S11b–c requires 45 mL of fluid against 17.7159 mL total space. Other trials remain separate. | [C-0007](../claims/C-0007.md) |
| Solar evidence in the Atlas omitted thermal conversion | Added Wang's thermoelectric result, separating voltage from inferred power. This paper already appeared in R00. | [S-0223](../sources/S-0223.md) |
| One symbol combined several hybrid outcomes | Show 3 robust, 12 conditional and 5 infeasible entries. The builder checks the original log, the rounded table, the exit code and error stream. | [I-0057](../experiments/R02/I-0057/RESULT.md) and [capture](../experiments/R02/I-0057/runs/primary.stdout) |
| A better schedule could be mistaken for better sensing | Keep the comparison between schedules distinct from the question of what extra information buys. | [Q-0007](../questions/Q-0007.md) and [T-0005](../tasks/T-0005.md) |
| Older status notes stopped before the recent forecast results | Linked the later rest, load, forecasting and robustness outcomes and retained earlier failures. | [I-0059](../iterations/I-0059.md) and [D-0009](../decisions/D-0009.md) |

The review is retrospective. The results in the source studies remain the authors' observations. This review checked the transcription, units and scope. No second independent scientist validated the new interpretation. The two recovered source PDFs remain outside the distributable archive.

## How to read the numbers

- **494 records × 22 properties** describe a calculated molecular family. The 462 ordered axis pairs are different views of the same records. The two flagged records remain visible. Coverage gaps can arise from how the library was constructed.
- **Four paths × six questions** give 24 review entries. The 19 observations have 15 reference entries, including a supplement from the same publication and a project result. Repeated references do not provide independent validation.
- **30 rest histories and 43,230 readings** come from eight specimens. Keep the two conditioning directions separate. These are voltage observations with the service disconnected.
- **Nine archived target durations** involve three NASA specimens at 15 W. The first comparison was retrospective. The later comparisons used earlier observations from the same specimens. The seventh-step recalibration failed its prediction.
- **Five fractions × four assumptions** use normalized quantities. A guarantee is valid only for the declared range and information assumptions. No physical watts or hours can be inferred from these numbers.
- **14 inventory rows** include duplicate, incompatible, unverified and method-only leads. Some entries describe a source or a collection. The row count is neither a specimen count nor a count of eligible observations.

## Reproduce the software checks

Use the repository root in PowerShell. The review environment used Python 3.14.7 and Node 24.19.0. The optional browser tests used Playwright Core 1.56.1, axe-core 4.10.3, Chrome 159.0.8154.58 and Edge 158.0.4370.45. RTK wraps the commands on this workstation. The app itself uses local HTML, CSS and JavaScript.

```powershell
rtk python -B research/simulation_plan.py
rtk python -B research/check_evidence.py
rtk python -B research/check_iteration_results.py
rtk python -X utf8 atlas/tools/verify.py
rtk python -X utf8 atlas/tools/verify.py --browser both --package
rtk git diff --check
```

The first three checks need the full checkout and history. The Atlas guide gives the optional browser dependency installation command. The package check overwrites `outputs/local/amperes-atlas.zip` after verification. Save a separate local copy before rebuilding if preserving an earlier edition matters.

The review checks cover 19 tasks and 12 research stages, recorded evidence and selected later captures, 21 automated software tests, 20 automated accessibility scans per browser, six viewport widths for the app, report layout checks and a simulated missing dataset. Packaging compares two builds, verifies hashes and tests a new extraction in each browser. These checks do not certify accessibility, experimental reproducibility or real-world performance.

The local console capture lives at `outputs/local/atlas-review-checks.txt`. It includes the ZIP digest, software versions and exit statuses. Each ZIP also includes its own `SHA256SUMS.txt`. The console capture and downloaded PDFs in `outputs/local/review-20261212/` stay outside the ZIP. Their absence in another checkout is expected. Verify the source bytes against S-0222 and S-0223 before reusing local downloads.

## Maintain the documents

| Editable input | Regeneration or check |
|---|---|
| [Research text](ATLAS_RESEARCH_REVIEW.md), [styles](../atlas/tools/research.css) | `rtk python -X utf8 atlas/tools/research_review.py` with markdown-it-py 4.2.0. Review headings, table labels and local links. |
| [Evidence cards](../atlas/data/evidence.js), [comparison](../atlas/data/comparison.js), [report styles](../atlas/tools/report.css) | `rtk node atlas/tools/report.cjs`. Inspect the app and printable version together. |
| [Archived replay builder](../atlas/data/build_replays.py) | `rtk python -X utf8 atlas/data/build_replays.py --check`. Retain failed predictions. Review pins before any new import. |
| [Reference inventory](REFERENCE_CONDITIONS.csv) | Check identity, role, source and shared evidence group. Preserve the underlying sources. Add specimen-level records only as documentation permits. |
| Research graph and decisions | Keep prior decisions immutable. Add dated evidence and a new record for changed claims. Verify the graph against the fixed roadmap before any status change. |

Do not edit generated pages or datasets directly. Full-project links from supporting notes may go beyond the private snapshot. Use the complete repository for historical protocols, commits and underlying archives.

## Next review meeting

1. **Data owner.** Bring the intersection of measured loads, ambient conditions, cutoffs and ports across the three roles. Keep raw target outcomes sealed. [T-0004](../tasks/T-0004.md) remains open.
2. **Model owner.** Specify the strongest preset controller and the ideal-information upper bound at equal cost and action limits. Keep [I-0058](../experiments/R02/I-0058/PROTOCOL.md) unexecuted until its own protocol is ready.
3. **Chemistry reviewer.** Check the volume reading independently, reconcile the mediator naming and equation 3, and keep the high-rate trial distinct from the long cycling series.
4. **Independent reviewer.** Look for a source or counterexample that reverses each decision. Record unresolved conditions explicitly. Do not advance the gate on documentation alone.
