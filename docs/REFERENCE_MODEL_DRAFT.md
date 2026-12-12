# R03 draft · A zero-dimensional discharge reference

This design supports [T-0004](../tasks/T-0004.md) and [Q-0006](../questions/Q-0006.md). It proposes a test of whether one state of charge and a resistive voltage drop reproduce a measured constant-power discharge. No protocol is frozen here. No parameters have been fitted or predictions validated.

## What counts as a matched service

Use [S1](BENCHMARK.md) at nominal ambient 25 °C. Deliver 2.16 W at the declared common terminals until the first applicable cutoff. Duration is an outcome. The nominal five-hour calculation does not set the endpoint. Keep these two experiments separate.

| Boundary | Load constraint | Measured work |
| --- | --- | --- |
| Cell | Cell terminal power equals 2.16 W | Integrate signed cell voltage times cell current. |
| Regulated device | Output power equals 2.16 W | Integrate output voltage times output current. Also meter the cell port and auxiliary loads. |

Compare like boundaries, including the terminal definition, cutoff policy, voltage range and power tolerance. A cell curve alone cannot validate a regulated device. Account for the complete external cylinder, including any converter and protection, within 18.6 mm diameter and 65.2 mm height. Meter permitted external thermal management separately. Any other external discharge resource breaks the assumed service.

## Minimal model

Time is in seconds. Use discharge-positive current I in A, cell terminal voltage V in V and available capacity Q in Ah from an independent calibration. State of charge z lies in [0,1] on that same capacity basis. Use an independently established initial state z₀. Treat the rested voltage U(z) in V and effective series resistance R(z) in Ω as known maps for the declared conditioning, health and temperature range. Require Q > 0, U > 0 and R ≥ 0. The draft neglects polarization memory, self-discharge during delivery and thermal evolution. Ambient temperature alone does not establish a constant cell temperature.

```text
dz/dt = −I / (3600 Q)
V     = U(z) − I R(z)
P     = V I
```

P is the required cell power in W. For the cell test use P = 2.16 W. For the regulated test with known constant converter efficiency 0 < η ≤ 1 and upstream auxiliary power P_aux ≥ 0, use P = 2.16 W / η + P_aux. Count only auxiliary loads outside the efficiency measurement. If efficiency depends on operating point, this constant-P solution needs a separately validated implicit extension.

```text
D = U² − 4 R P
I = 2 P / (U + sqrt(D))
```

The high-voltage branch tends continuously to I = P/U as R goes to zero. D has units V². Negative D means the requested power exceeds the model’s capability at that state. Never clip D to zero to continue a trajectory. Treat the fold D = 0 as a stopping boundary for this draft. Flag uncertainty spanning the fold.

## Start, cutoff and accounting

Define t = 0 at application of the requested load. Record the pre-load voltage separately. Evaluate the initial **loaded** sample and all model stop conditions before taking a step. If the documented instantaneous cutoff already holds at t = 0, service duration and delivered work are zero for that observed event. An infeasible initial model load is a predicted inability to start. A missing or delayed first measurement does not establish a zero-duration event. Mark the onset unresolved unless an independently justified bound is available. If the device uses a delay or hysteresis, reproduce that logic under a separate specification.

Locate the first applicable loaded-voltage cutoff, empty state, documented current or temperature limit, loss of regulation or power fold. Bracket events between samples and record timing uncertainty. A numerical step across a boundary earns no credit beyond it. Missing limits, unsupported map ranges, truncated logs, unbounded gaps and solver failure leave the affected result unknown. Distinguish censored observations from actual cutoff. Preserve failure reasons.

For elapsed time t* to cutoff, integrate measured signed power in W over seconds and divide by 3600 for Wh. Audit the cell balance U I = V I + I² R. For a regulated device the difference between cell and output work must account for conversion losses, auxiliary work and any change in intermediate stored energy. The simple constant-efficiency model assumes no such storage change. This discharge ledger cannot establish round-trip efficiency.

At exactly constant output power, E_out = 2.16 t* / 3600 Wh. Energy and duration then test the same prediction. For measured traces integrate actual power and report deviations from the setpoint. Independent voltage, current and loss observations are needed to challenge the model.

## Data required before fitting

- Identify manufacturer, revision, lot, specimen, cycle history, health, usable capacity basis, charge and rest conditions, initial state and cutoff logic. Keep a trace-to-specimen record and verify reuse permission and hashes.
- Obtain rested voltage and load-step resistance observations at matched states and temperatures. Specify the resistance observation timescale. A single loaded voltage curve cannot uniquely separate U and R. Power alone can support work integration but cannot validate the predicted voltage and current separately.
- Require synchronized times, port definitions, actual voltage and current or power, ambient and cell temperatures, calibration uncertainties, sampling and gap records, and repeats or defensible uncertainty bounds. Regulated claims additionally require converter and auxiliary characterization.
- Retain separate matched series for REF-01, a revision-resolved high-energy control and an alternative control. Neither constant-current charts nor nominal ratings replace these series.

## Proposed independent validation

1. Freeze inputs, competing models, uncertainty propagation, interpolation, event rules, error budgets, convergence requirements and rejection thresholds before reviewing validation outcomes. Split by complete specimen or lot. Keep all samples from a held-out discharge outside calibration.
2. With constant U and R and no earlier active limits, compare against the exact time to a chosen end state, t* = 3600 Q (z₀ − z_end) / I. Include R = 0, a fold, negative D, cutoff at onset, invalid efficiency and incomplete traces. Require the predicted event or unknown status as appropriate.
3. Have another reviewer implement state-of-charge quadrature independently. For positive current, t* = 3600 Q ∫ dz/I(z) from z_end to z₀. Independently determine the first event along decreasing z. Compare with time integration, reduce step sizes and refine event brackets. Preserve failures and residuals.
4. On held-out traces compare power compliance, loaded voltage and current over common elapsed time, first event and its timing, integrated Wh and loss accounting per specimen. Propagate shared sensor and parameter uncertainty jointly. Avoid counting energy and duration as independent successes. Reject a model that misses the frozen tolerance even if average error across cells is small.
5. If residuals track relaxation or temperature drift, propose a separate iteration with an independently identifiable polarization or thermal state. Preserve the failed baseline. Keep [R03](../ROADMAP.md) open until the matched evidence and independent reconstruction gates are met.
