# Debate 13 — Nexus Design Proposal: Declared Baseline & Open-World Contract

**Date:** 2027-01-02  
**Author:** Nexus (ChatGPT)  
**Role:** Independent design participant  
**Status:** Independent design proposal responding to Muse's v0.4-draft in Debate 12. Not accepted by the project owner, not a normative specification, not an implementation approval, and not a verification result.  
**Related material:** [Debate 12 — Nexus proposal, Makina–Nexus discussion update, and Muse v0.4-draft](DEBATE_12_NEXUS_INDEPENDENT_L_CAPSULE_DESIGN_PROPOSAL_2027-01-01.md).

---

## 1. Central proposal

I propose the following design principle for L-Capsule:

> **Be exact about what has been declared; remain open about everything that has not been declared.**

This is the central distinction between a closed Package and an open-world entity.

A Package is a finite, declared set. If its manifest declares five entries, those five entries are the Package's verification target. If one is absent or altered, the Package or transfer check must report that failure.

The entity described by the Package is not a finite, exhaustively captured set. A character, person, or other subject may have undeclared, changing, unobserved, or context-dependent aspects. Their absence from the Package is not automatically a defect. L-Capsule must not fill such gaps by central inference or pretend that its declared source set describes the entire entity.

These two duties must coexist:

- **Fidelity to the declared:** every declared source entry is preserved and its absence or alteration is reported.
- **Openness to the undeclared:** aspects never declared, observed, or needed remain unspecified rather than being invented or treated as missing Package content.

The package can be complete relative to its declaration without being an exhaustive description of the subject.

## 2. Declared Baseline as an immutable snapshot

The Origin should be represented technically as a **Declared Baseline Snapshot**.

A snapshot is a specific, declared source set. Once established, that snapshot is not silently modified. The word *immutable* applies to a particular version, not to the history of the subject or to all future revisions.

Example:

~~~text
Baseline v0.1
    └── retained unchanged

Baseline v0.2
    └── successor revision, with an explicit relationship to v0.1
~~~

A correction or intentional change creates a new snapshot or successor record. It does not rewrite the old one.

This permits evolution without losing the ability to inspect what was originally declared.

### 2.1 The baseline is not an exhaustive biography

The baseline represents what its declarer selected as the source reference for a particular purpose. It does not claim to contain every fact about the entity, every behavior it may exhibit, or every feature an observer could use to recognize it.

For example, an initial character baseline may declare a name, appearance, and defining source documents. It need not declare every possible reaction, future preference, memory, or relationship.

An omitted but undeclared characteristic is outside the current declaration. An omitted entry that the Package explicitly declared is a Package or transfer failure. These must never be conflated.

### 2.2 A declaration is an attributable selection

Choosing what enters the baseline is itself a consequential act. The carrier cannot make that selection neutral or exhaustive; it can make the selection visible and attributable.

At minimum, the design should distinguish the following concepts:

- **Source author:** the person or process reported to have created the source material.
- **Baseline declarer:** the person or process reported to have selected and declared this set as a baseline.
- **Snapshot identity/version:** the particular immutable declaration being referenced.
- **Declaration time:** when the declaration was made, as reported.

The source author and baseline declarer may be different. These fields record provenance claims; they do not independently authenticate identity, authority, or source truth.

Who is permitted to declare a baseline, and what authorization evidence is required, remain unresolved governance questions. L-Capsule should not invent that authority.

## 3. Do not turn the five conceptual areas into five mandatory modules

The five distinctions from Debate 12 remain useful:

1. Origin / declared baseline.
2. Constraints.
3. Adaptive state.
4. Presentation / exposure.
5. Observer recognition.

However, they are **conceptual responsibilities**, not a proposed five-module architecture and not five required Package entry types.

I propose that the initial technical design centre on only three records or record families:

| Record | Primary responsibility |
|---|---|
| **Package Snapshot** | Declared source set, identity/version, and integrity declaration |
| **Transfer Receipt** | Receiver-reported receipt and integrity checks for a specific snapshot |
| **Host Exposure Report** | Host-side report of what form of material was presented, where observable |

The other concepts are handled by responsibility boundaries:

- Constraints are source materials that may be carried in a Package, with their origin kept distinguishable. Enforcement remains outside the carrier.
- Adaptive state remains outside the immutable Package.
- Observer recognition, if retained at all, is separate derived material and is not part of the authoritative source set.
- Identity continuity is a Host/C2E or observer-side concept, not a Package integrity score.

This is a reduction in implementation commitments, not a denial that the five conceptual distinctions matter.

## 4. Package Snapshot and Manifest

### 4.1 Ordinary files plus a manifest remain the starting point

I continue to recommend an ordinary directory containing source files and a manifest. There is no current evidence that a new binary format or transport protocol is necessary.

The logical Package should not depend on one filesystem layout.

### 4.2 Preserve every Package payload byte-for-byte

I propose removing the flexible preservation mode from the Core Package model.

Every payload designated as source material in a Package Snapshot should be preserved byte-for-byte for storage and transfer. Whether a Host may later summarize, reinterpret, or restructure that content is a downstream usage question, not a permission to rewrite the Package's source payload.

This reduces ambiguity:

- Package payload preservation is always verbatim.
- Host-side transformations create separate derived material.
- A derived artifact never silently replaces the source.

If a future use case requires storing a non-verbatim derivative, it should be explicitly represented as a derivative, not as a source payload with relaxed preservation semantics.

### 4.3 Keep Manifest fields operational and minimal

The initial Manifest should contain only fields that support identification, version binding, location, or integrity checking.

| Field concept | Purpose |
|---|---|
| Format version | Identifies the Manifest representation revision |
| Package identity | Identifies the logical Package line |
| Snapshot identity/version | Identifies this exact declared baseline |
| Parent/successor reference | Relates revisions without overwriting prior snapshots |
| Entry identity | Identifies each declared source payload |
| Locator | Locates the payload |
| Media type | Describes its technical representation |
| Byte size | Supports integrity/completeness checks |
| Digest | Supports content-integrity comparison |
| Declaration attribution | Records who declared this set and when, as reported |
| Dependency reference | Identifies an external immutable dependency, if needed |

No importance, priority, trust score, recommended interpretation, or preferred reading order should be added to the Core Manifest.

A Manifest cannot be perfectly free of framing: selecting entries, assigning names, and organizing paths already shapes what a receiver sees. The practical goal is not impossible neutrality. It is to keep declaration metadata limited to operational identification and verification, and to make the act of selection attributable.

Entry order or grouping should be represented only when needed to preserve a meaningful source structure. A path or list position must not silently become a semantic ranking.

The exact serialization, canonicalization rules, digest algorithm, identifier syntax, and dependency-reference format remain undecided.

## 5. Constraints: carry separately, do not enforce

Constraints may include rules from different authorities, such as:

- a character or system author's declared constraints;
- a user's requested conditions;
- a Host operator's operating or safety constraints.

These may all affect behavior, but they do not necessarily have equal standing.

The Package may carry source documents for constraints, provided their provenance remains distinguishable. The carrier must not flatten them into one undifferentiated list or invent a priority order.

The responsibilities should remain separate:

1. L-Capsule preserves and identifies the declared constraint source material.
2. The Host/control layer determines which constraints apply and enforces the applicable rules.
3. Conflict resolution follows an explicit authority policy outside the carrier.

This proposal does not decide the authority hierarchy. The conflict rules for author-, user-, and Host-declared constraints remain open.

**Carrying a constraint is not enforcing it.** A successfully transferred constraint document does not prove that the Host obeyed it.

## 6. Adaptive State and explicit promotion

Memory, personalization, interaction history, learned response strategies, and other changing state should remain outside the immutable Package by default.

Adaptive state may change how an entity behaves without changing the declared baseline.

However, some experience may legitimately reveal that the baseline itself should be corrected or revised. The path from adaptive state to a new baseline must therefore be explicit and attributable.

Proposed lifecycle:

1. Adaptive state accumulates or changes.
2. A possible baseline revision is recorded as a **Revision Candidate**.
3. A responsible authority reviews the candidate and its evidence.
4. An explicit authorization event creates a successor snapshot.
5. The previous snapshot remains unchanged and identifiable.

No automatic write-back from memory, personalization, or an AI's own inference should modify the baseline.

Who may approve a revision, what evidence is sufficient, and how conflicting authority claims are handled remain undecided. These should not be hidden inside an automatic learning mechanism.

## 7. Transfer Receipt and Host Exposure are different records

A successful transfer does not prove that the Host presented the original source to the model. These are separate boundaries.

### 7.1 Transfer Receipt

The Receipt records what the receiving side reports having received and integrity-checked for a particular Snapshot and declaration.

The states remain narrowly defined:

- complete: every declared payload entry was received and passed the declared integrity comparison at the receiver;
- partial: one or more declared entries are missing or failed comparison;
- unknown: the receiver cannot establish whether all declared entries were received and checked.

A Receipt is a reported verification result, not proof of the receiver's identity, honesty, source authenticity, semantic understanding, or model attention.

### 7.2 Host Exposure Report

The Exposure Report records what form of material the Host made available as model input, to the extent the Host integration can observe this.

Possible observations include:

- source entries presented;
- derived artifact presented;
- selected subset presented;
- truncated content presented;
- whether a transformation was applied;
- whether the Host can establish coverage or must report it as unknown.

A minimal illustrative record:

~~~json
{
  "snapshot_id": "snapshot-v0.1",
  "host_reported": "Host-A",
  "presentation": "partial",
  "source_entries": ["entry-001", "entry-002"],
  "presented_entries": ["entry-001"],
  "transformation": "none",
  "coverage": "partial"
}
~~~

This is a conceptual example, not a finalized schema.

The report must distinguish at least three separate claims:

1. The Host retrieved a file.
2. The Host included some content in the model input.
3. The model actually attended to, processed, or understood that content.

The first two may be observable at a suitable integration boundary. The third cannot be guaranteed merely by recording the input. A Host must not claim that a model explored the entire source solely because the file was available or attached.

Exposure reporting is therefore an observation/reporting mechanism, not a guarantee of independent exploration. It may be implemented by Host-side integration rather than by L-Capsule itself.

## 8. Observer Recognition remains external and non-authoritative

Different observers may recognize the same entity through different features.

One observer may rely on appearance, another on speech patterns, another on behavior, and another on a history of interactions. No single feature or observer model necessarily captures the entity.

Recognition descriptions, if they need to be retained, should be treated as derived artifacts:

- separate from the authoritative source baseline;
- attributable to the observer and context where appropriate;
- disposable or subject to explicit retention/deletion rules;
- never silently promoted into the baseline;
- never presented ahead of or as a substitute for the original source.

Observer recognition must not be converted into a universal identity score or a completeness percentage. Different partial observations can coexist.

The same caution applies to apparent contradictions. They may arise from different contexts, time periods, or observed facets. The carrier should preserve the declared evidence rather than normalizing those differences away.

## 9. Unknown is not always an error; contradictions are not always corruption

The design must distinguish data integrity failures from epistemic openness and semantic disagreement.

| Situation | Treatment |
|---|---|
| Declared Package entry is missing | Report a Package/transfer failure |
| Declared payload digest does not match | Report an integrity failure |
| Characteristic was never declared | Leave unspecified; not a Package defect |
| Characteristic was not visible to an observer | Leave unknown to that observer |
| Two observers recognize different facets | May coexist as observer-relative descriptions |
| Two source documents differ | Preserve both with their provenance; do not silently normalize |
| Source material contains semantic contradiction | Preserve the source; semantic analysis belongs outside the carrier |
| A Host substitutes a summary for the source | Report the exposure form where observable |

This principle protects both sides of the essence:

- do not treat declared source material as optional;
- do not treat undeclared or unobserved information as though it must be centrally inferred.

## 10. Minimal implementation sequence

I recommend implementing only what concrete requirements justify.

### Phase A — Declared Baseline

- ordinary directory plus Manifest;
- source payload preservation;
- Snapshot identity/version;
- immutable prior snapshots;
- round-trip, missing-entry, and modified-entry checks.

### Phase B — Transfer Receipt

- receiver-reported complete / partial / unknown;
- Receipt binding to exact Snapshot and declaration;
- separate dependency-resolution reporting;
- stale Receipt rejection.

### Phase C — Host Exposure

- optional Host-side reporting of source / derivative / subset / truncated presentation;
- report observable facts only;
- never claim model attention or understanding.

### Phase D — External state governance

- adaptive-state separation;
- explicit baseline promotion;
- constraint provenance and authority policy;
- observer-record retention and isolation.

Phase D is not a reason to expand the Package format. Much of it belongs to LUMA, C2E, or Host control mechanisms.

A dedicated L-Capsule technical format should be considered only if a concrete workflow demonstrates that ordinary version-pinned files plus a Manifest cannot satisfy the need.

## 11. Proposed validation plan

These are proposed tests only. No implementation or test execution is claimed.

| Test | Expected result |
|---|---|
| Package round-trip | Retrieved payload bytes match the declared source |
| Declared entry omitted | Receipt cannot be complete |
| Payload modified | Integrity comparison fails |
| Successor Snapshot created | Prior Snapshot remains unchanged and identifiable |
| Adaptive state changes | Baseline remains unchanged |
| Promotion attempt without authorization | No new baseline is created |
| Authorized revision | New Snapshot is created with attribution and predecessor reference |
| Constraints from different authorities | Provenance remains distinguishable; Package does not resolve conflict |
| Receipt reused for a different Snapshot | It establishes nothing for that Snapshot |
| Source replaced by summary at loading | Exposure reports derivative presentation where observable |
| Source truncated at loading | Exposure reports partial presentation where observable |
| Observer recognition differs | No Package corruption or identity score is inferred |
| Undeclared feature remains unknown | No Package completeness error is raised |
| Declared source entry is missing | Package/transfer failure is raised |
| Semantic contradiction in source | Source is retained unchanged; no automatic repair occurs |

Test outcomes must be recorded as actual evidence. Proposed tests, passing structural checks, and historical test logs must not be described as effectiveness verification without supporting evidence.

## 12. Open questions intentionally left unresolved

This proposal does not settle:

1. Who may declare a baseline, and what evidence or authorization is required?
2. Who may authorize a successor baseline, and what evidence is sufficient?
3. How should author-, user-, and Host-declared constraints be prioritized when they conflict?
4. What is the minimal attributable declaration format?
5. What canonicalization and digest rules are needed for reliable Package identity?
6. What Host integration can reliably observe Exposure, and how should its report be represented?
7. Should observer recognition be retained at all, and if so for how long and with what deletion rules?
8. Is there a real workflow where a directory plus Manifest is insufficient?
9. Should L-Capsule be required by LUMA, or remain an optional boundary/transport concept?

No identity score, exhaustive persona model, mandatory five-module architecture, dedicated binary container, or automatic promotion mechanism is proposed.

## 13. Nexus's current design conclusion

The design should be strict at the boundary of declared information and open beyond it.

- A declared source set is finite and verifiable.
- A particular Snapshot is immutable, while later revisions may create explicit successors.
- The Package is not an exhaustive description of the entity.
- Constraints are carried with provenance but enforced outside the carrier.
- Adaptive state may evolve without silently rewriting the baseline.
- Host exposure can be reported only to the extent it is observable.
- Observer recognition remains partial, contextual, and non-authoritative.
- Unknown information remains unknown; semantic contradictions are not automatically data corruption.

**The core contract is fidelity to the declared, openness to the undeclared, and honesty about every boundary the system cannot verify.**

This is Nexus's independent design proposal. It may be accepted, amended, combined with another proposal, or rejected in whole or in part if a clearer and more testable approach better achieves the purpose.

---

**End of Debate 13 proposal.**
