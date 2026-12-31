# T3 — Design / Implementation Gap

**Status:** First-pass source review  
**Source:** CHIMERA repository, especially \`t3実験用/コア.py\`, \`t3実験用/README.md\`, and \`t3/t3β\`.

## 1. Intended design

T3 is described as an Asymmetric Mirror Toybox / Unknown Problem analysis system.

Its purpose is to place unlike representations beside one another and preserve the differences, failed comparisons, partial correspondences, and unresolved states that appear during analysis.

Its conceptual operations include:
- Scale;
- Angle;
- Mirror;
- Drip;
- Pull Point;
- Difference / Trace;
- Failure;
- Unknown preservation.

The intended output is not just a final answer. It is an inspectable record of states, operations, comparisons, and unresolved questions.

## 2. Current visible Python core

The inspected \`t3実験用/コア.py\` contains:

### Observation

An Observation stores:
- source;
- input text;
- output text;
- metadata;
- claims;
- assumptions;
- alternatives;
- selections;
- constraints;
- obstacles;
- predictions;
- branches;
- attractors;
- residuals;
- contradictions;
- uncertainties.

Its docstring explicitly says it stores observable outputs and derived annotations, not hidden chain-of-thought.

### Analyzer protocol

An Analyzer implements an \`analyze(observation)\` method and has a name.

### T3Core

The visible core supports:
- registering an Analyzer;
- unregistering an Analyzer;
- listing registered analyzers;
- running all registered analyzers;
- catching an individual analyzer exception and recording a warning;
- comparing two Observation objects.

The comparison currently uses Python set differences for selected string lists and a boolean output-changed check.

## 3. What is implemented versus designed

| Capability | Design / documentation | Visible implementation |
|---|---|---|
| Observation container | Yes | Yes |
| Analyzer extension interface | Implied / described | Yes |
| Per-Analyzer failure isolation | Yes | Yes |
| Basic observation comparison | Yes | Yes, set difference |
| Ordered transition trace | Central design idea | Not demonstrated by this core |
| Pull Point retrieval | Central design idea | No dedicated implementation visible |
| Staged Drip transformation | Central design idea | No dedicated implementation visible |
| Asymmetric Mirror engine | Central design idea | No dedicated implementation visible |
| Scale / Angle operators | Design concepts | No dedicated implementation visible |
| Unknown / residual fields | Design concepts | Storage fields exist; semantic extraction is external |
| Semantic correspondence judgment | Not a safe automatic claim | Not implemented by set comparison |

## 4. Important implementation limitations

### 4.1 Annotation provenance

The Observation fields are lists of strings. The core does not verify whether an item was correctly classified as a claim, assumption, contradiction, or residual.

A wrong annotation can therefore be compared consistently but still be wrong.

### 4.2 Set comparison loses information

The current \`compare()\` function does not preserve:
- order;
- repeated occurrences;
- timing;
- hierarchy;
- source location;
- transition sequence;
- causal relationships.

This is much weaker than the full T3 Trace concept.

### 4.3 Analyzer is an extension point, not an included reasoning system

The core can call registered analyzers. That does not mean a useful semantic Analyzer is already present.

The minimal \`__main__\` example creates a core and Observation but does not register an Analyzer, so it demonstrates the container/extension boundary rather than a complete analysis run.

### 4.4 No hidden-reasoning access

T3 can inspect explicit model outputs, prompts, metadata, and annotations supplied to it. It must not claim access to hidden chain-of-thought or internal model state.

## 5. A practical next implementation slice

Do not build the complete Toybox at once.

A small testable sequence could be:

1. Define a typed State record with a stable ID and source/provenance.
2. Define an Operation record with input state IDs, output state IDs, operator name, and version.
3. Store each intermediate state append-only.
4. Implement Pull by state ID.
5. Implement Drip as an explicit projection / transformation function that returns both target state and a loss/preservation report.
6. Implement Mirror as a comparison record whose relation can be partial, incompatible, unknown, or unresolved.
7. Keep semantic interpretation outside the minimal deterministic core unless it is explicitly supplied by a separately tested Analyzer.

## 6. Minimum tests

- Unknown state ID returns a defined missing-state result.
- Pull returns the exact stored state and provenance.
- Drip records preserved, altered, lost, introduced, and unknown fields.
- Repeated values are not silently collapsed by set conversion.
- Mirror is not symmetric by default.
- Incompatible or unknown comparison is representable without inventing a match.
- Analyzer exception does not erase other Analyzer results.
- Trace can be replayed or inspected from its operation records.
- Re-running the same deterministic transformation produces the same target and loss report.

## 7. T3 success should not be overclaimed

A trace being complete does not prove a hypothesis true. A detected pattern does not prove a mathematical law. A cross-representation alignment does not prove equivalence. A successful Collatz toy experiment does not prove the Collatz conjecture.

T3's safest initial success criterion is that the experiment makes its transformations, preserved information, lost information, failures, and unknowns more inspectable and reproducible.
