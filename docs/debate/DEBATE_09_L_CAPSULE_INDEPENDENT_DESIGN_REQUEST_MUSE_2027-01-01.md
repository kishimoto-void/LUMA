# Debate 09 — Independent first design of L-Capsule (Muse / Kurokawa-san)

**Date:** 2027-01-01  
**Requested reviewer:** Muse (Kurokawa-san)  
**Subject:** L-Capsule — a new capsule designed specifically for LUMA  
**Status:** Independent design request. This document records an initial task and owner-stated direction; it is not a specification, architecture decision, implementation request, or adoption approval.

## 1. Request

Please create an independent first design proposal for **L-Capsule**, starting from a clean page.

The main condition is that the proposal should not be constrained by the architecture, terminology, data structures, or implementation patterns of the previous Capsule work. Please do not treat this as a version upgrade or a refactoring exercise. Reconsider the problem itself, then propose the simplest design that adequately addresses it.

The purpose of this first pass is to obtain your own technical model before it is shaped by another model's architecture proposal. Please do not optimize for agreement with ChatGPT / Nexus or with any historical implementation. Preserve disagreements and uncertainty explicitly.

You are being asked to design and challenge the concept, not to implement it. Do not modify LUMA's existing specifications, create runtime code, or treat a proposed mechanism as approved.

## 2. Project context

LUMA is a character-concierge guidance system: it is intended to guide how a Host AI should behave. LUMA is not currently defined as an independent AI runtime, and L-Capsule should not be assumed to create one.

L-Capsule is a separate design area within the LUMA repository. Its purpose and relationship to LUMA are still being worked out.

## 3. Current owner-stated information needs

At present, two broad information areas are anticipated:

1. **General / universal information** — information whose value or applicability is not limited to one character. The exact meaning, boundaries, categories, and examples of "universal" have not yet been fixed.
2. **Strict character-definition materials** — character settings expressed in precise source documents, including Markdown (MD). Exact wording, structure, ordering, and distinctions may matter; casual paraphrase or lossy summarization may be unacceptable.

These are starting observations, not a final classification or a demand that both areas use one format. Please examine whether they belong in one capsule, separate capsules or layers, or a different model entirely. Also identify any important information class that is missing from this initial description.

## 4. Historical Capsule intent — background, not an architecture constraint

The earlier Capsule research was motivated by an information-transfer problem:

- Preserve the original information, including abstract or nuanced material, without accidental loss or alteration during handling and transfer.
- Avoid having a central or distributing LLM interpret, summarize, normalize, or rewrite the source before other LLMs receive it.
- Make the same source information available to multiple receiving LLMs so that each can explore and interpret it independently, using its own knowledge and capabilities.
- Treat the Capsule primarily as a means of preserving and carrying information, rather than as the authority that decides what the information means.

This is a recollection of the original design intent and a set of hypotheses to examine. It is not evidence that the old design achieved these properties, and it does not require L-Capsule to use the same mechanism.

Please test the assumptions. For example, distinguish exact preservation of source bytes or text from semantic equivalence, successful interpretation, source authenticity, and correct behavior. A shared payload cannot by itself guarantee that different Host models tokenize, understand, or act on it in the same way.

## 5. Design questions to investigate

Use your own judgment to organize the proposal. At minimum, address the following questions:

- What is the actual problem L-Capsule should solve, and what concrete use cases justify a separate capsule?
- What should be retained, and what should merely be referenced? What must remain unchanged?
- What does "the same information" mean in a technically testable sense?
- How should strict character-definition documents be handled without silently losing wording, formatting, hierarchy, or version identity?
- What is the right boundary between the capsule and the Host AI? Which responsibilities should explicitly remain outside the capsule?
- What failure modes matter: truncation, corruption, reordering, partial delivery, stale versions, duplication, missing context, or other cases?
- What guarantees are realistically achievable, and what claims would be misleading?
- Is a dedicated capsule justified, or would a much simpler document-management / transfer approach be sufficient?

These are investigation prompts, not a prescribed architecture or exhaustive checklist.

## 6. Freedom to propose a different solution

You may recommend a substantially different structure from the historical Capsule line. You may replace, combine, simplify, or discard any prior concept.

Please do not assume or preserve:

- Hash-A / Hash-B or any other historical hash division;
- historical protocol names, indexes, modules, schemas, or folder structures;
- a particular serialization, storage, transport, cryptographic, or runtime design;
- a Multi-Agent System inside the finished L-Capsule;
- a requirement to carry every kind of information in one universal container.

Do not introduce provenance, authenticity, information-verification, or trust-scoring functions merely because they sound useful. Explain whether any such function is actually required for the stated L-Capsule problem; otherwise keep it outside the initial scope.

A conclusion that a smaller solution, an external component, or no dedicated capsule is more rational is acceptable. Please explain the evidence and trade-offs rather than forcing a capsule-shaped answer.

## 7. Expected deliverable

Please provide one independent initial design document containing:

1. Your problem definition and proposed scope.
2. Your interpretation of the two current information areas, including any revised classification.
3. Core requirements, non-goals, and boundaries.
4. Your proposed conceptual model and an explanation of why it is appropriate.
5. At least one plausible alternative and the trade-offs against your preferred approach.
6. Main failure modes and how the design would detect or handle them.
7. A small, practical verification plan with observable acceptance criteria.
8. Open questions, assumptions, and points where you disagree with this request or its historical assumptions.

Clearly distinguish source-confirmed facts, owner-stated intent, your inference, your proposal, and unknowns. Do not present an untested property as a verified guarantee.

## 8. Review boundary

For this first pass:

- Do not write implementation code.
- Do not update the L-Capsule README or other LUMA normative documents.
- Do not treat this request as permission to migrate old Capsule assets.
- Do not change LUMA phase gates or G01–G25 statuses.
- Keep your proposal independently attributable, with its source basis and limitations stated.

After the independent proposal is available, it can be compared with other independent proposals, challenged, and revised. Agreement between reviewers will not by itself count as proof.

---

**Request origin:** LUMA project owner  
**Prepared by:** ChatGPT / Nexus  
**Requested response:** Muse (Kurokawa-san)
