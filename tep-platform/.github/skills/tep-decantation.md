---
name: tep-decantation
description: Calcul de vitesse de chute (Stokes, Allen, Newton), théorie de Hazen (décanteur idéal), décantation floculante, Kynch et lamellaire.
---

# Décantation

## 1. Décantation discrète (particules isolées)
- **Paramètre $K$ (choix du régime)** :
  $$K = d_p \left[ \frac{(\rho_p - \rho_L) \cdot g \cdot \rho_L}{\mu^2} \right]^{1/3}$$
- **Loi de Stokes** ($Re < 1$, $K < 2{,}62$) : $v = \frac{g (\rho_p - \rho_L) d_p^2}{18 \mu}$
- **Loi d'Allen** ($1 < Re < 500$, $2{,}62 < K < 43{,}5$) : $v = \frac{0{,}153 \cdot g^{0{,}71} \cdot d_p^{1{,}14} \cdot (\rho_p - \rho_L)^{0{,}71}}{\rho_L^{0{,}29} \cdot \mu^{0{,}43}}$
- **Loi de Newton** ($500 < Re < 10^5$, $43{,}5 < K < 2360$) : $v = 1{,}74 \sqrt{\frac{g \cdot d_p (\rho_p - \rho_L)}{\rho_L}}$

## 2. Décanteur idéal (Hazen)
- **Vitesse de Hazen / Charge hydraulique superficielle** : $C_h = v_0 = \frac{Q}{S_H} = \frac{Q}{L \cdot l}$
- **Rendement (particules identiques $v_p < v_0$)** : $R = \frac{v_p}{v_0} \cdot 100$

## 3. Décantation floculante & Kynch
- **Essai en colonne** : $R(\%) = \sum \left[ \frac{\Delta h_n}{H} \right] \left( \frac{R_n + R_{n+1}}{2} \right)$
- **Facteurs correcteurs (batch → réel)** : Taux de débordement $\times (0{,}6\text{–}0{,}8)$, Temps de séjour $\times (1{,}25\text{–}1{,}75)$.
- **Décanteur lamellaire (contre-courant)** :
  $$u_1 = \frac{Q}{n \cdot l \cdot (L \cos \theta + e \sin \theta)}$$
- **Ordres de grandeur (vitesses ascensionnelles)** : Statique $\le 1{,}5\text{ m/h}$ | Pulsator : $3$ à $5\text{ m/h}$ | Pulsatube/Superpulsator : $6$ à $10\text{ m/h}$.