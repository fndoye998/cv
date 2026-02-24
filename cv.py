import streamlit as st

# Configuration de la page
st.set_page_config(page_title="CV - Fatou NDOYE", page_icon="🌍")

# Contenu du CV en Markdown
st.markdown("""
# Fatou NDOYE
**Étudiante en Géomatique | Technicienne SIG & Analyse de Données** 📍 Dakar, Sénégal | 📞 **+221 77 028 87 32** | 📧 [fndoye998@gmail.com](mailto:fndoye998@gmail.com)  
🗣 Français (Courant)

---

## 📋 Profil Professionnel
Actuellement en formation de **BTS en Géomatique (2026-2027)**, je maîtrise la chaîne de traitement de l'information géographique : de l'acquisition de données sur le terrain à l'analyse spatiale et la production cartographique.

---

## 🎓 Formation
* **2026 - 2027 : Brevet de Technicien Supérieur (BTS) en Géomatique**
* **2025 - 2026 : Baccalauréat**

---

## 🛠 Compétences Techniques

### 🌍 SIG & Cartographie
* **Gestion de données :** Saisie, organisation et mise à jour de données géographiques.
* **Cartographie :** Création et lecture de cartes thématiques, numérisation de cartes.
* **Analyse Spatiale :** Introduction à la télédétection et traitement d'images satellites.
* **Géodésie :** Bases en systèmes de coordonnées et projections.

### 📐 Topographie & Terrain
* Réalisation de levés topographiques simples.
* Notions de topographie générale.

### 📊 Informatique & Soft Skills
* **Excel :** Traitement et analyse de données.
* **Professionnalisme :** Travail en équipe et respect strict des consignes techniques.
""")

# Optionnel : Un petit message de succès en bas de page
st.success("CV chargé avec succès sur Streamlit !")