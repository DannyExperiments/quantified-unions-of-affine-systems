# Quantified unions of at most three affine systems

[![Repository verification](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/quantified-unions-of-affine-systems/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24719299-blue)](https://doi.org/10.5281/zenodo.24719299)

A Boolean formula with an arbitrary quantifier prefix and at most three affine disjuncts can be decided in polynomial time. A universal bit is covered by a free component or by two forced components with opposite values. A known hardness theorem at four makes the width threshold sharp.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/abs/2604.15927) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

The height is x. Above the four base points (y,z), mark the bits supplied by x=0, x=y and x=z. Three fibers contain both bits. The fiber over (0,0) loses its upper point.

## Verification

The partial Lean check covers the universal binary-fiber coverage criterion and the width-three term bound. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
