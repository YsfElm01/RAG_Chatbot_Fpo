//apres modif___________________________
document.getElementById("sendButton").addEventListener("click", sendMessage);
document.getElementById("messageInput").addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});

function sendMessage() {
    const input = document.getElementById("messageInput");
    const message = input.value.trim();
    if (!message) return;

    // Affiche message utilisateur
    addMessage("user", message);
    input.value = "";

    // Affiche "en train d'écrire..."
    document.getElementById("typingIndicator").style.display = "flex";

    fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("typingIndicator").style.display = "none";
        addMessage("bot", data.answer);
    })
    .catch(() => {
        document.getElementById("typingIndicator").style.display = "none";
        addMessage("bot", "❌ Erreur serveur.");
    });
}

function addMessage(sender, text) {
    const chat = document.getElementById("chatMessages");
    const div = document.createElement("div");
    div.className = `message ${sender}-message`;
    div.innerHTML = `<div class="message-bubble"><p>${text}</p></div>`;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}






