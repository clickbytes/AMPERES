# AMPERES Atlas

[Documentation index](../docs/RESEARCH_HANDOFF.md) · [Reference inventory](../docs/REFERENCE_CONDITIONS.csv) · [Current decisions](../decisions/D-0009.md)

**[Read the full research review](research.html)** for the revised priorities, scope of the 45 mL volume exclusion and reference requirements. The × in the evidence table means the reported setup is too large. The model grid uses ✓ for every case, ◐ for some cases and × for no allowed case. Their scope is limited to the specified synthetic model.

**Start here.** Open [index.html](index.html) from the local checkout in Chrome or Edge. Keep the directory structure intact. JavaScript must be enabled. The data ships with the app, so browsing the atlas and checking designs works offline. Opening external papers requires internet access.

Open **Guide** for a plain-English tour and a source register. The workspace covers six questions. [Data source and dependency audit](INTEGRATIONS.md).

1. **Explore** · Which molecular properties occur together in the source dataset?
2. **Evidence map** · Which measurements would let us judge a storage mechanism?
3. **Design lab** · What would a device need to deliver to keep a 2.16 W load running?
4. **Model checks** · How well did a forecast match a real discharge? How do assumptions affect a synthetic design?
5. **Rest curves** · How does the voltage depend on the path to the same target charge level?
6. **Inspect CSV** · Which intervals in a local record have enough data for energy accounting?

The scientific project remains at [3 of 12 stages](../STATUS.md). The atlas is a research tool. It cannot certify performance or establish scientific priority.

## Short walkthroughs

### A first decision in one minute

Open Design lab and reset the inputs. Imagine packing a water tank and a pump into one box. A larger pump may move water faster, but it leaves less space for the tank. The Atlas lets you see both limits.

1. The default 2.16 W load needs 10.80 Wh over five hours. At 90% efficiency the storage must provide 12 Wh before conversion, assuming no additional draw.
2. Move **Space for hardware** from 10% to 20%. The remaining storage can still deliver power fast enough, but it runs out of energy early.
3. Keep all other assumptions fixed. Under **Change one assumption**, try the hardware limit. The answer is 15% on the slider because it moves in whole percentage points. The continuous bound is about 15.33%.

This is a numerical example. A material that achieves both assumed densities inside that space has yet to be demonstrated. For a testable comparison, start with the [measurement questions](review.html). A controller can be evaluated once we know what each module can supply as it empties. Reinforcement learning can wait until a simple schedule has a measurable shortfall and a more informed controller could plausibly close it.

### Inspect two molecules

On a phone, expand **Axes and filters** to change the chart. Use **Inspect current selection** and **Back to map** to jump between a point and its details. The property guide explains unfamiliar terms in everyday language.

To keep a result, expand **Save or reopen this view** and choose **Save view**. The JSON file records the source version, axes, filters, selected and pinned IDs, geometry state and coverage settings. Use **Open view** to restore them. It does not store the rotation, design scenarios or private CSV data. A file from another dataset or with an invalid selection is rejected. Use CSV export for a table of visible values.

Start with molecular mass across the bottom and calculated redox potential up the side. Each source record has a pair of coordinates on the chart. Multiple records can share a point. Repeated clicks cycle exact overlaps. Grey stacks include different nitrogen counts. The ID selector works even for tiny or crowded marks. The axes retain their full-library ranges as you filter.

Select **Pin for comparison**, then another molecule. Scroll down to see the selected value minus the pinned value for all 22 properties. Try the nitrogen filters or use a partial ID. A pinned row stays in the comparison when filtered out. Reset map clears filters and the pin.

Select **Coverage** to inspect empty regions. Counts show the filtered subset. A dot means no record in the full dataset, an × means the current filters hide every record in that region. A blank region cannot establish physical impossibility, lack of prior art or the existence of an undiscovered material. Try 4, 6 and 8 bands to see how strongly the apparent gaps depend on resolution. For continuous values bands have equal widths across source extrema. The lower edge belongs to each band, and the final one includes the maximum. Integer counts use contiguous whole-number bands with at most one band per possible integer. Labels round only for display. Shading scales with the square root of the visible count relative to the busiest region.

Select **Li-reduced** to see a second coordinate file. Drag the molecule or focus it and use the arrow keys to rotate. Read the element counts under the structure. Coordinates show static geometries. The CSV property values stay fixed. Variation in model potential cannot be converted into a runtime advantage without the rest of the device.

Choose **Only flagged rows** to inspect two source inconsistencies. **Export CSV** downloads visible data including original row numbers and the article DOI. [Source files, fields, caveats, license and regeneration](data/README.md).

Use **Property filters** to intersect up to five numeric ranges. For example, set redox potential to at least 1.5 V and molecular mass to at most 200 Da. An open end leaves that side unrestricted. Reversed bounds give an error and disable export until corrected. Changing the property in a range clears both limits to avoid carrying numbers across units.

Scroll to **Five properties at once** for a parallel coordinates plot. Each horizontal scale spans the full source range for one property. Follow a molecule from top to bottom. The solid line is selected, the dashed line is pinned, and the faint lines are the filtered population. Lines connect attributes of the same record. Their slopes depend on the chosen axis order and scaling. They do not represent trajectories or statistical confidence. You can show five different columns at once and swap their positions by choosing an existing property. All plots, the ID list and CSV export share the filters.

### Follow a question

Open [the printable review](review.html) for a single reading copy with a comparison, four short profiles, seven missing measurements and a source register. The document works without JavaScript. Click a table entry to reach the supporting observation or path, then use a bracketed number for the source and reading depth. For print, choose A4 at 100% with browser headers and footers off. The layout allows one section per sheet. Other printer settings and fonts can change pagination.

In **Evidence map**, choose **DHFL + 27S4CFL** and **Charge attribution**. The chemical helper can also store charge. A useful comparison must track both substances. The highlighted question lists all paths needing that measurement. If the current path lacks the selected question, the first linked path opens. The inverse works when changing paths.

Green lines connect the current path to its open questions. Dashed blue lines mark other paths sharing the active question. The thicker green line is the selected relationship. Every evidence card shows the study boundary, result, limitation and source. Several cards can share a publication. The 494 compounds in Explore form a different dataset. The map makes no claim that any one of them occurs in these four designs.

The comparison table asks six common questions. On narrow screens choose one question above the table. Select an entry to read the evidence and its limits. A solid circle applies to the specific question in the column. It does not imply a validated device. For example, the hybrid circuit was tested on a bench supply. That directly demonstrates sharing but gives only related evidence for battery discharge. A question mark means no qualifying result in this review. A solar input is handled separately under the S3 service.

### Test a design

Try the supplied illustrative inputs. Leave space for electronics, then increase that space until the requirements exceed the assumed storage density. Next reduce sustained power even with plenty of energy available. The device may have fuel left and still lack the flow needed to run.

The green line shows the minimum energy density required at each hardware fraction. Above the curve there is enough energy. The amber region fails the power requirement. Green shading clears both arithmetic checks. The blue point is your current hypothesis. The chart scale adapts to the energy requirement. Inspect the figures below for exact comparisons and expand **Energy accounting & limits** to see where energy goes.

Use **Add design** to compare up to ten named configurations. **Load** copies a saved configuration back to the controls. **Reset inputs** preserves the comparison list. Export JSON before reloading or closing the tab. Import validates all records and adds them together, rejecting the entire file on any error or duplicate name. Only JSON files exported by this version are supported. Data stays in memory and files you choose to save.

### Check a prediction

Open **Model checks**. On the seventh reference discharge of RW18 the fitted voltage rule predicted cutoff over four minutes early. Reusing the previous duration and scaling by charge came closer. Choose the sixth discharge to see why it is important to check individual cells even when an average improves. The graph displays signed forecast errors on one fixed axis. The table shows durations and average absolute error. All test cases are at 15 W. They are method checks outside the service in Design lab.

Scroll to **Can two modules meet the target?** At a 75% share, change from linked losses to independent limits. The guarantee disappears because the allowed combinations changed. This is a separate synthetic example. Its normalized duty values have no conversion to the NASA observations or the device calculator.

### Follow a cell through time

Open **Rest curves** at Lithium Werks, 50%. The source reports separate measurements after charge and discharge conditioning. Move the time slider or click the plot. The table shows the original voltage and change from minute zero. Choose the first 15 minutes to inspect the fastest changes. Selecting a shorter window clamps the cursor to its end. Switch to millivolts to compare each curve with its own start. Only the target levels present in that specimen's files appear.

The [source and license](data/rest/README.md) cover eight specimens and six source chemistry labels. Nominal ratings describe individual specimens. These curves were taken with the load disconnected. Voltage recovery alone cannot establish electrical energy retention. The graphs do not establish which chemistry performs best.

### Inspect a local trace

In **Inspect CSV**, choose **Try synthetic example**. It replaces the current preview with the [example file](data/example-trace.csv) and sets the interval limit to one second. **Next excluded interval** cycles through the two intervals around a missing sample and the long interval from 6 to 9 seconds. Change the maximum from one second to three. Coverage rises from five to eight seconds. The missing sample still affects both neighboring intervals.

The chart measures seconds from the first sample. The slider shows the original timestamps and row identifiers. **Clear** discards the preview. The selected data remains in memory only until cleared, replaced or the page is reloaded. Read the [format contract](TRACE.md) before importing a normalized trace. A successful preview does not validate the research. Preserve original bytes and keep sealed data out of this tool.

## What the calculator assumes

The fixed service follows the draft [benchmark](../docs/BENCHMARK.md). The complete external cylinder is 18.6 mm in diameter by 65.2 mm tall. Its bounding volume is about 17.716 cm³. The output is 2.16 W at nominal ambient 25°C. Temperature is a service label here. Thermal dynamics are outside this calculation.

Let V be the complete volume in litres, f the hardware fraction, η conversion efficiency, r the fraction of internal electrical work retained after a chosen rest, A internal auxiliary draw in W, T target hours and P terminal load in W. Percentages become fractions, and internal draw in mW is divided by 1000. Let D be usable energy density before the rest in Wh/L and B sustained internal power density in W/L. Both use the volume remaining after hardware.

| Quantity | Expression | Unit |
|---|---|---|
| Storage volume | V × (1 − f) = S | L |
| Internal power | P / η + A = L₀ | W |
| Energy required at terminals | P × T | Wh |
| Minimum D | L₀ × T / (S × r) | Wh/L |
| Minimum B | L₀ / S | W/L |
| Energy budget in hours | D × S × r / L₀ | h |
| Maximum hardware fraction | 1 − max(L₀ × T / (D × r), L₀ / B) / V | fraction |

A negative maximum means no hardware fraction suffices. The power bound must hold through cutoff. The energy budget only becomes a time estimate if the power check passes. The two comparisons allow an absolute numerical tolerance of 10⁻¹⁰ in hours and watts respectively. Display rounding occurs after evaluation. The hardware percentage is rounded down to two decimal places. The app does not infer retention from an unspecified rest duration.

The initial values are teaching examples. Slider ranges are interface limits. They do not establish which properties can coexist. This calculation omits packing shape, tolerance, dynamic voltage, temperature, degradation, charge energy, manufacturing and safety. The reference cell's 10.8 Wh is nominal. Its measured service result is still unknown. No state transition, new scientific result or change to I-0058 is implied.

### Inverse calculation

The **Change one assumption** tool asks for the nearest allowed setting on each slider that satisfies both checks, leaving all other inputs fixed. Shorter runtime changes the requested service, so it is labeled separately. For a passing design, show how much each individual requirement can tighten before it fails. For a failing design, show the first passing value in the direction of improvement. A missing solution means the single slider cannot achieve both conditions inside the displayed range.

The energy and power conditions are monotone in each setting under this constant model. Increasing density, sustained power, retention or efficiency helps. Increasing auxiliary draw, hardware fraction or duration hurts at least one bound. Binary search over the finite slider grid finds the least favorable value that still passes. No optimal material or feasible joint parameter distribution is implied. Changing two parameters together can invalidate both individual ranges.

Software acceptance check: independently enumerate every slider position with the other settings fixed using the reference volume, available power and available energy in joules. Require identical boundary positions for a passing case, energy failure, power failure and joint failure. Check the end stops separately. If a single knob cannot repair the design, do not suggest its limit as a solution.

## Running and testing

The runtime uses plain HTML, CSS and JavaScript. No build, external scripts, API keys, database account or package installation is required to open it. For local HTTP use from the repository root, an optional loopback server can also serve the adjacent project notes.

```powershell
rtk python -m http.server 8090 --bind 127.0.0.1
```

Open [the local app](http://127.0.0.1:8090/atlas/) then use Ctrl+C to stop the server. Serve this checkout only on a trusted local machine. The directory also contains research files.

Run the following checks from the repository root. The developer setup uses Node 24 and Python 3. The first command works without browser dependencies. The optional full check uses installed Chrome and Edge, Playwright Core and axe-core. The two npm packages stay in the ignored local output directory. They are unnecessary for normal use.

```powershell
rtk python -X utf8 atlas/tools/verify.py
rtk npm install --prefix outputs/local/atlas-tests --no-audit --no-fund --ignore-scripts playwright-core@1.56.1 axe-core@4.10.3
rtk python -X utf8 atlas/tools/verify.py --browser both --package
```

The checks cover the pinned source bytes, round-trip extraction, coordinate pairs, plot domains, known discrepancies, evidence references, reference dimensions, independent joule accounting across 2,187 settings, and malformed design files. Browser checks exercise the actual local app, listen for script errors and unintended network requests, and check horizontal fit at widths 320, 375, 768, 901, 1024 and 1440. Set the environment variable ATLAS_BROWSER to msedge to use installed Edge. Tests cover software behavior. Scientific validation remains separate.

Use `--browser chrome` or `--browser msedge` to check one browser. Omit `--package` to leave the existing archive untouched. The full command rebuilds the ZIP twice and requires identical hashes. The accessibility test opens a temporary loopback server and runs selected automated WCAG checks. [Verification scope and limitations](VERIFICATION.md).

## Where to make changes

The [research review source](../docs/ATLAS_RESEARCH_REVIEW.md) and [stylesheet](tools/research.css) produce [research.html](research.html). After editing them, regenerate with `rtk python -X utf8 atlas/tools/research_review.py` using markdown-it-py 4.2.0. Only this regeneration needs the package. Normal checks verify the source and page fingerprints without installing it. The [renderer](tools/research_review.py) expects six sections and five tables.

| File | Responsibility |
|---|---|
| [index.html](index.html), [atlas.css](atlas.css), [navigation.js](navigation.js) | App layout, responsive styling and hash navigation |
| [model.js](model.js), [explore.js](explore.js), [profiles.js](profiles.js), [geometry.js](geometry.js) | Molecular records, projections, comparison and static coordinate viewer |
| [coverage.js](coverage.js), [glossary.js](glossary.js) | Grid occupancy and property explanations |
| [data/comparison.js](data/comparison.js) | Questions and evidence summaries for each path |
| [tools/report.cjs](tools/report.cjs), [tools/report.css](tools/report.css) | Regenerate review.html with `rtk node atlas/tools/report.cjs` after changing the evidence or layout |
| [data/quinones/build.py](data/quinones/build.py) | Recreate catalog.js from pinned source files. Never edit generated output by hand. |
| [data/evidence.js](data/evidence.js), [evidence.js](evidence.js) | Hand-curated paths, observations, studies and open questions, plus interactive relationship display |
| [design-model.js](design-model.js), [design.js](design.js) | Pure calculations, input validation, chart, comparison and file exchange |
| [data/build_replays.py](data/build_replays.py), [replay.js](replay.js) | Convert existing archive results to replays.js and display predictions and synthetic limits |
| [data/rest/build.py](data/rest/build.py), [rest.js](rest.js) | Verify the CC BY 4.0 voltage files and display original time series |
| [trace-model.js](trace-model.js), [trace.js](trace.js) | Read-only CSV preview, segment checks, local digest and power view |
| [data/build_example.py](data/build_example.py) | Run `rtk python atlas/data/build_example.py` after changing the example CSV to update its offline copy |
| [tests](tests) | Node and real browser checks |

Treat checked-in JS sources as reviewed code. Never paste untrusted data into executable files. Add new external datasets as separate, attributed records with explicit units and conditions, including a versioned offline import and tests. If the source changes, review its license and meaning again before updating any pin.

## Private portable copy

From the project root run the following after any edits to the app or its inputs.

```powershell
rtk python -X utf8 atlas/tools/package.py
rtk python -X utf8 atlas/tools/check_package.py
```

The first command verifies all generated views, checks HTML links and writes a private working copy to `outputs/local/amperes-atlas.zip`. Only explicitly listed project files and pinned CSV names are included. The second command checks the archive against the working files and its SHA-256 manifest, then runs the browser tests and data rebuild checks on a freshly extracted copy. The test runner uses the optional local browser dependency in the original checkout. Extract the complete archive to use it. Open `AMPERES-Atlas/atlas/index.html`. The app needs no server or developer tools.

This package is a working snapshot. It includes the source data, attribution, direct in-app references and selected project notes. Links within the notes can point to other research records outside the package. Consult the complete project for those. No automated publishing or upload is involved.
