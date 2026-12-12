# I-0032 · LG M50T paired CSV intake

The [protocol](PROTOCOL.md) and implementation were frozen in e7dd6a4. Python 3.14.7 exited zero. Six verified HTTP 206 responses transferred 1,135,158 bytes. The two catalogue hashes and overlap matched I-0031. Both selected CSVs passed local header, inflated length and directory CRC checks. [Raw diagnostic stream](runs/primary.stdout)

| Experiment 1 cell D RPT0 | Rows | Elapsed s | Current mA, min to max | Voltage V, min to max | Recorded temperature °C, min to max |
|---|---:|---:|---|---|---|
| 0.1C | 35,246 | 35,243.754 | −499.901 to −499.368 | 2.500 to 4.171 | 23.625 to 26.542 |
| 0.5C | 6,916 | 6,913.008 | −2500.225 to −2495.106 | 2.500 to 4.117 | 24.130 to 30.704 |

Both files explicitly identify time in s, voltage in V, current in mA, charge in mA·h and temperature in °C. Discharge current is negative in these two exports. There are no duplicate or decreasing time values. The CSV parser and plain-line check agreed on row counts and time ordering. No nonfinite or missing values occurred in the checked time, voltage, current and temperature columns. The charge column was identified by its label and not tested numerically.

The time origins differ and are nonzero. Any future comparison needs to reset time independently and retain the absolute recorded values as provenance. The two observed temperature ranges differ. A higher-current prediction error can therefore combine electrical and thermal effects. Recorded temperature does not independently verify ambient conditions. No CSV was persisted or redistributed. No model was fitted. The scope remains same-recorder data intake for constant-current method validation outside R03.
