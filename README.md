
# 🤖 IntelliBot: Native Tool-Calling Autonomous AI Agent

IntelliBot is a state-of-the-art, cyberpunk-themed autonomous intelligence system built with **LangChain** and powered by the **Gemini 3.5 Flash** large language model. This system leverages state-of-the-art native **API-level tool calling** mechanics to dynamically route complex user queries across an ecosystem of real-time web search engines, live currency exchange APIs, local weather intelligence services, mathematical computation chains, and structured reference frameworks.

Unlike legacy text-parsing agent architectures, IntelliBot relies on structured tool binding to completely bypass brittle regex parsing loops, delivering maximum system reliability, low execution latency, and deterministic schema conformity.

---

## 🌌 System Architecture

IntelliBot functions by establishing an autonomous execution loop driven by native functional tool invocation parameters:

1. **User Query Ingestion**: The user inputs raw, multi-layered text inquiries into the custom Streamlit terminal.
2. **Native Tool Routing**: Instead of relying on a slow text-based *Thought ➔ Action ➔ Action Input* plain-text loop, the Gemini model outputs a structured JSON argument layout directly specifying which function to invoke.
3. **Parallel Schema Validations**: Arguments intended for custom tools undergo strict data typing and parameter constraints enforced by structural **Pydantic** parameter configurations.
4. **Context Injection & Execution Assembly**: Executed API and wrapper payloads are returned to the agent context workspace, where the engine compiles the final analytical answer.


```

```text
SUCCESS: Updated tool-calling-focused README-v2.md generated successfully.


```

+------------------+         +----------------------------+         +------------------------+
|                  |  Input  |                            |  Plan   |                        |
|  Streamlit UI    |-------->|    LangChain Agent Core    |-------->|  Agent Executor Loop   |
| (Terminal Panel) |<--------| (Gemini Native Tool Calls) |<--------| (Structured Arguments) |
|                  | Output  |                            | Context |                        |
+------------------+         +----------------------------+         +------------------------+
|
+----------------------------+----------------------------+
|             |              |              |             |
v             v              v              v             v
[DuckDuckGo] [WeatherStack] [ExchangeRate]  [Wikipedia]   [LLMMathChain]
Web Search     Real-Time API   Currency Pair  Knowledge Base  Exact Calc

```

---

## 🛠️ Integrated Agent Tooling System

The agent is fully armed with a decoupled, modular suite of specialized functions imported dynamically from `tools.py`:

* **🔍 DuckDuckGo Search Tracker**: Performs raw live web indexing scrapes to track real-time current developments, headlines, and breaking changes.
* **🌤️ WeatherStack Intelligence**: Hits real-time global weather nodes to resolve precise atmospheric structures, temperature readings, and climate matrices for explicit geographic locations.
* **💱 Global Currency Pair Converter**: Uses strict structured **Pydantic mapping schemas (`CurrencyInput`)** to safely make authenticated REST payloads to currency conversion parameters (`exchangerate-api`), executing multi-layered mathematical conversions automatically.
* **📚 Wikipedia Deep Knowledge Graph Query**: Targets high-density historical queries and baseline background knowledge frameworks via indexed API wrapper definitions.
* **🧮 Enhanced LLM Math Calculator**: Leverages LangChain's internal `LLMMathChain` pipeline to completely eliminate LLM hallucination over decimal arrays, compounding formulas, and dense engineering math targets.

---

## 🗂️ Repository Structure

```text
├── agents.py          # Primary application execution node containing UI definitions and AgentExecutor loop
├── tools.py           # Decoupled tool orchestration manifests containing individual tool schemas
├── requirements.txt   # Global python package dependency matrix
└── README.md          # Comprehensive architectural manual

```

---

## 🚀 Rapid Deployment & Installation Blueprint

### 1. Clone the Target System Environment

```bash
git clone <repository-url>
cd intellibot-ai-agent-using-langchain

```

### 2. Isolate Dependencies (Virtual Environment Isolation)

```bash
# Instantiate Python virtual environment container
python -m venv venv

# Activate on Linux / macOS Terminal nodes:
source venv/bin/activate

# Activate on Windows PowerShell nodes:
.\\venv\\Scripts\\Activate.ps1

```

### 3. Synchronize Package Matrix

Install the exact production dependencies required to maintain system functionality:

```bash
pip install -r requirements.txt

```

### 4. Inject Environmental Authentication Credentials

Create a `.env` initialization configuration file in the root level of your environment to store your system keys securely:

```env
GOOGLE_API_KEY="your_gemini_api_key_goes_here"

```

### 5. Launch the Intelligence Cluster

Run the central execution node to spin up the local serving interface:

```bash
streamlit run agents.py

```

---

## 📟 Production Code Overview

### Central Execution Subsystem (`agents.py`)

This script pulls structural prompt structures natively out of the secure upstream hub, configures the underlying tool schemas into the model execution context, and styles the user dashboard using rich embedded CSS injection.

```python
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_classic import hub
import streamlit as st

# Import decoupled tool definitions
from tools import *

# Pull the tool calling prompt blueprint (explicitly mapped for tool-calling APIs)
prompt = hub.pull("hwchase17/openai-tools-agent")

# Initialize the generative model
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

# Construct the native tool calling agent instance
agent = create_tool_calling_agent(
    llm=llm,
    tools=[search_tool, get_weather_data, convert_currency, wikipedia, calculator],
    prompt=prompt
)

# Wrap agent logic inside the execution loop
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather_data, convert_currency, wikipedia, calculator],
    verbose=True,
    handle_parsing_errors=True
)

```

### Decoupled Core Tooling Manifests (`tools.py`)

Tools are cleanly decoupled to allow for independent optimization, argument verification via abstract schemas, and isolated testing operations.

```python
from langchain_core.tools import tool
from pydantic import BaseModel
import requests

class CurrencyInput(BaseModel):
    base_currency: str
    target_currency: str
    amount: float

@tool(args_schema=CurrencyInput)
def convert_currency(base_currency: str, target_currency: str, amount: float) -> str:
    \"\"\"Converts an amount from base_currency to target_currency via a native Pydantic schema validation input.\"\"\"
    url = f'[https://v6.exchangerate-api.com/v6/3ff3481a6d6989b90e3bc8a7/pair/](https://v6.exchangerate-api.com/v6/your_exchange_api_key/pair/){base_currency}/{target_currency}'
    response = requests.get(url)
    data = response.json()
    rate = data["conversion_rate"]
    return f"{amount} {base_currency} = {amount * rate} {target_currency}"

```

---

## ⚡ Prompts to Test System Cross-Routing Capabilities

Because IntelliBot utilizes an advanced, native tool-calling `AgentExecutor` loop, it excels at complex, cross-domain multi-layered operations. Test its capability with these sample inputs:

* **The Multi-Step Pipeline Query**:
> *"Check the weather right now in Tokyo, find out what currency Japan uses, and calculate how much 750 USD would be worth in that local currency."*


* **The Real-Time Deep Dive Query**:
> *"Find the latest news regarding the current Formula 1 championship standings and verify details about the leading constructor team on Wikipedia."*


* **The Analytical Math Query**:
> *"What is the exact value of `((345 * 12) / 4) ^ 2.5`? Run this calculation directly through your computational tools."*



---

## 💎 Custom Interface Styling Architecture

IntelliBot's graphical environment bypasses standard layout templates by implementing direct web font loading and comprehensive CSS injection parameters:

* **Cyberpunk Theme Grid Topology**: Styled around high-contrast variable palettes featuring vibrant cyan (`#00ffe7`) and neon pink (`#ff4d8f`) layout lines against a dark space background (`#060912`).
* **Dynamic Layout Elements**: Employs animated scaling glow states, responsive tool cards, custom placeholder inputs, and styled spinner overrides that completely mask raw engine outputs.
* **Robust Card Rendering Framework**: Responses are securely containerized inside specific modular divs accented with linear gradient accents to present long-form execution structures with high legibility.

---
