# Shubham Singh — Portfolio

Personal portfolio site presenting work across AI evaluation, benchmark tooling, systems verification, and full-stack software engineering.

**Live site:** https://shubham-singh-portfolio-omega.vercel.app  
**GitHub:** https://github.com/singhsubm

## Focus areas

- AI evaluation and task-scoring utilities
- Coding-agent reliability and repeated-trial analysis
- Evidence-backed document retrieval
- Backend API engineering and application security
- Systems verification with C17, Verilog, AXI, Cocotb and open-source simulators

## OpenFOAM CFD task engineering

Five separate engineering task case studies, each with its own company-listed build date and technical focus:

| Project | Company-listed build date | Focus |
|---|---:|---|
| [Slot-die coating bead release](case-studies/openfoam-cfd/slot-die-release.md) | 26 Dec 2025 | Multiphase battery-slurry coating bead stability |
| [Slot-die operating-envelope bracketing](case-studies/openfoam-cfd/slot-die-envelope.md) | 27 Sep 2026 | Lower/upper releasable-film limits at two web speeds |
| [Parameterised slot-die case generator](case-studies/openfoam-cfd/slot-die-generator.md) | 02 Dec 2025 | Generate OpenFOAM cases for in-range speed/film settings |
| [Compressible annular air-seal generator](case-studies/openfoam-cfd/compressible-air-seal.md) | 07 Dec 2026 | Rotor seal leakage, shaft power and air temperature |
| [Buffered labyrinth-seal assessment](case-studies/openfoam-cfd/buffered-labyrinth-seal.md) | 28 Dec 2025 | Buffer-pressure threshold across four operating conditions |

The owner reports Opus 5.6 results of 5/5 for each completed task and Neon platform results of either 2/5 or 3/5 per task. The individual Neon score-to-task mapping was not retained, so no per-task score is guessed.

**Date note:** these are the build dates supplied in the company task inventory. The delivered ZIP did not contain the original Git history or build receipts. GitHub publication commits are dated when this portfolio archive is actually published; the company build dates are not represented as Git commit dates.

## Selected projects

| Project | What it demonstrates |
|---|---|
| [Agent Evaluation Toolkit](https://github.com/singhsubm/new-one) | JSONL validation, weighted checks, scoring and evaluation reports |
| [Agent Reliability Lab](https://github.com/singhsubm/SHOP) | pass@k, Wilson intervals, repeated-trial summaries and instability diagnostics |
| [Agent Evaluation Console](https://github.com/singhsubm/popX) | Browser dashboard for evaluation report inspection and comparison |
| [Evidence-First Document Assistant](https://github.com/singhsubm/Smart_Assistant) | Page-level provenance, lexical retrieval and answer abstention |
| [AI Code Reviewer](https://github.com/singhsubm/AI-Code-Reviewer) | AI-assisted review API with input and API guardrails |
| [Local Business Directory](https://github.com/singhsubm/Local-Business-Directory) | Listing, booking and role-aware authorization workflows |
| [Audio Broadcast System](https://github.com/singhsubm/Audio-Broadcast-System) | WebRTC signalling and broadcaster/listener session handling |
| [Driver Drowsiness Safety](https://github.com/singhsubm/Driver-Drowsiness-Safety) | OpenCV-based eye monitoring prototype |

## Run locally

This is a static HTML/CSS/JavaScript site.

```bash
python -m http.server 8000
```

Open http://localhost:8000.

## Validation

The repository includes a dependency-free HTML structure test:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the test suite for pushes to `main` and pull requests.

## Accuracy and scope

The portfolio lists public projects and technical focus areas. It does not claim unverified performance improvements, client outcomes, publications, or academic credentials. Example datasets in the linked evaluation tools are labelled synthetic where applicable.

The resume PDF is retained as supplied. Update it separately when the source resume changes.
