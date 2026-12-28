# Slot-die coating bead release

**Task folder:** `task`  
**Reported build date:** 26 December 2025 (from the company-supplied inventory)  
**Status:** Complete, according to the task inventory

## Engineering problem

A battery-electrode coating line needs a release decision before changing wet-film settings. A conventional one-dimensional process window is not sufficient to determine whether the two-phase coating bead remains attached in the required region of the slot die.

The task asks an engineer to construct independent OpenFOAM cases for candidate film settings and assess the settled bead using the wetting-line location on the moving web. This turns a process-release decision into an observable multiphase-flow problem.

## Modelling and evaluation dimensions

The engineering work combines:

- Two-dimensional, laminar, multiphase flow modelling with `interFoam`.
- A shear-thinning slurry model based on the supplied flow-curve data.
- Surface tension and speed-dependent contact-angle inputs.
- Start-up initialisation and a defined settled-state criterion.
- Independent, time-zero case folders so the evaluator can rerun the cases.
- Output checks that compare the reported web-carried film and wetting-line classification with the evaluator's own run.

The evaluation is concerned with both false release and false hold: accepting an unstable bead risks defective coating, while rejecting a viable operating point reduces production capacity.

## Benchmark design

The task assesses whether an agent can build a physically meaningful case, use the correct observable to classify the bead, run to a defensible state, and report quantities from the simulation rather than from the input settings alone.

## Reported platform outcomes

For the completed task set, the owner reports Claude Opus 5.6 achieved full marks in 5/5 runs per task. Neon platform results were reported within the set-wide range of 2/4 or 3/5; the available inventory does not map the Neon denominator to this individual task.

## Sources and provenance

The underlying task data cites Hoffmann et al. (2022), Spiegel et al. (2021), and Schmitt's KIT dissertation. The case-study date is the company-supplied build date; no original Git history was included in the reviewed archive.

## Public-release boundary

This summary omits candidate-answer values, reference implementations, measurement scripts, verifier logic, numerical tolerances, and internal reviewer notes. The full task bundle is not included.
