# DHFL · Supplement and missing measurements

## Latest finding · I-0059

The [public PMC version 1 supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13614088.1/pg6c00053_si_001.pdf#page=14) is accessible. See [S-0222](../sources/S-0222.md) for hashes, reading depth, tables and a trial-by-trial review. S10 changes mediator identity, S11a selects cycles by temperature and S11b–c uses 45 mL of fluid. Only that last configuration is excluded by the [volume check](../claims/C-0007.md). Paired source records and a complete work balance remain missing.

## Earlier access attempts

**Can we calculate useful electrical work?** We need voltage and charge from the same trial, plus the cost of restoring the mediator.

On 2026-12-12 UTC the [publisher listing for Shon et al.](https://pubs.acs.org/apcach/article-abstract/doi/10.1021/acsphyschemau.6c00053/5256014) identified one PDF covering the rate calculation protocol, mediator characterization and figures S9–S12 on charging, discharging, rate and temperature. S13–S20 cover proposed pathways and mechanism calculations. Only the listing was read. The PDF, its license and embedded data remain unverified.

Direct PMC access returned browser verification. [Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13614088/fullTextXML) timed out. Two index searches found no separate data publication. That leaves its existence unresolved.

Check whether the supplement separates trials and provides a common time axis, current, voltage and temperature measurement boundary. Determine whether the plots and documentation support integration of work or only a voltage estimate. Comparing timed and continuous mediation requires matched inventories and accounting for return of the mediator to its starting state. [Review scope](../experiments/R00/I-0001/primary-check.md)

The indexed [PMC record](https://pmc.ncbi.nlm.nih.gov/articles/PMC13614088/) later identified `pg6c00053_si_001.pdf`. The public PMC package request returned 404 and the ACS supplement path exposed no PDF content. Reading level remains metadata only. For precision, the two searches used the DOI suffix with the title and the full DOI with the supplement identifier.

The indexed publisher **Data Availability** statement points to the article and supplement without a separate archive ID. It leaves open whether raw measurements accompany the plots. Digitizing a voltage–charge plot would require a consistent charge scale and unambiguous trial assignment. Integrating voltage over charge in Ah yields Wh for that phase at the measurement boundary. A closed cycle also needs charging, reset and both electrolyte inventories. [Data Availability and Supporting Information](https://pubs.acs.org/apcach/article-abstract/doi/10.1021/acsphyschemau.6c00053/5256014)

Header checks timed out at the [supplementaryFiles endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13614088/supplementaryFiles). The [PMC file URL](https://pmc.ncbi.nlm.nih.gov/articles/instance/13614088/bin/pg6c00053_si_001.pdf) returned HTTP 200 with HTML content type. We retrieved no PDF content and verified no supplementary plots.
