async function sendMessage() {

    let message = userInput.value.trim();

    if (message === "") {
        return;
    }

    chatbox.innerHTML += `
        <div class="message user">
            <div class="bubble">
                🧑 ${message}
            </div>
        </div>
    `;

    userInput.value = "";

    chatbox.scrollTop = chatbox.scrollHeight;

    typing.style.display = "block";

    let response = await fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            message: message
        })
    });

    let data = await response.json();

    typing.style.display = "none";

    chatbox.innerHTML += `
        <div class="message bot">
            <div>
                <div class="bubble">
                    🤖 ${data.reply}
                </div>

            </div>
        </div>
    `;


    chatbox.scrollTop = chatbox.scrollHeight;

}

function toggleDarkMode() {

    document.body.classList.toggle("dark-mode");

}

// ENTER KEY SENDING

document.getElementById("userInput")
    .addEventListener("keypress", function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    });