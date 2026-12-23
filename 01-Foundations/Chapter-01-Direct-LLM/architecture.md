# Chapter 01 – Architecture

## Direct LLM invocation

```mermaid
flowchart TD
    A[User] --> B[Python application]
    B --> C[Read API key from environment]
    C --> D[Initialize Gemini client]
    D --> E[Send prompt through API]
    E --> F[Gemini model inference]
    F --> G[Generated response]
    G --> H[Python application handles response]
    H --> I[Display output]
```

## Runtime sequence
1. The user or application supplies a prompt.
2. The Python application reads the API key from its environment.
3. The application initializes the provider client.
4. The application sends the prompt and model identifier.
5. The provider processes the request and generates output.
6. The application receives the response and handles its text.

## Characteristics
- Direct request-response interaction with an LLM provider.
- No retrieval pipeline or vector database.
- No automatic conversation memory.
- No autonomous tool selection or execution.
- The application controls when and how the model is invoked.

## Classification
This is a basic LLM-powered application, not an agentic system. Calling an LLM API alone does not make an application agentic.
