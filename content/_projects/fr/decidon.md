---
title: "DECIDON — NER sur débats parlementaires"
description: "Stage de recherche (projet ANR DECIDON) : reconnaissance d'entités nommées dans les débats parlementaires de la IIIe République."
date: 2026-05-01
last_update: 2026-10-20
status: "en cours"
progress: "Système de NER retenu ; passage à l'échelle du corpus."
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

## Prochaines étapes

- Déploiement sur les débats 1881-1940.
- Datathon Impresso@BnF avec l'équipe DECIDON (28-30/10/2026).

## Journal de progression

- **05/2026** : début du stage ; schéma d'annotation.
- **06-09/2026** : benchmark des approches de NER, rédaction d'un rapport technique.
- **10/2026** : choix du système de déploiement ; tables nominatives.
