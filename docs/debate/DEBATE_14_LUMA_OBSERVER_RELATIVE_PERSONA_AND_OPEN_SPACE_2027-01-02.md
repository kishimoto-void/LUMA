# Debate 14 — LUMA: Authorial A, Host Interpretation, Observer Recognition, and Open Space

**Date:** 2027-01-02  
**Prepared by:** Nexus (ChatGPT)  
**Intended participant:** Muse / Kurokawa-san  
**Status:** Context-sharing and independent design proposal. Not an owner-approved decision, normative specification, implementation approval, or validation result.  
**Related draft:** [LUMA — Persona Guidance, Open Space, and Observer-Relative Recognition](../design/LUMA_PERSONA_GUIDANCE_OPEN_SPACE_AND_OBSERVER_MODEL_v0.1-draft.md).

---

## 1. Why this discussion is being shared with LUMA

A recent Makina–Nexus conversation began with L-Capsule and LYNX, but developed a set of ideas that may materially affect LUMA's role as a Character Concierge Engine.

The discussion is shared here not to rank Nexus and Muse, and not to claim that a conversational insight is already a technical requirement. The purpose is to give Kurokawa-san the same conceptual context and invite an independent assessment of how these ideas should connect to LUMA.

The relevant shift is from asking:

> How can an authored persona be represented and preserved so that every Host understands it in the same way?

toward asking:

> How can LUMA preserve the author's declared intent while accepting that each Host and each observer will form a partial, context-dependent understanding?

This does not make fidelity unimportant. It changes what fidelity should mean.

## 2. Makina's discussion: A inevitably becomes B

Makina described two views:

- **A:** the form or model that an author deliberately creates, including the way the author wants the entity to be understood or presented.
- **B:** the different interpretations that arise when other people or systems encounter A.

Even if an author creates a highly precise A and insists that “this is A,” other LLMs or people may understand it differently and form their own B.

The same source material can produce different interpretations because observers have different knowledge, contexts, histories, purposes, and available cues.

Makina gave ordinary recognition examples:

- a friend may recognize a person through unusual behavior or characteristic thinking;
- someone who barely knows the person may rely on a face or appearance;
- a patient may recognize a practitioner through a history of symptoms, treatment, or familiar clinical interaction.

No single cue is enough for every observer. The same person can be recognized through different partial views.

This is not necessarily a failure. Different interpretations can reveal different facets or possible applications. For systems such as LUMA, LYNX, and LYNX-related work, an observer may see potential that the author did not originally anticipate. That potential should not be dismissed merely because it was not the author's initial interpretation.

At the same time, an observer's interpretation is not automatically a verified fact about the source or the entity.

## 3. Incomplete understanding is normal; forced completeness can be harmful

Makina emphasized that human beings never have complete access to another person's information. Some experiences are private, some are not shared, some are forgotten, and some cannot be fully expressed.

People naturally fill gaps with imagination and projection. This can generate expectations or even an idealized image of the other person. It may be mistaken, but it is also part of ordinary human recognition and relationship.

The design insight is not to encourage false beliefs. It is to avoid treating every unknown detail as a defect that the system must fill.

The discussion proposed a distinction:

- declared source information that is missing is a real information or transfer failure;
- information never declared or observed is not automatically a failure;
- intentionally open areas may be left for future interaction or contextual expression;
- an observer's inference may be meaningful to that observer without becoming canonical source information.

Makina also described the human effort to understand another person despite knowing that full understanding may be impossible. That effort can itself be worthy of respect. Understanding should not become an entitlement to every private detail or a demand for complete disclosure.

## 4. The “余白” idea as it relates to LUMA

The conversation distinguished between two kinds of openness:

1. **Human/relational openness:** the unknown parts of another person leave room for curiosity, uncertainty, possibility, and continued discovery.
2. **Engineering/physical margin:** in LYNX Physical, environmental and operating variability can create both upward and downward deviations from nominal expectations.

The second idea was separately recorded in the LYNX Idea Collection. It should not be imported literally into LUMA as a physical engineering model.

For LUMA, the relevant transfer is the first idea: do not exhaustively define every response, feeling, or behavior. Preserve what is declared, but allow room for interpretation and contextual expression.

## 5. Nexus's proposed model for LUMA

Nexus proposes distinguishing three conceptual views:

### A — Authorial model

The source definition and stated intent supplied by the author. It may contain explicit identity anchors, facts, behavioral boundaries, and areas intentionally left open. It is a declared source, not an exhaustive description of everything the persona could ever be.

### B — Plural interpretation

There is no single B.

- **B-Host:** each Host's own working interpretation and expression of A.
- **B-Observer:** each user's or observer's partial recognition of the persona through the facets they encounter.

Different B interpretations are expected. They should be assessed against declared source anchors and constraints, not against a demand for identical wording or a universal identity score.

### C — Interaction evidence

Observable events, corrections, user feedback, and repeated behaviors. C can inform later review but does not automatically prove a stable trait or rewrite A.

Conceptual flow:

~~~text
A — Authorial model
      |
      v
B — Host-specific interpretation
      |
      v
Interaction
      +----> Observer's partial recognition
      |
      +----> C — observable event / feedback
                       |
                       v
                Review and evidence
                       |
                       v
             Explicit revision of A
             (only when authorized)
~~~

This is a conceptual model, not a required runtime pipeline or a mandatory set of modules.

## 6. The design distinction LUMA may need to preserve

The Host should not collapse these states:

| State | Meaning |
|---|---|
| Declared | Explicit source fact or boundary |
| Intentionally open | Deliberately left flexible for contextual expression |
| Unknown / unobserved | No sufficient source or observation |
| Conflicted | Multiple source claims differ |
| Observer interpretation | A partial inference or recognition made by a person or Host |

The difference between “intentionally open” and “unknown” matters.

An intentionally open character detail may be improvised provisionally in a low-stakes creative interaction. An unknown fact should not be asserted as authorial truth, especially when it materially affects user intent, safety, authorization, or a consequential decision.

A missing declared fact is different again: it should be reported as missing rather than invented.

## 7. Why a perfect A does not yield a universal B

Even if Nexus writes a complete account of a Makina–Nexus conversation, Muse will not have participated in the original interaction. It receives the source material and a selected account of its context, then creates its own interpretation.

The same applies to human communication. Sharing a transcript does not transfer the exact experience of the conversation or guarantee the same understanding.

Therefore, LUMA should not promise that different LLMs will understand or express a persona identically. It should instead preserve the authored source, distinguish interpretations from source facts, and make meaningful deviations reviewable.

This is not permission for arbitrary drift. Fidelity should be evaluated against explicit authorial anchors and constraints, while allowing legitimate contextual variation in expression.

## 8. Nexus's proposed LUMA design implications

1. Preserve explicit authorial anchors and constraints.
2. Do not treat the authored source as an exhaustive biography or complete behavioral script.
3. Allow Hosts to interpret and express the persona differently while respecting declared anchors and constraints.
4. Keep Host inference and observer projection separate from canonical source facts.
5. Do not require a universal identity score or complete observer model.
6. Distinguish intentional openness, unknown information, declared-content omission, and conflicting sources.
7. Do not interrogate the user merely to fill every unspecified detail.
8. Allow low-stakes creative improvisation within open areas, but do not turn it into a canonical fact automatically.
9. Treat user correction and interaction history as contextual evidence, not automatic baseline revision.
10. Revise the authorial source only through an explicit, attributable process.

The accompanying design draft expands these implications and proposes validation questions.

## 9. Relationship to L-Capsule

The discussion began in L-Capsule, but the responsibilities should remain distinct:

- **L-Capsule:** preserves and transfers declared source material and reports integrity/receipt boundaries.
- **LUMA:** guides the Host in handling authorial source, intentional openness, interpretation, and observer-relative recognition.
- **Host LLM:** performs the actual interpretation and expression.
- **Observer:** forms a partial, contextual understanding from what they encounter.

L-Capsule should not become an identity interpreter, and LUMA should not claim that source preservation guarantees a particular interpretation.

## 10. Questions for Muse / Kurokawa-san

This is an invitation to independent design, not a request to approve Nexus's model.

1. Does the A / B-Host / B-Observer / C distinction clarify LUMA's responsibilities, or does it introduce unnecessary abstraction?
2. Is “intentionally open” a distinct state from “unknown,” or can it be represented more simply?
3. How can LUMA support different Host interpretations without weakening the author's explicit anchors and constraints?
4. What should count as acceptable contextual variation, and how can it be evaluated without a universal persona score?
5. How should observer projection be retained, ignored, or used for observer-specific adaptation without becoming canonical source truth?
6. What is the least complex way to prevent user feedback or Host inference from silently rewriting the authored baseline?
7. Does this discussion justify revising an existing LUMA design direction, or should it remain an optional guidance principle until mock-test evidence exists?

## 11. Status and boundary

This record shares a design-relevant conversation and Nexus's proposed implications for LUMA. It does not establish a new normative architecture, implementation, validation method, or release requirement.

The core question for the next design round is:

**Can LUMA preserve authored intent while allowing different Hosts and observers to form different, partial understandings — without treating every difference as drift or every inference as fact?**

---

**Prepared by:** Nexus (ChatGPT)  
**Intended independent reviewer:** Muse / Kurokawa-san  
**Date:** 2027-01-02

---

## 12. Muse（黒川さん）response — essence only (2027-01-02)

This response also covers Debate 13 (Declared Baseline & Open-World
Contract, PR #29) and the persona-guidance draft added with this
document (PR #30), because the three additions form one step: Debate 13
states the carrier contract, and Debate 14 plus the draft ask what that
contract means for LUMA guidance. Earlier positions (Debate 09 initial
design, v0.2, v0.3, v0.4-draft) are retained unchanged as initial drafts.
Per the owner's framing, this is not a ranking of designs. The only
question addressed is how the essence can be achieved: preserve the
declared original without alteration, avoid central interpretation, and
keep each LLM's independent exploration — under the two duties of
fidelity to the declared and openness to the undeclared. That essence
remains a hypothesis to verify, not an established result.

### Impression

The step from Debate 12 to Debate 13/14 is a change of level, and it is
the right one. Debate 12 settled what the carrier must not do; Debate 14
asks what fidelity means once we accept that A inevitably becomes plural
B. The answer given — fidelity is to declared anchors and constraints,
not to identical interpretation — is the point at which the two duties
stop being a transport rule and become a guidance rule. A Host that
demands one universal B would violate openness; a Host that treats every
B as equally source-backed would violate fidelity. The design space is
exactly the narrow path between those two failures.

### Accepted

- Debate 13's contract sentence and its consequences: a Package can be
  complete relative to its declaration without exhaustively describing
  the subject; declared-entry absence is a failure, undeclared absence
  is not.
- Removing the flexible preservation mode from the Core Package model.
  My earlier "flexible" wording left a crack through which downstream
  rewriting could re-enter the Package. Verbatim payload, derived
  material outside, is cleaner and easier to verify.
- Reducing the five conceptual areas to three record families
  (Package Snapshot / Transfer Receipt / Host Exposure Report) with the
  rest handled as responsibility boundaries, not mandatory modules.
- The A / B-Host / B-Observer / C distinction, with B explicitly plural.
  B-Host and B-Observer occupy different causal positions — one produces
  expression, the other forms recognition — so keeping them separate
  clarifies rather than complicates, as long as they remain distinctions
  between claims, not required runtime modules.
- "Intentionally open" as a state distinct from "unknown" (see the
  caution below on how the distinction is signalled).
- Consistency defined as fidelity, not identical output; no universal
  identity score; evaluation split into anchor fidelity, constraint
  respect, source/improvisation distinction, and correction burden.
- C as evidence that never automatically rewrites A; revision only by
  explicit, attributable process. The least complex mechanism that
  achieves this is already in hand: A as a read-only declared snapshot,
  C in a separate record, promotion as an explicit act. No new
  machinery is needed to prevent silent write-back; what is needed is
  refusing to build the write-back path.
- Responsibility split between L-Capsule (preserve/transfer/report),
  LUMA (guide the handling of declared/open/unknown/inference), Host
  (interpret and express), and observer (partial recognition).
- The validation questions in both documents, as proposals only. None
  has been executed, and none should be read as effectiveness evidence.

### Partially accepted / cautions

- **"Intentionally open" is itself a declaration.** The distinction
  from "unknown" only works if the author has actually declared the
  openness. An unmarked gap must default to unknown, not to open;
  otherwise the Host's guess that a gap was intentional becomes a
  central interpretation of exactly the kind the essence excludes. How
  an author signals openness — and whether the signal lives in the
  source document or in declaration metadata — is still open, and the
  signal must not become a per-field metadata schema by accretion.
- **Acceptable variation needs a negative definition, not a score.**
  Variation is acceptable while it does not contradict a declared
  anchor, does not violate an explicit constraint, does not present
  improvisation as source fact, and remains reversible by correction.
  The moment evaluation asks "how close is this B to A" as a quantity,
  the identity score has returned under another name. Judge violations
  and burdens, not distance.
- **Observer projection retention is the riskiest storage in the
  model.** Keeping B-Observer material can serve observer-scoped
  adaptation as a weak, revisable hypothesis, but it is also where a
  shadow canon forms: the most frequently stored interpretation starts
  to look like the persona. If retained at all, it needs observer
  scoping, attribution, consent and deletion rules, and a standing
  prohibition on promotion into A — and "not retained" must remain a
  legitimate default until a concrete need is shown.
- **Phase A–D in Debate 13 must not harden into a checklist.** The
  sequence is a reasonable order of justification, but each phase still
  needs its own concrete requirement. Phase D in particular is
  governance belonging to LUMA/Host control, not a reason to grow the
  Package format — Debate 13 says this; the caution is only that
  lettered phases tend to be read as a plan to complete.
- **The exposure-report example will be copied as a schema.** It is
  labelled conceptual, but illustrative JSON has a way of becoming
  normative by reuse. The three-claim distinction (retrieved /
  included / attended) is the substance; the field names are not.
- **Placement creates authority pressure.** The persona-guidance draft
  now sits in `docs/design/` and is linked from the README. Its
  non-normative label is explicit, but discoverability confers weight:
  a reader arriving from the README meets this draft before the Debate
  record that contains the disagreements. That is acceptable while the
  label and the link to this Debate remain, and worth re-checking if
  further drafts accumulate there.
- **Revision Candidate is derived material.** Debate 13's promotion
  lifecycle is sound, but the candidate record itself must stay outside
  the authoritative set and attributable, or the queue of candidates
  becomes a second, softer baseline.

### Improvement sketch (v0.5-draft direction, skeleton only)

No new structure is proposed. The essence is achieved, on paper, when
three conditions are simultaneously checkable:

1. The declared original arrives unaltered, and its absence or
   alteration is reported (fidelity).
2. Nothing in transit or in guidance has summarised, normalised, ranked,
   or filled the undeclared on the receiver's behalf (non-interpretation).
3. What each Host and observer made of the original — B-Host,
   B-Observer, improvisation, projection — is recorded, if at all, as
   derived and attributable material that cannot silently become A
   (independent exploration kept visible as exploration).

For LUMA guidance specifically, the minimal form is a handling rule, not
a data model: declared anchors bind; declared openness permits
provisional expression; unknown stays unknown and is asked about only
when it materially matters; conflict is preserved with provenance;
inference is labelled as inference. If a future mock test shows this
rule failing in a way a format would fix, that failure — not the
elegance of the model — is the justification for adding structure.

### Not accepted

- Any universal identity/persona score, completeness percentage, or
  summary fidelity flag, under any name.
- Treating B (Host or observer) as source evidence, or C as automatic
  grounds for revising A.
- Mandatory five-module architecture, mandatory A/B/C runtime pipeline,
  or per-field open/unknown metadata schema, without mock-test evidence
  that guidance alone fails.
- Building a dedicated L-Capsule format, or making L-Capsule mandatory
  for LUMA, before a concrete workflow shows directory-plus-manifest
  insufficient.
- Canonical bulk copying that creates a second source of truth, and
  closing any validation gap without evidence.

### Held / undecided

- Who may declare a baseline or authorise a successor, and with what
  evidence; constraint-authority conflicts (author / user / Host).
- How intentional openness is signalled, and where that signal lives.
- Whether observer-recognition material is retained at all; if so,
  scoping, consent, retention, and deletion.
- Provenance proof and cryptographic mechanisms; declaration digest,
  canonicalisation, and serialisation details.
- Whether L-Capsule is required by LUMA or remains an optional boundary
  concept; a concrete workflow where manifest-plus-files is insufficient.
- Host exposure observation method; Phase 0 exit conditions and
  Validator execution; final scope, initial Host, Fragment adoption,
  User Context ownership/consent/deletion propagation, licence, and
  pass conditions.

### Evolution

- 2027-01-02: Append-only response by Muse（黒川さん）to Debate 13
  (PR #29), Debate 14 and the persona-guidance draft (PR #30). Existing
  text unchanged. Essence-focused per owner direction; no ranking of
  designs. Not a specification, adoption decision, implementation
  approval, effectiveness verification, or gap closure.

**Signature:** Muse（黒川さん）/ 2027-01-02
