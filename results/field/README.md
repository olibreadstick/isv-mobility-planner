# Montréal field evaluation

Section 6.1 covers the deployed n8n prototype on the Montréal Run 2 scenario. Each configuration was attempted three times. The files here transcribe existing records. They do not contain raw n8n execution exports or complete evaluator worksheets.

## GPT-5.2 configuration comparison

The current manuscript's Table 4 gives the following means. See the [corrected heatmap](ablation_corrected.png) and [scoring guide](rubric.md).

| Criterion | Proposed | LLM-only | Calendar-tool agent |
|---|---|---|---|
| IR-01 Event coverage | 2.00 | 2.00 | 2.00 |
| IR-02 Conflict detection | 2.00 | 2.00 | 2.00 |
| IR-03 Priority reasoning | 2.00 | 2.00 | 2.00 |
| IR-04 Alternative recommendation | 1.33 | 1.00 | 1.00 |
| IR-05 Active-user filtering | 2.00 | 1.00 | 1.00 |
| IR-06 Schedule feasibility | 2.00 | 1.00 | 0.67 |
| Mean route accuracy | 94.44% | 75.00% | 72.22% |

## Files and sources

| File | Contents |
|---|---|
| [ablation_scores.csv](ablation_scores.csv) | Table 4 means for six criteria and three configurations. Final per-trial criterion scores were unavailable. |
| [ablation_summary.csv](ablation_summary.csv) | Route accuracy, completion, response time and approximate token means from Table 4 and Table III of the original paper. |
| [ablation_runs.csv](ablation_runs.csv) | Nine timings and approximate token counts from the run notes and July 30, 2026 baseline discussion. The full workflow also appears in the model comparison. |
| [model_comparison.csv](model_comparison.csv) | Trial totals and timing for 18 completed missions. Six timeout entries represent two reported 0/3 outcomes. Their trial numbers are placeholders. |
| [model_summary.csv](model_summary.csv) | Eight models. Mean latency and route accuracy come from the trial records. Similarity and composite scores follow the original Table IV. |
| [followup_questions.csv](followup_questions.csv) | Seven prompts and condensed response targets from the notes, pp. 20–21. |
| [followup_scores.csv](followup_scores.csv) | 42 question-level records for six GPT models from pp. 22–24. Some values summarize repeated responses. GPT-5.5 question 6 lacks timing and token data. |
| [followup_summary.csv](followup_summary.csv) | Table IV pass rates and route-memory accuracy for all eight models. Only aggregate follow-up results were available for Gemini. |

## Interpreting the records

Page references point to *Runs initial route generation*. The original paper is *Design and Development of an Agentic System for Context-Aware Daily Mobility Services*. Blank cells indicate unavailable measurements or identifiers. The private notes and conversations are excluded.

The GPT-5.2 rescoring on pp. 31–32 gives 11, 11 and 12 points, consistent with 94.44%. Those notes assign 2.00 to IR-04 and 1.33 to IR-06. The corrected heatmap and current Table 4 assign 1.33 to IR-04 and 2.00 to IR-06. The CSV preserves the manuscript means. The trial totals alone cannot establish which criterion lost points on each run. An earlier 88.89% estimate for this configuration was superseded.

The GPT-5.4 mini attribution is provisional. The entries labelled “Current model” on pp. 10–13 match the later score sequence on pp. 32–33. GPT-5.6 Sol follows the retained run order. One Gemini 3.1 Pro Preview entry lacks an explicit trial number. The Gemini records follow pp. 25–30 and Table IV where p. 34 differs. For GPT-5.6 Sol question 5, the consolidated score of 2 on p. 24 supersedes the preliminary 1.33 on p. 22.
