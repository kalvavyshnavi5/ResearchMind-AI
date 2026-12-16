let finalReport = "";

async function generateResearch() {

    const topic = document.getElementById("topic").value.trim();

    const loading = document.getElementById("loading");
    const results = document.getElementById("results");
    const agentResults = document.getElementById("agentResults");
    const button = document.getElementById("generateBtn");

    if (!topic) {
        alert("Please enter a research topic.");
        return;
    }

    loading.textContent = "AI Agents are working... Please wait.";

    button.disabled = true;
    button.textContent = "Generating...";

    results.hidden = true;
    agentResults.replaceChildren();

    try {

        const response = await fetch(
            "https://researchmind-ai-xe70.onrender.com/api/research",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    topic: topic
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Research failed.");
        }

        finalReport = data.report;

        displayAgent(
            "Research Agent",
            data.research
        );

        displayAgent(
            "Analysis Agent",
            data.analysis
        );

        displayAgent(
            "Fact Checking Agent",
            data.fact_check
        );

        displayAgent(
            "Final Research Report",
            data.report
        );

        results.hidden = false;

        loading.textContent = "Research completed successfully!";

    } catch (error) {

        loading.textContent = "Error: " + error.message;

    } finally {

        button.disabled = false;
        button.textContent = "Generate Research Report";

    }
}


function displayAgent(title, content) {

    const container = document.getElementById("agentResults");

    const card = document.createElement("div");
    card.className = "agent-card";

    const heading = document.createElement("h3");
    heading.textContent = title;

    const paragraph = document.createElement("p");
    paragraph.textContent = content || "No content generated.";

    card.appendChild(heading);
    card.appendChild(paragraph);

    container.appendChild(card);
}


function downloadReport() {

    if (!finalReport) {
        alert("No report available.");
        return;
    }

    const blob = new Blob(
        [finalReport],
        { type: "text/plain;charset=utf-8" }
    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;
    link.download = "ResearchMind-Report.txt";

    link.click();

    URL.revokeObjectURL(url);
}