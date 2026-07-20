async function uploadPDF() {

    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("uploadStatus");

    if (!fileInput.files.length) {
        status.innerHTML = "<p class='error'>Please select a PDF.</p>";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    status.innerHTML = "<p class='loading'>Uploading PDF...</p>";

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        console.log("Upload Response:", data);

        status.innerHTML = `<p class="success">${data.message}</p>`;

    } catch (err) {

        console.error(err);
        status.innerHTML = "<p class='error'>Upload failed.</p>";

    }

}

async function askPDF() {

    const questionBox = document.getElementById("question");
    const question = questionBox.value.trim();

    if (question === "") return;

    const chatBox = document.getElementById("chatBox");

    chatBox.innerHTML += `
        <div class="user-message">
            <strong>👤 You</strong><br>
            ${question}
        </div>
    `;

    chatBox.innerHTML += `
        <div class="ai-message loading" id="loading">
            🤖 Thinking...
        </div>
    `;

    try {

        const response = await fetch("/ask_pdf", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        console.log("Ask PDF Response:", data);

        document.getElementById("loading").remove();

        // Handle different response formats
        let answer = "";

        if (typeof data.answer === "string") {
            answer = data.answer;
        } else if (data.answer?.content) {
            answer = data.answer.content;
        } else if (data.answer?.text) {
            answer = data.answer.text;
        } else {
            answer = JSON.stringify(data.answer, null, 2);
        }

        chatBox.innerHTML += `
            <div class="ai-message">
                <strong>🤖 AI</strong><br>
                ${answer}
            </div>
        `;

        questionBox.value = "";
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (err) {

        console.error(err);

        const loading = document.getElementById("loading");
        if (loading) {
            loading.innerHTML = "❌ Error while generating response.";
        }

    }

}

document.getElementById("question").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        askPDF();
    }
});

// ================= AI AGENT =================

async function askAgent() {

    const questionBox = document.getElementById("agentQuestion");
    const question = questionBox.value.trim();

    if (question === "") return;

    const chatBox = document.getElementById("agentChatBox");

    chatBox.innerHTML += `
        <div class="user-message">
            <strong>👤 You</strong><br>
            ${question}
        </div>
    `;

    chatBox.innerHTML += `
        <div class="ai-message loading" id="agentLoading">
            🤖 Thinking...
        </div>
    `;

    try {

        const response = await fetch("/agent", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: question
            })
        });

        const data = await response.json();

        document.getElementById("agentLoading").remove();

        chatBox.innerHTML += `
            <div class="ai-message">
                <strong>${data.tool}</strong><br><br>
                ${data.answer}
            </div>
        `;

        questionBox.value = "";
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (err) {

        console.error(err);

        const loading = document.getElementById("agentLoading");

        if (loading) {
            loading.innerHTML = "❌ Error while contacting AI Agent.";
        }

    }

}

document.getElementById("agentQuestion").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        askAgent();
    }
});