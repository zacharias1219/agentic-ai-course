# Agentic AI: From Zero to Production

A 10-hour, hands-on, code-first curriculum for building real AI agents — not demos.

## Who This Is For

- AI/ML engineers who want to move from prototype to production
- Technical researchers building multi-agent systems
- Enterprise teams evaluating agent architectures

## What You Will Build

By the end of this course you will be able to:

- Decide **when** agents are appropriate (and when they are not)
- Build single-agent and multi-agent systems from scratch
- Use tools, structured outputs, memory, RAG, and MCP
- Evaluate, trace, and debug agent behavior
- Deploy agents safely in enterprise environments with governance guardrails
- Deliver a working capstone project with tests and failure analysis

## Curriculum Map

| Module | Topic | Key Skills |
|--------|-------|------------|
| `00` | Pre-Assessment | Calibration |
| `01` | Foundations | Decision framework, cost/complexity |
| `02` | Agent Loop | Core loop, termination, cost limits |
| `03` | Tools + Structured Outputs + MCP | Typed tools, schemas, MCP |
| `04` | Memory + RAG + Context | Retrieval, chunking, budgeting |
| `05` | Eval Basics | Success criteria, zombie test, evals as code |
| `06` | Design Patterns | ReAct, reflection, planning, HITL, validation |
| `07` | Multi-Agent | Routing, handoffs, team practices |
| `08` | Advanced Eval + Observability | Mocked tests, A/B, OTel traces |
| `09` | Production + Security + Enterprise | Sandboxing, integrations, governance |
| `10` | Failure Modes | Loops, injection, overreach, incident response |
| `11` | Capstone | End-to-end build + showcase |
| `12` | Post-Course | 30/60/90-day roadmap |

## Installation

```bash
git clone https://github.com/zacharias1219/agentic-ai-course.git
cd agentic-ai-course
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python setup/verify_environment.py
```

See `setup/install.md` for platform-specific instructions.

## How to Use This Repo

1. Read the `concept_notes.md` in each module folder
2. Work through `exercises.md`
3. Complete the `starter/` code (intentionally incomplete)
4. Run `pytest` to check your work
5. Only then compare with `solution/`
6. Never open `solution/` first — you will learn nothing

## Running Tests

```bash
# All tests
pytest

# Single module
pytest 02_agent_loop/tests/

# With output
pytest -v 05_eval_basics/tests/
```

## Capstone

See `11_capstone/` for four project options, a rubric, and showcase instructions.

## Folder Structure

```
shared/          # Reusable config, models, guardrails, evals
data/            # Datasets, eval sets, knowledge base
docs/            # Guides, glossary, rubric, checklists
setup/           # Installation and verification
00–12/           # Numbered module folders
```

## License

MIT — see `LICENSE`.
