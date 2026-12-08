---
layout: page
title: CV
permalink: /cv/
comments: false
lang: fr
translation_key: cv
---

<p class="cv-download"><a class="button" href="{{ site.data.cv.fr.path | default: '/assets/docs/cv_mathieu_riviere.pdf' | relative_url }}" download>Télécharger le CV en PDF</a>{% if site.data.cv.fr.updated %} <span class="meta">version du {{ site.data.cv.fr.updated | date: "%d/%m/%Y" }} · <a href="{{ site.data.cv.repo }}" target="_blank" rel="noopener">source LaTeX</a></span>{% endif %}</p>

<!-- Contenu généré au build depuis le dépôt github.com/icimathieu/CV (scripts/fetch_external.py) : modifier cv.tex / cv_en.tex là-bas, pas ici. -->

{% include cv/fr.md %}
