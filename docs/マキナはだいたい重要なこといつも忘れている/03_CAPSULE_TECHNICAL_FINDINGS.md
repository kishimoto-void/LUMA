# Capsule Technical Findings — Concrete Issues and Audit Notes

**Status:** First-pass technical audit notes  
**Rule:** Defects, limitations, and open questions are distinguished below.

## 1. CapsulehumanMAS / MIN7.1

Source: [capsule_min7_1.py](https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/capsule_min7_1.py)

### 1.1 Recent observation sequence bug

The code assigns an observation sequence using:

\`\`\`python
seq = len(self._recent) + 1
\`\`\`

The recent list is capped at \`RECENT_LIMIT = 5\`. After it fills and the oldest entry is removed, its length remains five. Later observations can therefore repeatedly receive sequence number 6.

This does not appear to affect semantic weighting because sequence is documented as metadata, but it breaks the expectation that the observation sequence is monotonic.

**Suggested correction:** maintain a separate monotonically increasing observation counter, independent of the bounded recent-log length.

### 1.2 Hash-A scope is narrower than a full implementation seal

\`verify_hash_a()\` checks the digest of the Hash-A object. In MIN7.1, Hash-A defines a very small symbol-level core. The check does not attest to:
- Observer keyword lists;
- Observer implementation;
- Capsule class implementation;
- external policy text;
- the complete runtime behaviour.

Therefore, the accurate claim is “the Hash-A payload can be checked for tampering,” not “the entire Capsule implementation is cryptographically sealed.”

**Suggested correction:** document the protected payload boundary precisely. If implementation or policy attestation is required, define a separate versioned manifest / digest boundary rather than silently expanding Hash-A's meaning.

### 1.3 Observer is lexical, not semantic

The included Observer scans for configured words such as distance, confidence, score, similarity, progress, quality, contradiction, or uncertainty phrases.

That demonstrates a deterministic test mechanism, not general semantic comprehension. A candidate can avoid those words while making the same conceptual mistake.

The source itself warns that this Observer is not semantic truth.

**Suggested correction:** keep it labelled as a lexical fixture. Do not use its output as proof that semantic drift or false equivalence has been detected.

### 1.4 Export / restore gap

The file exposes an export representation, but the inspected implementation does not provide a corresponding general restore/import routine for that export format.

**Status:** implementation gap to verify against later revisions. Do not claim round-trip persistence from export alone.

### 1.5 Snapshot provenance question

Snapshot reforge checks that the snapshot's Hash-A value matches the current Hash-A. That protects against loading a snapshot from a different core, but it is not by itself proof that the snapshot object was originally emitted by this Capsule instance.

This is an audit question, not a confirmed exploit.

Questions to settle:
- Is snapshot provenance required, or is matching core identity sufficient?
- Should a snapshot include a signed or otherwise verifiable creation record?
- Is the snapshot intended to be trusted only as internal in-process data?

## 2. Conductor integration boundary

Source: [conductor.py](https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/conductor.py)

The Conductor's \`current_state\` is a plain string, and \`build_problem()\` creates a ProblemSpec. The current code does not automatically:
- fetch Capsule state;
- call \`Capsule.drift()\`;
- invoke snapshot / restore;
- manage multiple LLMs;
- run an execution loop;
- evaluate or accept a result.

This is not necessarily a defect because the guide explicitly calls Conductor a skeleton. It is a boundary that must remain visible.

## 3. MIN3 / Axis-Capsule numeric gate

Sources:
- [MIN3 implementation](https://github.com/kishimoto-void/Capsule-Roleplay/blob/main/axiom_min3.py)
- [Axis-Capsule implementation](https://github.com/kishimoto-void/Axis-Capsule/blob/main/axiom_axis.py)

The value \`0.20\` is used in identity / gate / force logic. It is a real decision-relevant constant in those implementations.

It is not the same parameter as the TPC / T2 Drift percentage. The units and semantics differ:

- Capsule identity gate: bounded numeric identity / permission-related value.
- TPC Drift: experimental allowance for exploratory deviation.

They must not be merged into one global “threshold” concept.

## 4. Numeric triage

| Number / value | Observed use | Classification |
|---|---|---|
| \`0.20\` | MIN3 / Axis-Capsule identity or gate checks | Decision-relevant threshold |
| \`0.15\` | TPC Plus15 / MIN_DRIFT template | Declared experimental parameter; measurement semantics incomplete |
| \`5\` | MIN7.1 RECENT_LIMIT | Bounded log capacity |
| \`6\` | MIN7.1 sequence result after recent-log cap fills | Consequence of sequence bug |
| \`0.8\` | Test string “confidence is 0.8” | Test fixture text, not a configured threshold |
| \`[:16]\` | Short hash display | Presentation truncation, not hash security strength |

## 5. Cross-cutting risks

1. **Semantic overclaim:** lexical or structural validation is mistaken for semantic validation.
2. **Boundary overclaim:** a small immutable hash is described as if it seals the whole implementation.
3. **Default bypass:** gate logic may be weaker than intended when a permissive default argument is omitted.
4. **State provenance:** a valid-shaped snapshot may not be a provenance-authenticated snapshot.
5. **Sequence correctness:** bounded storage length is incorrectly reused as a global event counter.
6. **Integration ambiguity:** a prompt skeleton may be mistaken for a connected MAS controller.

## 6. Recommended verification tasks

- Add a test with more than ten consecutive MIN7.1 observations and assert unique monotonic sequence numbers.
- Mutate Observer rules while keeping Hash-A unchanged and confirm/document the intended integrity boundary.
- Test lexical bypasses and classify the Observer explicitly as a fixture.
- Define whether MIN7.1 export requires an import counterpart.
- Construct a snapshot with a matching Hash-A but external origin and document expected trust behaviour.
- Test callers that omit MIN3 identity arguments.
- Verify that Conductor and Capsule are or are not connected by an explicit adapter; do not infer connection from repository co-location.
