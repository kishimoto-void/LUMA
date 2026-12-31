# Drift-Rate Experiment — Recovered Intent and Reproducibility Plan

**Status:** Partial reconstruction  
**Evidence classes:** Source-confirmed template + project-owner recollection + proposed replication plan.

## 1. Recovered experiment question

The project owner's recollection is that an early experiment compared different Drift allowances to determine which setting produced the most interesting answers.

The remembered conditions were:

- 0% Drift;
- 5% Drift;
- 15% Drift.

The remembered objective was a kind of “Drift-rate championship”: run comparable problems under different conditions, then compare the results for novelty and usefulness.

This 0% / 5% / 15% three-condition experiment is currently **conversation recollection**, not a surviving result record confirmed in the repository.

## 2. What the source confirms

The CHIMERA repository contains a \`Drift-15% ≌ Experiment Template\`.

It defines 15% as an experimental allowance intended to preserve exploratory room and delay immediate convergence to familiar patterns. It explicitly says that 15% does **not** mean a 15% error from the correct answer.

The template uses two transitions:

\`\`\`text
Global Expansion:
x1 + D1?  ≌G→ z1

Macro Contraction:
z1  ≌M→ x2 + D2?
\`\`\`

It asks the experimenter to preserve drift hypotheses and observe changes, rather than force early equality or resolution.

The corresponding intended question is whether delaying early convergence and retaining drift can expose intermediate structures that ordinary direct answering may omit.

## 3. What is not yet confirmed

The files inspected do not establish:
- that 0%, 5%, and 15% were all run;
- how many repetitions each condition received;
- whether the same prompt and model settings were held constant;
- what counted as “interesting”;
- which condition won;
- whether the reported 15% was measured as a quantity or only declared in the prompt;
- whether Diffusion and Convergence were tested as independent operations or only as a two-stage prompt procedure.

The T2 results ledger lists Drift Ablation and Diffusion / Convergence as experiment sections, but its headings are a planned organization, not completed result evidence.

## 4. Important distinction: parameter label versus measured percentage

The template includes \`MIN_DRIFT = 0.15\` and a \`level\` field passed to a solver. This makes the parameter explicit in the proposed interface.

It does not itself define a measurable denominator for “15% of drift.”

Before claiming an objectively controlled 5% or 15% intervention, a replication must define:
- what exactly is being varied;
- what the percentage is a percentage *of*;
- how the condition is enforced;
- how compliance is observed;
- what happens when the model ignores the instruction.

Do not silently reinterpret the original percentage as token count, branch count, probability, semantic distance, or answer error.

## 5. Reconstructed minimum experiment

### Conditions

| Condition | Label | Intended role |
|---|---:|---|
| Baseline | 0% | No explicit Drift allowance / ordinary comparison condition |
| Low Drift | 5% | Limited exploratory deviation |
| Higher Drift | 15% | Greater exploratory allowance |

The labels above reconstruct the remembered comparison. Their operational instructions must be recovered from original prompts if available; otherwise define and version a new operationalization before running.

### Shared controls

Keep constant within each paired comparison:
- exact problem statement;
- exact system / user prompt except the Drift condition;
- model and model version;
- generation parameters;
- context and memory conditions;
- tool availability;
- output budget;
- evaluation rubric.

Randomize output order before human review. Where practical, hide condition labels from evaluators.

### Process

1. Give the same problem to each condition.
2. Preserve the first output and all intermediate branches.
3. Run the same expansion phase for each condition.
4. Run the same contraction / convergence phase for each condition.
5. Preserve rejected candidates and unresolved residuals.
6. Compare both the final answer and the path that produced it.
7. Repeat with more than one problem; do not generalize from a single prompt.

## 6. What “interesting” should mean

Do not collapse all value into one opaque “interestingness” score.

Record separate dimensions, for example:

| Dimension | Review question |
|---|---|
| Novelty | Did the output introduce a non-obvious but intelligible candidate? |
| Relevance | Was the candidate connected to the original problem? |
| Structural value | Did it expose a useful relation, representation, or constraint? |
| Usefulness | Could the candidate guide a next investigation or decision? |
| Coherence | Did the expansion remain internally understandable? |
| Grounding | Were factual claims supported, or clearly marked as hypotheses? |
| Traceability | Can the reviewer identify where the candidate came from? |
| Contraction quality | Did the later phase retain useful branches and reject weak ones for explicit reasons? |

An unexpected or entertaining answer is not automatically a useful discovery. Novelty must be considered alongside relevance and grounding.

## 7. Diffusion / Convergence question

The associated research question is whether expansion and contraction can be carried out as explicit protocol steps without requiring a more elaborate runtime.

A minimal test can compare:
- direct baseline answer;
- Drift-only prompt;
- expansion-only prompt;
- expansion followed by contraction;
- 0% / 5% / 15% conditions using the same two-stage process.

This should determine whether the effect is attributable to Drift, to the expansion/contraction structure, or to their interaction.

## 8. Proposed recording schema

\`\`\`yaml
experiment_id:
problem_id:
condition: "0% | 5% | 15%"
condition_definition:
prompt_version:
model:
model_version:
parameters:
run_id:
initial_output:
drift_candidates: []
expansion_branches: []
contraction_actions: []
retained_candidates: []
rejected_candidates: []
residuals: []
unknowns: []
human_interventions: []
ratings:
  novelty:
  relevance:
  structural_value:
  usefulness:
  coherence:
  grounding:
reviewer_notes:
evidence_status: "planned | executed | partial | invalid"
\`\`\`

## 9. Interpretation rules

- If 15% produces more novelty but less relevance, report that trade-off rather than declaring a winner.
- If 0% performs best, that is a valid result.
- If conditions do not differ, report no observed difference under those conditions.
- If the percentage cannot be enforced or measured, report the conditions as prompt labels rather than quantitative Drift levels.
- A single run cannot establish a stable optimum.
- Preserve negative and inconclusive runs.

## 10. Recovery status

- **Source-confirmed:** 15% Drift template; Global Expansion and Macro Contraction; early convergence delay; branch / difference observation; 0.15 parameter declaration.
- **Conversation recollection:** a 0% / 5% / 15% “interesting answer” comparison or championship.
- **Not found in inspected result files:** a completed ranking or winning percentage.
- **Next recovery target:** original comparison prompts, experiment transcripts, and any results not yet stored in CHIMERA.
