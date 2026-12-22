---
name: tep-coagulation-floculation
description: Dimensionnement de la coagulation-floculation (Jar Test, potentiel Zêta, réactifs, gradient de vitesse G, puissance dissipée).
---

# Coagulation - Floculation (AEP)

## 1. Stabilité colloïdale
- **Force ionique** : $I = \frac{1}{2} \sum C_i Z_i^2$
- **Épaisseur de la double couche (Debye-Hückel à 25 °C, en nm)** : $\delta = \frac{0{,}31}{\sqrt{\sum C Z^2}}$
- **Potentiel Zêta** : $Z = \frac{4 \pi \mu U}{D}$ (eaux naturelles : $-30$ à $-35\text{ mV}$).

## 2. Coagulants usuels et plages de pH optimales
- **Sulfate d'alumine** $Al_2(SO_4)_3, 18H_2O$ : $10$ à $150\text{ g/m}^3$, pH $5{,}5$ à $8$ (optimal $Al(OH)_3$ : $5{,}8$ à $7{,}2$).
- **Chlorure ferrique** $FeCl_3$ : $5$ à $150\text{ g/m}^3$, pH $4$ à $11$ (optimal $Fe(OH)_3$ : $5{,}5$ à $8{,}3$).
- **Sulfate ferreux** $FeSO_4, 7H_2O$ : $10$ à $100\text{ g/m}^3$ (avec oxygénation à pH 8 ou +12 % $Cl_2$).

## 3. Floculation orthocinétique et dimensionnement
- **Gradient de vitesse ($s^{-1}$)** :
  $$G = \sqrt{\frac{P}{\mu \cdot V}}$$
- **Nombre de Camp** : $G \cdot t = G \cdot \frac{V}{Q}$ (recommandé : $10^4$ à $10^5$).
- **Valeurs pratiques** :
  - **Coagulation** (mélange rapide) : $G = 300$ à $600\text{ s}^{-1}$ pendant quelques secondes à minutes.
  - **Floculation** (mélange lent) : $G = 30$ à $60\text{ s}^{-1}$ pendant $15$ à $30\text{ min}$.
- **Puissance dissipée (floculateur à pales)** :
  $$P = \frac{1}{2} C_d \cdot \rho \cdot A_p \cdot V_{rel}^3$$
  Avec $C_d = 1{,}8$ (pale plate) et $V_{rel} = 0{,}75 \cdot v_p$.