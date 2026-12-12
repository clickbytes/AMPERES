// Generated from AMPERES records by build_replays.py
window.REPLAYS=[
  {
    "id": "I-0054",
    "cycle": 1,
    "forecastTestPassed": null,
    "models": [
      "Use RW17 time",
      "Scale RW17 by charge",
      "Fixed voltage map"
    ],
    "cells": [
      {
        "name": "RW18",
        "observed": 1441.57,
        "predicted": [
          1537.02,
          1529.418741691575,
          1508.2540122887592
        ]
      },
      {
        "name": "RW19",
        "observed": 1517.42,
        "predicted": [
          1537.02,
          1537.5635398475263,
          1533.0755808829724
        ]
      },
      {
        "name": "RW20",
        "observed": 1496.7,
        "predicted": [
          1537.02,
          1535.541236507345,
          1517.8371226139923
        ]
      }
    ],
    "meanAbsoluteError": [
      51.789999999999964,
      48.94450601548207,
      34.49223859524128
    ]
  },
  {
    "id": "I-0055",
    "cycle": 6,
    "forecastTestPassed": true,
    "models": [
      "Use first time",
      "Scale first by charge",
      "Fixed voltage map",
      "Use RW17 time"
    ],
    "cells": [
      {
        "name": "RW18",
        "observed": 1150.29,
        "predicted": [
          1441.57,
          1256.8246444717013,
          1276.5138512532747,
          1537.02
        ]
      },
      {
        "name": "RW19",
        "observed": 1094.28,
        "predicted": [
          1517.42,
          1300.636958878266,
          1255.358281431644,
          1537.02
        ]
      },
      {
        "name": "RW20",
        "observed": 1139.15,
        "predicted": [
          1496.7,
          1315.2605170925872,
          1290.377249555191,
          1537.02
        ]
      }
    ],
    "meanAbsoluteError": [
      357.3233333333333,
      163.00070681418478,
      146.17646074670316,
      409.1133333333333
    ]
  },
  {
    "id": "I-0056",
    "cycle": 7,
    "forecastTestPassed": false,
    "models": [
      "Refit voltage map",
      "Fixed voltage map",
      "Use previous time",
      "Scale previous by charge"
    ],
    "cells": [
      {
        "name": "RW18",
        "observed": 1060.1200000000001,
        "predicted": [
          798.7108875259808,
          1199.5632332204002,
          1150.29,
          1110.8051811135058
        ]
      },
      {
        "name": "RW19",
        "observed": 977.7900000000001,
        "predicted": [
          699.703876838358,
          1199.4771826464864,
          1094.28,
          1066.5543588371652
        ]
      },
      {
        "name": "RW20",
        "observed": 1015.35,
        "predicted": [
          774.1798024608435,
          1217.066116084325,
          1139.15,
          1097.9172023376082
        ]
      }
    ],
    "meanAbsoluteError": [
      260.22181105827264,
      187.61551065040376,
      110.15333333333326,
      74.00558076275964
    ]
  }
];
window.SPLITS={
  "target": 0.41,
  "table": [
    {
      "fraction": 0.0,
      "values": [
        0.384522,
        0.350033,
        0.380519,
        0.37287
      ],
      "decisions": [
        "conditionally_feasible",
        "conditionally_feasible",
        "infeasible",
        "conditionally_feasible"
      ]
    },
    {
      "fraction": 0.25,
      "values": [
        0.397592,
        0.36219,
        0.393451,
        0.385543
      ],
      "decisions": [
        "conditionally_feasible",
        "conditionally_feasible",
        "conditionally_feasible",
        "conditionally_feasible"
      ]
    },
    {
      "fraction": 0.5,
      "values": [
        0.410661,
        0.374347,
        0.406383,
        0.398217
      ],
      "decisions": [
        "robust",
        "conditionally_feasible",
        "conditionally_feasible",
        "conditionally_feasible"
      ]
    },
    {
      "fraction": 0.75,
      "values": [
        0.417365,
        0.380583,
        0.413016,
        0.404717
      ],
      "decisions": [
        "robust",
        "conditionally_feasible",
        "robust",
        "conditionally_feasible"
      ]
    },
    {
      "fraction": 1.0,
      "values": [
        0.377378,
        0.343387,
        0.37345,
        0.365942
      ],
      "decisions": [
        "infeasible",
        "infeasible",
        "infeasible",
        "infeasible"
      ]
    }
  ]
};
