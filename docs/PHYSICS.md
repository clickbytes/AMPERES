# Physics, state graph and inverse problem

## Boundary and units
A state is an ensemble description at a specified scale, temperature, pressure, composition, charge, phase, geometry, interface and history. Track electron and ion reservoirs, counterspecies, solvent, catalysts, control work, heat reservoirs and external inputs. Edges are physically allowed transformations, not just geometrical similarity. A full cycle restores material inventories, control state and declared storage state; degradation is tracked as a nonclosed side process and charged to lifetime.

| Quantity | Representation |
|---|---|
| G, U, H, F | J or J/mol with amount and ensemble; distinguish Gibbs G, Helmholtz F and enthalpy H |
| Stoichiometry | signed species counts; elemental/charge balance including reservoirs |
| Activation free energy | J/mol; direction, temperature, method and uncertainty |
| Transition rates | s^-1 or declared rate law with concentration/geometry |
| Transport | conductivity S/m, diffusivity m²/s; phase, conditions |
| Electrical port | V, A, time, terminal power and signed energy |
| Thermal/mechanical ports | temperature and heat, force/displacement or pressure/volume, signed work |
| Retention/degradation | time, side paths, cycle number, state of health |

## Accounting
For a closed material system, ΔU = Q_in + W_in (including all work; output negative). Open-system balances additionally include matter enthalpy/chemical potentials and flow work under a consistent convention. At constant temperature and pressure, reversible maximum non-expansion work from a discharge is -ΔG; actual electrical work is at most that under those boundary conditions. At constant T,V use Helmholtz free energy instead. For equilibrated redox cells E_rev = -ΔG/(nF), with F the Faraday constant; account for concentration and activity through electrochemical potentials. For an idealized metal anode, Q_mAh/g = nF/(3.6 M_g/mol); not a complete-cell capacity.

E_out,Wh = integral V_terminal(t) I_out(t) dt / 3600, with time in seconds. Include conversion, control and standby losses at the same system boundary. For a rechargeable, electrical-input-only full cycle, η_rt = E_out/E_in ≤ 1 within uncertainty; report both gross and net energy. For external heat, light, fuel, motion or material replacement, separately report resource flows and exergy; no direct comparison to pure electrical storage without matched inputs. For heat supplied by an equilibrium reservoir T_h relative to sink T_c, reversible work ≤ Q_h(1-T_c/T_h); a finite-temperature changing resource requires integration. No isothermal single-bath work extraction over a closed cycle without another resource. Use second-law entropy production ≥ 0 for the complete system plus environment. A catalyst changes barriers, not equilibrium free-energy differences.

## Configurational test case (abstract, not a reaction recipe)
Let A and B be two configurations of identical composition, B higher in free energy at chosen conditions. A⁺ and B⁺ are corresponding charge states. Consider an electrically driven route A → B through charge-transfer/structural steps and a discharge B → A with a complementary electron/ion reservoir. An isomerization with electrochemical trigger may merely release heat. To claim direct electrical recovery, integrate signed terminal work after subtracting the trigger and restore the counter-reaction. For any closed stoichiometric thermodynamic loop at fixed reservoir state, sum of state-function differences is zero; the cycle cannot deliver net work without charging input or another resource. Treat reverse rates and local detailed balance consistently (for equilibrium elementary states, k_ij/k_ji = exp[-(G_j-G_i)/(RT)] with compatible standard states and activities). Distinguish kinetic gating from changed thermodynamic driving force.

Transition-state estimate k ≈ κ k_B T/h exp[-ΔG‡/(RT)] is conditional on the rate theory assumptions and transmission factor κ. Retention and discharge power must be jointly supported. Check irreversible reactions, mass transfer, leakage, parasitic heat, stress, fatigue, and cell-scale limitations. Barriers and free energies computed at incompatible levels are not one calibrated model.

## Counterfactual optimization
Let x encode state graph, materials, structure, process and device controls; p be jointly constrained measurable properties; y(x,p,s) be service metrics under profile s. Seek nondominated y subject to conservation, safe operating limits, geometry, availability and a calibrated uncertainty set. For a fixed target y*, solve min d(p,p0) over the attainable joint property set and all admitted architectures, subject to target and other gates. Report normalized changes separately, units, sensitivity, alternate solutions, dependence on distance choice and optimizer bounds. Infeasibility needs a certified relaxation/exhaustive finite check or stated conditional proof; solver timeout is unknown. A relaxed upper bound below threshold can exclude its covered class if proven; a relaxed feasible point does not establish a realizable material.

Test standard graph methods, direct multiobjective search, random/stratified search and constrained optimization at equal budgets. PRISM-style Jacobian/SVD/Fisher checks identify parameter combinations only relative to the observation model and covariance; validate nonlinear identifiability and uncertainty separately. SEED-G-style edge types distinguish derivation, equivalence, approximation, analogy and coupling.

## Scale chain
Electron/molecule → crystal/mesostructure → interface/transport → full device → system service. Each bridge specifies preserved quantities, closure, error and validity domain. Validate small systems against analytic or independent models before refining. Higher resolution is not automatically more accurate.
