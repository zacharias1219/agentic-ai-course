# Glossary

## Core Concepts

**Chatbot**
A stateless question-answer system. Given input, produces output. No tools, no memory, no planning. Examples: FAQ bots, simple customer service scripts.

**Copilot**
An LLM-powered assistant embedded in a workflow. Suggests actions but humans approve and execute. Example: GitHub Copilot, Notion AI.

**Agent**
A system that perceives, reasons, acts, and reflects in a loop. Has tools it can call, memory it can read, and the ability to take multi-step actions to complete goals without human approval at every step.

**Agentic RAG**
Retrieval-Augmented Generation where the agent decides when and how to retrieve — not a fixed pipeline. The agent may issue multiple queries, filter results, or decide retrieval is unnecessary.

**Context Window**
The maximum number of tokens an LLM can process in a single call. Everything the agent “sees” must fit. Context budgeting is the discipline of managing what goes in.

**Context Budget**
An explicit allocation of tokens across system prompt, tools, memory, retrieved documents, and conversation history. Without budgeting, large retrievals silently push out important content.

**Eval**
An automated test that measures agent behavior against a defined criterion. Unlike unit tests, evals often involve LLM-as-judge or semantic similarity scoring.

**Zombie Test**
An eval that checks the agent terminates correctly when given inputs designed to cause infinite loops or unreachable goals.

**Guardrail**
A constraint enforced at runtime that prevents unsafe or out-of-scope actions. Examples: max steps, cost limit, scope constraint, dangerous-action approval gate.

**HITL (Human-in-the-Loop)**
A design pattern where the agent pauses and asks a human to approve or provide information before continuing.

**Handoff Contract**
A typed schema that defines what one agent must provide when transferring work to another. Prevents silent failures from schema mismatches.

**MCP (Model Context Protocol)**
An emerging open standard for how agents expose and consume tools and context across different frameworks and runtimes.

**A2A (Agent-to-Agent)**
A pattern where one agent calls another agent as a tool. Requires handoff contracts.

**ReAct**
Reasoning + Acting. A pattern where the agent interleaves thought steps and tool calls to solve multi-step problems.

**Reflection**
A pattern where the agent evaluates its own output and revises it before returning a final answer.

**Planning**
A pattern where the agent decomposes a goal into sub-tasks, sequences them, and executes with dependency awareness.

**Observability**
The ability to understand what an agent did, why, and at what cost. Requires structured traces, not just logs.

**OTel (OpenTelemetry)**
An open-source observability framework. The standard for agent traces in production.

**Governance**
The set of policies, checklists, and human oversight mechanisms that make agent deployment safe and auditable in an enterprise context.
