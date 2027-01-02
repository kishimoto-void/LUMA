# N-Capsule — Neutral Capsule

**Status:** Design workspace with an experimental reference generator prototype under [`generator/`](generator/). This README is an orientation document, not a normative specification, finalized format, implementation approval, or validation result.

## 1. Purpose

N-Capsule is a proposed **use-case-neutral capsule foundation** for declaring, preserving, and transferring a collection of source materials without making the carrier responsible for interpreting their meaning.

The intention is to investigate a small common foundation that can serve different applications. Application-specific semantics should remain in separate profiles or consuming systems rather than becoming assumptions of the neutral core.

“Neutral” means neutral with respect to the intended application. It does **not** mean that contained information is true, safe, trusted, authentic, complete, or free from interpretation by a receiving system.

## 2. Relationship to L-Capsule

The current project direction distinguishes two levels:

- **N-Capsule (Neutral Capsule):** the candidate general-purpose foundation for package declaration, source preservation, and transfer-related boundaries.
- **L-Capsule:** the LUMA-oriented design workspace. Its persona-specific requirements and handling rules belong to the LUMA side, not to the neutral foundation.

The intended relationship is that L-Capsule may use N-Capsule as a common foundation through a LUMA-specific profile. This is a design direction to investigate, **not yet a finalized dependency, compatibility guarantee, or adopted specification**.

L-Capsule remains a separate workspace. Creating N-Capsule does not automatically revise or supersede its existing proposals.

## 3. Candidate responsibilities of the neutral foundation

The following are areas for investigation, not mandatory modules or a finalized feature list:

- **Package declaration:** identify the materials that the package declares as included.
- **Source preservation:** retain source payloads without silently summarizing, normalizing, rewriting, or replacing them.
- **Structure:** describe how declared items belong to the package, while avoiding unnecessary assumptions about their meaning.
- **Integrity checking:** make it possible to detect whether received payloads differ from the declared payloads.
- **Provenance description:** preserve available attribution and derivation information without pretending that a declaration authenticates itself.
- **Transfer reporting:** distinguish what was declared, what was received, and what was actually checked.
- **Extension boundary:** allow an application-specific profile to add its own requirements without making those requirements universal.

A checksum can support an integrity comparison; by itself it does not prove authorship, authenticity, trustworthiness, or correctness. Reports must state what was checked and must not imply checks that were not performed.

## 4. Boundaries and non-goals

N-Capsule should not, by default:

- interpret, summarize, rank, or complete the meaning of source materials;
- infer facts from omissions or turn an undeclared gap into an intentional declaration;
- decide whether the payload is true, safe, authoritative, or appropriate for a particular use;
- impose persona, character, memory, or other application-specific semantics on every package;
- define a Host LLM's internal reasoning, attention, interpretation, or behavior;
- require a particular runtime, model, prompt structure, transport protocol, storage service, or serialization format;
- make every possible extension a mandatory part of the neutral foundation.

These boundaries are provisional design constraints for exploration. Concrete workflows may reveal that some additional responsibility is necessary; any such addition should be justified by an observable requirement rather than by generality alone.

## 5. Design principles

### 5.1 Declare rather than infer

The package should make clear what it declares. The carrier must not silently convert absence into a claim about authorial intent.

### 5.2 Preserve before interpretation

The neutral foundation should preserve source materials as supplied. Interpretation belongs to the receiving application or Host, and should remain distinguishable from the source.

### 5.3 Separate integrity, authenticity, and trust

Detecting a payload mismatch is not the same as proving who supplied a payload or whether its contents should be trusted.

### 5.4 Report evidence within its limits

A receipt or report should distinguish declared information, observed events, completed checks, and unchecked assumptions. It must not claim more than the receiving environment can actually observe.

### 5.5 Keep the core small

Prefer the simplest structure that supports a demonstrated workflow. A directory plus manifest remains a legitimate baseline. A dedicated format, protocol, or complex module structure should not be introduced unless that baseline demonstrably fails a real requirement.

## 6. Candidate concepts — not a prescribed schema

Several conceptual questions may need to be addressed:

- **Package declaration:** what the sender says belongs to the package.
- **Payload:** the source materials themselves, preserved separately from descriptive metadata where appropriate.
- **Transfer record:** what was sent, received, or checked in a particular handoff.
- **Profile:** application-specific rules layered on top of the neutral foundation.

These names do not establish mandatory files, folders, record types, or serialization. Their necessity and boundaries remain open for design and testing.

## 7. Open design questions

The following are intentionally unresolved:

- Is a directory plus manifest sufficient, or is there a demonstrated need for a dedicated capsule format?
- What is the minimum package declaration needed across different use cases?
- Which payload types must be supported, and can the neutral core treat them as opaque content?
- How should integrity checks identify the algorithm and the exact bytes or representation checked?
- What provenance information can be recorded without implying authentication?
- How should missing, altered, unsupported, or unverified items be reported?
- Are transfer receipts necessary in the core, or can they remain an optional profile or workflow artifact?
- How should profiles extend the core without changing the meaning of existing declarations?
- Which compatibility and versioning rules are genuinely needed?

No answer is implied by this README.

## 8. Initial design method

Start with a small, concrete handoff workflow and compare the simplest directory-plus-manifest baseline against the requirements.

Add a concept, field, format, or mechanism only when the workflow exposes a specific failure or unmet requirement. Record what is guaranteed, what is merely reported, and what remains outside the system's control.

L-Capsule can serve as an early application candidate, but it must not be treated as proof that the neutral foundation is universal. Additional use cases would be needed before making broader claims about generality.

## 9. Status

N-Capsule remains in the design and prototype stage. An experimental Python reference generator can create and verify a directory-plus-manifest package, but it has not established a normative format or demonstrated general-purpose compatibility.

This README does not establish:

- a finalized specification or normative schema;
- a finalized package format, production runtime, or transfer protocol;
- security, authenticity, or trust guarantees;
- a mandatory dependency for LUMA or L-Capsule;
- compatibility with other systems;
- completed validation or demonstrated general-purpose capability.

The initial reference generator is documented in [`generator/README.md`](generator/README.md). The next design step is to exercise it against a concrete package-and-handoff workflow, test whether the directory-plus-manifest baseline is sufficient, and use observed failures—not hypothetical generality—to justify further structure.

---

**Working rule:** Keep the neutral foundation genuinely neutral, keep application-specific meaning in its profile, and let demonstrated requirements—not the desire for a universal design—determine complexity.
