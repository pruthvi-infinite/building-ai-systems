# Chapter 04 – Architecture: Local Prompt Pipeline

## 1. Component architecture
```text
+----------------------+
|      User / CLI      |
+----------+-----------+
           | topic, audience, style
           v
+----------------------+
|  ChatPromptTemplate  |
+----------+-----------+
           v
+----------------------+
|      ChatOllama      |
+----------+-----------+
           | HTTP to local API
           v
+----------------------+
|   Ollama Runtime     |
| localhost:11434      |
+----------+-----------+
           v
+----------------------+
|     llama3.2:3b      |
| Local model inference|
+----------+-----------+
           | assistant message
           v
+----------------------+
|   StrOutputParser    |
+----------+-----------+
           v
+----------------------+
|   Text to the user   |
+----------------------+
```

## 2. Responsibilities
| Component | Responsibility |
|---|---|
| CLI | Collects runtime input |
| ChatPromptTemplate | Creates system and human messages |
| ChatOllama | Adapts LangChain calls to Ollama chat API |
| Ollama runtime | Loads and serves the model |
| llama3.2:3b | Generates the response |
| StrOutputParser | Extracts response text |

## 3. Request flow
1. User enters topic, audience, and style.
2. `ChatPromptTemplate` inserts values into structured messages.
3. LCEL passes messages to `ChatOllama`.
4. `ChatOllama` sends the request to Ollama.
5. Ollama performs inference with the selected model.
6. The response returns through LangChain.
7. `StrOutputParser` extracts text for the CLI.

## 4. Deployment boundary and security
This exercise runs Python and Ollama on the same machine, using `http://localhost:11434`. If Ollama is moved to another host or exposed to a network, restrict access, add appropriate authentication/network controls, and use TLS across untrusted networks. Local inference alone does not guarantee end-to-end privacy: review logs, telemetry, plugins, and other integrations.

## 5. Cloud alternative
A cloud implementation replaces the local adapter/runtime endpoint with a provider-specific LangChain integration and credentials. Prompt and parser stages can remain similar. Prompts are sent to the provider, so assess retention, residency, access, and contractual controls.

## 6. Hybrid deployment
A production system may route requests to local or cloud models based on sensitivity, complexity, latency, availability, and cost. Routing must be explicit, tested, and observable. Do not automatically send sensitive input to a cloud fallback without approved policy.

## 7. Operational considerations
Model/runtime versioning; hardware and capacity planning; latency and throughput benchmarks; concurrency and queueing; endpoint security; prompt/model version tracking; evaluation; and graceful handling of unavailable runtime or missing models.
