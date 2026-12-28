# Parameterised slot-die OpenFOAM case generator

**Task folder:** `task_e1`  
**Reported build date:** 2 December 2025 (from the company-supplied inventory)  
**Status:** Complete, according to the task inventory

## Engineering problem

Coating engineers repeatedly need to create a CFD case when web speed or wet-film settings change. Manually editing geometry, material properties, boundary conditions, and initial fields for every new operating point is slow and introduces avoidable configuration errors.

The task asks for a command-line utility that generates a complete OpenFOAM case from requested process settings and the supplied task data.

## Modelling and software dimensions

- A parameterised Python command-line interface.
- Generation of a self-contained two-dimensional `interFoam` case.
- Use of the supplied shear-thinning slurry data and speed-dependent contact-angle inputs.
- Interpolation between measured operating points within the declared working range.
- Mesh, geometry, fields, solver controls, and initialisation generated as a coherent case.
- Tool execution kept separate from solver execution: the generator prepares the case; the downstream workflow runs the solver and evaluates the result.

## Benchmark design

Unlike a single simulation task, this task tests generalisation across a continuous operating range. The generated cases are intended to be exercised at evaluator-selected settings, including settings not disclosed in advance. The tool must therefore encode the relationships between inputs and physical case configuration rather than hard-code a few demonstrated examples.

## Reported platform outcomes

For the completed task set, the owner reports Claude Opus 5.6 achieved full marks in 5/5 runs per task. Neon platform results across the five-task set were reported as 2/5 or 3/5 per task. The supplied inventory does not preserve which result maps to this task.

## Sources and provenance

The task data cites Hoffmann et al. (2022), Spiegel et al. (2021), and Schmitt's KIT dissertation. The displayed build date comes from the company-supplied inventory; no original Git history was present in the reviewed archive.

## Public-release boundary

The actual generator, reference implementation, alternate/naive implementations, grader, measurement utilities, private scoring logic, and detailed input data are not included in this public summary.
