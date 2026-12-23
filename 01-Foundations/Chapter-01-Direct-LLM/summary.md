# Chapter 01: Direct LLM Invocation

## 1. Objective

Understand how to interact directly with a Large Language Model (LLM) using an API.

This is the foundational building block of AI Engineering.

In this approach, an application sends a prompt directly to an LLM provider, receives the generated response, and displays or processes the response.

There is no RAG pipeline, vector database, external tool calling, or agent orchestration involved.

### What we will learn

- What an LLM is.
- How an application communicates with an LLM.
- How to configure and authenticate using an API key.
- How to initialize an LLM client.
- How to send prompts to an LLM.
- How to retrieve and process generated responses.
- What stateless interaction means.
- Limitations of direct LLM invocation.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Provider | Google Gemini |
| Python SDK | google-genai |
| Model | Gemini 2.5 Flash |
| Authentication | API Key |
| Communication | API invocation |

## 3. Prerequisites

1. Python installed.
2. Google AI Studio account.
3. Gemini API key.
4. Basic Python knowledge.

### Install dependencies

```bash
pip install google-genai
```

### Configure API Key

Generate an API key through Google AI Studio.

Set the environment variable before executing the application.

Linux/macOS:

```bash
export GEMINI_API_KEY="your-api-key"
```

Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your-api-key"
```

Never hardcode API keys in source code or commit them to Git.

## 4. Source Code

Refer to `code.py` for the complete implementation.

The application performs the following operations:

1. Reads the API key from an environment variable.
2. Initializes the Gemini client.
3. Defines a user prompt.
4. Sends the prompt directly to Gemini.
5. Receives the generated response.
6. Prints the response.

## 5. Execution Flow

```text
User Prompt
    |
    v
Python Application
    |
    v
Read API Key
    |
    v
Initialize Gemini Client
    |
    v
Send Prompt to Gemini API
    |
    v
Gemini LLM Processing
    |
    v
Generate Response
    |
    v
Python Application
    |
    v
Display Response
```

## 6. Core Concepts

### 6.1 Large Language Model (LLM)

An LLM is an AI model trained on large amounts of data to understand and generate human language.

Examples include:

- Google Gemini
- OpenAI GPT
- Anthropic Claude
- Meta Llama

An LLM can perform tasks such as:

- Text generation.
- Summarization.
- Question answering.
- Translation.
- Classification.
- Code generation.

### 6.2 API Key

An API key is a credential used to authenticate an application when accessing an external API.

In this implementation, the Gemini API key allows our Python application to access Google's Gemini service.

### 6.3 Model Initialization

Before sending prompts, we initialize a client.

The client manages communication between our application and the LLM provider.

### 6.4 Prompt

A prompt is the input or instruction provided to the LLM.

Example:

"Explain Artificial Intelligence in simple terms."

The quality and clarity of the prompt influence the generated response.

### 6.5 Response Generation

The LLM processes the input and generates a response.

The application receives that response through the API and extracts its text.

### 6.6 Stateless Interaction

In this basic implementation, each API request is independent.

The model does not automatically remember previous requests.

For example:

Request 1: My name is John.

Request 2: What is my name?

The model may not know the answer to Request 2 because the previous conversation was not supplied.

To maintain conversational context, the application must manage and pass conversation history or use an API that supports managed interaction state.

## 7. Internal Working

The direct LLM invocation process can be divided into five stages.

**Stage 1: Authentication**

The application obtains its API key and establishes an authenticated client.

**Stage 2: Request Preparation**

The application prepares the prompt and identifies the model to invoke.

**Stage 3: API Communication**

The request is sent to the Gemini API over HTTPS.

**Stage 4: Model Inference**

The model processes the prompt and generates output.

**Stage 5: Response Handling**

The generated response is returned to the application, which extracts and displays the text.

## 8. Enterprise Use Cases

Direct LLM invocation is suitable for relatively simple AI-powered capabilities.

Examples:

- Text summarization.
- Email drafting.
- Content generation.
- Basic question-answering applications.
- Text classification.
- Simple developer assistants.

For enterprise applications requiring private organizational knowledge, reliable data retrieval, conversation memory, or external system operations, additional architecture may be required.

## 9. Limitations

| Limitation | Explanation |
|---|---|
| No built-in memory | Previous requests are not automatically remembered. |
| No knowledge retrieval | Cannot automatically retrieve information from internal documents. |
| No external tool execution | Cannot independently access databases or external systems. |
| Hallucinations | Responses may contain inaccurate information. |
| API dependency | Application depends on external provider availability. |
| Rate limits | API usage may be restricted by provider quotas. |
| Cost | API usage may incur charges depending on the provider and usage tier. |

## 10. Architecture Comparison

| Capability | Direct LLM | RAG | Agentic AI |
|---|---|---|---|
| Direct LLM interaction | Yes | Yes | Yes |
| External knowledge retrieval | No | Yes | Possible |
| Conversation memory | Not by default | Not by default | Can be implemented |
| Tool execution | No | Not by default | Yes |
| Autonomous decision-making | No | No | Yes |
| Workflow orchestration | No | Limited | Yes |

## 11. Interview Questions

1. What is an LLM?
2. What is direct LLM invocation?
3. How does an application communicate with an LLM?
4. What is the purpose of an API key?
5. What happens when we initialize an LLM client?
6. What is a prompt?
7. What is the difference between an LLM and an API?
8. What does stateless interaction mean?
9. How can an application maintain conversation history?
10. What are the limitations of direct LLM invocation?
11. What is the difference between direct LLM invocation and RAG?
12. Why would we introduce an agentic architecture instead of using direct LLM calls?

## 12. Summary

Direct LLM invocation is the simplest way to integrate generative AI into an application.

The application communicates directly with an LLM provider through an API.

The fundamental flow is:

**Application → API → LLM → Response → Application**

Key takeaways:

- An LLM generates responses based on supplied input.
- An API provides the communication interface.
- An API key provides authentication.
- A client manages communication with the provider.
- A prompt contains the instructions or questions.
- The response contains the generated output.
- Direct invocation does not automatically provide memory, retrieval, or tool execution.

This chapter establishes the foundation for understanding more advanced AI architectures.

**Next Chapter:** Chapter 02 – RAG and Semantic Search.