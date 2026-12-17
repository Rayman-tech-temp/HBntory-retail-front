// Retrieve the HTML elements
const queryForm = document.getElementById("query-form");
const questionInput = document.getElementById("question");
const chatHistory = document.getElementById("chat-history");
const loadingMessage = document.getElementById("loading");
const errorMessage = document.getElementById("error");

const messages = [];

function formatAnswer(answer) {
    return answer
        .replace(/\\/g, "")
        .replace(/\*\*(.*?)\*\*/g, "$1")
        .replace(/__(.*?)__/g, "$1")
        .replace(/\*([^*\n]+)\*/g, "$1")
        .replace(/_([^_\n]+)_/g, "$1")
        .replace(/`([^`]+)`/g, "$1")
        .replace(/^\s*#{1,6}\s+/gm, "")
        .replace(/\s+\*\s+/g, "\n• ")
        .replace(/^\s*(?:[-*+] |\d+\. )/gm, "• ")
        .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1");
}

function renderMessages() {
    chatHistory.replaceChildren();

    messages.forEach((message) => {
        const bubble = document.createElement("div");
        bubble.className = `chat-message ${message.role}`;

        const label = document.createElement("span");
        label.className = "message-label";
        label.textContent = message.role === "user" ? "You" : "Herbert";

        const content = document.createElement("p");
        content.textContent = message.content;

        bubble.append(label, content);
        chatHistory.appendChild(bubble);
    });

    chatHistory.scrollTop = chatHistory.scrollHeight;
}

questionInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        queryForm.requestSubmit();
    }
});

queryForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = questionInput.value.trim();

    // Validate user input
    if (!question) {
        errorMessage.textContent = "Please enter a question.";
        errorMessage.hidden = false;
        return;
    }

    // Clear previous messages
    errorMessage.hidden = true;

    messages.push({
        role: "user",
        content: question,
    });
    questionInput.value = "";
    renderMessages();

    // Display loading message
    loadingMessage.hidden = false;

    try {
        const response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ question }),
        });

        if (!response.ok) {
            throw new Error(`AI service returned ${response.status}`);
        }

        const data = await response.json();
        messages.push({
            role: "assistant",
            content: formatAnswer(data.answer || "No answer was returned."),
        });
        renderMessages();
    } catch (error) {
        console.error(error);
        errorMessage.textContent = "Unable to contact Herbert right now.";
        errorMessage.hidden = false;
    } finally {
        loadingMessage.hidden = true;
    }
});
