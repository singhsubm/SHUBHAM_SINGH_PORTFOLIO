# Slot-die coating operating-envelope bracketing

**Task folder:** `task_h1`  
**Reported build date:** 27 September 2026 (from the company-supplied inventory)  
**Status:** Complete, according to the task inventory

## Engineering problem

The coating team needs trustworthy lower and upper wet-film release limits at two web speeds. A one-dimensional estimate supplies an initial planning window, but the task requires the limits to be checked by multiphase CFD rather than accepted from the simplified calculation.

The task frames each limit as a bracket: one case on the releasable side and one on the non-releasable side. It also requires the result to remain stable under further mesh refinement.

## Modelling and evaluation dimensions

- Two-dimensional laminar `interFoam` modelling of the coating bead.
- Speed-dependent slurry/contact-angle inputs.
- Separate cases for lower and upper operating limits at each requested speed.
- Settled-state classification based on the web-side wetting line.
- Bracketing resolution and mesh-independence checks.
- Independent rerun of each submitted case from its initial state.

The core engineering challenge is identifying a useful process envelope without confusing a broad planning estimate with a demonstrated CFD-supported release range.

## Benchmark design

This is an operating-limit identification task rather than a single-point prediction. It tests whether the agent can construct a reproducible set of cases, find both sides of a transition, and support the resulting limit with mesh sensitivity evidence.

## Reported platform outcomes

For the completed task set, the owner reports Claude Opus 5.6 achieved full marks in 5/5 runs per task. Neon platform results across the five-task set were reported as 2/5 or 3/5 per task. The supplied inventory does not preserve which result maps to this task.

## Sources and provenance

The coating input data cites Hoffmann et al. (2022), Spiegel et al. (2021), and Schmitt's KIT dissertation. The displayed build date comes from the company-supplied inventory and was not independently authenticated from Git history.

## Public-release boundary

No operating-limit values, reference code, incorrect reference approaches, verifier source, numerical acceptance bands, or internal reviewer notes are published.
