---
name: tep-filtration
description: Dimensionnement de la filtration sur lit granulaire (Darcy, Kozeny-Carman, Ergun), granulométrie (TE, CU) et suivi du colmatage.
---

# Filtration sur Lit Granulaire

## 1. Lois de perte de charge (lit propre)
- **Loi de Darcy (laminaire)** : $\frac{\Delta P}{H} = \frac{\mu}{K} V = R \cdot \mu \cdot V$
- **Équation de Kozeny-Carman** ($k \approx 5$, $a/v = 6/d$ pour grains sphériques) :
  $$\frac{\Delta P}{H} = \frac{k \cdot \mu}{\rho \cdot g} \cdot \frac{(1 - \varepsilon)^2}{\varepsilon^3} \cdot \left(\frac{6}{d}\right)^2 \cdot V$$
- **Équation d'Ergun (transitoire/turbulent)** :
  $$\frac{\Delta P}{H} = \frac{k_1 \cdot \mu}{\rho \cdot g} \cdot \frac{(1 - \varepsilon)^2}{\varepsilon^3} \cdot \left(\frac{a}{v}\right)^2 \cdot V + \frac{k_2}{g} \cdot \frac{(1 - \varepsilon)^2}{\varepsilon^3} \cdot \left(\frac{a}{v}\right) \cdot V^2$$

## 2. Caractérisation du média filtrant
- **Taille effective (TE)** : Maille laissant passer 10 % de la masse.
- **Coefficient d'uniformité (CU)** : $CU = \frac{d_{60}}{d_{40}}$ (souhaitable $< 1{,}6$, max $1{,}8$).
- **Porosité** : $p = 1 - \frac{\rho_u}{\gamma_s}$.
- **Condition minimale de fluidisation** : $\Delta P = H (\rho_s - \rho) g (1 - \varepsilon)$.