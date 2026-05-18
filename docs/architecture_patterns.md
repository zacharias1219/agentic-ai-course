# Architecture Patterns

A quick reference for the patterns taught in Sessions 5–7.

## ReAct (Reasoning + Acting)

**When to use**: Multi-step research tasks, tool selection problems, anything requiring interleaved thinking and action.

**Core loop**:
```
Thought → Action → Observation → Thought → ...
```

**Failure class it solves**: Jumping to tools without reasoning, or reasoning without acting.

**Watch out for**: Runaway reasoning chains. Add a max-thought-steps limit.

## Reflection

**When to use**: Output quality matters more than speed. Code generation, writing, analysis.

**Core loop**:
```
Generate → Critique → Revise → (repeat N times)
```

**Failure class it solves**: First-draft outputs that are technically correct but low quality.

**Watch out for**: Infinite revision loops. Set a max-revision count. Track whether quality is actually improving.

## Planning

**When to use**: Complex goals with multiple dependent subtasks. Report generation, research pipelines.

**Core loop**:
```
Goal → Decompose → Sequence → Execute (with dependency checks)
```

**Failure class it solves**: Agents that try to do everything at once or execute steps out of order.

**Watch out for**: Over-planning. Some tasks don’t need a plan. Ask: would a human write a plan first?

## Human-in-the-Loop (HITL)

**When to use**: High-stakes actions (deleting data, sending emails, financial transactions), low-confidence decisions.

**Core loop**:
```
Agent proposes action → Human approves/rejects/modifies → Agent executes
```

**Failure class it solves**: Agents acting on incorrect assumptions without a way to correct them.

**Watch out for**: HITL fatigue. If humans approve everything automatically, the loop provides no value.

## Validation Loop

**When to use**: Structured output generation where correctness can be tested (JSON, code, SQL).

**Core loop**:
```
Generate → Validate → If invalid: regenerate with error context → Validate → ...
```

**Failure class it solves**: Silent output corruption from schema mismatches.

**Watch out for**: Max retries must be set. Silent failure after N retries is better than an infinite loop.

## Routing

**When to use**: Multi-agent systems where tasks need to be directed to specialized agents.

**Core pattern**:
```
Input → Router classifies intent → Routes to specialist → Result returned via handoff contract
```

**Failure class it solves**: One monolithic agent trying to do everything, hallucinating outside its expertise.

**Watch out for**: Router classification errors. Test the router independently before testing the full pipeline.

## Handoff Contracts

**Not a pattern but a discipline**: Every agent-to-agent transfer must use a typed schema. No freeform string handoffs.

```python
class ResearchHandoff(BaseModel):
    query: str
    findings: list[str]
    sources: list[str]
    confidence: float  # 0.0-1.0
    next_action: Literal["write", "clarify", "abandon"]
```

**Why it matters**: Without typed contracts, a change in one agent silently breaks another. Changelogs and typed handoffs are the foundation of maintainable multi-agent systems.
