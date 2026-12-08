---
title: "Cartes postales du Vaucluse"
description: "Pipeline VLM d'extraction, de nettoyage et de géoréférencement de cartes postales anciennes, et carte interactive."
date: 2026-01-01
last_update: 2026-12-08
status: "clos, poursuivi au sein de CartaData"
progress: "Carte publiée par le Département ; pipeline désormais proposé au sein de CartaData."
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

Pipeline reproductible pour extraire, nettoyer et géoréférencer des cartes postales anciennes : OCR par VLM, extraction de métadonnées, requêtage de bases de données via API comme garde-fou, géocodage, carte interactive. Né au hackathon de l'École nationale des chartes (2026) avec Mathias Garnier, Maxime Létoffé et Chahan Vidal-Gorène, poursuivi au sein de l'aspirante Junior-Entreprise [CartaData](https://cartadata.github.io/cartadata-website) ([pôle Géolocalisation](https://cartadata.github.io/cartadata-website/poles/geolocalisation/)).

## Fait

- Carte publiée par le Département : [maps.vaucluse.fr](https://maps.vaucluse.fr/index.php/view/map?repository=archives&project=cartes_postales_vaucluse).
- Table ronde avec les archivistes et la DSI des Archives de Vaucluse (Avignon, 16/02/2026).
- [Portfolio et démo](https://huggingface.co/spaces/icimathieu/cartes_portfolio) sur Hugging Face.
- Atelier « Spatialization » à l'[école d'été distam+](https://etudes-areales.cnrs.fr/programme-summer-school/) (INHA, 19/06/2026) : le workflow appliqué au fonds photographique de l'IFRI (fiches en persan et latin).
- Retrouver le point de vue du photographe : la carte ancienne est comparée, point par point, à des photos de rue d'aujourd'hui ([Panoramax](https://panoramax.fr), puis Google Street View) par appariement de points (LightGlue). Sur 44 cartes géoréférencées à la main, 13 réponses, toutes justes (écart médian de 76 m au vrai point) ; sinon, le système s'abstient.
- Essai avec le LiDAR HD de l'IGN (ville reconstruite en 3D, puis vues calculées depuis des milliers de positions) : peu de résultats, le relief bâti d'une vieille ville se ressemble trop d'un point à l'autre.
- Présentation et démonstration à la journée d'études de l'ADEMEC (BnF Richelieu, 02/12/2026) : [support (PDF)](/assets/docs/cartadata_ademec_2026-12-02.pdf).

## Prochaines étapes

- Projet clos ici, poursuivi au sein de CartaData : généralisation à d'autres fonds d'archives.
- Vues aériennes au [hackathon pictorIA × Archives nationales](https://pictoria.hypotheses.org/7055) (16-18/12/2026).

## Journal de progression

- **02/2026** : table ronde aux Archives de Vaucluse.
- **04/2026** : benchmark ; portfolio Hugging Face.
- **06/2026** : atelier de l'école d'été distam+ (INHA, Campus Condorcet).
- **09-10/2026** : point de vue du photographe (Panoramax, Street View, LightGlue) ; essai LiDAR HD.
- **12/2026** : journée ADEMEC ; projet poursuivi au sein de CartaData.
