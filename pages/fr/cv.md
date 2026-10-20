---
layout: page
title: CV
permalink: /cv/
comments: false
lang: fr
translation_key: cv
---

<p><a class="button" href="{{ '/assets/docs/cv_mathieu_riviere_2026.pdf' | relative_url }}" download>Télécharger le CV en PDF</a></p>

# Mathieu Rivière

Étudiant en M2 « Humanités numériques et computationnelles » — École nationale des chartes · Université PSL

**Adresse mail :** mathieu.riviere@chartes.psl.eu

**Site :** [https://icimathieu.github.io/](https://icimathieu.github.io/)

**GitHub :** [https://github.com/icimathieu](https://github.com/icimathieu)

**Hugging Face :** [https://huggingface.co/icimathieu](https://huggingface.co/icimathieu)

**ORCID :** [https://orcid.org/0009-0006-5829-7152](https://orcid.org/0009-0006-5829-7152)

**HAL :** [idHAL mathieu-riviere-2003](https://hal.science/search/index/?q=*&authIdHal_s=mathieu-riviere-2003)

---

## Profil

Mon mémoire d'histoire des sciences porte sur la pasteurisation de la France métropolitaine (1870-1914) et croise pastoriens, revues scientifiques, presse et parlementaires sous la IIIe République ; il mobilise scraping, OCR, structuration de corpus, annotation, RAG et classification.

**Perspectives :** agrégation d'histoire puis doctorat à forte composante numérique et computationnelle.

---

## Formation

- **École nationale des chartes, École normale supérieure & Université PSL** — Master « Humanités numériques et computationnelles » (2025 – actuel)
  Séminaires de recherche en histoire et philosophie (EHESS, ENS) ; travaux dirigés d'humanités numériques (ENC) ; cours magistraux de géographie (Sorbonne) ; cours du soir PSL « Une histoire de l'IA (1940-2026) » (M. Husson, 2026-2027).
  Conception de la page « Alumni » du site du master ([hn.chartes.psl.eu](https://hn.chartes.psl.eu)).
  Membre de la Junior-Entreprise CartaData, sollicité pour des prestations variées.

- **Université Paris 1 Panthéon-Sorbonne** — Licence d'histoire, mention Très Bien (2022 – 2025)
  Compléments en histoire et informatique ; séminaires d'histoire et de philosophie ; auditeur libre en licence de science politique ; cours du soir au Louvre.

- **Lycée Saint-Louis (Paris 6e)** — CPGE PCSI (2021 – 2022) — 23e / 46.

---

## Expérience de recherche

### Stage de recherche — reconnaissance d'entités nommées (NER)
**Mai – décembre 2026 — Projet ANR DECIDON (WP3) — EPITA · ENC · EHESS (LaDéHiS)**
Étude computationnelle de la vie parlementaire sous la IIIe République (1870-1940) : circulation des problèmes publics entre presse et Parlement et mécanismes de mise à l'agenda. Guide et schéma d'annotation, coordination des annotations ; benchmark de six familles d'approches NER (règles, spaCy, BERT, GLiNER, LLM, ensembles) ; système par vote retenu pour le déploiement sur les débats 1881-1940 ; extraction de relations. OCR et structuration des tables nominatives du *Journal officiel* (1881-1939). Participation, avec l'équipe DECIDON, au datathon Impresso@BnF (28-30 oct. 2026). Équivalent 5 mois à temps plein.

### Stage — édition numérique et textométrie
**Janvier – avril 2025 — Groupe CACTUS, ENS de Lyon**
Participation à l'édition numérique de textes médiévaux de la [Base de Français Médiéval](https://txm-bfm.huma-num.fr/txm/) : recherche et intégration de métadonnées ; correspondances manuscrits/textes ; relecture d'éditions ; annotation de zones (bounding boxes) sur enluminures.

---

## Projets en humanités numériques (sélection)

### Mémoire — construction d'un corpus de la pasteurisation (1870-1914) (2025 – actuel)
Mémoire d'histoire des sciences, sous la direction d'Anne Rasmussen (EHESS) et de Marie Puren (EPITA, ENC). Scraping Gallica et extraction de métadonnées ; OCR de revues scientifiques (fin XIXe – début XXe) avec benchmark de plusieurs modèles ; structuration de corpus et bases de données.
- **Dépôts :** [scraping_pdf](https://github.com/icimathieu/scraping_pdf) · [transcription](https://github.com/icimathieu/transcription) · Mini-mémoire (PDF) : [latex_memoire](https://github.com/icimathieu/latex_memoire/blob/main/memoire/main.pdf)

### Ateliers « Structured Data » et « Spatialization » — co-animation (juin 2026)
École d'été *From Closure to Sharing* (patrimoine de l'Afghanistan et des territoires voisins), INHA & Campus Condorcet, consortium Huma-Num Distam. Avec Maxime Létoffé (ENC, EPHE), en anglais : spatialisation du fonds photographique de l'IFRI (fiches persan/latin) — OCR, structuration par LLM contraint, liaison Wikidata, géocodage GeoNames. Prestation CartaData.
- **Dépôt :** [atelier_spatialisation_INHA](https://github.com/icimathieu/atelier_spatialisation_INHA)

### Cartes postales du Vaucluse — pipeline VLM & cartographie (janvier – avril 2026)
Hackathon ENC et Junior-Entreprise CartaData. OCR de cartes postales par VLMs, extraction et nettoyage de métadonnées, requêtage de bases de données via API comme garde-fou, géoréférencement, structuration JSON/CSV et carte interactive (HTML). Pipeline en cours de généralisation à d'autres fonds d'archives. Table ronde avec les archivistes et la DSI des Archives de Vaucluse (Avignon, 16 févr. 2026) ; présentation flash et démonstration à la journée ADEMEC (2 déc. 2026).
- **Carte publiée par le Département :** [maps.vaucluse.fr](https://maps.vaucluse.fr/index.php/view/map?repository=archives&project=cartes_postales_vaucluse) · [Dépôt](https://github.com/icimathieu/vaucluse) · [Démo](https://icimathieu-cartes-portfolio.hf.space/essayer)

---

## Compétences techniques

- **Programmation & data :** Python (numpy, pandas, networkx, scikit-learn, PyTorch) ; HTML, JavaScript, RSS.
- **IA :** LLM et VLM (Gemma, Qwen, Mistral, Gemini ; API ou local via vLLM, llama.cpp) ; prompting, décodage contraint, agents ; fine-tuning (QLoRA), distillation ; génération de données synthétiques (augmentation, dégradation) ; graphes de connaissances et GNN.
- **TAL & textométrie :** TXM, Iramuteq ; spaCy, modèles BERT (CamemBERT, hmBERT), GLiNER ; *topic modeling* ; classification, NER, extraction de relations, RAG, stylométrie, détection d'émotions.
- **OCR, computer vision & annotation :** pero-ocr, YOLO (local) ; Qwen-VL, Gemini (API) ; Label Studio ; conception de schémas et guides d'annotation.
- **Spatialisation :** géocodage (Nominatim, GeoNames, Wikidata), géoréférencement, structuration de métadonnées géographiques, geopandas, cartographie interactive (folium) ; agents LLM couplés à un moteur de recherche ; géolocalisation de photographies à l'échelle de la rue par appariement d'images (MegaLoc, LightGlue) ; reconstruction 3D (LiDAR HD).
- **Scraping :** BeautifulSoup (parsing HTML), Selenium (contournement d'anti-bots), Scrapy (*crawling*) — presse et archives (*L'Histoire*, *Le Monde diplomatique*, Archives de Vaucluse) ; IIIF et APIs patrimoniales (Gallica, BnF).
- **Structuration & bases de données :** XML-TEI, XPath, SQL, LaTeX ; workflows d'édition numérique.
- **Outils :** Git/GitHub, Hugging Face ; pilotage de machines distantes et de serveurs (SSH).

---

## Langues

**Français** langue maternelle · **Anglais** C1 (TOEIC 860, 2020) · **Allemand** B1–B2.

---

## Popularisation

### Vidéaste — [Histosef](https://www.youtube.com/@LHistosef/videos)
**2023 – 2026**
Production de contenus audiovisuels de vulgarisation historique sur YouTube, à partir de lectures scientifiques et d'essais.

### Rédacteur — *L'Ouvreuse* (webzine, Sorbonne)
**2024 – 2025**
