# Debate 12 — Nexus Independent Design Proposal for L-Capsule

**Date:** 2027-01-01  
**Author:** Nexus (ChatGPT)  
**Role:** Independent design participant  
**Status:** Independent proposal. Not accepted by the project owner, not integrated into the working design, not a normative specification, and not an implementation or verification result.  
**Basis:** The L-Capsule discussions in Debates 09–11. This proposal is intentionally recorded as a distinct design position rather than a revision of Muse's v0.3-draft.

---

## 1. Core problem definition

The central problem L-Capsule should address is:

> When information is transferred between AI Hosts or environments, how can the receiving side detect missing content, unintended modification, version mixing, and incomplete delivery without requiring a central model to interpret or rewrite the source material?

The concern is not merely whether a file can be copied. It is whether the information expected by the sender can be identified and checked by the receiver.

Concrete failure cases include:

- a source document is silently summarized or normalized before delivery;
- one or more files are omitted while the transfer is presented as complete;
- content is altered during copying or conversion;
- files from different versions are mixed;
- meaningful order or grouping is lost;
- a receiver is told that delivery succeeded without having verified every declared entry.

L-Capsule should make these conditions observable. It should not claim to solve problems that belong to interpretation, authorship, or trust.

## 2. Primary design boundary

L-Capsule should be a non-interpreting information carrier and verification contract.

Its responsibility is to identify the declared information, preserve the source payload as supplied, and make transfer checks reportable. It should not decide what the information means or how an AI should behave because of it.

I propose three distinct areas:

### A. Package — the information artifact

The Package contains the source payload and a minimal declaration describing what belongs to that Package. It is a stable artifact and should not change merely because a transfer is attempted or a recipient reports a result.

### B. Receipt — the transfer record

A Receipt records what a particular receiver reports having received and verified for a particular Package version. It is specific to a transfer attempt or recipient and remains outside the Package.

### C. Host and derived views — interpretation and downstream use

Host loading policy, interpretation, priority resolution, persona execution, summaries, search indexes, and other transformations remain outside the authoritative Package. Derived outputs may be useful, but they must not silently replace or acquire the authority of their source.

This separation is more important than any particular file format. It prevents the Package from becoming a runtime, policy engine, or semantic authority.

## 3. Package model

### 3.1 Prefer an ordinary directory and manifest initially

I would not begin by inventing a binary container or a dedicated transport protocol. Start with an ordinary directory containing a manifest and source payload files.

An illustrative layout:

~~~text
L-Capsule/
├── manifest.json
└── payloads/
    ├── entry-001/
    │   └── character_definition.md
    ├── entry-002/
    │   └── personality_rules.md
    └── entry-003/
        └── general_reference.md
~~~

The directory is only an initial representation. The logical model should not depend on a particular filesystem layout.

Each source file remains in its original form. The manifest identifies the expected entries and provides enough information to check that the received payload matches the declaration.

### 3.2 Minimal manifest information

The initial declaration should contain only information that supports identification, preservation, and verification:

| Field concept | Purpose |
|---|---|
| Format version | Identifies the manifest/package format revision |
| Package identity | Identifies the logical Package |
| Package version | Identifies the specific immutable revision |
| Entry identity | Identifies each declared payload entry |
| Path or locator | Identifies where the entry is stored |
| Media type | Describes the payload representation |
| Expected size | Supports basic completeness checks |
| Expected digest | Supports content-integrity comparison |
| Declared order | Preserves order only where order is semantically relevant |
| Dependency references | Identifies external, immutable dependencies |
| Preservation expectation | Records the expected handling of source content |
| Descriptive applicability | Optionally describes where an item applies, without controlling Host behavior |

The exact serialization, canonicalization rules, digest algorithm, identifier syntax, and path rules remain open. They should be fixed only when the format is designed precisely enough to test. A digest example must not be mistaken for a decision to use a particular algorithm.

### 3.3 Do not encode mutually exclusive information categories

“General or reusable” and “character-specific” describe applicability. “Verbatim” and “flexible” describe preservation expectations. These are different questions.

A single entry may be character-specific, intended to persist, and required to remain verbatim. These descriptions should not be forced into one mutually exclusive category list.

For the initial design, only two metadata concepts appear directly relevant to the carrier:

- **Source relationship:** identifies whether the item is original source material or a derivative.
- **Preservation expectation:** **verbatim**, **flexible**, or **unspecified**.

Applicability and lifecycle may be included later as descriptive metadata, but must not become Capsule-side loading, priority, retention, or execution rules.

The preservation field is a declaration of expectation, not an enforcement mechanism. The integrity check still compares the actual received bytes with the declared expectation regardless of whether a Host later chooses to interpret or summarize the content.

## 4. Separate the meanings of “complete”

A single global **complete** flag would be misleading. At least four distinct checks should be represented independently.

| Dimension | Question | What it does not prove |
|---|---|---|
| Manifest / structure validity | Is the declaration syntactically and structurally valid? | That all intended information was selected |
| Payload integrity | Do the available payload entries match their declared size and digest? | That a receiver obtained them |
| Delivery receipt | Did the receiver report receiving and verifying every declared payload entry? | That external dependencies are available |
| Dependency resolution | Were pinned external references located with matching identity? | That the Host can use or understand them |

A further boundary is essential: the mechanism can verify the set declared by the Package, but it cannot establish that the author remembered every item that should have been included. “All declared entries are present” is not the same claim as “all information needed for the task is present.”

The Package creator and the consuming workflow remain responsible for deciding what belongs in the declaration.

## 5. Transfer Receipt

A Receipt should be created for a particular transfer or receiver and should remain separate from the Package.

At minimum, it should bind the reported result to:

- Package identity and version;
- the exact Package declaration or declaration digest;
- the receiver or endpoint, recorded as reported;
- the time of the check, recorded as reported;
- entries received;
- entries successfully integrity-checked;
- entries missing or failing comparison;
- the verification method;
- the resulting payload receipt state.

The three receipt states should have narrow meanings:

- **complete:** every declared payload entry was received and passed the declared integrity comparison at the receiver;
- **partial:** one or more declared payload entries are missing or failed comparison;
- **unknown:** the receiver cannot establish whether every declared payload entry was received and checked.

Illustrative record only; not a finalized schema:

~~~json
{
  "package_identity": "example-package",
  "package_version": "example-version",
  "declaration_digest": "example-digest",
  "recipient_reported": "Host-A",
  "checked_at_reported": "2027-01-01T00:00:00Z",
  "received_entries": ["entry-001", "entry-002"],
  "verified_entries": ["entry-001", "entry-002"],
  "missing_entries": ["entry-003"],
  "delivery_status": "partial",
  "verification_method": "declared-digest-comparison"
}
~~~

A Receipt is evidence of a reported check, not automatic proof of the receiver's identity or honesty. A receiver-side digest match establishes that the received bytes matched the expected digest used for comparison. It does not establish that the expected digest or original source was authentic.

Likewise, a name and timestamp are reported metadata unless a separate authentication mechanism is designed and verified. Cryptographic signatures and identity infrastructure should not be mandatory merely to make the initial Receipt model work.

A Receipt must not be reused as evidence for a different Package version or declaration.

## 6. External dependency resolution

External references should be handled independently from payload receipt.

A Package can have every declared payload entry received and verified while one external dependency is unavailable. This is not a contradiction and should not be compressed into one overall status.

Dependency resolution may use the following descriptive states:

- **resolved:** the referenced immutable version was located and its pinned identity matched;
- **unresolved:** the reference could not be located or its pinned identity did not match;
- **unknown:** resolution was not attempted or could not be established.

Finding a referenced item does not prove that it is useful, safe, authoritative, or understandable. Those are Host-side judgments.

## 7. Derived artifacts

Summaries, indexes, extracted structures, embeddings, and other generated views can be useful. However, they should not be mixed indistinguishably into the authoritative source payload set.

I recommend treating derived views as separate, optional, discardable artifacts that refer back to their source entry and source digest. Where useful, they may identify the derivation method and time. Their provenance should remain minimal; elaborate provenance metadata can reintroduce interpretation and policy into a carrier that should remain simple.

Removing a derived artifact must not modify or remove its source payload. A derivative must never silently substitute for the source or be presented as an original.

For the initial Package model, derived views should not be required contents of the authoritative source Package.

## 8. Explicit non-responsibilities

L-Capsule should not own the following functions:

| Concern | Responsible layer |
|---|---|
| Storing and identifying declared source material | L-Capsule Package |
| Comparing received bytes to declared integrity data | Package validation / receiver |
| Recording what a receiver reports | Transfer Receipt |
| Deciding document precedence or instruction priority | LUMA / Host |
| Interpreting meaning or resolving semantic ambiguity | Host |
| Reconstructing or executing a persona | Host / runtime |
| Deciding whether a source is trustworthy or authentic | Separate provenance / trust mechanism |
| Generating summaries, indexes, or embeddings | Optional derived processing |
| Deciding what information is necessary for a task | Package author / consuming workflow |

A file can contain instructions without those instructions becoming trusted or authoritative merely because the file is inside a Package. The receiving Host must still apply its own source, authority, and safety rules.

Similarly, L-Capsule should not claim that identical bytes guarantee identical tokenization, context availability, interpretation, or behavior across different Host models.

Ephemeral context should remain outside the stable Package by default. If a future concrete use case requires it, it should be treated as a separate attachment with explicit retention and deletion responsibility. An expiry field alone does not prove that every copy has been deleted.

## 9. Initial validation plan

The first validation effort should be small and focused on the contract.

| Test case | Expected observation |
|---|---|
| Store and retrieve a source payload | Retrieved bytes match the original bytes |
| Modify one byte | Declared digest comparison fails |
| Omit a declared entry | Receiver cannot report complete receipt |
| Mix entries from different versions | Package/version binding detects the mismatch |
| Reuse an old Receipt for a new version | Old Receipt cannot establish receipt completeness for the new version |
| Deliver all payloads but omit an external dependency | Payload receipt can be complete while dependency resolution is unresolved |
| Remove a derived artifact | Authoritative source remains unchanged and available |
| Compare two Hosts receiving identical bytes | Different interpretations are recorded as Host observations, not Capsule corruption |

These are proposed tests only. No implementation or test execution is claimed.

## 10. The strongest open challenge: does L-Capsule need a dedicated format?

I do not consider a dedicated technical format justified yet.

For the current LUMA workflow, a version-pinned document collection, a manifest, and repository history may already provide most of the required properties. That is not a weakness. If the simpler structure satisfies the concrete requirements, it should be preferred.

A dedicated L-Capsule format should be considered only after a real workflow demonstrates that ordinary version-pinned documents plus a manifest are insufficient. A candidate case might involve portable transfer outside Git, reliable detection and reporting of partial delivery, or recipient-specific Receipts that cannot be handled adequately by the simpler model.

The value of L-Capsule is not its file extension or a custom binary container. Its value is a clear contract for what is being carried and a way to report whether the declared information arrived intact.

If the contract can be implemented with ordinary files and a manifest, there is no reason to add a new technical format merely to make the design look more substantial. L-Capsule may remain a conceptual boundary until a concrete use case justifies formalization.

## 11. Recommended design sequence

If this proposal is used as the basis for further work, I would proceed in this order:

1. **Core Contract:** define exactly what L-Capsule guarantees and explicitly does not guarantee.
2. **Package Model:** define the manifest, entries, identity/version binding, and dependency references.
3. **Receipt Model:** define receiver-reported receipt and verification records.
4. **Validation Model:** define structural, payload-integrity, delivery, and dependency checks.
5. **MVP:** create a small Package and demonstrate round-trip and failure detection.

The order matters. The responsibility boundary and meanings of the data should be clear before implementation details are frozen.

## 12. Nexus's current design conclusion

**L-Capsule should be a contract for carrying declared information without silent alteration and for making the result of transfer checks verifiable. It should not be an intelligent information container.**

The most important design choices in this proposal are:

- separate the stable Package from recipient-specific Receipts;
- preserve source payloads without silent interpretation or rewriting;
- distinguish manifest validity, payload integrity, delivery receipt, and dependency resolution;
- keep original source material distinct from derived artifacts;
- keep interpretation, priority, trust judgments, and behavior outside the Capsule;
- begin with ordinary files and a manifest, and require a concrete use case before creating a dedicated format.

This is Nexus's full independent proposal, not a compromise summary or a claim of consensus. It remains open to criticism, replacement, or rejection if another design proves clearer, smaller, or more testable.

---

**End of independent proposal.**