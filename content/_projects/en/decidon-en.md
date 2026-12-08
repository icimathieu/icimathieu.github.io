---
title: "DECIDON — NER on parliamentary debates"
description: "Research internship (ANR project DECIDON): named-entity recognition on Third Republic parliamentary debates."
date: 2026-05-01
last_update: 2026-12-08
status: "closed"
progress: "Internship completed; reports published on HAL, project outputs released as they come."
project_order: 3
featured: true
comments: true
categories: [project]
tags: [ner, nlp, annotation, parliament, history]
lang: en
translation_key: project-decidon
permalink: /en/projects/decidon/
---

## Objective

Research internship (May – December 2026) on the ANR project [DECIDON](https://anr.fr/Projet-ANR-25-CE38-4063) (EPITA · ENC · EHESS), a computational study of parliamentary life under the Third Republic (1870-1940): how public problems circulate between the press and Parliament, and agenda-setting mechanisms. My contribution focuses on **named-entity recognition (NER)** (WP3) in the debates of the *Journal officiel*.

## Done

- Annotation guide and schema, coordination of the annotation effort (Label Studio).
- Benchmark of six families of approaches (rules, spaCy, BERT, GLiNER, LLMs, ensembles); a voting system was selected for deployment.
- Relation extraction (function → person).
- OCR and structuring of the *Journal officiel* name indexes (1881-1939).
- Impresso@BnF datathon with the DECIDON team (28-30/10/2026): NER on the 1894 press.

## Outputs

Not all outputs and code are public yet; what already is:

- Two reports on HAL (in French): [annotation guide](https://hal.science/hal-05888275) and [technical report evaluating NER models and strategies](https://hal.science/hal-05888307).
- Datasets and models: see the [Publications](/en/publications/) page, updated automatically.
- For the whole DECIDON project: [GitHub](https://github.com/DECIDON) · [Hugging Face](https://huggingface.co/DECIDON) · [Zenodo](https://zenodo.org/communities/anr-25-ce38-4063-01/) · [ANR page](https://anr.fr/Projet-ANR-25-CE38-4063).

## Progress log

- **05/2026**: internship begins; annotation schema.
- **06-09/2026**: benchmark of NER approaches, technical report written.
- **10/2026**: deployment system chosen; name indexes; Impresso@BnF datathon.
- **11/2026**: annotation guide and technical report published on HAL.
- **12/2026**: internship ends.
