---
title: "Vaucluse postcards"
description: "VLM pipeline to extract, clean, and georeference historical postcards, with an interactive map."
date: 2026-01-01
last_update: 2026-12-08
status: "closed, continued within CartaData"
progress: "Map published by the Département; pipeline now offered within CartaData."
project_order: 2
featured: true
comments: true
repo_url: "https://github.com/icimathieu/vaucluse"
repo_url_secondary : "https://github.com/icimathieu/cartes_portfolio"
repo_url_third: "https://github.com/icimathieu/atelier_spatialisation_INHA"
demo_url: "https://icimathieu-cartes-portfolio.hf.space/essayer"
categories: [project]
tags: [python, mapping, data, ocr, scraping, vlm, api, gpu]
lang: en
translation_key: project-vaucluse
permalink: /en/projects/vaucluse/
---

## Objective

A reproducible pipeline to extract, clean, and georeference historical postcards: VLM-based OCR, metadata extraction, database querying via API as a safeguard, geocoding, interactive map. Started at the École nationale des chartes hackathon (2026) with Mathias Garnier, Maxime Létoffé and Chahan Vidal-Gorène, continued within the [CartaData](https://cartadata.github.io/cartadata-website) aspiring junior enterprise ([geolocation unit](https://cartadata.github.io/cartadata-website/poles/geolocalisation/)).

## Done

- Map published by the Département: [maps.vaucluse.fr](https://maps.vaucluse.fr/index.php/view/map?repository=archives&project=cartes_postales_vaucluse).
- Round table with the archivists and IT department of the Archives de Vaucluse (Avignon, 16/02/2026).
- [Portfolio and demo](https://huggingface.co/spaces/icimathieu/cartes_portfolio) on Hugging Face.
- "Spatialization" workshop at the [distam+ summer school](https://etudes-areales.cnrs.fr/programme-summer-school/) (INHA, 19/06/2026): the workflow applied to the IFRI photographic collection (cards in Persian and Latin).
- Recovering the photographer's viewpoint: the old postcard is matched, point by point, against present-day street photos ([Panoramax](https://panoramax.fr), then Google Street View) with keypoint matching (LightGlue). On 44 hand-georeferenced postcards, 13 answers, all correct (median error of 76 m from the true point); otherwise, the system abstains.
- Trial with the IGN's LiDAR HD (city rebuilt in 3D, then views computed from thousands of positions): few results, as the built skyline of an old town looks too alike from one spot to the next.
- Presentation and demo at the ADEMEC study day (BnF Richelieu, 02/12/2026): [slides (PDF, in French)](/assets/docs/cartadata_ademec_2026-12-02.pdf).

## Next steps

- Project closed here, continued within CartaData: generalization to other archival collections.
- Aerial photographs at the [pictorIA × Archives nationales hackathon](https://pictoria.hypotheses.org/7055) (16-18/12/2026).

## Progress log

- **02/2026**: round table at the Archives de Vaucluse.
- **04/2026**: benchmark; Hugging Face portfolio.
- **06/2026**: distam+ summer school workshop (INHA, Campus Condorcet).
- **09-10/2026**: photographer's viewpoint (Panoramax, Street View, LightGlue); LiDAR HD trial.
- **12/2026**: ADEMEC study day; project continued within CartaData.
