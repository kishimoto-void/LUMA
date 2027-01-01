# L-Capsule

L-Capsule is a new design workspace for a capsule intended specifically for LUMA.

**Status:** Initial exploration. This README is an orientation note, not a specification or implementation approval.

## Current purpose

The current direction is to investigate a way to retain and transfer information used by LUMA, especially:

- information with a general or broadly reusable character (the exact boundary of "universal" information remains to be defined);
- strict character-definition materials, including Markdown documents whose wording and structure may carry requirements.

These are initial information domains, not a finalized data model. The design may separate, combine, or reject them if the evidence supports a better approach.

## Design intent to revisit

The earlier Capsule research explored a carrier that would preserve source information during transfer without having a central LLM interpret, summarize, normalize, or rewrite it before delivery. The intent was to let each receiving LLM examine the same source material independently, using its own capabilities and context.

This is remembered design intent to be examined and tested, not a verified technical property or a binding architecture.

In particular, identical source bytes do not guarantee identical tokenization, context availability, interpretation, or behavior across different Host models. L-Capsule must define precisely what it can guarantee and what remains the responsibility of the Host.

## Design freedom

L-Capsule is being designed from a clean starting point. Existing Capsule names, hashes, protocols, schemas, module boundaries, and implementation choices are not constraints. Reuse is permitted only when independently justified.

No runtime, transport mechanism, security model, serialization format, or internal architecture is established by this folder.

L-Capsule is not automatically a mandatory LUMA component. Its relationship to LUMA must be justified by concrete requirements and later review.

## Working rule

Prefer a design that is clear, proportionate, implementable, and testable. Do not add complexity merely to preserve historical terminology or to make the design appear original.

See [the independent design request](../docs/debate/DEBATE_09_L_CAPSULE_INDEPENDENT_DESIGN_REQUEST_MUSE_2027-01-01.md) for the first design task.
