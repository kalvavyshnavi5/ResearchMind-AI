def research_agent(topic, ask_ai):
    prompt = f"""
    You are a professional Research Agent.

    Research the following topic:
    {topic}

    Provide:
    1. Introduction
    2. Background
    3. Important concepts
    4. Recent developments you know
    5. Key findings

    Be clear and informative.
    Do not invent sources or citations.
    """

    return ask_ai(prompt)