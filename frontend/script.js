const button = document.getElementById("predict-btn");

button.addEventListener("click", async () => {
    button.textContent = "Analyzing Symptoms...";
    button.disabled = true;

    setTimeout(async () => {
        const matchesContainer =
            document.getElementById("matches-container");

        const matchesCard =
            document.getElementById("matches-card");

        const resultCard =
            document.getElementById("result-card");

        try {
            const userSymptoms =
                document.getElementById("symptoms").value;
            const response = await fetch(
                `http://127.0.0.1:8000/predict?symptoms=${encodeURIComponent(userSymptoms)}`
            );

            const data = await response.json();

            if (data.error) {
                alert(data.error);
                return;
            }

            matchesContainer.innerHTML = "";

            data.matches.forEach(match => {
                matchesContainer.innerHTML += `
                    <div class="match-item">
                        <span>${match.disease}</span>
                        <span class="match-score">${match.score}%</span>
                    </div>
                `;
            });

            document.getElementById("disease").textContent =
                data.disease;

            const severityElement =
                document.getElementById("severity");

            severityElement.textContent = data.severity;

            const severityClass =
                data.severity.toLowerCase();

            severityElement.className =
                `badge ${severityClass}`;

            document.getElementById("specialist").textContent =
                data.specialist;

            document.getElementById("question").textContent =
                data.question;

            matchesCard.classList.remove("hidden");
            matchesCard.classList.add("show");

            resultCard.classList.remove("hidden");
            resultCard.classList.add("show");
        } catch (error) {
            console.error(error);
            alert("Backend connection failed. Check FastAPI server and browser console.");
        } finally {
            button.textContent = "Predict Disease";
            button.disabled = false;
        }
    }, 1500);
});