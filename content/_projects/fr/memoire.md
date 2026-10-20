---
title: "Mémoire"
description: "Pasteuriser la France métropolitaine. Construction et exploration d'un corpus numérique (1870-1914)."
date: 2025-10-01
last_update: 2026-10-20
status: "en cours (M2)"
progress: "Corpus collecté ; OCR de masse en cours."
project_order: 1
featured: true
comments: true
repo_url: "https://github.com/icimathieu/scraping_pdf"
repo_url_secondary: "https://github.com/icimathieu/transcription"
repo_url_third: "https://github.com/icimathieu/latex_memoire"
categories: [projet]
tags: [memoire, recherche, ocr, gallica, histoire-des-sciences]
lang: fr
translation_key: project-memoire
---

## Objectif

Mémoire d'histoire des sciences, sous la direction d'Anne Rasmussen (EHESS) et de Marie Puren (EPITA, ENC), sur la pasteurisation de la France métropolitaine (1870-1914) : pastoriens, revues scientifiques, presse et parlementaires sous la IIIe République.

## Corpus

- **Revues scientifiques** : 52 revues (agricoles, médicales, industrielles, biologiques…), environ 1 million de pages (Gallica).
- **Journal officiel** : débats parlementaires 1881-1914, et JO 1870-1880.
- **Presse** : 18 titres (Gallica, Europeana).

## Fait

- Scraping Gallica (IIIF et PDF) et extraction des métadonnées ; index du corpus.
- OCR : benchmark de plusieurs moteurs, pero-ocr retenu ; débats du JO 1881-1914 et revues océrisés.
- Mini-mémoire de M1 rédigé en LaTeX ([latex_memoire](https://github.com/icimathieu/latex_memoire)) : historiographie, problématique, sources.

## Prochaines étapes

- Terminer l'OCR (JO 1870-1880, presse).
- Structurer les numéros océrisés en articles.
- Exploration du corpus et rédaction du mémoire de M2.

## Journal de progression

- **26/02/2026** : création de la page projet.
- **18/03/2026** : pipeline de scraping PDF terminé (API Gallica, Selenium).
- **06/2026** : mini-mémoire de M1 rendu.
- **09/2026** : OCR des débats du JO (1881-1914) et des revues terminé ; scraping du JO 1870-1880.
