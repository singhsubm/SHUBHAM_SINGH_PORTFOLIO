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
