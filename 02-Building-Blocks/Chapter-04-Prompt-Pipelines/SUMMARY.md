# Chapter 04 – Summary

## 1. What is a Prompt?

A prompt is the input provided to an LLM to guide its response. It can contain instructions, context, examples, and the user's request.

Prompt quality influences how clearly and consistently a model responds.

## 2. What is Prompt Engineering?

Prompt engineering is the practice of designing and refining prompts to guide an LLM toward useful outputs.

It includes defining the task, providing context, specifying constraints, and describing the expected response format.

## 3. What is a Prompt Template?

A prompt template is a reusable structure containing fixed instructions and variable placeholders.

Instead of writing a new prompt for every request, an application supplies different values to the same template.

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} for a {audience} audience."
)

formatted_prompt = prompt.invoke(
    {
        "topic": "RAG",
        "audience": "beginner",
    }
)
```

## 4. What is ChatPromptTemplate?

`ChatPromptTemplate` creates structured chat prompts containing different message roles, such as system and human messages.

```python
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful technical assistant."),
        ("human", "Explain {topic}."),
    ]
)
```

## 5. What is LCEL?

LangChain Expression Language (LCEL) is a way to compose LangChain runnable components into sequences and more complex workflows.

The pipe operator (`|`) passes the output of one component to the next.

```python
chain = prompt | llm | StrOutputParser()
```

## 6. What is StrOutputParser?

`StrOutputParser` converts a model response into plain text.

It is useful when the application needs a string rather than the full model response object.

## 7. Prompt Pipeline Execution

The Chapter 04 implementation follows this sequence:

1. Accept runtime input values.
2. Format the prompt using `ChatPromptTemplate`.
3. Invoke the Gemini chat model.
4. Parse the model response using `StrOutputParser`.
5. Return the final text.

## 8. Advanced Concepts – Prompt Design and Pipeline Composition

The basic pipeline uses one prompt template, one chat model, and one output parser. More advanced applications can use specialized prompting techniques and compose multiple runnable components.

### 8.1 System and Human Messages

Chat prompts commonly use different message roles.

- **System message:** Defines the assistant's behavior, role, and constraints.
- **Human message:** Contains the user's request or input.
- **AI message:** Represents model-generated content.
- **Tool message:** Represents a tool's returned result in a tool-enabled workflow.

Separating instructions from user input makes prompts easier to maintain and understand.

### 8.2 Few-Shot Prompting

Few-shot prompting provides examples of the expected input and output format inside the prompt.

The model uses these examples as guidance for the current task.

**Example use cases:**
- Classifying support tickets.
- Extracting information in a consistent format.
- Rewriting text according to a defined style.
- Mapping natural-language requests to categories.

Few-shot examples guide model behavior but do not guarantee exact outputs.

### 8.3 Zero-Shot and One-Shot Prompting

- **Zero-shot prompting:** Gives the model instructions without examples.
- **One-shot prompting:** Provides one example.
- **Few-shot prompting:** Provides multiple examples.

Use examples when the expected behavior or output format is difficult to describe using instructions alone.

### 8.4 Partial Prompt Variables

Partial variables allow some prompt values to be fixed in advance, while other values are supplied at invocation time.

This is useful when common instructions or configuration values are reused across requests.

```python
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} for a {audience} audience."
)

configured_prompt = prompt.partial(audience="beginners")

messages = configured_prompt.invoke(
    {"topic": "vector databases"}
)
```

### 8.5 Output Parsers

Output parsers transform model responses into a format that applications can consume.

Common examples include:

- `StrOutputParser`: Produces plain text.
- `JsonOutputParser`: Parses output into JSON-compatible data.
- `PydanticOutputParser`: Parses output according to a Pydantic model schema.

Structured output still requires validation and error handling. A prompt requesting JSON does not, by itself, guarantee valid JSON.

### 8.6 Sequential Chains

A sequential pipeline passes the output of one processing stage into another.

For example:

1. Generate an outline for a topic.
2. Pass the outline to a second prompt.
3. Expand the outline into a detailed explanation.

Sequential composition is useful when a task naturally has dependent stages.

### 8.7 Parallel Runnable Pipelines

Parallel composition executes multiple runnable branches using the same input and collects their outputs.

For example, an application could generate a summary and a list of keywords in separate branches.

This can reduce orchestration complexity when the branches do not depend on one another.

### 8.8 RunnableLambda and RunnablePassthrough

- `RunnableLambda` converts a Python function into a runnable component.
- `RunnablePassthrough` passes input through a pipeline, often while preserving or assigning values.

These components help integrate custom Python logic into LCEL pipelines.

### 8.9 Prompt Routing

Prompt routing selects a prompt or processing path based on the type of request.

For example:
- Technical questions can use a technical explanation prompt.
- Summarization requests can use a summarization prompt.
- Email-writing requests can use an email drafting prompt.

Routing is useful when one application supports multiple task types.

### 8.10 Prompt Versioning and Evaluation

Prompts are application assets and should be managed like code.

Good practices include:
- Store prompts in source control.
- Track prompt changes and versions.
- Test prompts with representative inputs.
- Compare output quality across prompt versions.
- Evaluate accuracy, consistency, relevance, and format compliance.

### 8.11 Prompt Injection Awareness

Prompt injection occurs when untrusted input attempts to override the application's intended instructions or influence its behavior.

Important practices include:
- Treat user-provided content and retrieved documents as untrusted data.
- Keep application instructions separate from user content.
- Do not rely on prompt wording as the only security control.
- Validate outputs before sensitive actions.
- Apply authorization and tool-level controls outside the prompt.

## 9. Choosing the Right Prompting Technique

| Technique | Purpose | Example use |
|---|---|---|
| Zero-shot | Instructions without examples | General explanations |
| One-shot | One example | Simple formatting |
| Few-shot | Multiple examples | Classification and extraction |
| Partial variables | Reuse fixed prompt values | Standardized assistant roles |
| Output parsing | Convert model output | Text or structured data |
| Sequential pipeline | Chain dependent stages | Outline then expand |
| Parallel pipeline | Run independent tasks | Summary and keywords |
| Prompt routing | Select task-specific prompts | Multi-purpose assistants |

## 10. Key Takeaways

- Prompt templates make prompts reusable.
- Chat prompts separate instructions and user messages by role.
- LCEL composes runnable components into pipelines.
- Output parsers convert model responses into application-friendly formats.
- Advanced prompting includes examples, partial variables, routing, and multi-stage composition.
- Prompt testing, versioning, and input/output validation are important for reliable applications.
