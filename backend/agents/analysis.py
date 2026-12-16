def analysis_agent(topic, research, ask_ai):
    prompt = f"""
    You are an AI Analysis Agent.

    Topic: {topic}

    Research Information:
    {research}

    Analyze the information.

    Provide:
    1. Main observations
    2. Advantages
    3. Disadvantages
    4. Challenges
    5. Future possibilities
    """

    return ask_ai(prompt)