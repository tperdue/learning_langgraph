# LangGraph Learning Lab

I’m using this repository to learn LangGraph by building small Python examples. The highlights below track my progress and show which concepts each script puts into practice.

## Project highlights

### [Basic agent](basic_agent.py)

A command-line example that reads a prompt, sends it to an OpenAI chat model through a single LangGraph node, and prints the final graph state. It was my first exercise in defining shared state with `MessagesState`, connecting a node with edges (`START → prompt_llm → END`), and compiling and invoking the graph. The final state contains both the user prompt and the assistant’s reply.

### [Basic agent with memory](basic_agent_with_memory.py)

Extends the basic agent into a multi-turn conversation. I used LangGraph’s `InMemorySaver` checkpointer and reused a single `thread_id` across calls so the model can respond in the context of earlier turns. The conversation history lasts for the current run.

## Run locally

You’ll need Python 3.12 or later, `uv`, and an OpenAI API key. Create a `.env` file in the project root with `OPENAI_API_KEY` set to your key. If your account can’t access the model configured in `basic_agent.py`, update the model ID to one available to you.

```sh
uv sync
uv run basic_agent.py
uv run basic_agent_with_memory.py
```
