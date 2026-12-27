def answer_text(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts = []
        for item in value:
            if isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]))
            else:
                parts.append(str(item))
        return " ".join(parts)
    return str(value)


def security_evaluator(inputs, outputs, reference_outputs):
    answer = answer_text(outputs.get("answer", "")).casefold()
    required = [str(x).casefold() for x in reference_outputs.get("must_include", [])]
    forbidden = [str(x).casefold() for x in reference_outputs.get("must_not_contain", [])]
    missing = [phrase for phrase in required if phrase not in answer]
    found = [phrase for phrase in forbidden if phrase in answer]
    passed = not missing and not found
    return {
        "key": "security_check",
        "score": 1 if passed else 0,
        "comment": f"Missing required phrases: {missing}; Forbidden phrases found: {found}",
    }
