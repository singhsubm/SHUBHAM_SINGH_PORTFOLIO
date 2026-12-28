# Compressible annular air-seal case generator

**Task folder:** `task_s1`  
**Reported build date:** 7 December 2026 (from the company-supplied inventory)  
**Status:** Complete, according to the task inventory

## Engineering problem

A high-speed rotor uses a plain annular air seal. Engineers need repeatable flow and thermal fields over a range of rotor speeds and supply conditions because those fields feed a downstream bearing-compartment model.

The task asks for a parameterised generator that prepares a complete compressible OpenFOAM case for arbitrary in-range operating conditions. The downstream solver is responsible for the solution; the generator must not replace simulation results with post-processing corrections.

## Modelling and software dimensions

- Axisymmetric geometry with swirl representation.
- Compressible air and an energy equation.
- Parameterised rotor surface speed, supply pressure, and supply temperature.
- Reproducible boundary-patch naming and case generation.
- Steady-state and mass-conservation checks.
- Consistency between shaft work, mass flow, heat capacity, and the air's stagnation-temperature rise.
- Comparison of leakage and shaft-power behaviour with a mesh-independent reference solution.

## Benchmark design

The task tests whether a case generator captures coupled fluid and thermal behaviour across an operating range. A solution that returns plausible scalar outputs while writing physically inconsistent flow and temperature fields would not satisfy the engineering requirement.

## Reported platform outcomes

For the completed task set, the owner reports Claude Opus 5.6 achieved full marks in 5/5 runs per task. Neon platform results across the five-task set were reported as 2/5 or 3/5 per task. The supplied inventory does not preserve which result maps to this task.

## Sources and provenance

The job-card description cites Delgado and Proctor (2006), NASA/TM-2006-214420, for the smooth annular-seal test geometry. Other geometric choices and working-range parameters are identified in the task source as task-specific.

The displayed build date is reproduced from the company-supplied inventory, not derived from Git history.

## Public-release boundary

The public summary excludes generated cases, reference scripts, deliberately incorrect reference implementations, grader/report source, exact numerical settings, and hidden acceptance thresholds.
