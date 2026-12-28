# OpenFOAM CFD Task Engineering — Selected Case Studies

Five completed, practitioner-style evaluation tasks covering multiphase coating, reusable CFD case generation, compressible turbomachinery sealing, and buffered labyrinth-seal operation.

These case studies describe the engineering work without exposing live benchmark answer keys, deliberately incorrect reference implementations, hidden grader code, calibration scripts, or reviewer notes. The original task bundles remain separate from this public portfolio.

## Completed task set

| Task folder | Reported build date | Engineering focus | State |
|---|---:|---|---|
| `task` | 26 Dec 2025 | Slot-die coating bead stability and release decisions across candidate wet-film settings | Complete |
| `task_h1` | 27 Sep 2026 | Minimum/maximum releasable film envelope at two web speeds | Complete |
| `task_e1` | 02 Dec 2025 | Parameterised generator for reusable slot-die OpenFOAM cases | Complete |
| `task_s1` | 07 Dec 2026 | Parameterised compressible annular air-seal case generator | Complete |
| `task_b1` | 28 Dec 2025 | Buffered labyrinth-seal purge-pressure assessment across four operating conditions | Complete |

**Date provenance:** dates above are reproduced from the company-supplied task inventory. The ZIP provided for the privacy review contained no Git history or build receipts, so these dates are recorded as supplied rather than independently authenticated. They are task build dates, not Git commit dates or publication dates.

## Platform evaluation (owner-reported)

The task owner reports the following platform results for the five completed tasks:

- **Claude Opus 5.6:** each completed task received full marks in 5/5 runs.
- **Neon:** platform results across the set were reported as either 2/5 or 3/5, depending on the task. The supplied inventory did not map each result to an individual task or include platform exports/screenshots, so this portfolio records the reported range without guessing a per-task allocation.

These are reported evaluation outcomes, not independent re-runs performed as part of this repository publication. The five task packages and their grader artefacts were not run as part of this documentation-only release.

## Case studies

- [Slot-die coating bead release](slot-die-release.md)
- [Slot-die operating-envelope bracketing](slot-die-envelope.md)
- [Reusable slot-die case generator](slot-die-generator.md)
- [Compressible annular air-seal generator](compressible-air-seal.md)
- [Buffered labyrinth-seal assessment](buffered-labyrinth-seal.md)

## Privacy and benchmark-integrity boundary

The supplied ZIP contained five complete task folders and 81 regular files. The automated privacy-pattern scan found no high-confidence email, credential, private-key, IP-address, local-home-path, or author-metadata matches. This is a pattern scan, not a guarantee that arbitrary encoded or unusual secrets are absent.

The raw packages include reference answers, plausible wrong implementations, grader/verifier source, measurement helpers, and task-design notes. Those are intentionally **not published**. Their disclosure could reveal answer construction or invalidate active evaluation tasks.

The three draft/pilot items listed separately by the task owner (`task_k`, `task_k_pilot`, and `task_w_pilot`) were not present in the supplied ZIP. They are not included in this public case-study set and have not passed the same privacy review.

## Public technical sources

The task data sheets cite public technical literature, including:

- Hoffmann et al. (2022), *Journal of Coatings Technology and Research*, [DOI: 10.1007/s11998-022-00660-8](https://doi.org/10.1007/s11998-022-00660-8) — cited by the coating-task source files as CC BY 4.0.
- Spiegel et al. (2021), Karlsruhe Institute of Technology publication record: [KIT repository](https://publikationen.bibliothek.kit.edu/1000138696).
- Schmitt, KIT dissertation: [KIT repository](https://publikationen.bibliothek.kit.edu/1000051733).
- Delgado and Proctor (2006), NASA/TM-2006-214420 — cited as the smooth annular-seal reference geometry.
- Dobek (1973), NASA CR-121131, *Labyrinth Seal Testing for Lift Fan Engines*: [NASA Technical Reports Server](https://ntrs.nasa.gov/citations/19730007797).

Source material is summarised, not republished. Any downstream reuse of source figures, geometry, measurements, or derived data must retain the applicable attribution and licence terms.

## Scope

This is a portfolio summary of task engineering and evaluation design. It is not a claim that the underlying CFD is a certified industrial design tool, that a Neon result was independently reproduced, or that the public case studies contain the original task, gold solution, or verifier.
