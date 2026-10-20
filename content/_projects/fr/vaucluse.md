---
title: "Cartes postales du Vaucluse"
description: "Pipeline VLM d'extraction, de nettoyage et de géoréférencement de cartes postales anciennes, et carte interactive."
date: 2026-01-01
last_update: 2026-10-20
status: "disponible"
progress: "Carte publiée par le Département ; pipeline en cours de généralisation."
project_order: 2
featured: true
comments: true
repo_url: "https://github.com/icimathieu/vaucluse"
repo_url_secondary : "https://github.com/icimathieu/cartes_portfolio"
repo_url_third: "https://github.com/icimathieu/atelier_spatialisation_INHA"
demo_url: "https://icimathieu-cartes-portfolio.hf.space/essayer"
categories: [projet]
tags: [python, cartographie, donnees, ocr, scraping, vlm, api, gpu]
lang: fr
translation_key: project-vaucluse
---

## Objectif

Pipeline reproductible pour extraire, nettoyer et géoréférencer des cartes postales anciennes : OCR par VLM, extraction de métadonnées, requêtage de bases de données via API comme garde-fou, géocodage, carte interactive. Né au hackathon de l'École des chartes (2026) avec Mathias Garnier, Maxime Létoffé et Chahan Vidal-Gorène, poursuivi avec la Junior-Entreprise CartaData.

## Fait

- Carte publiée par le Département : [maps.vaucluse.fr](https://maps.vaucluse.fr/index.php/view/map?repository=archives&project=cartes_postales_vaucluse).
- Table ronde avec les archivistes et la DSI des Archives de Vaucluse (Avignon, 16/02/2026).
- [Portfolio et démo](https://huggingface.co/spaces/icimathieu/cartes_portfolio) sur Hugging Face.
- Atelier « Spatialization » à l'[école d'été distam+](https://etudes-areales.cnrs.fr/programme-summer-school/) (INHA, 19/06/2026) : le workflow appliqué au fonds photographique de l'IFRI (fiches en persan et latin).

## Prochaines étapes

- Généraliser le pipeline à d'autres fonds d'archives.
- Présentation et démonstration à la journée ADEMEC (02/12/2026).

## Journal de progression

- **02/2026** : table ronde aux Archives de Vaucluse.
- **04/2026** : benchmark ; portfolio Hugging Face.
- **06/2026** : atelier de l'école d'été distam+ (INHA, Campus Condorcet).
