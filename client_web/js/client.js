// Retrieve the HTML elements
const queryForm = document.getElementById("query-form");
const questionInput = document.getElementById("question");
const responseArea = document.getElementById("response");
const loadingMessage = document.getElementById("loading");
const errorMessage = document.getElementById("error");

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
    responseArea.textContent = "";
    errorMessage.hidden = true;

    console.log("Question submitted!", question);

    // Display loading message
    loadingMessage.hidden = false;

    // Display placeholder response
    responseArea.textContent = `You asked: ${question}`;

    // Hide loading message
    loadingMessage.hidden = true;
});
