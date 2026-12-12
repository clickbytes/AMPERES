'use strict';
// A qualitative review of the cited evidence. These judgments apply only to this snapshot.
window.COMPARISON = {
  categories: {
    direct: 'Direct observation',
    related: 'Related evidence',
    exceeds: 'Setup too large',
    open: 'Missing here',
    separate: 'Different service',
  },
  columns: [
    {
      key: 'action',
      title: 'Storage action',
      question: 'Has anyone demonstrated the central mechanism?',
      gap: 'reset',
    },
    {
      key: 'discharge',
      title: 'Electrical output',
      question: 'Has a device supplied electrical power to a load?',
      gap: 'load',
    },
    {
      key: 'repeat',
      title: 'Repeated use',
      question: 'How much do we know about repeating the action?',
      gap: 'reset',
    },
    {
      key: 'stored',
      title: 'After a wait',
      question: 'Has the same setup delivered measured electrical work after a matched rest?',
      gap: 'hold',
    },
    {
      key: 'volume',
      title: 'Whole device',
      question: 'Do we know that the complete setup fits the external cylinder?',
      gap: 'size',
    },
    {
      key: 'matched',
      title: '2.16 W test',
      question: 'Has it met the AMPERES service comparison?',
      gap: 'load',
    },
  ],
  rows: {
    hybrid: {
      action: [
        'direct',
        'Power sharing',
        'bench',
        'The prototype circuit demonstrates controlled sharing. The gain depends on the original power path.',
      ],
      discharge: [
        'related',
        'Circuit test',
        'bench',
        'The researchers measured circuit losses with a laboratory supply. This does not establish runtime for the proposed pair of batteries.',
      ],
      repeat: [
        'related',
        'Simulations',
        'control',
        'The 243 simulated runs are control comparisons. They cannot establish physical cycle life.',
      ],
      stored: [
        'open',
        'Unverified',
        null,
        'The references do not provide paired before-and-after electrical work in the proposed hybrid.',
      ],
      volume: [
        'open',
        'Pack unknown',
        'p30b',
        'The P30B dimensions apply to a reference cell. They leave the size of the second module and converter unresolved.',
      ],
      matched: [
        'open',
        'Trace needed',
        null,
        'The two-module result in this project is synthetic. No qualifying complete hybrid discharge is in the reviewed set.',
      ],
    },
    dhfl: {
      action: [
        'direct',
        'Mediator effect',
        'addition',
        'The change in discharge voltage was measured after adding mediator. Chemical inventory changed between charge and discharge.',
      ],
      discharge: [
        'direct',
        'Flow cell',
        'efficiency',
        'Electrical discharge was measured in a flow cell. Auxiliary power, mediator inventory and integration still matter.',
      ],
      repeat: [
        'direct',
        'Mixed cycling',
        'cycling',
        'The combined capacity was tracked for 200 cycles. The load changed halfway through. The record covers both substances.',
      ],
      stored: [
        'open',
        'Work unknown',
        null,
        'A chemical lifetime alone cannot tell us what electrical work could be delivered after storage.',
      ],
      volume: [
        'exceeds',
        '45 mL of fluid',
        'fluids',
        'In S11b–c the liquids alone occupy 45 mL against 17.72 mL available. This excludes that high-rate setup as built. A smaller cell would need its own evidence.',
      ],
      matched: [
        'open',
        'Trace needed',
        null,
        'There is no comparable terminal trace at 2.16 W in the fixed volume and conditions.',
      ],
    },
    gosset: {
      action: [
        'direct',
        'Bond change',
        'bond',
        'The paper reports bond formation and cleavage in a two-electron process.',
      ],
      discharge: [
        'related',
        'Electron transfer',
        'bond',
        'The electrode process shows that electrons can be exchanged. The paper extract leaves net useful work at a device load open.',
      ],
      repeat: [
        'related',
        'Reversible step',
        'bond',
        'Chemical reversibility alone cannot establish how many usable cycles a battery delivers.',
      ],
      stored: [
        'open',
        'Work unknown',
        null,
        'A matched rest and discharge measurement for a complete cell is missing.',
      ],
      volume: [
        'open',
        'Cell unknown',
        null,
        'Active concentration, counter-electrode and housing need to be specified together.',
      ],
      matched: [
        'open',
        'Trace needed',
        null,
        'A complete device and comparable terminal trace remain unverified.',
      ],
    },
    solar: {
      action: [
        'direct',
        'Light switching',
        'switching',
        'Photochemical conversion and electrically triggered reversal were studied for a substituted molecular pair.',
      ],
      discharge: [
        'related',
        'Heat to voltage',
        'thermal',
        'Wang et al. measured voltage from a thermoelectric chip. The peak power estimate comes from chip characterization. Direct electrochemical discharge and net system work remain open.',
      ],
      repeat: [
        'direct',
        'Switching cycles',
        'switching',
        'The reported 1,000 cycles tracked molecular switching. This says nothing by itself about electrical cycle life.',
      ],
      stored: [
        'open',
        'Work unknown',
        null,
        'A trace of electrical work after a controlled dark interval is required.',
      ],
      volume: [
        'open',
        'Optics unknown',
        null,
        'All required optical and electrical equipment must be included in the device boundary.',
      ],
      matched: [
        'separate',
        'Solar input',
        null,
        'An external light source belongs to the S3 harvesting service. An electrically rechargeable equivalent would require a separate demonstration.',
      ],
    },
  },
};
