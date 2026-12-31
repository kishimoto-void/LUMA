# CHIMERA — TPC / T2 / T3 Recovered Overview

**Status:** Non-normative research reconstruction  
**Source repository:** [kishimoto-void/chimera](https://github.com/kishimoto-void/chimera)  
**Inspected repository activity:** 2026-10-08 to 2026-10-09

## 1. Central interpretation

CHIMERA is best read as an experimental research container for transforming and observing problem-solving trajectories, rather than as one finished algorithm.

The project's core question is not merely “Can an LLM answer correctly?” but:

> What changes when a problem is passed through different exploratory structures, controlled drift, transformation, and convergence procedures?

The documents explicitly distinguish exploration from verification and warn that an unexpected output is data, not automatically a discovery.

## 2. TPC / TPC1

TPC is described as a human-conducted multi-LLM research process.

The human operator:
- defines the problem;
- selects participating LLMs and roles;
- determines constraints and where drift is introduced;
- compares trajectories;
- decides what observations to retain;
- requests independent verification;
- determines when the experiment ends.

TPC treats drift as an experimental variable, not automatically as an error. It does not endorse uncontrolled hallucination.

Its rough process is:

\`\`\`text
Problem
  → Human Conductor
  → LLM / Specialist
  → Drift / Transformation
  → Another LLM / Specialist
  → Comparison / Convergence
  → Human Inspection
  → Snapshot / Research Data
\`\`\`

TPC is not documented as a fully autonomous agent. Human control is part of the experiment.

## 3. TPC incomplete frame and ≌

A recurring incomplete frame is:

\`\`\`text
x + ? ≌→ z
\`\`\`

The question mark represents unresolved difference, missing transformation, or exploratory space. The relation symbol \`≌\` is deliberately weaker than equality.

The constraint is important:
- do not fill the unknown merely to complete the expression;
- do not silently convert \`≌\` to \`=\`;
- retain alternative transformations;
- preserve the distinction between observation, hypothesis, and verification.

The Convergence Inference Template also uses:

\[
z_2 \overset{\≌}{\longrightarrow} D_0+x_1
\overset{\≌}{\longrightarrow} z_3
\]

It defines a route through an intermediate state; the expression is a reasoning scaffold, not a demonstrated mathematical law.

## 4. T2 — Problem-Mediated Exploration Protocol

T2's documented baseline sequence is:

\`\`\`text
INPUT
→ MATERIAL
→ SCALE
→ DRIFT
→ ≌C
→ HYPOTHESIS
→ DIFFUSION
→ CONVERGENCE
\`\`\`

T2 changes the input from something that should immediately produce an answer into something that can itself be transformed and explored.

### Material

Material is an intermediate representation derived from the problem. It may contain entities, variables, relations, constraints, invariants, differences, and unknowns.

The schema distinguishes material origin/state, including:
- M_input;
- M_external;
- M_derived;
- M_emergent;
- M_residual.

These labels do not guarantee truth or usefulness.

### Scale and Drift

Scale changes representation, granularity, or viewpoint.

Drift deliberately changes the exploration trajectory. It is not defined as arbitrary randomness; the protocol asks what changed, what remained, and what structure became visible.

### Structural correspondence (≌C)

≌C explores whether different Materials have a transferable or comparable structure without claiming identity.

The schema tracks preserved, transferable, transformed, incompatible, residual, emergent, and justification fields.

### Hypothesis, Diffusion, Convergence

T2 preserves multiple hypotheses, expands alternative branches, then contracts or organizes candidates using explicit criteria.

Convergence does not necessarily mean selecting one final answer. Residual and uncertainty may remain.

### Status boundary

T2 describes itself as an LLM-executable protocol / research prototype spanning prompt, protocol, pseudo-MAS, code, and specification. It is not evidence of a standalone autonomous MAS or an intrinsically more intelligent base model.

The T2 README explicitly says the available experiments do not establish general performance improvement over ordinary prompting.

## 5. T3 — Asymmetric Mirror Toybox

T3 shifts the emphasis from how to explore toward how to inspect what exploration and transformation did.

Its intended role is to make visible:
- intermediate states;
- representation changes;
- information preserved or lost;
- asymmetric correspondences;
- differences and non-correspondences;
- failures and unknowns.

Four central operations / concepts are:

- **Pull Point:** retrieve an arbitrary intermediate state or its features.
- **Drip:** perform staged transformation or reduction while recording what is preserved, lost, altered, introduced, or unknown.
- **Mirror:** place different Materials / representations side by side for comparison without assuming symmetry or equivalence.
- **Trace:** preserve operations, intermediate states, differences, failures, and unresolved items.

T3 uses Collatz as a test Material, not as a claim that the Collatz conjecture has been proved or disproved.

## 6. Conceptual shift across the line

| Layer | Primary question |
|---|---|
| TPC | What happens when heterogeneous LLMs explore with controlled drift? |
| T2 | What happens when the problem itself becomes transformable Material? |
| T3 | What can be observed and preserved about the transformations and their failures? |

This is a plausible research progression supported by the documents, but it should not be treated as proof of a formal version succession.

## 7. Important limitations

- A protocol can be followed by a model without being a deterministic software engine.
- A prompt asking for “15% drift” does not prove 15% was measured.
- A generated analogy is not a verified structural correspondence.
- A convergence label needs an explicit comparison basis.
- A trace of intermediate text is not access to hidden model reasoning.
- Collatz visualization or feature correspondence is not a mathematical proof.

## 8. Potential relevance beyond CHIMERA

The strongest reusable ideas are process traceability, provenance, explicit unknown states, human-controlled commitment, modular analyzers, and separating exploration from verification. Their possible use in LUMA is addressed separately; none is imported automatically.
