# Chapter 05 – Architecture: Gemini with LangChain and LangSmith

## 1. High-level architecture

```text
                  Developer / User
                         |
                         v
                    code.py
                         |
                         v
                ChatPromptTemplate
                         |
                         v
              ChatGoogleGenerativeAI
                         |
                  Google Gemini API
                         |
                         v
                  Gemini response
                         |
                         v
                  StrOutputParser
                         |
                         v
                   User response

       LangChain execution instrumentation
                         |
                         v
                     LangSmith
             Traces / Runs / Inspection
```

## 2. Component responsibilities

| Component | Responsibility |
|---|---|
| `main.py` | Application entry point and interactive loop |
| `.env` | Stores local API credentials and runtime configuration |
| `ChatPromptTemplate` | Formats system and user messages |
| `ChatGoogleGenerativeAI` | Sends requests to Google Gemini |
| `StrOutputParser` | Extracts response text |
| LangSmith | Records and displays traces when enabled |

## 3. Execution flow

1. `load_dotenv()` loads configuration from `.env`.
2. The application validates required credentials.
3. The user enters a question.
4. `chain.invoke()` executes the LCEL pipeline.
5. LangChain sends the model request to Gemini.
6. The response is converted to plain text by `StrOutputParser`.
7. LangSmith captures trace information because tracing is enabled.

## 4. Configuration flow

The project name is configured externally:

```env
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=your_project_name
```

`main.py` does not contain a fixed LangSmith project name. This makes it possible to select different projects without changing application code. The endpoint must also match the workspace's hosting region; see the endpoint mapping in the root `prerequisites.md`. These mappings may change, so verify the current LangSmith guidance when setting up.

## 5. Data boundary and privacy

Prompts and model outputs may be sent to Google for inference and recorded by LangSmith for tracing. Use non-sensitive sample content in this chapter. Review provider and workspace data-handling settings before using real data.
