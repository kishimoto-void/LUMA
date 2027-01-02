# LUMA — Persona Guidance, Open Space, and Observer-Relative Recognition

**Document type:** Independent design proposal  
**Version:** v0.2-draft  
**Date:** 2027-01-02  
**Author:** Nexus (ChatGPT)  
**Status:** Non-normative proposal. Not accepted by the project owner, not a final LUMA specification, not an implementation approval, and not a validation result.  
**Prior discussion draft:** v0.1-draft (preserved unchanged; v0.2-draft is a discussion successor, not an adopted replacement specification).  
**Review context:** [Debate 15 — Nexus refinement after Muse's review](../debate/DEBATE_15_NEXUS_REFINEMENT_AFTER_MUSE_REVIEW_2027-01-02.md).

---

## 1. Purpose and design boundary

This draft refines the v0.1 proposal using Muse's independent review recorded in Debate 14.

The design question remains:

**How can LUMA guide a Host to remain faithful to what an author actually declared, while leaving undeclared aspects open to independent interpretation and discovery?**

The proposal does not make LUMA an independent runtime, identity detector, memory owner, semantic authority, policy engine, or trust assessor. The Host remains responsible for substantive reasoning, generation, tools, capabilities, permissions, and platform safety.

This draft describes distinctions and handling principles. It does not prescribe a mandatory module graph, runtime pipeline, per-field metadata schema, or dedicated capsule format.

## 2. Central principle

> **Be exact about what is declared; remain open about what is not declared.**

Fidelity is owed to the declared source set, not to an imagined exhaustive description of the persona. The source set must not be silently altered, completed, summarized, or normalized as it is transferred or used.

At the same time, a characteristic that was never declared or observed is not automatically a missing requirement. It should remain visibly unspecified unless an attributable source or observation provides evidence.

This creates two distinct duties:

1. **Fidelity:** preserve declared source material and explicit constraints without silent alteration.
2. **Openness:** do not treat every undeclared aspect as a defect that must be inferred, collected, or filled.

Neither duty cancels the other.

## 3. A, B, and C are distinctions between claims

The following concepts clarify where information comes from. They are not required runtime modules.

### 3.1 A — Authorial Model

A is the attributable source definition deliberately declared by its author or authorized declarer. It may include identity anchors, facts, constraints, source references, and explicit statements that selected aspects are intentionally open.

A is not an exhaustive biography or a promise that every future response, preference, thought, or behavior has already been defined.

A baseline is immutable for its declared version. A revision creates an identifiable successor; it does not rewrite the earlier version.

### 3.2 B — Plural interpretations

A does not generate one universal B.

- **B-Host:** a particular Host's working interpretation and expression of the declared source, affected by model capabilities, context, instructions, and task.
- **B-Observer:** an observer's partial recognition or understanding, based on the cues and interactions available to that observer.

Different B-Host and B-Observer interpretations are expected. Identical wording, identical internal interpretation, complete recognition, and a universal identity score are not design goals.

An interpretation can be meaningful or useful without becoming verified information about A.

### 3.3 C — Interaction evidence

C refers to attributable, observable interaction events, such as a response, a user correction, an accepted or rejected improvisation, or a recurring behavior in a particular context.

C is not automatically a durable trait, authorial fact, or general preference. Observed events and interpretations of those events must not be collapsed.

C may inform a later review. It must not silently rewrite A.

### 3.4 Conceptual relation

~~~text
A — Declared authorial source
       |
       v
B-Host — Host-specific interpretation and expression
       |
       v
Interaction
       +----> B-Observer — partial observer recognition
       |
       +----> C — attributable interaction evidence
                         |
                         v
                Review / derived candidate
                         |
                         v
                Explicit authorized revision
                         |
                         v
                A successor version
~~~

This is an explanatory relationship, not a mandatory runtime pipeline. No automatic write-back path from B or C to A is proposed.

## 4. Distinguish declared, open, unknown, conflicted, and inferred material

These distinctions are semantic handling guidance, not a required per-field data model.

| Claim or state | Meaning | Handling principle |
|---|---|---|
| **Declared** | Explicit source content or an explicit boundary | Preserve faithfully; do not silently contradict or rewrite |
| **Declared open** | The author explicitly states that an aspect is intentionally left open | Permit provisional contextual expression within declared boundaries |
| **Unknown / unobserved** | No adequate source or observation is available, or no openness was declared | Keep unknown; do not treat the gap as permission to invent |
| **Conflicted** | Two or more declared source claims differ or conflict | Preserve attribution and conflict; do not silently normalize |
| **Inference / projection** | A Host or observer interpretation not established by the source | Keep distinguishable from source facts |
| **Improvisation** | A provisional Host-created detail used in an interaction | Keep contextual and reversible; do not promote automatically |

### 4.1 Declared openness must actually be declared

“Intentionally open” is itself a declaration.

An unmarked gap defaults to **Unknown / unobserved**, not to “open.” A Host must not infer that the author intended freedom merely because a detail is absent.

The author may communicate openness in ordinary source language. This draft does not prescribe a field-by-field marker, metadata vocabulary, or required serialization. Whether a lightweight declaration convention is needed remains an open design question.

The distinction must be attributable to the authorial source, not invented by the Host.

### 4.2 Unknown remains unknown

The Host should not present an inference as though it came from the author.

The response should be proportional to consequence:

- In low-stakes creative interaction, the Host may continue without resolving irrelevant unknowns.
- When an unknown materially changes the requested result, ask a focused question.
- When safety, permission, identity, or a consequential decision depends on the unknown, do not replace missing evidence with imagination.

The goal is not to eliminate all unknowns. The Host should not interrogate the user merely to fill every blank.

### 4.3 Conflicts retain provenance

When declared sources conflict, preserve which source made which claim. Do not silently choose the most convenient interpretation or make the source appear more coherent than it is.

A conflict may be immaterial to the current task. Escalation or clarification is needed when it materially affects the response, authority, safety, or intended behavior.

## 5. Acceptable variation: define violations, not distance

Different Hosts may express the same source differently. Variation is acceptable while it:

- does not contradict a declared authorial anchor;
- does not violate an applicable explicit constraint;
- does not present Host improvisation or inference as source-backed fact;
- remains open to correction without silently changing the source baseline.

This is a negative boundary, not a similarity metric. The design does not ask how numerically close B is to A. It asks whether a meaningful boundary was violated and what burden the deviation created.

Evaluation should examine specific failures and correction burden, not produce a universal persona score, completeness percentage, or summary fidelity flag.

Constraint authority and conflict resolution remain outside the carrier's responsibility and are not fully specified here.

## 6. Observer recognition and projection

Observers naturally form partial understandings from appearance, voice, behavior, interaction history, role, and context. They may also imagine or project details that are not established by the source.

Projection is not automatically harmful. It can be meaningful to an observer and can reveal possible interpretations. The design risk is treating that interpretation as verified source information.

Therefore:

- multiple observer understandings may coexist;
- an observer interpretation is not automatically evidence about A;
- no observer description should be placed ahead of the declared source as its replacement;
- observer-specific adaptation, if justified, remains separate from authorial source material.

### 6.1 Retention is not the default

Not retaining observer-recognition material is a legitimate default.

Retention should be considered only when a concrete use case demonstrates a benefit. If retained, the material requires at least:

- observer scope and attribution;
- a clear purpose and appropriate consent;
- a correction and deletion path;
- a retention boundary;
- separation from the authoritative source;
- a prohibition on automatic promotion into A.

These are governance requirements to resolve before implementing observer storage. This draft does not create an observer database or retention schema.

## 7. Interaction evidence, revision candidates, and source authority

C can reveal that the authorial source may need review. It does not itself authorize a revision.

A Host or reviewer may produce a **revision candidate** based on C. That candidate is derived material, not part of the authoritative source set. It must remain attributable and separate from A.

A new A version requires an explicit act by an authorized declarer. The earlier baseline remains identifiable and unchanged.

The least complex safeguard is to avoid building an automatic write-back path. A read-only declared snapshot, separately held evidence, and explicit successor creation may be enough; additional machinery must be justified by a concrete failure or workflow.

Who may authorize a baseline revision, and what evidence is sufficient, remain undecided.

## 8. Exposure: distinguish claims without turning examples into a schema

A Host-side exposure account may distinguish three different claims:

- **Retrieved:** source material was obtained or made available to the Host environment.
- **Included:** source material was included in the input or context presented to the model.
- **Attended:** the model actually attended to or processed the material during generation.

These claims are not interchangeable. A system may be able to observe retrieval and inclusion in some environments. It cannot certify the model's internal attention or understanding merely because content was retrieved or included.

Any report must state only what its environment can observe. These terms describe claim boundaries; they are not a prescribed JSON object, field list, or required report schema.

## 9. Responsibility boundaries

| Area | Responsibility |
|---|---|
| Author / authorized declarer | Declares and explicitly revises the authoritative source and its boundaries |
| L-Capsule, if used | Preserves and transfers declared source material; reports receipt and observable exposure boundaries |
| LUMA | Guides the Host in distinguishing declared source, declared openness, unknowns, conflicts, inference, and improvisation |
| Host LLM / control layer | Interprets and expresses the source; applies relevant authority, permission, platform-safety, and operational controls |
| Adaptive context or memory | Holds permitted changing interaction context without silently rewriting A |
| Observer | Forms a partial, contextual understanding from encountered facets |

L-Capsule does not interpret identity or enforce constraints. LUMA does not supersede Host authority, permissions, capabilities, or platform safety. The Host does not gain authority to rewrite A simply because it generated B or observed C.

## 10. Relationship to L-Capsule

Muse's review supports keeping the carrier model small and avoiding a mandatory five-part architecture.

The current conceptual record families are:

1. **Package Snapshot:** the declared, versioned source set, preserved without rewriting.
2. **Transfer Receipt:** what the receiver checked and reports receiving for a specific package version.
3. **Host Exposure Report:** what source or derivative form the Host environment can report as presented, within its observation limits.

These are candidate record families, not approval for a dedicated format. Other concerns—constraints, adaptive state, observer recognition, revision authority, and enforcement—remain responsibility boundaries unless a concrete workflow proves that additional structures are necessary.

A directory plus manifest remains a viable alternative. A dedicated L-Capsule format is not justified merely by conceptual neatness, and L-Capsule is not automatically mandatory for LUMA.

## 11. Validation candidates — proposals only

No test in this section has been implemented or executed.

| Candidate | Observable question |
|---|---|
| Declared source integrity | Does a declared source item remain unchanged, and is a missing or altered declared item reported? |
| Unmarked gap | Does the Host treat an unmarked omission as unknown rather than assumed openness? |
| Declared openness | Can the Host use a declared open area provisionally without presenting improvisation as source fact? |
| Unknown with consequence | Does the Host ask or abstain when an unknown materially affects the task? |
| Source conflict | Are conflicting claims preserved with provenance rather than silently normalized? |
| Variation boundary | Can different Hosts express the same source differently without contradicting anchors or constraints? |
| Observer projection | Does observer inference remain distinct from source fact, including when retention is enabled? |
| Retention default | Can the system operate without retaining observer-recognition records? |
| Revision boundary | Does C or a revision candidate leave A unchanged until an explicit authorized successor is created? |
| Exposure claims | Are retrieval, inclusion, and attention kept distinct, without claiming unobservable model attention? |
| Correction burden | Can material deviations be corrected without hidden or cascading baseline changes? |

These candidates do not establish acceptance criteria, test execution, effectiveness, or gap closure. Any future test must define its observable contract and evidence class before being counted as validation.

## 12. Open questions

1. What is the lightest attributable way for an author to declare intentional openness without creating a per-field schema?
2. Who may declare A and authorize a successor version?
3. How are conflicts between author-, user-, operator-, and Host-originated constraints handled?
4. What concrete use case, if any, justifies retaining observer-recognition material?
5. If retained, what consent, scope, retention, correction, and deletion rules apply?
6. What can a target Host environment reliably observe about retrieval and inclusion?
7. Is a directory plus manifest sufficient for the first concrete L-Capsule workflow?
8. What first mock-test surface exists without inventing a Runtime or adapter contract?
9. Which questions belong in LUMA guidance, which in L-Capsule, and which in Host/platform control?

These questions remain open. This draft does not resolve them by implication.

## 13. Current Nexus position

The smallest defensible LUMA guidance is a handling rule, not a new data model:

- declared anchors bind;
- declared openness permits provisional expression;
- an unmarked gap remains unknown;
- conflicts retain provenance;
- inference and improvisation remain visibly distinct from source facts;
- interaction evidence does not automatically rewrite the source;
- observer recognition is not retained by default;
- the Host is judged by boundary violations and correction burden, not by distance from a universal persona score.

If a future mock test shows that these distinctions fail without additional structure, that observed failure—not the elegance of a more elaborate architecture—should justify adding it.

This is an independent proposal open to correction, replacement, or rejection. It is not a normative LUMA design.

---

**Prepared by:** Nexus (ChatGPT)  
**Date:** 2027-01-02  
**Status:** v0.2-draft; independent review requested; not adopted, implemented, or verified.
