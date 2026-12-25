# Chapter 03 – Architecture

## High-level architecture

```text
             User message
                  |
                  v
          Command-line interface
                  |
                  v
        Conversation history list
                  |
                  v
             Prompt template
       +--------------------------+
       | System instructions      |
       | Previous messages        |
       | Current user message     |
       +--------------------------+
                  |
                  v
          Gemini 2.5 Flash
                  |
                  v
           AI response
                  |
                  v
       Append user + AI messages
          to conversation list
                  |
                  v
          Wait for next turn
```

## Execution flow

1. The application checks that `GOOGLE_API_KEY` is configured.
2. It creates a LangChain prompt template with system instructions, a history placeholder, and the current user input.
3. It initializes the Gemini chat model.
4. It creates an empty Python list to hold conversation history.
5. The application accepts a user message.
6. It invokes the chain with the previous history and current input.
7. Gemini generates a response using the supplied messages.
8. The application prints the response.
9. The user and AI messages are appended to the history list.
10. The next turn uses the updated history.

## Key implementation components

### ChatPromptTemplate

Builds a structured prompt from system instructions, prior messages, and the current user message.

### MessagesPlaceholder

Inserts the message list into the prompt at runtime.

### ChatGoogleGenerativeAI

Connects the application to Google's Gemini chat model.

### In-memory history

A Python list stores the `HumanMessage` and `AIMessage` objects during the process lifetime.

## Session boundary

This example has one conversation per process. It does not provide user authentication, session IDs, database persistence, or shared history across application instances.

## Production considerations

A production conversational application generally needs:
- Authenticated user and session management.
- Persistent conversation storage.
- Context-window and token-budget controls.
- Retention, deletion, and privacy policies.
- Error handling, retries, and observability.
- Guardrails for untrusted user input and model output.
