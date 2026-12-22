---
name: tep-qualite-normes
description: Paramètres de pollution, calcul des débits, Équivalent-Habitant (EH), biodégradabilité et normes algériennes de potabilité et de rejet.
---

# Qualité de l'eau, Débits et Normes (Algérie)

## 1. Caractérisation de la pollution (Eaux usées)
- **Rapport de biodégradabilité ($DCO / DBO_5$)** :
  - $DCO / DBO_5 \le 2$ : Traitement biologique direct.
  - $2 < DCO / DBO_5 < 3$ : Traitement biologique avec adaptation de souches.
  - $DCO / DBO_5 > 3$ : Traitement physico-chimique (pratiquement non biodégradable).
- **Matières Volatiles en Suspension (MVS)** : Représentent généralement 70 à 80 % des MES (volatilisées à 550 °C).

## 2. Calcul des débits
Avec $D = 150\text{ L/hab/j}$ (dotation AEP), $N$ (population) et $T_r = 0{,}8$ (coefficient de rejet) :
- **Débit journalier** : $Q_{moy,j} = D \cdot N \cdot T_r$ ($m^3/j$)
- **Débit moyen horaire** : $Q_{moy,h} = \frac{Q_{moy,j}}{24}$ ($m^3/h$)
- **Débit diurne (16h)** : $Q_d = \frac{Q_{moy,j}}{16}$ ($m^3/h$)
- **Débit de pointe en temps sec** : $Q_p = K_p \cdot Q_{moy,h}$ (ou selon débit moyen en L/s)
  - $K_p = 1{,}5 + \frac{2{,}5}{\sqrt{Q_{moy}}}$ si $Q_{moy} \ge 2{,}8\text{ L/s}$
  - $K_p = 3$ si $Q_{moy} < 2{,}8\text{ L/s}$

## 3. Notion d'Équivalent-Habitant (EH) et Flux
- **Charges spécifiques moyennes** : $DCO = 120\text{ g/hab/j}$, $DBO_5 = 60\text{–}70\text{ g/hab/j}$, $MES = 70\text{–}90\text{ g/hab/j}$, $NTK = 15\text{ g/hab/j}$, $PT = 2\text{ g/hab/j}$.
- **Flux polluant** : $F\text{ (kg/j)} = C\text{ (kg/m}^3\text{)} \times Q\text{ (m}^3\text{/j)}$.
- **Charge organique (%)** : $(\text{Pollution reçue en DBO}_5 / \text{Capacité nominale}) \times 100$.

## 4. Normes de référence (Algérie)
- **Potabilité (Décret exécutif n° 14-96 du 4 mars 2014 modifiant le 11-125)** :
  - Aluminium : $0{,}2\text{ mg/L}$ | Ammonium : $0{,}5\text{ mg/L}$ | Nitrates : $50\text{ mg/L}$ | Nitrites : $0{,}2\text{ mg/L}$ | Fer total : $0{,}3\text{ mg/L}$ | Manganèse : $50\text{ }\mu\text{g/L}$.
  - Turbidité : $5\text{ NTU}$ | pH : $6{,}5 \le pH \le 9$ | Conductivité : $2800\text{ }\mu\text{S/cm}$ | TH : $500\text{ mg/L } CaCO_3$.
  - Microbiologie : *E. Coli* = 0 / 100 mL | Entérocoques = 0 / 100 mL | Spores sulfitoréductrices = 0 / 20 mL.
- **Rejets liquides industriels (Décret exécutif n° 06-141 du 19 avril 2006)** :
  - pH : $6{,}5\text{–}8{,}5$ | MES : $30\text{ mg/L}$ | $DBO_5$ : $35\text{ mg/L}$ | DCO : $120\text{ mg/L}$ | NTK : $25\text{ mg/L}$ | PT : $2\text{ mg/L}$ | Huiles et graisses : $3\text{ mg/L}$ | Hydrocarbures totaux : $20\text{ mg/L}$.