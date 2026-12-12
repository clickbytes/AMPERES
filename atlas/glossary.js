'use strict';
// Descriptions explain the meaning and limits of each column, without assigning merit.
window.FIELD_GUIDE = {
  MW: [
    'Mass of one molecule, in daltons.',
    'A lighter molecule can still need more packaging or solvent. The value alone does not give energy per kilogram of a cell.',
  ],
  deltaE_V: [
    'Calculated potential for a reaction involving the molecule and lithium.',
    'A full battery also needs an opposite electrode. Real voltage under load depends on both sides and on losses.',
  ],
  nAtom: [
    'How many atoms the source counts in one molecule, including hydrogen.',
    'This is the tabulated count. Check flagged rows against the coordinate file.',
  ],
  nHeavyAtom: [
    'How many atoms remain if you ignore hydrogen.',
    'Here “heavy” means any element other than hydrogen. It is a count, not a mass.',
  ],
  nC: [
    'Carbon atoms in the molecular formula.',
    'Count alone cannot distinguish different arrangements of the same atoms.',
  ],
  nH: [
    'Hydrogen atoms in the molecular formula.',
    'Hydrogen content depends on the chemical form used in the source.',
  ],
  nN: [
    'Nitrogen atoms in the molecular formula. This also sets the color group in Explore.',
    'Location and bonding can change the effect of nitrogen. Compare otherwise similar structures.',
  ],
  naAromAtom: [
    'Atoms classified as part of an aromatic system.',
    'Aromaticity is a chemical classification assigned by the descriptor software. It does not specify stored charge.',
  ],
  nAromBond: [
    'Bonds classified as aromatic by the source software.',
    'This classification comes from the source structure. The 3D viewer only shows approximate connections.',
  ],
  nBonds: [
    'Connections between atoms other than hydrogen.',
    'The source counts molecular connections. A double bond still joins one pair of atoms.',
  ],
  nBonds2: [
    'Connections including those to hydrogen.',
    'Check the counting convention before comparing with another database.',
  ],
  nBondsS: [
    'Bonds classified as single bonds in the source.',
    'A single bond may have restricted motion. See the separate rotatable bond count.',
  ],
  nBondsD: [
    'Bonds classified as double bonds in the source.',
    'The count does not identify which bond participates in an energy storage reaction.',
  ],
  nRing: [
    'Ring count according to the source descriptor.',
    'Different ring definitions can give different totals in molecules with shared edges.',
  ],
  nRotBt: [
    'Bonds categorized as rotatable by the source.',
    'This can help describe flexibility. It does not give the energy required for a rotation.',
  ],
  RotBtFrac: [
    'The share of bonds classified as rotatable by the source.',
    'This source ratio has no units. A value of 0.1 means one tenth under that counting rule.',
  ],
  nHBAcc_Lipinski: [
    'Sites counted as potential hydrogen-bond acceptors under a Lipinski rule.',
    'A descriptor alone cannot determine solubility in a battery electrolyte.',
  ],
  topoRadius: [
    'Shortest reach from a central atom to the farthest atom in the molecular graph, measured in bond steps.',
    'Think of the shortest route from the best placed hub to its most distant stop. This is separate from physical distance.',
  ],
  topoDiameter: [
    'Longest of the shortest paths between atoms in the molecular graph.',
    'This is a count of connections. It is not the physical width of a molecule.',
  ],
  Kier1: [
    'First Kier shape index. It summarizes molecular connectivity using paths one bond long.',
    'Compare this unitless index within the same descriptor convention. It is not a measured volume.',
  ],
  Kier2: [
    'Second Kier shape index. It uses paths two bonds long to describe connectivity.',
    'This index is sensitive to the branching pattern. Equal values need not imply identical shapes.',
  ],
  Kier3: [
    'Third Kier shape index. It uses paths three bonds long to describe connectivity.',
    'This index describes graph structure. Use the coordinates to inspect a particular calculated geometry.',
  ],
};
