# I-0050 · Check the NASA power programme on RW18

Follow I-0048 and I-0049. Select RW18 as the next specimen by archive label before reading its measurements. Use the same first exact reference power discharge label, range and integrity constraints, and no replacement of the first matching step. Use the same criterion: median observed power must fall within 0.75 W of the documented 15 W. Compare voltage, observed duration, recorded temperature and signed current separately with RW17. Report work over the actual observed interval and the difference between both quadratures. Do not treat repeated files or the shared instrument as independent calibration.

Run `python -B experiments/R03/I-0050/check_second_cell.py` from repository root with separate captured streams. Do not persist the MAT bytes or temporary redirect. Preserve failures and unknowns. This is a second-specimen method control, outside R03 acceptance.
