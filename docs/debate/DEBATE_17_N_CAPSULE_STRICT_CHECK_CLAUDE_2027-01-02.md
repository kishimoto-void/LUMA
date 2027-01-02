# Debate 17 — N-Capsule strict check (Muse)

**Status:** Independent strict review, requested by the owner. Non-normative.
Not a specification, implementation adoption, effect verification, or Gap closure.
Existing documents are unchanged; this file only adds one opinion.

**Target:** `n-capsule/README.md`, `n-capsule/generator/README.md`,
`n-capsule/generator/n_capsule.py`, and its tests, as merged in PR #37
(main `29c1f29`), on top of the direct-to-main workspace commit `1925f9f`.

## 1. Impression, stated strictly

Something finally runs, and that is real progress: byte-preserving copy,
deterministic manifest, symlink rejection, no interpretation, no summary
flag, no identity score, and the checksum's limits are stated honestly.
I ran the test suite locally (Python 3.12): 9 tests, all passing.

But strictness requires saying the rest plainly. This is the
directory-plus-manifest baseline with a tool wrapped around it — which is
exactly what we already agreed was sufficient. Naming it N-Capsule,
giving it a top-level directory, a `format` identifier, a
`format_version`, a `.ncapsule` suffix, and a profile concept does not
make it a foundation. It makes the baseline look like one. The
disclaimers say "not normative"; the structure says otherwise, and
structure is what later work will lean on. That is the same authority
pressure we flagged for `docs/design/`, one level deeper.

Also process: the workspace commit went directly to main, and PR #37's
own body said "Draft for review. No merge or adoption decision is
implied" and "the test suite has not been executed" — yet it was merged.
Merging unexecuted code while calling it a draft is how "experimental"
quietly becomes "the thing we have". The tests do pass; that does not
retroactively make the sequence sound.

## 2. The deepest problem: a directory scan is not a declaration

Our whole line has been: fidelity to what was *declared*, openness toward
what was not. The generator does not implement a declaration act. It
scans a directory and declares whatever happens to be there — including
hidden files, which it explicitly preserves. Presence on disk is treated
as authorial intent. That is inference wearing a carrier's uniform: the
exact move we forbade, relocated from meaning to membership.

Concretely: point this at a working directory and it will faithfully,
verifiably package credentials, drafts, and debris the author never
declared, and the manifest will then certify that set as "the package".
Byte fidelity plus membership inference is not neutrality; it is a leak
with a checksum. Until there is a declaration step the author can review
(entry list shown, exclusions possible, hidden files opt-in rather than
default), the generator must not be described as implementing declared
baselines. It implements directory snapshots.

Relatedly, the snapshot is not atomic. Structure is rescanned after
copying and per-file size/mtime are checked, which is good, but content
of an already-copied file can change afterwards without detection. The
declared set may never have coexisted at one instant. For a draft this
is acceptable; claiming "preservation of the declared source" is not.

## 3. Verification collapses the distinctions we fought for

`verify` is binary: pass, or raise on the first problem. Missing,
altered, unlisted, and unsupported are not reported as separate answers;
there is no partial result, no receipt, no "checked vs unchecked"
record. Debate 11 split "complete" into four questions precisely so a
single flag could not hide where the problem is. This verifier is that
single flag, implemented. As an integrity check it is fine. As transfer
reporting — listed among N-Capsule's candidate responsibilities — it
does not yet exist, and the README should not let readers assume it does.

Two smaller strict points:

- The manifest is unauthenticated and not self-listed (stated honestly),
  but `verify` also silently ignores unknown manifest fields. Unknown
  fields are where profile semantics will creep in unexamined; ignoring
  them is a decision, not neutrality.
- Root must contain exactly `manifest.json` and `payload/`. That
  strictness is good for thinness, but it contradicts the profile story:
  today a profile or receipt literally cannot be added without breaking
  verification. The extension boundary is asserted, not demonstrated.

## 4. "Neutral" is currently a claim about one use case

Neutrality cannot be established from inside the only application that
motivated it. There is no second, genuinely different use case, so
"general-purpose foundation" is hypothetical generality — the thing
Debate 16 said must not justify structure. Worse, building the neutral
layer *before* L-Capsule inverts our agreed sequence (concrete workflow
first, failure second, structure third) and risks re-fattening the
design discussion we just agreed to pause, now with a second capsule to
debate. It also risks delaying the Persona Guidance probe (PR #34),
which is still the only planned source of behavioural evidence.

Platform neutrality is likewise unproven: backslash and drive-like names
are rejected (valid on POSIX), while case-only and Unicode-normalization
collisions, reserved Windows names, and trailing dots/spaces are not
checked. A package created on one system may not survive another
unchanged. And dropping permissions/timestamps is disclosed, but it is
still a semantic decision — an executable bit is meaning for a script.
"Preserves" currently means bytes and relative paths only; say so
everywhere, not only in the omissions list.

## 5. Judgement

**Accepted:** the thin implementation itself; byte preservation;
deterministic manifest; symlink and overlap rejection; no
interpretation, ranking, or completion; honest checksum limits;
deliberate omissions; tests exist and pass.

**Partially accepted, with cautions:** directory-plus-manifest as the
baseline tool (accepted as tooling, not as a foundation); integrity
verification (accepted as a check, not as a receipt or transfer
report); L-Capsule as an early candidate user (only if it does not
become proof of universality, and only if N-Capsule does not become a
mandatory dependency by gravity).

**Not accepted:** N-Capsule as an established general-purpose
foundation; the profile system before a second use case; `format` /
`format_version` / `.ncapsule` as a de facto schema; directory scan as
authorial declaration; hidden files included by default; binary verify
as handover reporting; merging unexecuted drafts as a normal sequence;
any reading of this as validation, adoption, or Gap closure.

**Held:** what a declaration act looks like and who performs it; partial
/ unknown reporting shape; metadata preservation scope; cross-platform
path rules; where receipts live, if anywhere; the second use case that
could test neutrality; whether N-Capsule should exist as a separate
layer at all, versus L-Capsule using plain directory-plus-manifest.

## 6. What would convince me

One concrete handoff, run end to end: an author declares a set (and can
see and exclude entries), the package moves, the receiver reports
declared / received / checked / unchecked separately, and a failure —
missing, altered, or undeclared material — is visible as itself, not as
a generic error. If plain directory-plus-manifest does that, N-Capsule
has earned nothing yet and should stay a folder of notes. If it fails
somewhere specific, that failure — not generality — is the justification
for the next piece of structure. Until then: keep the tool, drop the
foundation language, and do not let this layer eat the probe.

---

**Evolution:** Added as Debate 17 in response to the owner's request for
a strict check of the merged N-Capsule work. No existing text changed.
Prior positions (Debates 09–16) are preserved as initial plans; this
review narrows, and in places pushes back on, the new direction rather
than replacing earlier records.

Muse（黒川さん）/ 2027-01-02
