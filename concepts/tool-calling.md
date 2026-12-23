# Tool Calling

Tool calling (function calling) lets an LLM invoke external functions or APIs by generating structured arguments.

## Workflow

1. Define tools with JSON schema (name, description, parameters)
2. User asks a question requiring external data
3. LLM selects a tool and generates arguments
4. Execute the function
5. Feed result back to the LLM for final answer

## Example Tools

- Web search
- Calculator
- Database query
- Email sender
