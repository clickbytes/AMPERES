# Lumped voltage model under load

Draft method test outside R03. [R03 requirements](BENCHMARK.md) · [GITT results](REFERENCE_METHOD_LEADS.md)

**Why test memory?** Voltage recovers when a load stops. We want to know whether tracking that recovery also improves forecasts while the cell powers a device.

Let $I$ be discharge current in A, $q$ delivered charge in Ah and $p$ delayed polarization drop in V. $U(q,T)$ describes equilibrium voltage. The model uses $dq/dt=I/3600$, $dp/dt=(R_1 I-p)/\tau$ and $V=U(q,T)-R_0 I-p$. Resistances are in Ω and $\tau$ in s.

For constant current over $h$ seconds the exact update is $p(t+h)=R_1 I+(p(t)-R_1 I)\exp(-h/\tau)$. At zero current the state decays exponentially. Include the earlier 80 s fit as a candidate grid point. Its use under load needs verification.

| Quantity | Evidence needed before scoring |
|---|---|
| $U(q,T)$ and initial state | Matched conditioning, rested readings and a common charge scale. Residual polarization can persist after a finite rest. |
| $R_0$ | Samples around a current change with known time resolution. The recorded jump may already include fast relaxation. |
| $R_1$ and $\tau$ | Multiple pulse lengths or amplitudes with observations during and after load. One short pulse makes $R_1$ and $\tau$ particularly hard to separate. |
| $p(t_0)$ | Prior measured current history or a verified rest condition. Later voltages would leak evaluation data into initialization. |

Use the same $U$ and $R_0 I$ in the memoryless control to isolate the predictive value of $p$. Define the signals available to each thermal comparison. Either supply measured temperature to both models or predict it from current history and a thermal condition set before testing. [Cell E test scope](../experiments/R03/I-0038/RESULT.md)

First test a rectangular step and rest against independent numerical integration. Check continuity of $p$, the voltage jump $-R_0\Delta I$ and the polarization branch energy balance. Score the measured profile from its start before tuning on any held-out samples. Report load and rest errors separately. Constant-power validation then needs a separate trace matching the service.

I-0039 compared the exact solution with RK4 on a synthetic profile. At 0.5 s steps energy balance errors stayed below 4 × 10⁻¹⁰ J and the initial polarization effect decayed as predicted. This checks a limited numerical case. We still need measurements that constrain equilibrium voltage, polarization and thermal conditions before scoring. [I-0039 result](../experiments/R02/I-0039/RESULT.md)

I-0040 tested 1–60 s under load using a pre-pulse voltage anchor. On separate cell F, the exponential term reduced mean error from 9.85 to 9.29 mV. The 0.56 mV improvement missed the 5 mV threshold. Fitting on D selected the shortest allowed time, 10 s. Keep resistance plus charge-dependent drift as the baseline here. Test the exponential term further during rest or after power changes. Single-amplitude pulses leave parameter identification and the need for spatial modeling unresolved. [I-0040 result](../experiments/R03/I-0040/RESULT.md)
