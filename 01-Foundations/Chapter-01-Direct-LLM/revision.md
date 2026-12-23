# Chapter 01 – Quick Revision

## Core flow
Prompt → Application → Provider API → LLM → Response → Application

## Key terms

| Term | Meaning |
|---|---|
| LLM | Large Language Model |
| API | Interface for application-provider communication |
| API key | Credential used for API authentication |
| Client | SDK object used to make API requests |
| Prompt | Input supplied to the model |
| Inference | Model processing that generates output |
| Stateless request | A request without automatic prior-turn context |

## Remember
1. Keep API keys outside source code.
2. Initialize the SDK client before making a request.
3. Send the prompt to the selected model.
4. Handle the response safely; do not assume every response contains text.
5. Supply conversation history if the application needs continuity.
6. Direct LLM invocation does not inherently provide RAG, tools, or agentic behavior.

## One-line interview answer
Direct LLM invocation is an integration pattern in which an application sends a prompt to a hosted language model through an API and processes the generated response.

## Chapter checklist
- [ ] Understand the direct request-response flow.
- [ ] Configure API authentication securely.
- [ ] Initialize the model client.
- [ ] Submit a prompt and handle the response.
- [ ] Explain stateless requests and the architecture's limitations.

**Next:** Chapter 02 – RAG and Semantic Search.
