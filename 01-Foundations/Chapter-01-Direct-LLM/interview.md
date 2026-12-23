# Chapter 01 – Interview Preparation

## Fundamentals

### 1. What is direct LLM invocation?
Sending a prompt directly to a language model through a provider API and receiving the generated response.

### 2. What is the role of an API?
It defines the interface through which an application communicates with the model provider.

### 3. Why use an API key?
It authenticates and authorizes the application's API access. It should be stored securely, not hardcoded or committed.

### 4. What does client initialization do?
It creates an SDK client configured to communicate with the provider.

### 5. What is a prompt?
The input, question, or instruction supplied to the model.

### 6. What does stateless interaction mean?
A request does not automatically carry the previous request's context. The application must supply conversation history or use an API feature that manages state.

### 7. Can a chatbot be built with direct LLM calls?
Yes. The application can retain conversation turns and include relevant history in each request.

### 8. What are the limitations?
No built-in organizational retrieval, no automatic external tool execution, no automatic memory across independent calls, and possible inaccurate output.

## Architecture

### 9. How does direct LLM invocation differ from RAG?
Direct invocation sends the prompt to the model. RAG first retrieves relevant information from a knowledge source and supplies it as context to the model.

### 10. Does an LLM API call make an application agentic?
No. Agentic behavior involves a control loop or workflow in which the system can decide on steps, select or invoke tools, observe results, and continue toward a goal.

### 11. When is direct invocation appropriate?
For tasks such as summarizing supplied text, drafting, translation, or classification when no external knowledge retrieval or tool execution is needed.

## Scenario

**Question:** An application must summarize text pasted by a user. Is RAG required?

**Answer:** Usually not. The application already has the source text, so a direct model call is generally sufficient. RAG is useful when the answer needs information retrieved from a separate knowledge source.
