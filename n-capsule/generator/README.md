# Directory Snapshot Generator (experimental)

**Status:** Experimental local tool, revised after the strict review in Debate 17. This is not a normative N-Capsule format, production-ready security boundary, transfer protocol, or proof of general-purpose compatibility.

## Purpose

This tool creates a directory snapshot from a **human-reviewed selection plan**. It copies selected file bytes into a package directory and writes a manifest listing the selected entries and file digests.

The tool does not author, interpret, summarize, normalize, rank, or rewrite source content. Its current output is a simple directory plus manifest. Whether that is sufficient for any distinct capsule standard or separate N-Capsule foundation remains undecided.

## Workflow

Generation is deliberately a two-step action:

1. **Plan:** inventory candidate files and empty directories. The plan marks paths containing hidden components (a component beginning with `.`) as unselected by default. Other candidates are selected by default.
2. **Review and approve:** inspect the complete candidate list, set individual `selected` values to `true` or `false`, and set the top-level `approved` value to `true`. This is an operator action, not an authenticated signature or proof of authorship.
3. **Create:** the generator checks that the source inventory still matches the reviewed plan, copies only selected entries, compares copied bytes with the reviewed digests, and rescans the source to detect changes during creation where possible.
4. **Verify:** the receiver can run a local integrity check that reports declared, received, checked, unchecked, and issue details separately.

The selection plan contains candidate paths and file digests, including excluded candidates. Keep it private if the inventory itself is sensitive. The plan file is not copied into the package.

## Usage

From this directory:

```bash
python n_capsule.py plan PATH/TO/SOURCE PATH/TO/selection.json
```

Review `selection.json` in a text editor. Exclude any unwanted entries, explicitly opt in to any hidden entry that should be included, and set:

```json
{
  "approved": true
}
```

Do not replace the existing `entries` array; the example above only shows the approval field. Then create the package:

```bash
python n_capsule.py create PATH/TO/SOURCE PATH/TO/package --selection PATH/TO/selection.json
python n_capsule.py verify PATH/TO/package
```

The package directory has no required filename suffix.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The CI workflow tests Python 3.10 and 3.12. No third-party Python packages are required.

## Current package layout

```text
package/
├── manifest.json
└── payload/
    ├── document.md
    └── data/
        └── sample.json
```

The manifest records only selected files and explicitly selected empty directories. Parent directories needed to hold selected entries are structural and derived from those selected paths. The manifest is outside `payload/` and is not included in its own entry list.

The prototype manifest contains an `entries` array. File entries record a relative path, byte size, and SHA-256 digest. Directory entries record an explicitly selected empty directory. The implementation does not claim a stable schema, a format identifier, a format-versioning contract, or compatibility with other tools. Unknown manifest and entry fields are reported as unsupported rather than silently ignored.

## What “preserved” means here

The current tool preserves:

- selected regular-file byte content;
- selected relative path names, within the conservative portable path subset enforced by the tool;
- explicitly selected empty directories.

It does **not** preserve file permissions or executable bits, timestamps, ownership, ACLs, extended attributes, hard-link relationships, or other filesystem-specific metadata. An executable file may therefore not remain executable after packaging. The tool is not a lossless filesystem archive.

The path checks reject several names that are unsafe or ambiguous on common desktop filesystems, including backslashes, drive-prefixed names, Windows reserved device names, trailing dots/spaces, control, format, and surrogate code points, non-NFC names, and case-folding collisions. This is a conservative compatibility filter, not a guarantee that every operating system, filesystem, or path-length limit will behave identically.

## Source-change handling

The planner hashes candidate files. During creation, the tool checks the copied bytes against the reviewed plan and inventories the source again after copying. Detected changes cause creation to fail.

This is best-effort change detection, **not an atomic filesystem snapshot**. The tool does not lock the source tree or use filesystem snapshot facilities. Do not modify the source while planning or creating a package.

## Verification report and limits

`verify` is a **local package-integrity report**, not a transfer receipt or a record of a sender/receiver handoff. It does not prove that a network transfer occurred or identify who sent or received a package.

The report distinguishes:

- **declared:** entries listed in the manifest;
- **received:** files and directories currently observed inside the package at verification time. This is an observation label, not evidence that a transfer event occurred;
- **checked:** files whose size and digest were computed, plus directory structure checked;
- **unchecked:** declared entries that could not be checked;
- **issues:** separate categories such as missing, altered, undeclared, unsupported, type mismatch, and unsupported manifest fields.

The command prints JSON. It exits with code 0 for a valid report, 1 when the report contains integrity or support issues, and 2 for a command or input error.

A matching SHA-256 digest establishes only agreement with the current, unauthenticated manifest. It does **not** establish authorship, authenticity, authorization, trustworthiness, truth, safety, or semantic correctness. A party able to change both payload and manifest can make them self-consistent.

Extra package-root items and unknown manifest fields are reported as unsupported. No profile or extension mechanism is currently implemented.

## Deliberate non-goals

This prototype does not include content interpretation, automatic metadata inference, MIME detection, profile support, receipts, network transfer, compression, encryption, digital signatures, authenticity verification, metadata restoration, or LLM interaction.

Add behavior only when a concrete workflow demonstrates a need and the behavior can be described and tested. A directory plus manifest remains the baseline; this tool does not by itself justify a separate capsule format or establish N-Capsule as a general-purpose foundation.
