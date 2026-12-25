# Chapter 03 – Interview Questions

## 1. What is Conversational AI?

Conversational AI enables applications to interact with users over multiple exchanges and use previous interactions to understand follow-up questions.

## 2. What is the difference between single-turn and multi-turn conversations?

A single-turn interaction processes a request independently. A multi-turn interaction includes relevant previous messages so that later responses can use conversational context.

## 3. What is conversation history?

Conversation history is the sequence of messages exchanged between the user and the AI during a conversation.

## 4. What are the common message types in LangChain?

- `SystemMessage`: Instructions that guide model behavior.
- `HumanMessage`: User input.
- `AIMessage`: Model response.
- `ToolMessage`: Output returned by a tool.

## 5. What is `MessagesPlaceholder`?

It is a prompt-template component that inserts a list of messages into a prompt at runtime.

## 6. What is in-memory conversation history?

It is conversation data stored in application memory, such as a Python list. It is temporary and is normally lost when the application process stops.

## 7. What is session management?

Session management keeps conversations separate by associating each conversation with a session identifier. It helps prevent one user's conversation history from being mixed with another user's history.

## 8. What is the context window?

The context window is the amount of input and output token content a model can process within a request. Conversation history consumes part of this available context.

## 9. Why can long conversations become a problem?

As history grows, more tokens are sent to the model. This can increase latency and cost and may eventually exceed the model's context limit.

## 10. How can an application manage long conversation history?

It can retain a recent message window, summarize older turns, retrieve relevant past messages, or combine these strategies.

## 11. What is the difference between conversation history and RAG?

Conversation history provides context from previous interactions. RAG retrieves relevant information from an external knowledge source and supplies it to the model.

## 12. Can conversational AI and RAG be combined?

Yes. Conversation history can help interpret follow-up questions, while RAG retrieves relevant external information to ground the answer.

## 13. What is window-based conversation history?

Window-based history retains only a limited number of recent messages or turns. It controls prompt size but may discard older information needed later.

## 14. What is conversation summarization?

Conversation summarization condenses older messages into a shorter representation that preserves important context. The application can include the summary alongside recent messages.

## 15. What is persistent conversation history?

Persistent history stores conversation messages outside temporary application memory, such as in a database. It allows conversations to survive application restarts and potentially be resumed later.

## 16. What is the difference between in-memory and persistent conversation history?

In-memory history is temporary and tied to the running process. Persistent history is stored externally and can be retrieved after a restart, subject to access controls and retention policies.

## 17. Why are session IDs important in conversational applications?

Session IDs associate messages with a particular conversation. They help isolate user sessions and retrieve the correct history for each interaction. Applications must also authorize access to sessions.

## 18. What is long-term memory in an AI application?

Long-term memory is selected information retained across separate conversations. It differs from raw conversation history, which generally contains the messages exchanged in a particular session.

## 19. What is the difference between conversation history and long-term memory?

Conversation history records the messages in a conversation. Long-term memory selectively retains useful information across sessions, often as summaries or structured facts.

## 20. What is Conversational RAG?

Conversational RAG combines conversation history with retrieval from an external knowledge source. History helps interpret follow-up questions, and retrieval supplies relevant external context.

## 21. What are important considerations when storing conversation history in production?

Consider authentication, session authorization, encryption, data retention, deletion, sensitive-data handling, database availability, and access auditing.

## 22. Does conversation history guarantee that an LLM will remember every previous detail?

No. The model can only use the history or memory supplied to it within the request, and that context is limited by the model's context window. Summaries and retrieval can also omit relevant details.
