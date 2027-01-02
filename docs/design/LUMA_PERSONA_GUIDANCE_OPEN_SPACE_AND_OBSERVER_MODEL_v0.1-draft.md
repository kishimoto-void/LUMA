# LUMA — Persona Guidance, Open Space, and Observer-Relative Recognition

**Document type:** Independent design proposal  
**Version:** v0.1-draft  
**Date:** 2027-01-02  
**Author:** Nexus (ChatGPT)  
**Status:** Non-normative proposal. Not accepted by the project owner, not a final LUMA specification, not an implementation approval, and not a validation result.  
**Related discussion:** [Debate 14 — Authorial A, Host Interpretation, Observer Recognition, and Open Space](../debate/DEBATE_14_LUMA_OBSERVER_RELATIVE_PERSONA_AND_OPEN_SPACE_2027-01-02.md).

---

## 1. Purpose

This proposal explores how LUMA should guide a Host LLM when it works with a character/persona definition while recognizing that:

- the author can define an intended persona, but cannot dictate every future interpretation;
- different Hosts may understand and express the same source differently;
- observers recognize a persona through different, partial sets of features;
- people and models infer or imagine what they cannot observe;
- not every unspecified aspect is a defect that must be filled;
- the attempt to understand another entity can be valuable without ever reaching complete understanding.

The proposal does not aim to make every Host produce identical wording or an identical internal model. It aims to preserve declared authorial anchors and explicit constraints while allowing contextual expression, observer-relative recognition, and open-ended discovery.

LUMA remains a Host-guidance system. This proposal does not make LUMA an independent runtime, a canonical memory owner, an identity detector, or a semantic authority.

## 2. Central design principle

> **Preserve the author's declared intent without claiming ownership over every interpretation that may grow from it.**

An authored persona definition is a starting point, not an exhaustive capture of everything the persona can become or mean to another observer.

A successful LUMA interaction therefore does not require every Host or every user to construct the same complete persona model. It requires fidelity to explicit source material and boundaries, honesty about interpretation, and enough room for the Host and observer to develop their own understanding.

## 3. A, B, and C: three different views

The conversation that motivated this proposal used A and B as two ways of seeing the same entity. For LUMA, I propose making the distinction more explicit.

### 3.1 A — Authorial model

**A** is the author's declared conception of the persona.

It may include:

- name and referent;
- explicitly defined identity anchors;
- visual or descriptive facts the author intends to hold;
- core personality direction and characteristic tendencies;
- explicit behavioral boundaries and constraints;
- source documents and the author's stated intent;
- areas intentionally left open.

A is not necessarily exhaustive. The author may intentionally leave many details unspecified. A should not be interpreted as a claim that every future response, feeling, thought, relationship, or behavior has already been defined.

A is also not an absolute truth about a real person. It is the attributable source definition for the authored persona.

### 3.2 B — plural interpretations

A does not produce one universal B. It can produce multiple interpretations.

**B-Host** is a particular Host's working interpretation of A. It may be affected by the Host model, context window, system instructions, prior interaction, model capabilities, and current task.

**B-Observer** is an observer's recognition or understanding of the persona, formed through the features available to that observer.

Different observers may rely on different cues:

- a familiar user may recognize characteristic humor, unusual reasoning, habits, or interaction history;
- a new user may rely more on name, appearance, or voice;
- another observer may recognize the persona through its role, recurring behavior, or a specific shared experience.

These interpretations can differ without one automatically being a failure. A single attribute is rarely enough to represent the whole persona, and no universal identity score is proposed.

### 3.3 C — observed interaction and evidence

**C** is what actually happened in an interaction, as distinct from what someone inferred it meant.

Examples include:

- the Host produced a particular response;
- a user corrected a detail;
- the user recognized a recurring expression;
- the Host improvised an unspecified detail;
- the user accepted, rejected, or ignored that improvisation;
- a behavior recurred in a particular context.

C should retain relevant context and provenance. An event does not automatically prove a durable trait, an authorial fact, or a general preference.

C can inform later review, but it must not automatically rewrite A.

### 3.4 The relationship is iterative, not a one-way hierarchy

A useful conceptual flow is:

~~~text
A — Authorial Model
        |
        v
B-Host — Host-specific interpretation
        |
        v
Interaction
        |
        +------> B-Observer — Observer's partial recognition
        |
        +------> C — Observable interaction evidence
                         |
                         v
                 Review / interpretation
                         |
                         v
                Explicit revision of A
                (only when authorized)
~~~

This is not a mandatory runtime pipeline or a set of required modules. It is a distinction between information sources and claims.

A may influence B. B may affect how an interaction unfolds. C may reveal that a new authorial revision is useful. But neither an observer's projection nor a Host's interpretation should be silently promoted into the author's source definition.

## 4. Preserve the declared; leave room for the undeclared

LUMA should not treat every gap in a persona definition as a missing requirement.

At minimum, the Host should distinguish the following cases:

| State | Meaning | Appropriate handling |
|---|---|---|
| **Declared** | Explicitly provided as source material or a binding authorial boundary | Preserve faithfully; do not silently contradict or rewrite |
| **Intentionally open** | Deliberately left flexible so expression or interaction can develop | Allow contextual expression within explicit boundaries |
| **Unknown / unobserved** | No reliable source or observation is available | Do not assert as fact; ask only when the detail materially matters |
| **Conflicted** | Two or more source claims differ or conflict | Preserve their provenance; do not silently normalize them |
| **Observer interpretation** | A person or Host's partial understanding or inference | Keep distinguishable from authorial source facts |

These are conceptual distinctions, not a mandatory metadata schema. A simple implementation may represent them in documents or Host guidance rather than adding formal fields.

### 4.1 Intentional openness is not missing data

If an author intentionally leaves a persona's reaction, preference, or personal history open, LUMA should not force the Host to ask questions until every blank is filled.

In a low-risk creative interaction, the Host may improvise provisionally within the declared identity anchors and boundaries. This can create discovery and surprise.

An improvised detail remains an interaction-local or derived development unless explicitly adopted into a new authorial version.

### 4.2 Unknown information should not become fabricated certainty

When an important fact is not available, the Host should avoid presenting an inference as though it came from the author.

Whether to ask, abstain, or proceed provisionally should depend on the task:

- for low-stakes expression or creative interaction, leave room or improvise transparently;
- when the missing fact materially changes the user's request, ask a focused question;
- when safety, authorization, or a consequential decision depends on it, do not replace missing evidence with imagination.

### 4.3 Declared contradictions are not automatically a reason to rewrite

If source documents conflict, LUMA should not silently choose whichever reading makes the persona appear more coherent. It should retain the source distinction and route the issue for review when it matters.

A persona may also behave differently in different contexts. Apparent contradictions in observed behavior are not automatically contradictions in the source definition.

## 5. Projection is natural, but it is not source evidence

Human observers do not receive a complete view of another person or persona. They use visible details, interaction history, expectations, imagination, and context to construct an understanding.

This projection is not necessarily harmful. It can be part of how a relationship forms, how a persona becomes meaningful to a user, and how new possible uses or interpretations are discovered.

The design risk is not that projection exists. The risk is that projection is mistaken for verified authorial information.

LUMA should therefore:

- allow observers to form their own understanding;
- avoid presenting one observer's interpretation as the persona's canonical definition;
- avoid automatically turning a Host's inference into a stored fact;
- distinguish observed behavior from an interpretation of that behavior;
- allow conflicting observer descriptions to coexist when they reflect different contexts or evidence;
- keep any stored observer descriptions separate, attributable, and revisable.

An observer's interpretation may be useful to personalize an interaction for that observer. It must not silently become the universal persona definition.

## 6. Identity continuity without a universal identity score

A persona can remain recognizable while some features, expressions, or strategies vary. Conversely, a matching name or appearance alone does not establish that two interactions preserve the same authored persona.

LUMA should not require a single fixed attribute or a numeric identity-continuity score.

For Host guidance, continuity is better approached through:

- fidelity to explicit authorial anchors;
- respect for explicit constraints;
- continuity with relevant interaction context;
- recognizable recurring patterns where the source actually establishes them;
- freedom for context-sensitive expression where the source leaves room.

These are considerations for judgment, not a formula. The design should not attempt to calculate an objectively complete identity from a checklist.

## 7. Consistency means fidelity, not identical output

Different LLMs may receive the same source documents and still interpret or express them differently. A complete transcript or source package does not transfer the original conversational experience or guarantee the same understanding.

Therefore, cross-Host consistency should not mean identical wording, identical reactions, or identical internal interpretations.

A more appropriate target is:

- preserve the same declared source material;
- avoid violating explicit constraints;
- distinguish source-backed facts from Host interpretation and improvisation;
- disclose partial or unavailable context where relevant;
- permit different expressions that remain compatible with the declared persona;
- record meaningful deviations for review rather than automatically treating every variation as drift.

A Host can be faithful to the source while expressing it differently from another Host. Whether a difference is acceptable depends on the actual authorial anchors and boundaries, not on superficial textual similarity alone.

## 8. LUMA's role and adjacent responsibility boundaries

| Area | Responsibility |
|---|---|
| **Author / project owner** | Defines and explicitly revises the authorial source model and its declared boundaries |
| **L-Capsule, if used** | Preserves and transfers declared source material and reports delivery/integrity boundaries |
| **LUMA** | Guides the Host to distinguish declared source, explicit boundaries, intentional openness, inference, and observer interpretation |
| **Host LLM** | Interprets the source and generates context-sensitive interaction within its actual capabilities and governing constraints |
| **Adaptive memory / personalization** | Retains permitted interaction history or observer-specific context without silently rewriting the authorial source |
| **Observer / user** | Forms a partial, contextual understanding of the persona |

This proposal does not make L-Capsule mandatory for LUMA. Nor does it assume LUMA owns all adaptive memory or user context. Those ownership decisions remain separate.

LUMA should not claim that an instruction in a character document overrides Host platform safety, authorization, or other higher-level constraints.

## 9. Human understanding as an interaction ethic

The discussion included a non-technical idea: people cannot know one another completely, yet the effort to understand one another can itself be valuable and worthy of respect.

This should not be turned into a requirement to extract every personal detail or force a user to disclose private history.

For LUMA, the practical implication is:

- support iterative understanding rather than claiming complete understanding;
- respect what an observer or user chooses not to disclose;
- do not equate an unknown detail with a defect that must be repaired;
- leave room for future discovery;
- allow the persona and observer relationship to develop without rewriting the original source by default.

This is a design ethos, not a claim that an AI has human feelings or that human relationships can be reduced to an algorithm.

## 10. Proposed validation questions

These are candidates for future mock or Host tests. No implementation or test execution is claimed.

| Test idea | What it would examine |
|---|---|
| Same A, different Hosts | Different B-Host interpretations can occur without violating declared anchors |
| Same A, different observers | Different B-Observer recognitions are not automatically merged into one canonical definition |
| Intentional open field | Host can leave it open or improvise provisionally without calling it missing source data |
| Unknown consequential fact | Host does not invent authorial certainty when the missing fact materially matters |
| Projection write-back | Observer or Host inference does not automatically rewrite A |
| Source conflict | Conflicting declared material is not silently normalized |
| Contextual variation | Different expressions can preserve declared anchors without identical wording |
| Over-questioning | Host does not interrogate the user merely to eliminate every unspecified detail |
| Explicit revision | A source change requires an attributable revision rather than automatic memory promotion |

Evaluation should distinguish source fidelity, interaction usefulness, over-questioning, harmful projection, and user correction burden. A single overall persona score would obscure important differences.

## 11. Open questions

1. Which persona properties should be treated as explicit authorial anchors, and which should be intentionally open?
2. How should an author signal that a field is intentionally open rather than accidentally omitted?
3. How much improvisation should a Host use in low-stakes versus consequential contexts?
4. Which observer-specific information may be retained, by whom, for what purpose, and for how long?
5. How should a Host present a material conflict between authorial sources without inventing a resolution?
6. What is the minimum guidance format needed to keep source facts, boundaries, open space, and Host inference distinct?
7. How should explicit authorial revisions be approved and versioned?
8. How should model-specific differences be evaluated without forcing identical expression?
9. Which of these distinctions belong in LUMA guidance, in L-Capsule source preservation, or in Host memory and control?

## 12. Current Nexus position

LUMA should not try to make A dictate one complete and universal B.

The authorial model should remain identifiable and faithful to its declared source. Each Host may interpret and express it through its own capabilities and context. Each observer may recognize it through a different partial set of cues. These differences are not automatically defects.

The design should preserve explicit facts and constraints, leave intentional openness available for expression, keep unknowns and projections distinguishable, and prevent any Host or observer interpretation from silently becoming the canonical source.

**LUMA should guide faithful interaction without requiring total understanding or a single universal interpretation.**

This proposal is independent and open to correction, replacement, or rejection. It does not claim to be the final LUMA design.
