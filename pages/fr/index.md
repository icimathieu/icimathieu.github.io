---
layout: default
title: Accueil
description: Site personnel de recherche et d'écriture.
permalink: /
lang: fr
translation_key: home
---

<section>
  <h1>Humanités numériques, histoire, journalisme (& philosophie)</h1>
  <p>
    Je publie ici un carnet de recherche et des projets.
    Le site sert de point central entre écrits natifs, articles externes, GitHub et YouTube.
    Je suis élève en deuxième année du master Humanités numériques de l'École des chartes et
    je mène un mémoire en histoire des sciences sur les pastoriens et la IIIe République.
  </p>
  <p class="meta">
    Le lien <a href="{{ '/feed.xml' | relative_url }}">RSS</a> dans le footer permet de s'abonner aux nouvelles publications (billets du carnet) dans un lecteur RSS.
  </p>
</section>

<section>
  <h2>Rechercher</h2>
  <input class="search-box" type="search" placeholder="Ex : humanités numériques" aria-label="Rechercher dans les titres, contenus, tags et catégories" data-search-input>
  <div class="search-results" data-search-results></div>
</section>

<script>
  window.__SEARCH_INDEX_URL = "{{ '/search.json' | relative_url }}";
  window.__SEARCH_TEXTS = {
    indexUnavailable: "Index de recherche indisponible.",
    noResults: "Aucun résultat.",
    minChars: "",
    fallbackType: "contenu"
  };
</script>
<script src="{{ '/assets/js/search.js' | relative_url }}"></script>

<section>
  <h2>Derniers articles</h2>
  {% assign latest_posts = site.posts | where: "lang", "fr" %}
  <ul class="card-list">
    {% for post in latest_posts limit:3 %}
    <li class="card">
      <a href="{{ post.url | relative_url }}"><strong>{{ post.title }}</strong></a>
      <p class="meta">{{ post.date | date: "%d/%m/%Y" }}</p>
      {% if post.description %}<p>{{ post.description }}</p>{% endif %}
    </li>
    {% endfor %}
  </ul>
  <p><a href="{{ '/blog/' | relative_url }}">Voir tous les articles</a></p>
</section>

<section>
  <h2>Projets mis en avant</h2>
  {% assign featured = site.projects | where: "lang", "fr" | where: "featured", true | sort: "project_order" %}
  {% if featured.size < 3 %}
    {% assign featured = site.projects | where: "lang", "fr" | sort: "project_order" %}
  {% endif %}
  <ul class="card-list">
    {% for project in featured limit:3 %}
    <li class="card">
      <a href="{{ project.url | relative_url }}"><strong>{{ project.title }}</strong></a>
      {% if project.description %}<p>{{ project.description }}</p>{% endif %}
    </li>
    {% endfor %}
  </ul>
  <p><a href="{{ '/projets/' | relative_url }}">Voir tous les projets</a></p>
</section>
