def validate(question):

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if len(question) > 300:
        raise ValueError("Question is too long (Max 300 characters).")

    return question.strip()