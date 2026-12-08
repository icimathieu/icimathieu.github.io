---
title: "DECIDON — NER sur débats parlementaires"
description: "Stage de recherche (projet ANR DECIDON) : reconnaissance d'entités nommées dans les débats parlementaires de la IIIe République."
date: 2026-05-01
last_update: 2026-12-08
status: "clos"
progress: "Stage terminé ; rapports publiés sur HAL, livrables du projet publiés au fil de l'eau."
project_order: 3
featured: true
comments: true
categories: [projet]
tags: [ner, tal, annotation, parlement, histoire]
lang: fr
translation_key: project-decidon
---

## Objectif

Stage de recherche (mai – décembre 2026) sur le projet ANR [DECIDON](https://anr.fr/Projet-ANR-25-CE38-4063) (EPITA · ENC · EHESS), qui mène une étude computationnelle de la vie parlementaire sous la IIIe République (1870-1940) : circulation des problèmes publics entre presse et Parlement, mécanismes de mise à l'agenda. Ma contribution porte sur la **reconnaissance d'entités nommées (NER)** (WP3) dans les débats du *Journal officiel*.

## Fait

- Guide et schéma d'annotation, coordination des annotations (Label Studio).
- Benchmark de six familles d'approches (règles, spaCy, BERT, GLiNER, LLM, ensembles) ; un système par vote est retenu pour le déploiement.
- Extraction de relations (fonction → personne).
- OCR et structuration des tables nominatives du *Journal officiel* (1881-1939).
- Datathon Impresso@BnF avec l'équipe DECIDON (28-30/10/2026) : NER sur la presse de 1894.

## Livrables

Tous les livrables et le code ne sont pas encore publics ; ce qui l'est déjà :

- Deux rapports sur HAL : [guide d'annotation](https://hal.science/hal-05888275) et [rapport technique d'évaluation des modèles et stratégies NER](https://hal.science/hal-05888307).
- Jeux de données et modèles : voir la page [Publications](/publications/), mise à jour automatiquement.
- Pour l'ensemble du projet DECIDON : [GitHub](https://github.com/DECIDON) · [Hugging Face](https://huggingface.co/DECIDON) · [Zenodo](https://zenodo.org/communities/anr-25-ce38-4063-01/) · [page ANR](https://anr.fr/Projet-ANR-25-CE38-4063).

## Journal de progression

- **05/2026** : début du stage ; schéma d'annotation.
- **06-09/2026** : benchmark des approches de NER, rédaction d'un rapport technique.
- **10/2026** : choix du système de déploiement ; tables nominatives ; datathon Impresso@BnF.
- **11/2026** : guide d'annotation et rapport technique publiés sur HAL.
- **12/2026** : fin du stage.
