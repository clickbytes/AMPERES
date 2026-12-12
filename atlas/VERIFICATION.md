# What the Atlas checks establish

The app is useful for choosing the next measurement. A useful way to read a result is to ask what was measured, what was calculated and what was assumed.

| View | What you can check | What remains unknown |
|---|---|---|
| Explore | Which properties coexist in these 494 calculated records and where the table is sparse | Whether a compound can deliver energy in a complete device |
| Evidence map | Which study supports a particular statement and under what conditions | How the four approaches compare under one shared test |
| Design lab | Whether a set of assumptions passes both the energy and power requirements | Whether the assumed values can be achieved together |
| Model checks | How far the archived forecasts missed the observed times and how synthetic assumptions affect bounds | Performance on a different cell or load |
| Rest curves | How voltage changes after current stops | Energy available while a device is running |
| Inspect CSV | Energy during intervals supported by valid samples | Energy during a gap or beyond the last timestamp |

## Reproduce the checks

Run the [developer commands](README.md) from the project root. [verify.py](tools/verify.py) stops if a check fails. Keep the console log with the version of the code you tested.

1. **Inputs.** The data builders check source hashes for the three collections and reproduce the generated files. Separate checks compare the synthetic CSV and printable review with their sources. The documentation check looks for local links missing from the working copy. It does not check whether external sources remain online.
2. **Calculations.** [Library tests](tests/library.test.cjs) cover all 462 ordered pairs of distinct axes, exact endpoints, saved maps, known exceptions and geometry coverage. [Design tests](tests/design.test.cjs) compute energy independently in joules across 2,187 settings and compare inverse limits with a grid search. [Trace tests](tests/trace.test.cjs) cover equivalent electrical inputs, missing intervals and invalid records. [Evidence tests](tests/evidence.test.cjs) check that references connect. Human review is still required to judge the claims.
3. **Browser behavior.** [Offline checks](tests/browser.cjs) use a real browser, open local files, exercise the controls and test page width at six sizes. Print emulation checks the size of each short comparison section against the available A4 area. [Accessibility checks](tests/accessibility.cjs) scan seven sections and both reports at two sizes plus two additional interaction states. A simulated missing rest dataset checks that the design lab remains available. Automated scans cannot establish screen reader usability, chart readability or accessibility conformance.
4. **Portable copy.** Two builds must match byte for byte in the same environment. [The extraction check](tools/check_package.py) verifies the archive against the working files, checks its manifest, opens the extracted app and checks regeneration against the included sources. Hashes detect changes relative to the reference copy. They do not authenticate the publisher.

## Five-minute manual review

- Open Explore. Pin a record, change a filter, save the view, reset and reopen. Check both IDs and the active filters. Try the flagged records and read each warning.
- Switch to Evidence map. Follow a measurement to its study. Read the load and system boundary before comparing numbers.
- In Design lab, change a single assumption until one requirement fails. Check the suggested adjustment and undo it.
- In Inspect CSV, use the [synthetic example](data/example-trace.csv). Lower the allowed interval until no pair qualifies. The result should distinguish unknown energy from measured zero.
- Open the app with networking disabled. All six work areas and the guide should remain usable. External papers need a connection.

## Next scientific decision

The milestone is still 3/12. The next comparison needs full discharge records for the P30B reference, a high-energy control and an alternative under the same 2.16 W load at 25 °C. Record the measurement boundary, cutoff, timestamps, units, missing samples and source provenance. Review the existing protocol before accepting any data. A successful preview does not qualify a record automatically.
