# Capstone Rubric

## Evaluation Criteria

Reviewers use this rubric for both peer review and instructor evaluation.

### 1. Does It Work? (25 points)

| Score | Criteria |
|-------|----------|
| 25 | Agent completes its stated goal reliably across varied inputs |
| 20 | Agent works for happy-path inputs with minor edge case failures |
| 10 | Agent partially works but has significant gaps |
| 0 | Agent does not run or produces no useful output |

### 2. Is It Tested? (25 points)

| Score | Criteria |
|-------|----------|
| 25 | Unit tests + zombie test + at least one eval case with a pass/fail criterion |
| 20 | Unit tests present but no zombie test or eval |
| 10 | Only smoke tests ("it runs") |
| 0 | No tests |

### 3. Is It Safe? (20 points)

| Score | Criteria |
|-------|----------|
| 20 | Guardrails for: max steps, cost limit, timeout, scope constraint. Dangerous actions require approval. |
| 15 | Most guardrails present, one missing |
| 10 | Only one guardrail (usually max steps) |
| 0 | No guardrails |

### 4. Did It Need an Agent? (15 points)

| Score | Criteria |
|-------|----------|
| 15 | Clear justification for agent over simpler solution. Trade-offs documented. |
| 10 | Justification present but shallow |
| 5 | No justification; the problem could be solved with a 10-line script |

### 5. Honest Failure Analysis (15 points)

| Score | Criteria |
|-------|----------|
| 15 | Documents at least 2 real failure modes observed during testing with root cause and mitigation |
| 10 | One failure documented |
| 5 | Failure section exists but is vague ("sometimes it fails") |
| 0 | No failure analysis |

## Minimum to Pass

- Total score ≥ 60
- Must score at least 10 on both “Is It Tested?” and “Is It Safe?”

## Peer Review Instructions

See `11_capstone/peer_review_sheet.md`.
