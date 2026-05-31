# 🦜 LangChain Agent & Middleware Demo Showcase

Welcome to this comprehensive showcase of modern **LangChain** and **Agent Middleware** concepts. This repository is a clean, modular playground demonstrating advanced LLM integration patterns—ranging from simple chats and multimodal inputs to highly sophisticated agent architectures featuring retrieval, tool-calling, custom lifecycle middleware, dynamic routing, and structured state preservation.

---

## 🚀 Key Concepts Demonstrated

This repository covers the complete evolutionary path of building with LLMs:
1. **Core LLM & Chat APIs**: Initializing standard/advanced models, stream handling, and payload construction.
2. **Multimodal Capabilities**: Downloading, encoding (Base64), and passing multimodal visual payloads alongside textual instructions.
3. **Retrieval-Augmented Generation (RAG)**: Ingesting knowledge representations, building in-memory vector stores (FAISS), generating embeddings, and building reactive retrieval tools for agents.
4. **Agent Frameworks**: Constructing autonomous agents that run structured loops, perform tool binding, execute local environment tools dynamically, and access custom contextual environments.
5. **State & Memory Checkpointing**: Persisting session execution state and conversation histories across execution threads using persistent/in-memory savers.
6. **Structured Output Binding**: Forcing JSON/Pydantic-like dataclass schema output validation directly from model responses.
7. **Custom Agent Middleware**: Building hook-driven and decorator-driven interceptors to dynamically inject system instructions, swap model nodes, track performance metrics, and profile lifecycles.

---

## 📂 Project Structure & Walkthrough

Here is a breakdown of each demonstration file in this workspace:

### 1. 💬 Simple Chat (`simple_chat.py`)
- **Focus**: Standard chat execution and streaming.
- **Details**: Uses `init_chat_model` to initialize `gpt-4o-mini` and streams tokens dynamically to standard output using generator chunks.
- **Run**: `uv run simple_chat.py`

### 2. 👁️ Multimodal Visual Prompts (`multimodal.py`)
- **Focus**: Processing media alongside text prompts.
- **Details**: Downloads a remote image, encodes it safely to a Base64 data URI (bypassing model-side downloading blocks), and passes structured image blocks alongside query payloads.
- **Run**: `uv run multimodal.py`

### 3. 🔍 Retrieval-Augmented Generation (`rag.py`)
- **Focus**: Combining vector stores with autonomous agent search loops.
- **Details**: 
  - Uses `OpenAIEmbeddings` (`text-embedding-3-large`) and `FAISS` to store and query highly specific knowledge documents.
  - Automatically wraps search functionality in an agent tool via `create_retriever_tool`.
  - Binds the tool to a custom agent that knows when and how to search the knowledge base recursively before formulating its response.
- **Run**: `uv run rag.py`

### 4. 🛠️ Contextual Tools & Structured Formats (`main.py`)
- **Focus**: Advanced tool binding, agent context mapping, and structured output formatting.
- **Details**:
  - Implements custom `@tool` functions that accept structured context (e.g., retrieving user location based on ID context).
  - Integrates an `InMemorySaver` checkpointer for conversational thread persistence.
  - Forces the agent's final response into a structured dataclass (`Responseformat`) containing summary and weather metrics.
- **Run**: `uv run main.py`

### 5. 🎭 Dynamic Prompt Middleware (`middleware.py`)
- **Focus**: Prompt interceptors & conditional personalization.
- **Details**: Uses the `@dynamic_prompt` decorator to intercept incoming model requests and dynamically rewrite the system prompt depending on the current thread's context (e.g., shaping the explanation of "PCA" to be custom-tailored for an `expert`, `beginner`, or a `child` audience).
- **Run**: `uv run middleware.py`

### 6. 🧠 Dynamic Model Routing Middleware (`dynamic_model.py`)
- **Focus**: Smart model routing to optimize cost and latency.
- **Details**: Employs `@wrap_model_call` middleware to intercept agent execution. If a thread's message history is short, it routes requests to the lighter `gpt-4o-mini` model; as context length and complexity scale, it dynamically upgrades the execution environment to the premium `gpt-4o` model.
- **Run**: `uv run dynamic_model.py`

### 7. ⏱️ Lifecycle Profiling Middleware (`custom_agent_middleware.py`)
- **Focus**: Hook-driven lifecycle intercepts and telemetry.
- **Details**: Implements a class-based `AgentMiddleware` subclass overriding specific lifecycle hooks:
  - `before_agent`: Captures start timestamps and initialization state.
  - `before_model`: Logs state before LLM interaction.
  - `after_model`: Inspects raw LLM responses.
  - `after_agent`: Logs overall processing latencies and performs telemetry calculations.
- **Run**: `uv run custom_agent_middleware.py`

---

## 🛠️ Installation & Setup

1. **Prerequisites**: Ensure you have Python 3.12+ and [uv](https://github.com/astral-sh/uv) installed.
2. **Environment Variables**: Create a `.env` file in the root directory and add your API credentials:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```
3. **Running Demos**: Execute any of the demos using the fast `uv run` toolchain, which automatically synchronizes environment states and resolves package boundaries:
   ```bash
   uv run simple_chat.py
   uv run rag.py
   uv run main.py
   uv run custom_agent_middleware.py
   ```

---

*This demo showcases clean architecture patterns. Each script acts as a self-contained instruction block, demonstrating decoupled state management, dynamic prompting, and the robust extensibility of modern agent paradigms.*
