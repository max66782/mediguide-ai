const API_BASE = "http://127.0.0.1:8000";

const searchInput = document.getElementById("symptom-search");
const suggestionsBox = document.getElementById("symptom-suggestions");
const selectedContainer = document.getElementById("selected-symptoms");
const suggestedContainer = document.getElementById("suggested-symptoms");
const button = document.getElementById("predict-btn");

const MIN_SYMPTOMS = 3;

let allSymptoms = [];
const selectedSymptoms = new Set();

function titleCase(text) {
    return text.replace(/\b\w/g, (c) => c.toUpperCase());
}

async function loadSymptoms() {
    try {
        const response = await fetch(`${API_BASE}/symptoms`);
        const data = await response.json();
        allSymptoms = data.symptoms;
    } catch (error) {
        console.error(error);
        alert("Could not load symptom list. Check FastAPI server and browser console.");
    }
}

function renderSuggestions(query) {
    const filtered = allSymptoms
        .filter((symptom) => !selectedSymptoms.has(symptom))
        .filter((symptom) => symptom.includes(query.toLowerCase()))
        .slice(0, 8);

    suggestionsBox.innerHTML = "";

    if (query.length === 0 || filtered.length === 0) {
        suggestionsBox.classList.add("hidden");
        return;
    }

    filtered.forEach((symptom) => {
        const item = document.createElement("div");
        item.className = "symptom-suggestion-item";
        item.textContent = titleCase(symptom);
        item.addEventListener("click", () => selectSymptom(symptom));
        suggestionsBox.appendChild(item);
    });

    suggestionsBox.classList.remove("hidden");
}

function renderSelectedSymptoms() {
    selectedContainer.innerHTML = "";

    selectedSymptoms.forEach((symptom) => {
        const chip = document.createElement("div");
        chip.className = "symptom-chip";
        chip.innerHTML = `
            <span>${titleCase(symptom)}</span>
            <button aria-label="Remove">&times;</button>
        `;
        chip.querySelector("button").addEventListener("click", () => {
            selectedSymptoms.delete(symptom);
            renderSelectedSymptoms();
        });
        selectedContainer.appendChild(chip);
    });

    button.disabled = selectedSymptoms.size < MIN_SYMPTOMS;

    updateSuggestedSymptoms();
}

let suggestionRequestId = 0;

async function updateSuggestedSymptoms() {
    if (selectedSymptoms.size === 0) {
        suggestedContainer.classList.add("hidden");
        suggestedContainer.innerHTML = "";
        return;
    }

    const requestId = ++suggestionRequestId;

    try {
        const response = await fetch(`${API_BASE}/suggest-symptoms`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                symptoms: Array.from(selectedSymptoms)
            })
        });

        const data = await response.json();

        if (requestId !== suggestionRequestId) {
            return;
        }

        renderSuggestedSymptoms(data.suggestions || []);
    } catch (error) {
        console.error(error);
    }
}

function renderSuggestedSymptoms(suggestions) {
    suggestedContainer.innerHTML = "";

    if (suggestions.length === 0) {
        suggestedContainer.classList.add("hidden");
        return;
    }

    const label = document.createElement("span");
    label.className = "suggested-symptoms-label";
    label.textContent = "You might also have:";
    suggestedContainer.appendChild(label);

    suggestions.forEach((symptom) => {
        const chip = document.createElement("button");
        chip.type = "button";
        chip.className = "suggested-chip";
        chip.textContent = `+ ${titleCase(symptom)}`;
        chip.addEventListener("click", () => selectSymptom(symptom));
        suggestedContainer.appendChild(chip);
    });

    suggestedContainer.classList.remove("hidden");
}

function selectSymptom(symptom) {
    selectedSymptoms.add(symptom);
    renderSelectedSymptoms();
    searchInput.value = "";
    suggestionsBox.classList.add("hidden");
    searchInput.focus();
}

searchInput.addEventListener("input", () => {
    renderSuggestions(searchInput.value.trim());
});

document.addEventListener("click", (event) => {
    if (!event.target.closest(".symptom-search-wrapper")) {
        suggestionsBox.classList.add("hidden");
    }
});

loadSymptoms();

button.addEventListener("click", async () => {
    if (selectedSymptoms.size < MIN_SYMPTOMS) {
        alert(`Please select at least ${MIN_SYMPTOMS} symptoms for an accurate prediction.`);
        return;
    }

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
            const response = await fetch(`${API_BASE}/predict`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    symptoms: Array.from(selectedSymptoms)
                })
            });

            const data = await response.json();

            if (data.error) {
                alert(data.error);
                return;
            }

            matchesContainer.innerHTML = "";

            data.matches.forEach(match => {
                matchesContainer.innerHTML += `
                    <div class="match-item">
                        <span>${titleCase(match.disease)}</span>
                        <span class="match-score">${match.score}%</span>
                    </div>
                `;
            });

            document.getElementById("disease").textContent =
                data.disease;

            document.getElementById("description").textContent =
                data.description;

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
