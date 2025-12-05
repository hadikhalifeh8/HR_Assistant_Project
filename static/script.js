const formButton = document.getElementById("submit-btn");
const input = document.getElementById("message_input");
const chatbox = document.getElementById("chatbox");

async function sendMessage() {
    const message = input.value.trim();
    if (!message) return;

    // User message
    chatbox.innerHTML += `<div class="message-user">${message}</div>`;
    chatbox.scrollTop = chatbox.scrollHeight;

    input.value = ""; // clear textbox
    input.focus();

    // Typing indicator
    const typingElem = document.createElement("div");
    typingElem.className = "message-bot typing-dots";
    typingElem.innerHTML = `<span></span><span></span><span></span>`;
    chatbox.appendChild(typingElem);
    chatbox.scrollTop = chatbox.scrollHeight;

    // Send message to backend
    const response = await fetch("/chat_message", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: message})
    });
    const data = await response.json();

    // Remove typing
    typingElem.remove();

    // Show bot response
    chatbox.innerHTML += `<div class="message-bot">${data.response}</div>`;
    chatbox.scrollTop = chatbox.scrollHeight;
}

formButton.addEventListener("click", sendMessage);

input.addEventListener("keypress", (e) => {
    if (e.key === "Enter") {
        e.preventDefault();
        sendMessage();
    }
});
