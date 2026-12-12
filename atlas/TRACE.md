# Local trace inspection · software contract

The [project trace draft](../docs/TRACE_VALIDATION_DRAFT.md) sets the long-form record layout. Atlas previews one file selected by its reader. This engineering feature is limited to display and numerical bookkeeping. It cannot grant R03 eligibility, fit a model, infer a cutoff or update evidence. Never feed an unread scientific holdout into the preview before the relevant protocol permits inspection.

## Scope and input

One UTF-8 CSV with a header and one trace ID, up to 5 MB and 50,000 data rows. The compact profile below is intentionally stricter than the general draft. Use a normalized copy and preserve the original outside Atlas. Do not select private data in an untrusted browser environment.

```csv
trace_id,seq,t_s,channel,value,unit,quality,missing_reason,raw_locator
example,0,0,power,2.16,W,ok,,row-1
example,1,1,power,2.16,W,ok,,row-2
```

- The header order is fixed. Comma-separated fields may be quoted using double quotes. Escape a quote with a second double quote. No multiline fields, embedded control characters, empty rows, grouping separators or decimal commas.
- Use one nonempty ID and a nonempty raw locator per record. Each channel has strictly increasing nonnegative integer sequence numbers and strictly increasing nonnegative elapsed seconds. The first sequence number can be arbitrary. No automatic sorting or resampling.
- Use a single measurement boundary and synchronized timestamps. The viewer accepts either power in W or voltage in V plus discharge-positive current in A. Channel names are lowercase power, voltage and current. Voltage and current must share exactly the same timestamp list. Do not combine measured power with voltage and current in this view. The viewer cannot establish calibration, synchronization or the physical boundary from this file.
- A usable row has quality ok, a finite decimal value and an empty missing reason. This discharge-only view accepts nonnegative powers and currents and positive voltages. A row marked missing has an empty value and a nonempty reason. Preserve unknowns as missing. At least two timestamps are required.
- Set an explicit maximum interval in seconds for the preview. It is an assumption, separate from a validated sampling policy. A pair of successive samples is excluded if either reading is missing, either channel skips sequence numbers, or the interval exceeds the selected maximum. Draw no line across an excluded interval. Never assume a zero reading outside measured support.
- Convert a synchronized voltage and current pair to a pointwise product. Between included adjacent timestamps integrate power by the trapezoidal rule in seconds and divide by 3,600 to show Wh. Display observed span, integrated time, excluded intervals and covered energy separately. With no included intervals energy is unknown. A nominal 2.16 W line is a visual reference only.
- Preview results remain local to the page. Display the input SHA-256 if the browser supplies the Web Crypto digest interface. The digest identifies the selected bytes. It cannot validate the source. Reject failed inputs atomically and clear stale results. No file is sent, persisted in browser storage, committed or promoted to the research archive.

## Verification fixtures

The interval limit is inclusive. Near that boundary the preview compares the shortest decimal representations of parsed timestamps and the limit at a common integer scale. For example, 0.3 to 0.4 seconds fits a 0.1 second limit. This avoids binary subtraction errors. Parsing and energy arithmetic still use JavaScript numbers, so extra precision lost on input cannot be recovered.

Test synthetic constant and linear power, equivalent voltage/current, missing values, skipped sequences, poor sampling, reversal, duplicate timestamps, wrong units, nonfinite values, mixed IDs and mismatched clocks. A constant 2.16 W over 60 s has 0.036 Wh by direct multiplication. A ramp from 1 W to 3 W over 10 s encloses 20 joules. Require agreement within 10⁻¹² Wh for those fixtures. The numerical tolerance applies to software arithmetic only.
