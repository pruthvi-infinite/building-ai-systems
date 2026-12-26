# Chapter 04 – Architecture

## High-level architecture

```text
          User inputs
      (topic, audience, style)
                |
                v
        ChatPromptTemplate
       (format chat messages)
                |
                v
        ChatGoogleGenerativeAI
          (Gemini model)
                |
                v
         StrOutputParser
       (extract plain text)
                |
                v
         Display response
```

## Execution flow

1. `load_dotenv()` loads environment variables from the `.env` file.
2. The application checks that `GOOGLE_API_KEY` is available.
3. The user provides a topic, target audience, and writing style.
4. `ChatPromptTemplate` combines the system instructions and user-provided values into chat messages.
5. `ChatGoogleGenerativeAI` sends the messages to the configured Gemini model.
6. `StrOutputParser` converts the model response into a string.
7. The application displays the result.

## LCEL pipeline

```python
chain = prompt | llm | StrOutputParser()
```

The pipe operator composes runnable components into a sequence. The output of each component becomes the input to the next component.

## Main components

### ChatPromptTemplate

Defines a reusable chat prompt with message roles and runtime input variables.

### ChatGoogleGenerativeAI

Connects the pipeline to Google's Gemini chat model.

### StrOutputParser

Extracts text from the model response, giving the next component or calling application a plain string.

### LCEL

LangChain Expression Language provides a declarative way to compose runnable components using operators such as `|`.

## Design boundaries

This chapter demonstrates one linear prompt pipeline. It does not implement conversation history, retrieval, tools, branching workflows, automated evaluations, or production prompt versioning.
