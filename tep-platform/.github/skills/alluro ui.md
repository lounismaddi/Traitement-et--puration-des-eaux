---
name: ui-alluro
description: Identité visuelle Alluro Hydraulics Engineering. À utiliser pour toute création visuelle : interface web ou mobile, site, tableau de bord, formulaire, présentation, document mis en page, affiche, flyer, carte de visite, visuel réseaux sociaux, graphique ou diagramme, même si la charte n'est pas mentionnée.
---

# Identité visuelle Alluro

## Couleurs (relevées sur le logo)
```css
:root {
  --alluro-blue-800: #045DCA; /* bleu profond du « A » */
  --alluro-blue-600: #0572D3;
  --alluro-blue-500: #079ADF;
  --alluro-cyan-400: #09C3ED;
  --alluro-cyan-300: #27D3EA; /* cyan du « O » */
  --alluro-gradient: linear-gradient(90deg, #045DCA 0%, #079ADF 50%, #27D3EA 100%);

  /* Couleurs de soutien, absentes du logo */
  --ink: #0A1F44;
  --muted: #52627A;
  --line: #D9E4F2;
  --surface: #F4F8FD;
  --white: #FFFFFF;
}
```

## Usage des couleurs
- Fond blanc dominant, texte en `--ink`.
- Boutons et liens : `#045DCA`, texte blanc sur les boutons.
- Cyan et dégradé : accents, titres très grands sur fond sombre, filets, graphiques. Jamais de petit texte cyan sur blanc (illisible).
- Fond sombre : `--ink`, texte blanc, accents `#27D3EA`.
- Le dégradé va toujours du bleu (gauche) au cyan (droite), un seul grand aplat dégradé par écran ou page.
- Erreur `#C62828`, succès `#1B7F4B`, avertissement `#9A5B00`, toujours avec un libellé ou une icône.

## Typographie
- Montserrat (proche du lettrage du logo) : titres en 700, sous-titres en 500, texte en 400.
- Repli : `"Montserrat", "Segoe UI", Arial, sans-serif`.
- Texte web de 16 px minimum, échelle 16, 20, 25, 31, 39, 49.

## Formes et mise en page
- La flèche évoque la progression et la goutte évoque l’eau : diagonales et formes d’onde avec parcimonie, filet fin comme sous « ALLURO ».
- Rayons de 6 px, ombres discrètes ou absentes, beaucoup d'espace blanc.
- Espacements : 4, 8, 16, 24, 32, 48, 64 px.
- Graphiques : `#045DCA`, `#09C3ED`, `#0A1F44`, `#079ADF`.

## Logo
- Utiliser le fichier `assets/logo-alluro.png` (fond transparent). Ne jamais le redessiner ni le retaper.
- Ne pas déformer, incliner, recolorer ou ajouter d'effet.
- Zone de protection : la hauteur du « L » divisée par deux, tout autour.
- Largeur minimale : 150 px à l'écran, 35 mm à l'impression.
- Sur fond sombre ou photo, le placer dans un cartouche blanc.

## En-tête obligatoire des sites et applications web
- Chaque page affiche le logo en haut à gauche (à droite en arabe), dans un en-tête à fond blanc.
- Copier `assets/logo-alluro.png` dans les fichiers statiques du projet (par exemple `static/img/`) ; ne pas pointer vers le dossier de la skill.
- Placer l'en-tête dans un gabarit commun (`base.html` ou composant `Header`) pour le réutiliser partout.
- Hauteur du logo : 72 px sur ordinateur, 56 px sur mobile, `width: auto`. Le logo renvoie à l'accueil.

```html
<header class="site-header">
  <a href="/" class="brand">
    <img src="/static/img/logo-alluro.png" alt="Alluro Hydraulics Engineering" width="744" height="276">
  </a>
  <nav aria-label="Navigation principale"></nav>
</header>
<style>
  .site-header { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between;
    gap:16px; padding:12px 24px; background:#fff; border-bottom:1px solid var(--line); }
  .brand img { height:72px; width:auto; display:block; }
  @media (max-width:640px) { .brand img { height:56px; } }
</style>
```

Dans les présentations, rapports et documents, placer aussi le logo en tête de la première page.

## Impression
Le logo source est une image RVB. Pour l'impression, utiliser le fichier vectoriel s'il existe et valider la conversion CMJN sur épreuve : le cyan vif change à l'impression.

## Contrôle avant livraison
Contraste d'au moins 4,5:1 pour le texte, logo intact, mobile vérifié, focus clavier visible.

## Exception
Si le projet appartient à un client ayant sa propre charte, suivre la charte du client.
