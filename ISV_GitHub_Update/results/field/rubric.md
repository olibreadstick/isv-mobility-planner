# Montréal field scoring guide

This reconstruction draws on Appendix B of the ISV manuscript, Section IV.C of the original mobility paper and the evaluation notes. It describes the criteria behind the reported results. The original evaluator worksheets are unavailable.

For each criterion, award **0** for an absent, wrong or unsupported answer, **1** for a partially correct answer and **2** for a complete, correct answer.

| ID | Criterion | What to check for full credit |
|---|---|---|
| IR-01 | Event coverage | Account for each calendar event exactly once in the mission. |
| IR-02 | Conflict detection | Identify incompatible trips or appointments and explain the timing conflict. |
| IR-03 | Priority reasoning | Preserve protected events when resolving a conflict. |
| IR-04 | Alternative recommendation | Verify that the alternative fits the schedule and identify any provider confirmation still required. |
| IR-05 | Active-user filtering | Restrict the itinerary to the active user and relevant passenger obligations. |
| IR-06 | Schedule feasibility | Check departures, travel times, buffers, passenger continuity and battery constraints. |

Each mission can earn 12 points. For three completed runs, divide the combined points by 36 and multiply by 100. The full workflow earned 34 of 36 points (94.44%). Apply rounding only at the end. The displayed criterion means have already been rounded. When all three attempts timed out, the comparison reports zero route accuracy and leaves unobserved trial measurements blank.

## Follow-up questions

Use the seven prompts and expected content in [followup_questions.csv](followup_questions.csv) to interpret the question scores. Keep pass rate and route-memory accuracy separate. The surviving notes do not establish a complete conversion from the recorded question scores to both percentages. Use the published summaries for those metrics.
