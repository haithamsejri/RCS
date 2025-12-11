const API_URL = "http://127.0.0.1:5000/products";
let produitsActuels = []; // Pour garder en mémoire la liste des produits

// 1. CHARGER LES PRODUITS (GET)
async function chargerProduits() {
    const container = document.getElementById('liste-produits');

    try {
        const reponse = await fetch(API_URL);
        produitsActuels = await reponse.json(); // On stocke les données

        container.innerHTML = "";

        produitsActuels.forEach(p => {
            const carte = document.createElement('div');
            carte.className = 'card';
            carte.innerHTML = `
                <img src="${p.picture}" alt="${p.name}" onerror="this.src='https://via.placeholder.com/250?text=Image+Invalide'">
                <div class="card-body">
                    <div class="card-title">${p.name}</div>
                    <div class="card-desc">${p.description}</div>
                    <div class="card-price">${p.price} $</div>

                    <button class="btn-edit" onclick="preparerEdition(${p.id})">Modifier</button>
                    <button class="btn-delete" onclick="supprimerProduit(${p.id})" style="margin-top:5px">Supprimer</button>
                </div>
            `;
            container.appendChild(carte);
        });
    } catch (error) {
        console.error("Erreur:", error);
    }
}

// 2. SAUVEGARDER (Gère AJOUTER ou MODIFIER selon le cas)
async function sauvegarderProduit() {
    const id = document.getElementById('product-id').value;
    const name = document.getElementById('name').value;
    const price = document.getElementById('price').value;
    const description = document.getElementById('description').value;
    const picture = document.getElementById('picture').value;

    if (!name || !price) { alert("Remplissez les champs !"); return; }

    const data = { name, description, price: parseFloat(price), picture };

    try {
        if (id) {
            // CAS MODIFICATION (PUT)
            await fetch(`${API_URL}/${id}`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data)
            });
        } else {
            // CAS AJOUT (POST)
            await fetch(API_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data)
            });
        }

        annulerEdition(); // On vide le formulaire et on remet tout à zéro
        chargerProduits(); // On rafraîchit la liste

    } catch (error) {
        alert("Erreur lors de la sauvegarde");
    }
}

// 3. PRÉPARER L'ÉDITION (Remplit le formulaire)
function preparerEdition(id) {
    // On trouve le produit dans notre liste en mémoire
    const produit = produitsActuels.find(p => p.id === id);

    if (produit) {
        // Remplir les champs
        document.getElementById('product-id').value = produit.id;
        document.getElementById('name').value = produit.name;
        document.getElementById('price').value = produit.price;
        document.getElementById('description').value = produit.description;
        document.getElementById('picture').value = produit.picture;

        // Changer l'interface pour dire qu'on modifie
        document.getElementById('form-title').innerText = "Modifier le produit";
        document.getElementById('btn-save').innerText = "Mettre à jour";
        document.getElementById('btn-save').style.backgroundColor = "#f39c12"; // Orange
        document.getElementById('btn-cancel').style.display = "inline-block";

        // Remonter en haut de page
        window.scrollTo(0, 0);
    }
}

// 4. ANNULER L'ÉDITION
function annulerEdition() {
    document.getElementById('product-id').value = "";
    document.getElementById('name').value = "";
    document.getElementById('price').value = "";
    document.getElementById('description').value = "";
    document.getElementById('picture').value = "";

    // Remettre l'interface en mode "Ajout"
    document.getElementById('form-title').innerText = "Ajouter un nouveau produit";
    document.getElementById('btn-save').innerText = "Ajouter le produit";
    document.getElementById('btn-save').style.backgroundColor = "#27ae60"; // Vert
    document.getElementById('btn-cancel').style.display = "none";
}

// 5. SUPPRIMER (DELETE)
async function supprimerProduit(id) {
    if(confirm("Supprimer ce produit ?")) {
        await fetch(`${API_URL}/${id}`, { method: "DELETE" });
        chargerProduits();
    }
}
