# Chapter 04 – Interview Questions

## 1. What is a prompt?

A prompt is the input provided to an LLM. It can include instructions, context, examples, and a user request.

## 2. What is prompt engineering?

Prompt engineering is the practice of designing and refining prompts to guide model behavior and improve response quality.

## 3. What is a prompt template?

A prompt template is a reusable prompt structure containing variables that are populated at runtime.

## 4. What is the difference between PromptTemplate and ChatPromptTemplate?

`PromptTemplate` creates a text prompt. `ChatPromptTemplate` creates a structured sequence of chat messages with roles such as system and human.

## 5. What is LangChain Expression Language (LCEL)?

LCEL is a declarative way to compose LangChain runnable components into pipelines using operators such as the pipe operator (`|`).

## 6. What does the pipe operator do in LCEL?

It passes the output of one runnable component as the input to the next component.

## 7. What is StrOutputParser?

It converts a model response into plain text so the application can consume the result as a string.

## 8. What is the difference between a prompt and a prompt pipeline?

A prompt defines the input instructions and structure. A prompt pipeline connects the prompt with model invocation and other processing components to execute a complete workflow.

## 9. What is zero-shot prompting?

Zero-shot prompting asks the model to perform a task using instructions without providing examples.

## 10. What is few-shot prompting?

Few-shot prompting provides multiple examples in the prompt to demonstrate the expected behavior or output format.

## 11. What is the purpose of output parsers?

Output parsers transform model responses into formats that applications can consume, such as plain text or structured data.

## 12. What is the difference between sequential and parallel pipelines?

A sequential pipeline passes the output of one stage into the next dependent stage. A parallel pipeline executes independent branches using the same input and collects their results.

## 13. What is one-shot prompting?

One-shot prompting provides a single example of the expected input and output to guide the model.

## 14. What are partial prompt variables?

Partial variables are prompt values configured in advance, allowing the remaining variables to be supplied at runtime. They help reuse common instructions or settings.

## 15. What is the difference between zero-shot, one-shot, and few-shot prompting?

- Zero-shot: No examples are provided.
- One-shot: One example is provided.
- Few-shot: Multiple examples are provided.

## 16. What is a sequential prompt pipeline?

It is a pipeline in which the output of one stage becomes the input to a subsequent stage. For example, one prompt generates an outline and another expands it.

## 17. What is parallel runnable composition in LangChain?

Parallel composition executes multiple runnable branches using the same input and collects their outputs. It is useful for independent tasks such as generating a summary and keywords.

## 18. What is RunnableLambda?

`RunnableLambda` wraps a Python function so it can participate as a runnable component in an LCEL pipeline.

## 19. What is RunnablePassthrough?

`RunnablePassthrough` passes input through a pipeline without changing it. It can also be used with assignment patterns to preserve input fields while adding computed values.

## 20. What is prompt routing?

Prompt routing selects a prompt or processing path based on the incoming request. It is useful when an application supports different tasks that require different instructions.

## 21. What is structured output?

Structured output is a model response constrained or parsed into a defined format, such as JSON or a Pydantic schema. Applications should validate the result before relying on it.

## 22. What is prompt injection?

Prompt injection is an attempt by untrusted input to override or manipulate the intended instructions of an AI application. It requires layered controls beyond prompt wording alone.

## 23. Why is prompt versioning important?

Prompt versioning makes prompt changes traceable and testable. It helps teams compare behavior across versions and roll back changes that reduce quality.

## 24. How would you evaluate a prompt?

Test it with representative inputs and assess accuracy, relevance, consistency, instruction following, output format, and robustness against unexpected inputs.

## 25. Why should prompts and user input be kept conceptually separate?

Separating application instructions from untrusted user content makes prompt construction easier to reason about and supports safer handling. It is not a complete security boundary by itself.
