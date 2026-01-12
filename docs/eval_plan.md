# Evaluation Plan

## Metrics
1.  **Accuracy**: How closely do Agent grades match Human grades? (Ground Truth dataset required).
2.  **Reliability**: Consistency of scores across multiple runs of the same submission.
3.  **Latency**: Time to grade.
4.  **Cost**: Token usage per interview.

## Offline Evaluation
- **Dataset**: `tests/data/golden_dataset.json` containing {submission, rubric, expected_score, expected_feedback}.
- **Tool**: `scripts/benchmark_evaluator.py`.

## Online Evaluation
- **Feedback Loop**: Employers can "thumbs up/down" AI feedback.
- **Audit**: Random sampling of sessions for human review.
