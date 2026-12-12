# Four source examples for the R01 pilot

The [atlas](atlas.json) records the source boundaries fixed in the [protocol](PROTOCOL.md). It is an input to a representation check. No row supplies a synthetic test label, a calibrated model or a performance comparison.

| ID | Evidence and locator | What can enter the graph | What remains unresolved |
| --- | --- | --- | --- |
| R01-LI | [S-0001](../../../sources/S-0001.md), extract, and [REF-01](../../../docs/BENCHMARK.md#anchor) | The nominal capacity and voltage identify a reference cell. Its charge and delivery endpoints express the proposed service. | No matched load trace or electrode inventory verifies delivery or return to the initial state. |
| R01-MECH | [S-0005](../../../sources/S-0005.md), abstract, scope line | Mechanical input becomes chemical storage. The graph ends there. | A terminal output port is reserved for comparison. Its existence in the schema supplies no evidence of delivered work. Include mechanical input and restoration costs. |
| R01-MED | [S-0020](../../R00/I-0001/A/sources.md), extract, Fig. 2d control, Figs. 3 and 5 for context | Electrical charging precedes addition of a mediator. Discharge occurs after the inventory changes. The reported voltage and estimated pinacol fraction have different meanings. | The trial would require a return path for the added material. Neither the separate mixed cycling data nor the chemical half-life closes this path. |
| R01-PT | [S-0033](../../R00/I-0001/A/sources.md), abstract, AS29 | Illumination supplies energy. Released heat reaches the thermoelectric generator within the chosen boundary. The terminal and heat sink are distinct outputs. | A power maximum cannot determine integrated work. Optical input, thermal losses and regeneration remain unquantified. |

## Reading the graph

Use the source revision in the JSON and the blob identifiers in the protocol. State identifiers are local to an example. Each transition refers to named boundary ports where they are relevant. The internal heat-release edge has no named crossing. An empty port list here describes the modeled boundary and says nothing about unmeasured losses. Other ports, such as auxiliary work, may span more than one transition or denote a measurement still needed. The ordering describes a pathway, with no assumed dwell time, kinetic law or closure.

The [energy convention](../../../docs/PHYSICS.md#accounting) counts incoming transfers positively and outgoing transfers negatively. A port amount would be a nonnegative magnitude in its named unit. Multiply by its sign to enter the corresponding balance. The mediator entering R01-MED carries matter in mol. Its energetic contribution needs a separate record in J. Never add amounts across these two ledgers. A positive delivered-energy metric would report the magnitude at the outward electrical port after integrating under a specified service.

The [data contract](../../../docs/DATA_MODEL.md) distinguishes unsupported quantities from measured zeros. Null fields have local reasons. Ratings, voltage, population fraction and power keep their source units and evidential status. The atlas contains no calculated Wh, inferred species balance, lifetime, safety classification or cost. It makes no numerical assignments to counter-reactions.

## Authorship and separation

2026-12-12 UTC. The atlas author previously reviewed selected R00 literature, including S-0020. For this input the author used only the four named records and the pinned accounting, data and benchmark conventions. The author read the frozen protocol, including its public case requirements, without inspecting implementation, fixture data or expected labels. No new retrieval or analysis run was performed for this atlas.
