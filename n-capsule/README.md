# N-Capsule workspace — experimental directory snapshot tool

**Status:** Exploratory workspace. It currently contains a small directory-snapshot tool with a reviewed selection step and a local integrity checker. It is not a normative capsule format, a proven general-purpose foundation, or an adopted dependency of LUMA.

## 1. Current purpose

This workspace explores a narrow question:

> Can an ordinary directory plus a manifest, supported by a small tool for reviewed selection and integrity checking, handle a concrete handoff requirement?

The current implementation is intentionally a tool around the directory-plus-manifest baseline. Naming this workspace N-Capsule does not establish that a separate capsule layer or universal format is necessary.

The name **Neutral Capsule** is retained as a working label for the exploration. Neutrality across different applications has not been demonstrated; a second, genuinely different use case has not yet been evaluated.

## 2. Current implementation

The experimental [directory snapshot generator](generator/README.md) provides:

- a candidate inventory and human-reviewable selection plan;
- hidden-path exclusion by default, with explicit opt-in through review;
- package creation from an approved selection plan;
- byte-size and SHA-256 recording for selected files;
- a local integrity report that distinguishes declared, received, checked, unchecked, and issue states.

The tool is not a transfer protocol or receipt system. It does not authenticate a manifest or preserve all filesystem metadata. Its current boundaries and limitations are documented in the generator README.

## 3. Relationship to L-Capsule

L-Capsule remains a separate LUMA-oriented design workspace. N-Capsule is not currently a mandatory dependency of LUMA or L-Capsule.

L-Capsule may be used as an early concrete workflow for testing whether directory-plus-manifest handling is sufficient. That does not prove the approach is general-purpose, and L-Capsule-specific concepts must not be moved into this workspace without an independently demonstrated need.

No profile architecture is currently implemented or adopted.

## 4. Working principles

- **Declaration before packaging:** the tool must not treat mere presence on disk as authorial selection. The candidate list must be reviewable; the operator must explicitly approve the selection.
- **Hidden paths are excluded by default:** a hidden path is not silently included. It can be selected only through an explicit review action.
- **Preservation claims stay narrow:** the current implementation preserves selected file bytes, relative paths within its enforced portable subset, and explicitly selected empty directories. It does not preserve complete filesystem metadata.
- **Integrity is not authenticity:** a matching digest is evidence of agreement with an unauthenticated manifest, not proof of origin or trust.
- **Reports distinguish states:** a local integrity report is not a transfer receipt and must not imply an event it cannot observe.
- **Unknown extensions are visible:** unsupported fields and extra package-root items are reported rather than silently ignored.
- **Complexity needs a concrete failure:** a dedicated format, profile system, receipt, protocol, or additional metadata belongs only after a specific workflow demonstrates that the simpler baseline is insufficient.

## 5. Open questions

- Does the reviewed directory-plus-manifest workflow solve a real handoff problem end to end?
- What declaration and approval mechanism is appropriate for actual users and workflows?
- Which metadata, if any, must be preserved for a concrete use case?
- Are the current path restrictions sufficient for the intended systems, or too restrictive?
- Is a separate transfer record necessary, and what observable event would it actually record?
- Does a second, materially different use case reveal a requirement that the current tool cannot meet?
- Is there any concrete reason for N-Capsule to exist as a distinct layer rather than as a small tool or L-Capsule's use of ordinary files and a manifest?

These questions remain unresolved. This README does not select a schema, serialization contract, compatibility promise, profile model, or implementation language.

## 6. Status and next step

The next step is to exercise the reviewed-selection and integrity-report workflow with a concrete handoff, including deliberate missing, altered, undeclared, and unsupported cases. The result should be recorded as observed evidence with its environment and limitations.

Until such evidence exists, treat this as an experimental directory-snapshot tool in an exploratory workspace—not as an established neutral capsule foundation.
