from agent.calculator import calculate


def route_query(user_input: str):

    text = user_input.lower()

    math_symbols = ["+", "-", "*", "/", "**"]

    if any(symbol in text for symbol in math_symbols):
        return {
            "tool": "Calculator",
            "action": "calculator",
            "answer": calculate(user_input)
        }

    pdf_keywords = [
        "pdf",
        "document",
        "uploaded",
        "according",
        "chapter",
        "file"
    ]

    if any(word in text for word in pdf_keywords):
        return {
            "tool": "RAG",
            "action": "rag"
        }

    return {
        "tool": "Gemini",
        "action": "chat"
    }