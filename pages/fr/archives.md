---
layout: page
title: Archives
permalink: /archives/
comments: false
lang: fr
translation_key: archives
---

## Archives externes (articles et vidéos plus anciens)

{% assign fr_archives = site.archives | where: "lang", "fr" %}
{% assign archived_articles = fr_archives | where: "archive_type", "article" | sort: "date" | reverse %}
{% assign archived_videos = fr_archives | where: "archive_type", "video" | sort: "date" | reverse %}

{% if archived_articles.size > 0 %}
### Articles externes

<ul class="card-list">
  {% for item in archived_articles %}
  <li class="card">
    <a href="{{ item.wayback_url | default: item.external_url }}" target="_blank" rel="noopener"><strong>{{ item.title }}</strong></a>
    <p class="meta">{{ item.date | date: "%d/%m/%Y" }}{% if item.wayback_url %} · copie archivée (Wayback Machine) · <a href="{{ item.external_url }}" target="_blank" rel="noopener nofollow">site d'origine</a>{% endif %}</p>
  </li>
  {% endfor %}
</ul>
{% endif %}

{% if archived_videos.size > 0 %}
### Vidéos youtube (l'Histosef)

<ul class="card-list">
  {% for item in archived_videos %}
  <li class="card">
    <a href="{{ item.external_url }}" target="_blank" rel="noopener"><strong>{{ item.title }}</strong></a>
    <p class="meta">{{ item.date | date: "%d/%m/%Y" }}</p>
  </li>
  {% endfor %}
</ul>
{% endif %}
