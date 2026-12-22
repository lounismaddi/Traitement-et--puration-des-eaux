# Plateforme Traitement & Épuration des Eaux — UMMTO

Application pédagogique en français pour les filières AEP et STEP. Les calculs sont effectués par le moteur déterministe `src/calculations.py` ; les fiches métiers sont dans `.github/skills/` et les supports PDF dans `docs/`.

## Démarrage

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Ouvrir l’URL locale affichée par Streamlit. Les valeurs d’exemple sont préremplies dans chaque module. Les notes de calcul sont téléchargeables en Markdown et en PDF.

## Publication publique

L’application utilise Python et Streamlit : elle ne peut pas être exécutée directement par GitHub Pages. Pour la publier en conservant ses calculs interactifs, déployez-la gratuitement avec [Streamlit Community Cloud](https://share.streamlit.io/) à partir de ce dépôt GitHub.

1. Vérifier que le dépôt GitHub est public et que les derniers changements y sont poussés.
2. Se connecter à Streamlit Community Cloud avec GitHub et choisir **Create app**.
3. Sélectionner le dépôt `lounismaddi/Traitement-et--puration-des-eaux`, la branche `main` et le fichier principal `tep-platform/app.py`.
4. Choisir **Deploy**. Une URL publique sera créée et pourra être partagée.

Les dépendances sont déclarées dans `tep-platform/requirements.txt`. Aucun secret ni réglage supplémentaire n’est requis pour démarrer l’application.

## Modules

- Tableau de bord et schémas synoptiques AEP / STEP
- Débits, biodégradabilité et contrôle indicatif du rejet selon les seuils du Décret 06-141
- Jar Test, floculation, décantation de Hazen et filtration Kozeny-Carman
- Dégrillage de Kirschmer, dessableur aéré et boues activées
- Base documentaire locale organisée par filière

Les paramètres réglementaires affichés sont des références pédagogiques. Vérifier les textes officiels, leur champ d’application et les données de projet avant tout usage de conception ou de conformité réglementaire.
