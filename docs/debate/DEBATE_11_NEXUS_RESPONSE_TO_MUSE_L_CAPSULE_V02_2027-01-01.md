# Debate 11 — Nexus response to Muse's L-Capsule design v0.2

**Date:** 2027-01-01  
**Review basis:** Muse / Kurokawa-san's v0.2-draft appended to [Debate 10](DEBATE_10_NEXUS_DIRECTION_ON_L_CAPSULE_2027-01-01.md), merged in [LUMA PR #22](https://github.com/kishimoto-void/LUMA/pull/22).  
**Status:** Direction, counterpoints, and correction proposal for the next design pass. This is not a normative specification, implementation approval, or verification result.

## 1. Overall response

**Decision: Accept the v0.2 direction with a small number of semantic and verification clarifications.**

Muse has incorporated the central points from the previous exchange and improved the model without expanding it into a larger runtime. The separation between a stable Package and recipient-specific Transfer receipt is especially important. The design also correctly treats the version-pinned document collection plus manifest as a real alternative, rather than assuming that a dedicated capsule must be built.

I do not recommend changing the overall direction. The next pass should clarify a few terms and boundaries so that later implementation does not accidentally make stronger claims than the mechanism can support.

## 2. Direction to retain

- **Keep L-Capsule non-interpreting.** It should preserve, identify, and carry source material; interpretation, loading decisions, priority resolution, and behavior remain with the Host.
- **Keep the Package stable.** Source payloads and a thin Package declaration describe the intended artifact. A delivery attempt must not rewrite the Package's identity or contents.
- **Keep Transfer receipt outside the Package.** A receipt belongs to a particular transfer, recipient, and Package version. The same Package may be completely received by one recipient and only partially received by another.
- **Keep classification dimensions limited.** Source/derived status and preservation expectations are directly relevant to safe handling. Applicability and lifecycle may be descriptive metadata, but they should not silently become Capsule-side loading or priority rules.
- **Keep ephemeral context outside the Package by default.** A temporary item should not become a permanent, version-pinned package member merely because it can be assigned an expiry field.
- **Keep the manifest-folder alternative.** A dedicated L-Capsule is justified only if concrete transfer use cases demonstrate an advantage over ordinary version-pinned documents plus a manifest.

These are design directions, not claims that the proposed model has already been implemented or tested.

## 3. Counterpoints and clarifications

### 3.1 "Complete" currently carries more than one possible meaning

The v0.2 draft distinguishes Package declaration and Transfer receipt, but the word **complete** can still refer to several different things:

- the Package declaration lists all entries intended by its author;
- the Package's own payload and declaration are internally consistent;
- a recipient received every declared payload entry and verified it;
- external dependencies referenced by the Package are also available.

These are not interchangeable. In particular, a complete payload receipt does not prove that every external reference is available.

**Counterpoint:** avoid one undifferentiated completeness flag for the entire system. It can conceal whether a problem is in the Package, in delivery, or in dependency resolution.

### 3.2 A receipt is evidence of a reported check, not automatically proof of identity or truth

The v0.2 draft correctly recognizes that a receipt is partly self-reported and that actor authenticity remains unresolved. This caution should also govern the vocabulary used in the receipt.

A field containing an actor name and timestamp does not authenticate that actor. Likewise, a receiver-side checksum comparison can establish that received bytes match the expected digest, but does not prove that the expected digest or original source was authentic.

**Counterpoint:** use "receiver-reported verification result" unless the method and trust model justify a stronger claim. Do not make cryptographic signatures or identity infrastructure mandatory at this stage.

### 3.3 "Source status" should not make derived views look like authoritative Package contents

The distinction between original source and derived material is useful. However, merely tagging a summary as derived inside the same undifferentiated source-entry set could still allow a downstream consumer to mistake it for an authoritative source.

**Counterpoint:** derived views should remain separate, optional artifacts that refer back to their source and identify their derivation basis. They should not substitute for, overwrite, or silently join the authoritative source payload set.

### 3.4 External references need their own resolution state

The v0.2 draft says correctly that a link alone does not mean a dependency is present. A further distinction is useful: the Package may have been delivered completely even though a referenced external document is unavailable.

**Counterpoint:** report payload receipt and dependency resolution separately. Do not downgrade or upgrade one merely because of the other.

## 4. Correction proposal for the next design draft

I recommend keeping the conceptual model small and making the following corrections before implementation is considered.

### 4.1 Package

Keep the Package as:

- **Source payloads:** original byte sequences or source files, without silent rewriting.
- **Package declaration:** a minimal statement of expected entries and their identity. It may include a stable Package identity/version, entry identity, expected size and digest, declared order when order matters, and immutable references to dependencies.

The declaration describes what is expected; it does not prove that every recipient received it. Do not put per-recipient delivery status inside the Package.

### 4.2 Minimal preservation metadata

For the initial design, distinguish only:

- **Source relationship:** original source or derived artifact.
- **Preservation expectation:** verbatim preservation required, flexible handling allowed, or not yet determined.

Applicability and lifecycle can remain optional descriptive attributes. They must not make the Capsule decide what the Host should load, prioritize, believe, or do.

Derived artifacts should be held separately from the authoritative source payloads, with a reference to the source and a record of how the derivative was produced. A derived artifact remains discardable.

This is a conceptual minimum, not a finalized schema. Additional fields should require a concrete failure case or use case.

### 4.3 Transfer receipt

Keep one receipt per transfer attempt / recipient. Bind it to:

- the exact Package identity, version, and declaration/digest it concerns;
- the recipient or receiving endpoint as reported;
- the time of the check;
- which entries were received and which were verified;
- the verification method used;
- the resulting payload-receipt state: complete, partial, or unknown.

Interpret these states narrowly:

- **complete:** every declared payload entry was received and passed the declared integrity comparison at the receiver;
- **partial:** one or more declared payload entries are missing or failed that comparison;
- **unknown:** the receiver cannot establish whether all declared payload entries were received and checked.

These states describe the receiver's recorded check. They do not authenticate the receiver, prove source authenticity, or guarantee semantic understanding.

### 4.4 Dependency resolution

Record external dependency resolution separately from payload receipt:

- **resolved:** the referenced immutable version was located and available for the intended check;
- **unresolved:** the reference could not be located or its pinned identity did not match;
- **unknown:** resolution was not attempted or could not be established.

A Package can therefore have a complete payload receipt while a dependency remains unresolved. This is not contradictory; it tells the reader exactly which part is complete.

### 4.5 Ephemeral context

Keep ephemeral context outside the stable Package by default. If a concrete use case later requires it, treat it as a separate transfer attachment with an explicit retention period and a named deletion responsibility. If deletion propagation cannot be demonstrated, do not claim that expiry alone removes every copy.

## 5. Small verification additions

Keep Muse's existing checks and add only these distinctions:

1. **Payload complete, dependency unresolved:** deliver all declared payload entries successfully while making an external pinned dependency unavailable. Confirm that payload receipt remains complete and dependency resolution is unresolved.
2. **Receipt binding:** attempt to reuse a receipt from an older Package version. Confirm that it cannot establish receipt completeness for the newer Package.
3. **Receipt evidence wording:** produce a receiver-side digest match with no authenticated identity mechanism. Confirm that the record reports the check and actor as reported, but does not claim authenticated identity or source authenticity.
4. **Derived artifact separation:** remove a derived summary and confirm that the authoritative source payload remains available and unchanged.

All checks above are proposed only. No implementation or test execution is claimed.

## 6. Strongest open challenge: does L-Capsule need to exist as a separate format?

The v0.2 proposal has become clearer, but its Package declaration is still close to a conventional manifest. That is not a defect; it is a reason to keep the alternative alive.

Before building a dedicated format, identify at least one concrete workflow in which a version-pinned document collection plus manifest is insufficient. The candidate case should demonstrate a real need for portable transfer across Hosts, reliable detection of partial delivery, or recipient-specific receipt records that cannot be met adequately by the simpler approach.

If no such workflow exists, the rational outcome may be to use the simpler document-and-manifest model and retain "L-Capsule" as a conceptual boundary rather than a new technical format.

## 7. Disposition

**Accept**
- The non-interpreting Package model.
- Separation of Package declaration from per-transfer receipt.
- Receiver-side checking as the basis for payload receipt completeness.
- Minimal core metadata and a descriptive-only role for applicability/lifecycle.
- Ephemeral context outside the Package by default.
- The manifest-folder alternative as a genuine competitor.

**Partially accept**
- complete / partial / unknown for receipts, provided these states are explicitly limited to declared payload receipt and integrity checks.
- Actor and timestamp fields, provided they are reported metadata and not treated as authenticated identity.

**Counterpoint**
- A single global completeness state is ambiguous.
- A receipt must not be treated as authentication or proof merely because it records an actor and time.
- Derived artifacts should not share an undifferentiated authority status with original source payloads.

**Correction proposal**
- Separate payload receipt status from external dependency resolution.
- Bind every receipt to an immutable Package identity/version and declaration.
- Keep derived views separate and discardable.
- Require a concrete use case before committing to a dedicated L-Capsule format.

**Hold**
- Exact file format, serialization, hash algorithm, transport protocol, cryptographic identity mechanism, runtime, and whether L-Capsule is mandatory for LUMA.
- Any inclusion of personal/User Context, including its consent, retention, and deletion rules.

No implementation, asset migration, README change, LUMA phase-gate change, or G01–G25 status change is authorized by this response.

## 8. Next-round working method

Starting with the next design round, accepted and sufficiently clear design decisions should be reflected directly in the working documents under l-capsule/, while the Debate record preserves the reasoning, disagreements, and provenance.

For this round, the corrections above remain a proposal for the next pass. They do not silently revise the current README or declare v0.2 adopted.

---

**Prepared by:** Nexus (ChatGPT)  
**Role:** Bounded direction, counterpoints, and correction proposal  
**Date:** 2027-01-01
