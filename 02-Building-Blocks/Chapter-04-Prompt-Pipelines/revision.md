# Chapter 04 – Quick Revision

## Core flow
```python
chain = prompt | llm | StrOutputParser()
result = chain.invoke({"topic": "...", "audience": "...", "style": "..."})
```
- `ChatPromptTemplate`: builds structured messages.
- `ChatOllama`: calls a model served by Ollama.
- `StrOutputParser`: extracts plain text.
- LCEL: composes runnables with `|`.

## Ollama commands
```bash
ollama --version
ollama pull llama3.2:3b
ollama list
ollama run llama3.2:3b
```
Default local API: `http://localhost:11434`.

## Install dependencies
```bash
python -m pip install -r requirements.txt
```

## Local vs cloud
- Local: you operate hardware and serving; can remain local and work offline after setup.
- Cloud: provider operates serving; easier access to hosted models and managed scaling.
- Local is not automatically secure or free.
- Cloud requires assessment of provider terms, data handling, and network dependency.
- Hybrid routing and fallback must respect data governance.

## Remember
Ollama is the runtime. `llama3.2:3b` is the model. `ChatOllama` is the LangChain integration. LCEL composes prompt, model, and parser.
