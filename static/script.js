function showPage(pageName) {
    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active");
    });

    document.getElementById(pageName).classList.add("active");

    document.querySelectorAll(".nav-btn").forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.page === pageName
        );
    });

    const names = {
        home: "Dashboard",
        chat: "AI Nutrition Chat",
        bmi: "BMI Calculator",
        meal: "Meal Planner",
        food: "Food Explorer"
    };

    document.getElementById("breadcrumb").textContent =
        names[pageName];
}

document.querySelectorAll(".nav-btn").forEach(button => {
    button.addEventListener("click", () => {
        showPage(button.dataset.page);
    });
});


// AI CHATBOT
async function sendMessage() {
    const input = document.getElementById("chatInput");
    const button = document.getElementById("sendBtn");
    const messages = document.getElementById("chatMessages");

    const message = input.value.trim();

    if (!message || button.disabled) return;

    const userMessage = document.createElement("div");
    userMessage.className = "message user-message";
    userMessage.textContent = message;
    messages.appendChild(userMessage);

    input.value = "";

    const loading = document.createElement("div");
    loading.className = "message bot-message";
    loading.textContent = "NutriBot is thinking...";
    messages.appendChild(loading);

    button.disabled = true;
    messages.scrollTop = messages.scrollHeight;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({message})
        });

        const data = await response.json();

        loading.textContent = data.reply || "No response received.";

    } catch (error) {
        loading.textContent = "Unable to connect. Please try again.";
    } finally {
        button.disabled = false;
        messages.scrollTop = messages.scrollHeight;
        input.focus();
    }
}

document.getElementById("sendBtn").addEventListener("click", sendMessage);

document.getElementById("chatInput").addEventListener("keydown", event => {
    if (event.key === "Enter") sendMessage();
});


// BMI CALCULATOR
document.getElementById("bmiBtn").addEventListener("click", async () => {
    const height = document.getElementById("height").value;
    const weight = document.getElementById("weight").value;
    const result = document.getElementById("bmiResult");

    if (!height || !weight) {
        result.textContent = "Please enter both height and weight.";
        return;
    }

    result.textContent = "Calculating...";

    try {
        const response = await fetch("/bmi", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({height, weight})
        });

        const data = await response.json();

        if (!response.ok) {
            result.textContent = data.error || "Please check your measurements.";
            return;
        }

        result.textContent =
            `Your BMI is ${data.bmi}. Category: ${data.category}.`;

    } catch (error) {
        result.textContent = "Unable to calculate. Please try again.";
    }
});