# Delivery Guide (Instructors)

## Pedagogy Principles

1. **Code first, theory second.** Show a broken or incomplete agent, then explain why.
2. **Active checkpoint every 20 minutes.** Don’t lecture for 60 minutes straight.
3. **Real war stories.** Every session should have one production failure story.
4. **Application checkpoints, not recall.** “Fix this broken loop” > “Name the five parts of an agent.”
5. **Peer review before showcase.** Participants critique each other before the instructor does.

## Session Timing

| Session | Concept | Exercise | Review |
|---------|---------|----------|--------|
| 01 Foundations | 20 min | 25 min | 15 min |
| 02 Agent Loop | 15 min | 35 min | 10 min |
| 03 Tools/MCP | 20 min | 30 min | 10 min |
| 04 RAG | 20 min | 30 min | 10 min |
| 05 Evals | 10 min | 15 min | 5 min |
| 06 Patterns | 25 min | 25 min | 10 min |
| 07 Multi-Agent | 20 min | 30 min | 10 min |
| 08 Observability | 20 min | 30 min | 10 min |
| 09 Production | 30 min | 45 min | 15 min |
| 10 Failures | 15 min | 35 min | 10 min |
| 11 Capstone | — | 75 min | 15 min |

## Using Starter vs Solution

- **Starter code**: Distribute this before the session. It is intentionally broken or incomplete.
- **Solution code**: Show only after participants have genuinely attempted the exercise. Use as a comparison, not a handout.
- **Never paste solutions into chat** while participants are mid-exercise.

## Checkpoint Pattern

```
Explain concept (5 min)
Show broken code (3 min)
Participants fix it (12 min)
Discuss + reveal solution (5 min)
```

## Common Instructor Mistakes

- Spending too long on LLM internals. This course is about systems, not model architecture.
- Skipping the zombie test. It’s not optional — it catches infinite loops in production.
- Rushing Session 9. Production + security + governance is the most enterprise-valuable session.
