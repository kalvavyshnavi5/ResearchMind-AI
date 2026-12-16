def report_agent(topic, research, analysis, fact_check, ask_ai):
    prompt = f"""
    You are a Professional Report Generation Agent.

    Create a complete research report.

    Topic: {topic}

    Research:
    {research}

    Analysis:
    {analysis}

    Fact Checking:
    {fact_check}

    Report format:

    1. Title
    2. Abstract
    3. Introduction
    4. Research Findings
    5. Analysis
    6. Advantages and Disadvantages
    7. Challenges
    8. Fact Checking Notes
    9. Conclusion
    10. Future Scope

    Use professional and simple English.
    Do not invent references.
    """

    return ask_ai(prompt)