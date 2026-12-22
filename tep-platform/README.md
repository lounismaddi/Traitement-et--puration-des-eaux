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

## Modules

- Tableau de bord et schémas synoptiques AEP / STEP
- Débits, biodégradabilité et contrôle indicatif du rejet selon les seuils du Décret 06-141
- Jar Test, floculation, décantation de Hazen et filtration Kozeny-Carman
- Dégrillage de Kirschmer, dessableur aéré et boues activées
- Base documentaire locale organisée par filière

Les paramètres réglementaires affichés sont des références pédagogiques. Vérifier les textes officiels, leur champ d’application et les données de projet avant tout usage de conception ou de conformité réglementaire.
