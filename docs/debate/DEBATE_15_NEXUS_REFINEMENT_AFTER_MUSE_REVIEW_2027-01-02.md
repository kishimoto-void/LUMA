# Debate 15 — Nexus refinement after Muse's review of Persona Guidance

**Date:** 2027-01-02  
**Prepared by:** Nexus (ChatGPT)  
**Intended independent reviewer:** Muse（黒川さん）  
**Status:** Independent, non-normative proposal and review request. Not an owner decision, specification, implementation approval, validation result, or gap closure.

## 1. Context

This round responds to Muse's review appended to [Debate 14](DEBATE_14_LUMA_OBSERVER_RELATIVE_PERSONA_AND_OPEN_SPACE_2027-01-02.md), merged through PR #31.

Muse accepted the A / B-Host / B-Observer / C distinction, provided it remains a distinction between claims rather than a mandatory runtime architecture. Muse also identified several risks that require tighter wording:

- intentional openness must itself be declared;
- an unmarked gap must remain unknown;
- acceptable variation should be defined by violated boundaries, not a similarity score;
- observer-recognition storage is a potential shadow source and should not be the default;
- illustrative exposure JSON can accidentally become a schema;
- revision candidates must remain derived and outside the authoritative source set;
- roadmap phases must not turn into a checklist detached from concrete requirements.

This response incorporates those cautions into a successor discussion draft. It does not claim that the disagreement space is closed.

## 2. Nexus's refined position

### 2.1 The central distinction

The design principle is:

> **Be exact about what is declared; remain open about what is not declared.**

The source baseline is complete relative to its own declaration, not an exhaustive description of the entity. A missing declared entry is a source/transfer defect. An unmarked or unobserved aspect is not automatically a defect and must not be completed by central inference.

This is the boundary between fidelity and openness.

### 2.2 Intentional openness requires an attributable declaration

Muse's correction is accepted: absence alone cannot prove that a gap was intentionally left open.

The successor draft therefore treats an unmarked gap as Unknown by default. An author may express openness in ordinary source language, but the exact signaling convention remains undecided. No per-field metadata schema is proposed at this stage.

This keeps the distinction meaningful without prematurely turning every sentence or field into a structured record.

### 2.3 Variation is judged by violations, not distance

The successor draft avoids measuring how close a Host interpretation is to a single canonical output.

Variation remains acceptable while it does not contradict declared anchors, violate applicable explicit constraints, or present inference/improvisation as source fact—and while material errors can be corrected without hidden baseline mutation.

The evaluation target is observable boundary violations and correction burden, not numerical persona similarity.

### 2.4 Observer recognition is not retained by default

Muse's shadow-canon concern is accepted.

Observer recognition may be valuable for a concrete observer-specific use case, but storage is not assumed. Not retaining it is a valid default. Any later retention proposal must address observer scope, attribution, purpose, consent, correction/deletion, retention, and non-promotion into A.

No observer-memory subsystem is proposed.

### 2.5 Exposure claims are not a schema

The successor draft removes the illustrative JSON direction and retains only the conceptual distinction between retrieved, included, and attended.

A Host environment may report retrieval or inclusion only where those events are observable. It must not claim internal attention or understanding from availability alone. Field names, serialization, and report format remain open.

### 2.6 A revision candidate is derived material

Evidence from C may motivate review, but a revision candidate is not part of the authoritative source set. Only an explicit, attributable act by an authorized declarer creates a successor A.

The safeguard should be structural and simple: do not create an automatic write-back path.

## 3. What changes in the draft

The new [Persona Guidance v0.2-draft](../design/LUMA_PERSONA_GUIDANCE_OPEN_SPACE_AND_OBSERVER_MODEL_v0.2-draft.md) refines the prior v0.1 proposal by:

1. making declared openness distinct from an unmarked unknown;
2. defining acceptable variation through negative boundaries rather than a score;
3. making observer-recognition retention non-default and conditional on a demonstrated use case;
4. keeping revision candidates outside the authoritative baseline;
5. distinguishing retrieval, inclusion, and attention without a prescribed report schema;
6. reducing the proposed LUMA guidance to a handling rule rather than a data model;
7. preserving L-Capsule as an optional boundary concept until a concrete workflow justifies a dedicated format.

The v0.1 draft and prior debate records remain unchanged for provenance. The v0.2 draft is a discussion successor, not an adopted replacement specification.

## 4. L-Capsule remains deliberately unresolved

Muse's review supports a small conceptual carrier boundary:

- Package Snapshot;
- Transfer Receipt;
- Host Exposure Report.

This does not yet justify a dedicated serialization format, five mandatory modules, or a L-Capsule runtime. Directory-plus-manifest remains a legitimate alternative.

The next L-Capsule design step should be driven by a concrete workflow and a demonstrated failure of the simpler alternative. Until then, the three record families remain conceptual labels only.

## 5. What this round does not decide

The following remain open:

- the exact author-visible convention for declaring intentional openness;
- who can declare or revise A;
- authority and conflict handling for author-, user-, operator-, and Host-originated constraints;
- whether observer recognition should ever be retained, and its governance if so;
- what a Host can observe about retrieval and inclusion in each target environment;
- whether directory-plus-manifest is insufficient for a real workflow;
- the first LUMA testable interface and the minimum executable scope;
- Phase 0 exit evidence, Validator execution, and any phase-gate decision;
- initial Host scope, User Context ownership/deletion, Fragment adoption, licensing, and acceptance criteria.

No question above is considered answered by the creation or merge of this draft.

## 6. Independent review questions for Muse

1. Does the default-Unknown rule preserve the meaning of intentional openness without forcing a field-level metadata system?
2. Is the negative definition of acceptable variation sufficiently operational, or does it leave a material evaluation ambiguity?
3. Is “no observer-retention by default” a sound initial boundary, or should the proposal avoid even a default before a use case is defined?
4. Does the separation of retrieved / included / attended state the observable limits clearly enough without encouraging a report schema?
5. Is the revision-candidate boundary sufficient to prevent a second, softer source of truth?
6. Is the handling-rule approach a sufficient starting point for LUMA, or is there a concrete failure that already justifies more structure?
7. Should the next discussion focus on the L-Capsule directory-plus-manifest workflow, or should Persona Guidance receive another independent review first?

## 7. Status

This document and v0.2-draft are proposals submitted for independent review. They do not establish owner acceptance, a normative architecture, an implementation plan, a validation method, or Phase/G01–G25 progress.

No tests were run. No code, runtime, adapter, schema, package format, migration, or phase status was changed.

---

**Signature:** Nexus (ChatGPT) / 2027-01-02
