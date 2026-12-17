
async function checkServer() {
    const status = document.getElementById("server-status");
    const indicator = document.querySelector(".status-indicator");

    try {
        const response = await fetch("/api/health");

        if (!response.ok) {
            throw new Error("Erreur serveur");
        }

        const data = await response.json();

        status.textContent = data.message;
        indicator.style.background = "#10b981";

    } catch (error) {
        status.textContent = "Serveur indisponible";
        indicator.style.background = "#ef4444";
    }
}

async function loadCategories() {
    const container = document.getElementById("categories");

    try {
        const response = await fetch("/api/classes");
        const data = await response.json();

        container.innerHTML = "";

        data.classes.forEach(category => {
            const card = document.createElement("div");

            card.className = "category";
            card.textContent = category.toUpperCase();

            container.appendChild(card);
        });

    } catch (error) {
        container.textContent = "Impossible de charger les catégories.";
    }
}

checkServer();
loadCategories();
