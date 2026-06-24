const button = document.getElementById("predict-btn");

button.addEventListener("click", () => {
    button.textContent = "Analyzing Symptoms...";
    button.disabled = true;

    setTimeout(() => {
        const matchesContainer =
            document.getElementById("matches-container");

        const matchesCard =
            document.getElementById("matches-card");

        const resultCard =
            document.getElementById("result-card");

        matchesContainer.innerHTML = `
            <div class="match-item">
                <span>Flu</span>
                <span class="match-score">91%</span>
            </div>

            <div class="match-item">
                <span>Tuberculosis</span>
                <span class="match-score">43%</span>
            </div>

            <div class="match-item">
                <span>Food Poisoning</span>
                <span class="match-score">18%</span>
            </div>
        `;

        document.getElementById("disease").textContent =
            "Flu";

        const severityElement =
            document.getElementById("severity");

        severityElement.textContent = "Low";

        severityElement.className =
            "badge low";

        document.getElementById("specialist").textContent =
            "General Physician";

        document.getElementById("question").textContent =
            "Do you have a runny nose?";

        matchesCard.classList.remove("hidden");
        matchesCard.classList.add("show");

        resultCard.classList.remove("hidden");
        resultCard.classList.add("show");

        button.textContent = "Predict Disease";
        button.disabled = false;
    }, 1500);
});