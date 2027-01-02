# N-Capsule Reference Generator

**Status:** Experimental prototype, v0.1.0-draft. This is not a normative specification, production-ready security boundary, or proof of general-purpose compatibility.

## Purpose

The reference generator packages an existing directory tree as an N-Capsule directory. It does not author, interpret, summarize, normalize, rank, or rewrite the source content.

The first implementation is intentionally small and uses only the Python standard library. It is a practical probe of the initial package workflow, not a commitment to Python as the eventual implementation language.

## Scope of v0.1.0-draft

The generator currently:

- copies regular file bytes into a `payload/` directory;
- preserves relative paths, including hidden files and empty directories;
- records each file's byte size and SHA-256 digest in `manifest.json`;
- records directories so empty directory structure is retained;
- provides a separate verification command that checks the manifest against the package contents;
- refuses to overwrite an existing output path;
- rejects symbolic links and non-regular file entries rather than silently following or skipping them.

It does not preserve timestamps, ownership, permissions, ACLs, extended attributes, hard-link relationships, or filesystem-specific metadata. It does not follow external references or include files outside the selected source directory.

## Package layout

```text
example.ncapsule/
├── manifest.json
└── payload/
    ├── document.md
    ├── data/
    │   └── sample.json
    └── empty-directory/
```

The manifest is outside `payload/` and is not included in its own entry list.

## Usage

From this directory:

```bash
python n_capsule.py create PATH/TO/SOURCE PATH/TO/OUTPUT.ncapsule
python n_capsule.py verify PATH/TO/OUTPUT.ncapsule
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

Python 3.9 or newer is required. No third-party packages are needed.

## Initial manifest shape

The current draft uses a deliberately small JSON manifest:

- `format`: the package family identifier (`n-capsule`);
- `format_version`: the draft manifest version;
- `payload_directory`: the fixed payload directory name;
- `entries`: relative-path entries of type `directory` or `file`.

File entries include `size_bytes` and a `sha256` digest. Directory entries preserve the directory tree, including empty directories.

This is an implementation draft, not a finalized schema. Fields and serialization may change after concrete workflow review.

## Integrity and trust boundary

Verification establishes only that the current package structure and file bytes agree with the package's manifest under the checks implemented here.

A matching SHA-256 digest does **not** establish authorship, authenticity, authorization, trustworthiness, truth, safety, or semantic correctness. The manifest itself is not signed or authenticated. A party able to alter both payload and manifest can produce a self-consistent package.

The generator reports what it can check; it must not imply checks it has not performed.

## Deliberate omissions

No profile system, LUMA semantics, automatic metadata inference, MIME detection, compression, encryption, digital signatures, network transfer, content transformation, or LLM interaction is included in this first probe.

Add such behavior only when a concrete workflow demonstrates a need and its boundary can be stated and tested.
