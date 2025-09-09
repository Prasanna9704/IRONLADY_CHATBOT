async function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value.trim();
    if (!message) return;

    const chatBox = document.getElementById("chat-box");

    // Display user message
    const userMsg = document.createElement("div");
    userMsg.className = "user";
    userMsg.innerText = "👩 You: " + message;
    chatBox.appendChild(userMsg);

    input.value = "";

    // Fetch bot response from backend
    const response = await fetch("/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
    });
    const data = await response.json();

    // Display bot message
    const botMsg = document.createElement("div");
    botMsg.className = "bot";
    botMsg.innerText = "🤖 Bot: " + data.answer;
    chatBox.appendChild(botMsg);

    chatBox.scrollTop = chatBox.scrollHeight;
}
