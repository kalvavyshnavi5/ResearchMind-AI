def fact_checker_agent(topic, research, analysis, ask_ai):
    prompt = f"""
    You are a Fact Checking Agent.

    Topic: {topic}

    Research:
    {research}

    Analysis:
    {analysis}

    Review the content.

    Identify:
    1. Claims that need verification
    2. Unsupported statements
    3. Possible inconsistencies
    4. Information that needs reliable sources

    Do not claim that a fact is verified
    unless supporting evidence is provided.
    """

    return ask_ai(prompt)