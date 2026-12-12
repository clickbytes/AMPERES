# AMPERES agent workflow

Proposed operating plan for one coordinator and three agents. The [roadmap](../ROADMAP.md) defines acceptance. The [simulation graph](../research/SIMULATION_PLAN.md) defines technical dependencies. This diagram shows who hands work to whom. A retry creates a new iteration with a link to its predecessor.

## One research iteration

```mermaid
flowchart TD
    K["Coordinator · Check HEAD, pins, status and dependencies"] --> P["Reserve IDs and paths · Draft prediction and protocol"]
    P --> V{"Can the proposed test distinguish the hypotheses?"}
    V -->|No| D["Specify missing observation or redesign before execution"]
    D --> P
    V -->|Yes| F["Coordinator · Commit frozen protocol separately"]
    F --> A["A · Collect sources and assess eligibility"]
    F --> B["B · Prepare model and analytic checks on declared fixtures"]
    F --> C["C · Repeat eligibility screen independently"]
    A --> J{"Coordinator · Compare sealed eligibility reports"}
    C --> J
    J -->|Missing or disputed| X["Archive gaps and failures · Keep gate blocked"]
    J -->|Eligible| H{"Validation protocol frozen for these input hashes?"}
    H -->|No| N["Close screen · Prepare separate validation iteration"]
    H -->|Yes| M["Coordinator · Release fixed inputs and split"]
    M --> T["B · Fit on calibration data and seal predictions"]
    B --> T
    M --> R["C · Build independent comparator and seal outputs"]
    T --> U["Coordinator · Unlock held-out scoring"]
    R --> U
    U --> W["A · Audit provenance and split leakage"]
    U --> Y["C · Compare residuals, failures and uncertainty"]
    W --> G{"Coordinator · All gate criteria and independent checks satisfied?"}
    Y --> G
    G -->|No| X
    G -->|Yes| S["Record bounded conclusion and unlock next ready task"]
    X --> Z["Coordinator · Append evidence, review diff, verify and publish"]
    N --> Z
    S --> Z
```

Only dispatch tasks covered by the frozen protocol. In a source-only screen B may prepare a specification without fitting or running a model. If the screen fails, preserve B's work as preparatory material. Launch a new iteration from the updated status after publication.

## First dispatch while R03 is blocked

The [draft reference model](REFERENCE_MODEL_DRAFT.md) specifies the boundaries, analytic controls and requirements for held-out validation.
The [draft trace contract](TRACE_VALIDATION_DRAFT.md) describes the input records, specimen-level split and independent scoring.
The [reference evidence handoff](REFERENCE_EVIDENCE_HANDOFF.md) lists the unresolved fields to request from each data holder.

Start from the [original screen](../experiments/R03/I-0004/PROTOCOL.md), [M35A follow-up](../experiments/R03/I-0005/RESULT.md) and [service contract](BENCHMARK.md). The next screen needs a new source lead or search strategy. Record the added coverage before searching.

| Owner | Assignment | Required handoff |
|---|---|---|
| Coordinator | Reserve IDs, define search scope, eligibility rules and stopping conditions. Freeze before revealing results. | Parent SHA, protocol SHA, role paths, comparator, units and decision table |
| A · Evidence | Check the P30B anchor, high-energy and alternative controls. Track sample identity, revision, geometry, rights, conditioning, health, repeats, time base, power boundary and temperature. | Per-control manifest with hashes, exact source locations, exclusions and unknowns |
| B · Physics | Specify a lumped reference model. Separate terminal and delivered power, converter losses, cutoff and integration of delivered Wh. Declare which parameters could be inferred. | Equations, units, analytic limiting cases, proposed validation metrics and non-identifiable parameters |
| C · Replication | Apply the same source rules without reading A's verdict. For validation, independently implement the comparator without importing B's model. | Separate eligibility table, reproducible commands, discrepancies and a reasoned recommendation |

Use [MATTER and SEED-G](DEPENDENCIES.md) as references for provenance and dependency tracking, PRISM for identifiability. Two readings of one dataset count as one empirical source. A constant-current trace can support a separately scoped calibration study. It cannot certify measured delivery at 2.16 W and 25 °C. A qualifying trace permits validation. R03 still requires all controls and the frozen accuracy checks.

## Handoff rules

- Each assignment includes a question, allowed inputs, prohibited reads, output path, stop rule and recipient. Use separate role directories under the reserved iteration. Agents return paths, hashes, commands, environment, seed if relevant, raw errors, conclusions and unresolved issues.
- Keep independent outputs separate until both are sealed. Separate directories alone provide no access control. Use isolated inputs for blind tests and disclose any prior exposure. Reserve entire cells or profiles for validation before fitting.
- A and C submit their findings separately to the coordinator. Resolve disagreements against the frozen criteria and primary records. If unresolved, preserve both reports and block the affected claim. A changed threshold, dataset or hypothesis requires a new protocol.
- Only the coordinator edits shared registers, status and graph after review. Preserve nulls and failed runs. Verify links, units, unique IDs, dependency pins and the DAG. Run `python -B research/check_evidence.py` and `git diff --check`. Check repository identity before commits and push. Publish reviewed commits to main without force.

Run `python -B research/replay_synthetic.py` for an offline replay of the listed sealed computational controls from Git. It uses a fresh temporary directory per invocation and compares both output streams. The expected failed runs remain failures. For the archived traceback in I-0010, compare the exception line because checkout paths differ.

## How assignments evolve

| Ready stage | A | B | C |
|---|---|---|---|
| R04–R05 | Encode admissible states, reservoirs and constraints | Enumerate cycles and optimize net work | Check tiny cases exhaustively and seek counterexamples |
| R06 | Source joint material properties | Map properties to surviving requirements | Challenge phase, operating range and shared-source assumptions |
| R07 | Define observations, loads and uncertainty | Test kinetics and transport, adding spatial detail where justified | Compare passive, fixed-schedule and predictive controls on held-out cases |
| R08–R09 | Assemble device and resource ledger | Compute whole-device tradeoffs | Audit losses, safety exclusions and unmatched comparisons |
| R10–R11 | Repeat prior-art review | Package reproducible results and limitations | Independently replicate and recommend closure or a qualified-lab proposal |

For a separate synthetic identifiability study, A defines observable signals, B constructs competing mechanisms and C tries to produce indistinguishable histories. Start with [R01](../experiments/R01/I-0002/RESULT.md) and allow passive discharge and leakage to differ as discussed in [R02](../experiments/R02/I-0003/RESULT.md). Keep this study outside R03 acceptance. Defer material ranking until the required gates pass. Consider reinforcement learning only under the [R07 feedback test](SIMULATION.md#optional-r07-feedback-test).
