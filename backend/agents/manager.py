from agents.research import research_agent
from agents.analysis import analysis_agent
from agents.fact_checker import fact_checker_agent
from agents.report import report_agent


def run_research(topic, ask_ai):

    print("Starting ResearchMind AI...")

    print("Research Agent working...")
    research = research_agent(topic, ask_ai)

    print("Analysis Agent working...")
    analysis = analysis_agent(topic, research, ask_ai)

    print("Fact Checking Agent working...")
    fact_check = fact_checker_agent(
        topic, research, analysis, ask_ai
    )

    print("Report Agent working...")
    report = report_agent(
        topic, research, analysis, fact_check, ask_ai
    )

    return {
        "topic": topic,
        "research": research,
        "analysis": analysis,
        "fact_check": fact_check,
        "report": report
    }