# Buffered labyrinth-seal purge-pressure assessment

**Task folder:** `task_b1`  
**Reported build date:** 28 December 2025 (from the company-supplied inventory)  
**Status:** Complete, according to the task inventory

## Engineering problem

A lift-fan turbine seal uses buffer air to prevent hot gas from entering the seal cavity. The engineering decision is the minimum buffer supply pressure that maintains the required flow direction at the hot-gas-side knife edge over several operating conditions and thermally changed clearances.

The task asks for one assessment per specified condition, using a compressible, axisymmetric-with-swirl OpenFOAM representation of the labyrinth seal and buffer-air supply.

## Modelling and evaluation dimensions

- Multi-cavity labyrinth flow with rotating seal geometry.
- Compressible air and a turbulence-model choice.
- Representation of the buffer-air injection arrangement.
- Thermal growth and running-clearance effects across operating conditions.
- Flow-direction assessment at the hot-gas-side seal boundary.
- Mass-balance and steady-state checks.
- Mesh-sensitivity assessment and independent rerun of the submitted cases.

The key risk is reverse hot-gas ingestion: a seal can appear to pass a simple pressure check while failing the required local flow-direction condition.

## Benchmark design

This task combines geometry interpretation, operating-condition bookkeeping, compressible flow modelling, and a threshold decision. It requires the agent to evaluate each specified condition rather than assume that a single nominal operating point represents the entire seal.

## Reported platform outcomes

For the completed task set, the owner reports Claude Opus 5.6 achieved full marks in 5/5 runs per task. Neon platform results across the five-task set were reported as 2/5 or 3/5 per task. The supplied inventory does not preserve which result maps to this task.

## Sources and provenance

The source file cites L. J. Dobek (1973), NASA CR-121131, *Labyrinth Seal Testing for Lift Fan Engines*. The NASA report is linked in the source inventory at the [NASA Technical Reports Server](https://ntrs.nasa.gov/citations/19730007797).

The displayed build date is from the company-supplied inventory; no original Git history was included in the reviewed archive.

## Public-release boundary

This public summary does not expose the NASA-rig input files, detailed operating-condition values, reference implementations, calibration helpers, verifier code, exact acceptance margins, or expected numerical answers.
