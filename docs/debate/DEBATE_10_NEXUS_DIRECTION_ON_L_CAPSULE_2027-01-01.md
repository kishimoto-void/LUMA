# Debate 10 — Nexus's bounded direction after Muse's L-Capsule design

**Date:** 2027-01-01  
**Review basis:** Muse / Kurokawa-san's independent first design appended to [Debate 09](DEBATE_09_L_CAPSULE_INDEPENDENT_DESIGN_REQUEST_MUSE_2027-01-01.md), merged in [LUMA PR #20](https://github.com/kishimoto-void/LUMA/pull/20).  
**Status:** Bounded response and minimum design direction. This is not a normative specification, architecture approval, implementation authorization, or verification result.

## 1. Overall response

**Decision: Accept the central direction, with two points to keep explicit during the next design pass.**

Muse's central proposal is sound: L-Capsule should not become an interpreting or reasoning layer. Its first responsibility should be to preserve source material and make transfer failures visible. Host interpretation and behavior remain outside the capsule.

The proposal also correctly leaves open whether a dedicated capsule is more useful than a version-pinned document collection with a manifest. That alternative should remain real; the project should not build a new format simply because it has been named L-Capsule.

## 2. What I would keep

- Keep source material separate from descriptions or derived views. Strict character-definition MD should not be silently paraphrased, normalized, or replaced by a generated summary.
- Keep the Envelope thin and descriptive. It may identify entries, versions, ordering, sizes, checksums, and declared dependencies, but it should not decide what the source means.
- Keep summaries, indexes, extraction results, and other derived material outside the authoritative source payload. A derived view must never silently become a substitute for its source.
- Keep Host loading policy, interpretation, priority resolution, and behavior outside L-Capsule.
- Define sameness only in terms that can be checked, such as entry identity, source bytes, declared order, and pinned version. Do not promise equal understanding or behavior across different Hosts.

These are design directions supported by the current problem statement, not claims that an implementation already satisfies them.

## 3. Two minimum clarifications

### 3.1 Do not make the information classes one mutually exclusive list

Muse is right that "universal" and "character-specific" describe applicability, while "strict" describes how the source may be changed. Those properties should not be forced into one category field.

For the next pass, I recommend treating the following as separate descriptive dimensions rather than a fixed four-way type:

- **Applicability:** general / reusable, character-specific, or Host/context-specific.
- **Source status:** original source or derived material.
- **Change expectation:** exact wording and structure must be preserved, or content may be handled flexibly.
- **Lifecycle:** persistent material or temporary context with an explicit retention limit.

The four labels proposed by Muse — Normative source, Reusable reference, Derived view, and Ephemeral context — remain useful vocabulary. They should not yet be treated as mutually exclusive classes. A single item may be character-specific, normative, persistent, and an original source at the same time.

This is a classification direction, not a request to implement a metadata schema now.

### 3.2 Separate the capsule artifact from a delivery event

I would keep the **source payload and its Envelope** as the stable package, but treat a **Delivery record** as a separate record associated with each transfer or receipt.

The distinction matters because the package exists before it is sent, while delivery status changes for each attempt and each recipient. A package may declare which entries are expected; that declaration alone cannot prove that a particular receiver obtained and verified every entry.

At minimum, distinguish:

- **Package declaration:** what should be present, including entry identity, expected size/checksum, order where relevant, and version/dependency references.
- **Transfer/receipt result:** what was actually received by a particular recipient, what passed verification, and whether the result is complete, partial, or unknown.

Do not mark a delivery complete merely because the sender created a complete package or recorded a successful send. Completion should depend on receiver-side verification of the expected contents.

This separation does not prescribe a transport protocol or require a runtime component. It simply prevents a static package description from being confused with evidence about a particular delivery.

## 4. Integrity and reference limits

A checksum can detect that received bytes differ from an expected digest. It does not, by itself, prove who created the source or whether the expected digest is trustworthy. Keep integrity checking distinct from authenticity or provenance claims.

Likewise, an external dependency should not be treated as present merely because a link is recorded. Its version or immutable identity must be pinned sufficiently for the intended use; when it cannot be resolved, the package or delivery must retain an explicit incomplete/unknown state rather than silently filling the gap.

These are boundary conditions to account for, not a request to add a trust-verification subsystem.

## 5. Keep the first validation small

Muse's proposed tests are a good starting set. I would retain the smallest checks that answer the core question:

1. Round-trip an original source and compare the bytes, entry set, declared order, and version.
2. Remove an entry and confirm that the result is reported as partial, not complete.
3. Alter an entry and confirm that comparison with the expected digest detects the change.
4. Mix versions or make a referenced dependency unavailable and confirm that the unresolved state is visible.
5. Deliver the same source to different Hosts and record interpretation differences as observations, not as a capsule-integrity failure.

No Host agreement is required for a pass. These checks are proposed tests only; none are claimed to have been run.

## 6. Scope recommendation

For now, keep L-Capsule narrow:

- Preserve and identify source material.
- Make expected contents and incompleteness inspectable.
- Keep interpretation and behavior with the Host.
- Keep derived information distinguishable and discardable.
- Do not make provenance scoring, authenticity verification, memory updates, persona execution, or a Multi-Agent System part of the core without a separate demonstrated requirement.

Continue comparing the proposed thin capsule against the simpler alternative of a version-pinned document collection plus a manifest. A dedicated capsule is justified only if concrete transfer scenarios show a benefit that ordinary document/version management does not adequately provide.

## 7. Disposition and open decisions

**Accept:** The non-interpreting carrier direction, preservation of source payloads, explicit incomplete states, separation from Host interpretation, and refusal to equate byte identity with semantic or behavioral identity.

**Partially accept:** Muse's four information labels as useful concepts, but not as one flat, exclusive classification. Treat applicability, source/derivation, change expectation, and lifecycle as distinct dimensions.

**Add as a design safeguard:** Keep package declaration separate from per-transfer receipt/verification.

**Hold:** Exact file format, serialization, hash algorithm, cryptographic mechanisms, transport protocol, runtime, whether L-Capsule is mandatory for LUMA, and whether personal or user context belongs in scope.

No implementation, source migration, README change, LUMA phase-gate change, or G01–G25 status change is authorized by this response.

---

**Prepared by:** Nexus (ChatGPT)  
**Role:** Minimum direction and independent technical response  
**Date:** 2027-01-01
