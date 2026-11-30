# Unbounded bordism complexity for a fixed incoming torus

[![Repository verification](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/fixed-target-torus-bordism-complexity/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666161-blue)](https://doi.org/10.5281/zenodo.24666161)

Can the complexity of a bordism over the prescribed group be bounded by a dimensional constant times the boundary complexity? A fixed torus admits null-bordant maps whose bordisms need arbitrarily many simplices, even without orientability.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://doi.org/10.2140/gt.2026.30.1899) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

Four loops share one vertex in a genus-two surface spine. Taking a product with a circle adds one more independent cohomology class. Relative degree one forces all five classes to pull back independently.

## Verification

The partial Lean check covers the abstract zero-kernel deduction from the duality pairing. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
