# Chapter 04 – Interview Questions: Prompt Pipelines, LangChain, and Ollama

## Fundamentals

### 1. What is a prompt pipeline?
A sequence of reusable components that prepares input, builds prompts, invokes a model, and processes the result.

### 2. Why use a pipeline instead of one large function?
It separates responsibilities, improves reuse and testability, and makes stages easier to replace.

### 3. What is `ChatPromptTemplate`?
A LangChain component that creates structured chat messages from templates and variables.

### 4. What is `StrOutputParser`?
A parser that extracts text content from a model message response.

### 5. What is LCEL?
LangChain Expression Language, used to compose runnables. The `|` operator passes one stage's output to the next.

### 6. What does `prompt | llm | StrOutputParser()` do?
It formats the prompt, invokes the LLM, and converts the result to plain text.

### 7. What is Ollama?
A runtime for downloading, managing, and serving supported language models locally.

### 8. Difference between Ollama and Llama 3.2?
Ollama is the runtime/server. Llama 3.2 is a model family; `llama3.2:3b` identifies a model tag/variant.

### 9. What is `ChatOllama`?
The LangChain integration for calling chat models served by Ollama.

### 10. What is the default local Ollama API endpoint?
`http://localhost:11434`.

### 11. Does local Ollama inference require a cloud API key?
No. A local Ollama server can be called without a provider API key. Hosted cloud inference is a separate service.

### 12. What if the model is not downloaded?
Pull it with `ollama pull <model-tag>` and verify using `ollama list` before invoking it.

## Advanced questions (13 onward)

### 13. Key differences between local and cloud inference?
Local runs on infrastructure you operate; cloud uses provider-managed serving. They differ in hardware responsibility, privacy boundary, cost, scalability, maintenance, model catalog, and network dependency.

### 14. Advantages of local inference?
It can support data locality, offline use after setup, infrastructure control, experimentation, and avoiding per-request hosted API charges. Hardware and operations remain costs.

### 15. Disadvantages of local inference?
You own hardware, capacity, upgrades, security, availability, and scaling. Performance and quality depend on model and compute.

### 16. When choose a cloud LLM?
When hosted model capability or managed/elastic capacity is important and the cost and data-governance requirements are acceptable.

### 17. Is local inference automatically private and secure?
No. Review endpoint exposure, logs, telemetry, application integrations, access controls, and host security.

### 18. What is a hybrid LLM architecture?
One that uses local and cloud models, routing requests by policy such as sensitivity, complexity, latency, quality, availability, and cost.

### 19. What should be considered when sizing local inference hardware?
Model memory, quantization, context length, CPU/GPU, RAM/VRAM, concurrent requests, latency targets, and system overhead.

### 20. What is model quantization?
Reducing numerical precision of model weights to often reduce memory and compute needs, potentially with quality trade-offs.

### 21. How improve local inference latency?
Benchmark first; consider smaller/quantized models, suitable GPU acceleration, shorter prompts/context, bounded output, warm-up, and reduced resource contention.

### 22. How make prompt pipelines reusable?
Use templates with explicit variables, compose reusable runnables, separate configuration from code, and test stages and end-to-end behavior.

### 23. What is prompt/model routing?
Selecting a prompt or model based on request characteristics or policies. Routing must be tested, observable, and data-governance-aware.

### 24. How make LLM outputs more predictable?
Use clear instructions, constrained formats, parsing/schema validation, suitable parameters, and evaluation. These reduce variability but do not guarantee truth.

### 25. What should be versioned for reproducibility?
Application code, prompt versions, model tag/digest where possible, inference parameters, dependency versions, and evaluation data.

### 26. What risks arise when a local model falls back to cloud?
Sensitive data may cross a new trust boundary. Fallback must follow approved data-classification and privacy policies.

### 27. How evaluate a local model before production?
Use representative tests to assess quality, correctness, safety, latency, throughput, resource use, and cost against acceptance criteria.

### 28. Does local inference mean it is free?
No. Hardware, electricity, storage, operations, engineering time, and opportunity cost remain.

### 29. Difference between model serving and application orchestration?
Serving loads and exposes model inference. Orchestration coordinates prompts, models, tools, parsers, business logic, and workflows.

### 30. How secure an Ollama endpoint on a shared server?
Avoid public exposure by default. Restrict network access, use appropriate authentication and TLS for remote access, monitor usage, and protect the host and logs.
