---
name: tep-epuration-secondaire
description: Dimensionnement des traitements secondaires par boues activées (Cm, Cv, Mohlman, âge des boues, besoins en O2, Eckenfelder, aération).
---

# Traitements Secondaires — Boues Activées (STEP)

## 1. Paramètres de charge et classification
- **Charge massique** : $C_m = \frac{L_0\text{ (kg DBO}_5\text{/j)}}{X_a\text{ (kg MVS dans l'aérateur)}}$
- **Charge volumique** : $C_v = \frac{L_0\text{ (kg DBO}_5\text{/j)}}{V\text{ (m}^3\text{)}}$ (avec $C_v / C_m = [MVS]$).
- **Classification** :
  - Aération prolongée : $0{,}05 \le C_m < 0{,}1$ | $C_v < 0{,}40$ | Âge > 14 j | $R \ge 95\%$.
  - Faible charge : $C_m < 0{,}15$ | $C_v < 0{,}40$ | Âge 10–30 j | $R \ge 90\%$.
  - Moyenne charge : $0{,}15 \le C_m < 0{,}4$ | $0{,}5 < C_v < 1{,}5$ | Âge 4–10 j | $R = 80\text{–}90\%$.
  - Forte charge : $0{,}4 \le C_m < 1{,}2$ | $1{,}5 < C_v < 3$ | Âge 1,5–4 j | $R < 80\%$.

## 2. Décantabilité et Âge des boues
- **Indice de Mohlman** : $I_M = \frac{V\text{ (mL/L après 30 min)}}{M\text{ (g/L MES)}}$ (optimal : $80 < I_M < 150$).
- **Âge des boues** : $G = \frac{X_t}{\Delta X} = \frac{X_a \cdot V}{a_m \cdot L_e - b \cdot X_t}$.

## 3. Besoins théoriques en oxygène ($q_{O_2}$ en kg/j)
$$q_{O_2} = a' \cdot L_e + b' \cdot S_v + 4{,}3 \cdot N - 2{,}85 \cdot c' \cdot N$$
- **Coefficients de référence** : Forte charge ($a'=0{,}52, b'=0{,}11$) | Moyenne ($0{,}57, 0{,}08$) | Faible ($0{,}60, 0{,}07$) | Aération prolongée ($0{,}64, 0{,}07$).
- **Relations empiriques** : $a' = 0{,}5 \cdot C_m^{-0{,}12}$ et $b' = 0{,}13 \cdot C_m^{0{,}16}$.
- **Azote à nitrifier** : $N = NK_{entrée} - NK_{ass} - NK_{rejeté}$ avec $NK_{ass} = 5\%$ du flux de $DBO_5$ entrant ($c' \approx 70\%$).

## 4. Production de boues en excès (Eckenfelder)
$$\Delta B = B_{min} + f \cdot B_0 + a_m \cdot L_e - b \cdot X_a - B_{effl}$$
- Avec $a_m \approx 0{,}55$, $B_{effl}$ basé sur $30\text{ mg/L}$, et $a_m L_e - b X_a \ge 0{,}20 \cdot a_m L_e$ ($\approx 0{,}25 \cdot a_m L_e$ en aération prolongée).

## 5. Transfert d'oxygène
$$\frac{dC}{dt} = K \cdot (C_s - C_l) \quad \text{avec } K_T = K_{20} \cdot 1{,}02^{T - 20}$$
- L'aération représente 60 à 80 % de la dépense énergétique d'une station à boues activées.
```[cite: 112, 123, 130, 138, 140, 155, 164, 179]

Veux-tu maintenant qu'on passe au **moteur de calcul Python** correspondant (un fichier `calculations.py` déterministe qui exécute toutes ces formules) ?