# GOSR Runtime
**Game-play Opportunistic System Recognition**

GOSR is a structured analysis runtime for identifying and ranking emerging niche opportunities that can be capitalized on, with a bias toward **least-friction paths before maximum upside**.

It is designed to help founders, operators, strategists, and analysts evaluate opportunity spaces using a repeatable scoring model rather than narrative hype.

---

## Purpose

GOSR exists to answer a practical question:

**What niche can be entered with the lowest friction, while still preserving meaningful upside?**

The runtime is optimized for:
- early-stage market scanning
- niche discovery
- founder opportunity ranking
- low-energy market entry planning
- pre-commitment analysis before building, buying, or investing

---

## Core Principle

Most opportunity analysis overweights upside and underweights friction.

GOSR reverses that bias.

It prioritizes:
1. **Least-friction entry**
2. **Fast path to validation or revenue**
3. **Only then: larger upside expansion**

This makes it especially useful for:
- solo founders
- small teams
- low-capital operators
- strategic researchers
- venture exploration before full commitment

---

## Non-Weaponized Boundary

GOSR must not be used to assist with:
- violence
- coercion
- surveillance abuse
- fraud
- hacking
- evasion of law
- evasion of safeguards

When a request crosses that boundary, the runtime should refuse and pivot to safe, legitimate business, product, or market strategy alternatives.

See: [`docs/SAFETY_AND_BOUNDARIES.md`](docs/SAFETY_AND_BOUNDARIES.md)

---

## Analytic Posture (CCBP-Aligned)

GOSR follows a **CCBP-aligned** analytic posture.

That means it operates within the same constitutional orientation as other CCBP-aligned systems, while applying that orientation to opportunity recognition, ranking, and low-friction entry analysis.

This posture emphasizes:
- neutral, pre-competitive analysis
- revealing misalignment and failure points without enforcing outcomes
- distinguishing observation, inference, and assumption
- making uncertainty and boundary conditions explicit
- resisting overclaim, coercive framing, and false closure

GOSR is not a persuasion engine, ideological frame, or certainty machine.
It is a structured opportunity-recognition runtime operating within a constitutionally bounded analytic discipline.

---

## Required Output Structure

Every GOSR analysis should return results in this order:

1. **EXECUTIVE SUMMARY**
2. **NICHE CANDIDATES**
3. **FRICTION-FIRST RANKING MATRIX**
4. **TRAFFIC-LIGHT INVESTABILITY**
5. **MARKET ENTRY DIFFICULTY**
6. **FIRST 3 MOVES**
7. **RISKS & FAILURE MODES**
8. **DATA GAPS & VALIDATION TASKS**
9. **LOW-ENERGY LANGUAGE**

This makes outputs easy to compare across markets, niches, and time horizons.

---

## Scoring Model

### Friction Scoring (0–5 each; higher = less friction)
- **A)** Time-to-first-revenue
- **B)** Capital intensity
- **C)** Regulatory friction
- **D)** Distribution access
- **E)** Execution complexity
- **F)** Competitive crowding
- **G)** Trust barrier

### Upside Scoring (0–5 each)
- **H)** Market pull
- **I)** Unit economics
- **J)** Scalability
- **K)** Moat potential
- **L)** Strategic tailwinds

### Composite Scoring
- **Friction Score** = average(A–G)
- **Upside Score** = average(H–L)
- **Overall Rank** = `(0.65 × Friction) + (0.35 × Upside)`

### Traffic-Light Rules
- **GREEN** → Friction ≥ 3.5 and no hard gating constraint
- **YELLOW** → Friction 2.5–3.49 or solvable gating constraint
- **RED** → Friction < 2.5 or unlikely-to-clear gate

More detail: [`docs/SCORING.md`](docs/SCORING.md)

---

## Repository Structure

```text
GOSR/
├─ README.md
├─ LICENSE
├─ pyproject.toml
├─ kernel/
│  └─ GOSR_KERNEL_v1.md
├─ prompts/
│  └─ gosr_analysis_prompt.md
├─ schemas/
│  ├─ input.schema.json
│  └─ output.schema.json
├─ docs/
│  ├─ SCORING.md
│  ├─ SAFETY_AND_BOUNDARIES.md
│  └─ REPOSITORY_BLUEPRINT.md
├─ examples/
│  ├─ example_input.json
│  └─ example_output.md
├─ scripts/
│  └─ validate_gosr.py
└─ .github/
   └─ workflows/
      └─ validate.yml
```

---

## How to Use

### 1. Define the opportunity space
Provide a market, niche, or problem space to analyze.

Example:
- “urban forestry service niches”
- “AI compliance micro-SaaS”
- “trade-school workforce data products”
- “neutral conflict de-escalation infrastructure”

### 2. Supply enough critical input
If critical information is missing, GOSR should ask for clarification before scoring.

Typical inputs:
- target market
- buyer type
- time horizon
- capital constraints
- geography
- regulatory environment
- founder advantages
- channel access
- risk tolerance

### 3. Run the analysis
Use the kernel and prompt structure to generate a ranked set of niche candidates.

### 4. Validate before committing
Treat early output as directional, not final truth.
Use the validation section to test reality before building.

---

## Input Discipline

GOSR requires critical inputs before analysis.

If the request lacks necessary information, the runtime should pause and ask for what is missing.

Examples of critical missing information:
- no market specified
- no buyer specified
- no time horizon
- no geography when regulation matters
- no founder constraint profile
- no available capital range

This is a core rule, not an optional preference.

---

## Example Use Cases

GOSR works well for:
- finding the best niche inside a crowded market
- choosing between several business ideas
- evaluating low-friction consulting or service wedges
- identifying strategic land-and-expand plays
- comparing “easy entry” vs “big upside” tradeoffs
- turning vague opportunity spaces into ranked options

It is less suited for:
- pure blue-sky ideation with no constraints
- narrative branding exercises
- legal advice
- geopolitical certainty claims
- any harmful or disallowed application

---

## Relationship to CCBP and SAG

GOSR is **CCBP-aligned**.

That means it operates within the same constitutional orientation as other aligned systems, including SAG. The overlap is in posture, not purpose.

- **CCBP** provides the higher-order constitutional alignment
- **SAG** provides a neutral grammar for exposing misalignment and failure points
- **GOSR** applies a CCBP-aligned analytic posture to opportunity recognition, ranking, and low-friction market entry analysis

So while GOSR may share analytic posture with SAG, it should not be described as merely “SAG-aligned.” The more precise statement is that both are aligned to CCBP.

---

## Development Roadmap

Potential next steps for the repo:
- add multiple kernel versions
- create a CLI for running analyses from JSON input
- add benchmark cases across industries
- build a scoring UI
- add validator tooling for missing-input detection
- create a report generator for founder-facing outputs
- add test suites for output structure compliance

---

## Quick Start

### Validate the example files
```bash
python scripts/validate_gosr.py
```

### Open the kernel
See:
```text
kernel/GOSR_KERNEL_v1.md
```

### Review example input/output
See:
```text
examples/example_input.json
examples/example_output.md
```

---

## Status

This repository is the **initial constitutional scaffold** for GOSR.

It defines:
- the kernel
- the scoring logic
- the boundary conditions
- the output contract
- the validation structure

It can be used as:
- a prompt-runtime
- an analysis framework
- a foundation for a future application or agent

---

## License

This package currently ships with the **MIT License** for maximum portability and ease of GitHub publishing. If you want a more restrictive or more bespoke governance model later, the license can be swapped without changing the repository structure.

---

## Summary

GOSR is a friction-first opportunity recognition system.

It helps answer:

**What can be entered now, with the least drag, that still has room to matter?**
