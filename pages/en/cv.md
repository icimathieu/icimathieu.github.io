---
layout: page
title: CV
permalink: /en/cv/
comments: false
lang: en
translation_key: cv
---

<p class="cv-download"><a class="button" href="{{ site.data.cv.en.path | default: '/assets/docs/cv_mathieu_riviere_en.pdf' | relative_url }}" download>Download CV as PDF</a>{% if site.data.cv.en.updated %} <span class="meta">version of {{ site.data.cv.en.updated | date: "%d/%m/%Y" }} · <a href="{{ site.data.cv.repo }}" target="_blank" rel="noopener">LaTeX source</a></span>{% endif %}</p>

<!-- Contenu généré au build depuis le dépôt github.com/icimathieu/CV (scripts/fetch_external.py) : modifier cv.tex / cv_en.tex là-bas, pas ici. -->

{% include cv/en.md %}
