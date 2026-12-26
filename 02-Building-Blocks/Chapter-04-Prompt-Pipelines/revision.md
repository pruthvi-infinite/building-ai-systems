# Chapter 04 – Quick Revision

## Core pipeline

**Input values → Prompt template → Chat model → Output parser → Result**

## Key components

| Component | Responsibility |
|---|---|
| `ChatPromptTemplate` | Creates structured chat prompts |
| `ChatGoogleGenerativeAI` | Invokes Gemini |
| `StrOutputParser` | Converts model output to a string |
| LCEL `\|` | Composes runnable components |
| `load_dotenv()` | Loads environment variables from `.env` |

## Prompting techniques

- **Zero-shot:** Instructions without examples.
- **One-shot:** One example.
- **Few-shot:** Multiple examples.
- **Partial variables:** Preconfigure reusable prompt values.
- **Prompt routing:** Select a prompt based on the request.

## Pipeline composition

- **Sequential:** Output of one stage feeds the next.
- **Parallel:** Independent branches run on the same input.
- **RunnableLambda:** Wraps custom Python logic as a runnable.
- **RunnablePassthrough:** Passes input through a pipeline.

## Output parsing

- `StrOutputParser`: Plain text.
- `JsonOutputParser`: JSON-compatible output parsing.
- `PydanticOutputParser`: Parsing against a Pydantic schema.

## Environment setup

```bash
cp .env.example .env
```

Add the API key to `.env`:

```dotenv
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Run:

```bash
python code.py
```

## Remember

- Templates improve reuse and consistency.
- LCEL connects runnable components.
- Model output should be validated when applications depend on a specific structure.
- Prompts should be versioned and tested.
- Prompt instructions alone are not a security boundary.
