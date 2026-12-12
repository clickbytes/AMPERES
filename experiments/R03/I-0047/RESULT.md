# I-0047 · NASA reference power programme documented

The [protocol](PROTOCOL.md) was frozen in 6cb6546. The display run exited zero. Four checked HTTP 206 responses under the pinned ETag transferred 6,473 bytes. The selected Rmd is 20,568 bytes after decompression. It passed CRC and length checks. The archived [capture](runs/primary.stdout) retains metadata and line indices only. The optional excerpt display was transient.

Read excerpts of the primary archive documentation. Lines 12 and 38–52 identify RW17–RW20 and their MAT/R counterparts. Lines 69–74 define step type, relative time and whole-experiment time in seconds, voltage in V, current in A and temperature in °C. Line 105 explicitly documents the separate 15 W constant-power reference after each block of 50 random-walk cycles. Lines 276–277 and 333–335 identify the step comment field and the label reference power discharge. The example plots use measured voltage and current from those steps. The reference label is a selection rule for a future trace audit.

No MAT or Rda member was decoded, no commanded power confirmed from the measured product V×I, and no licensed reuse or ambient condition for the selected trace was established in this read. This 15 W protocol remains a method lead outside R03 acceptance.
