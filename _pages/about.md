---
title: "Seonghyun Yang"
permalink: /
author_profile: true
---
I am an M.S. student in Industrial and Management Engineering at [POSTECH](https://www.postech.ac.kr/). My research interests are:

- Insurance-linked securities
- Systemic risk
- Emerging risks
- Asset pricing

## Position

- Graduate Research Assistant, [AIRM Research Group](https://airm.postech.ac.kr/), POSTECH, Feb. 2025 – Present

## Education

- M.S. in Industrial and Management Engineering, POSTECH, Feb. 2025 – Present
- B.S. in Financial Engineering, Ajou University, Mar. 2021 – Feb. 2025
  - Double major in Software and Computer Engineering

{% for category in site.publication_category %}
{% assign papers = site.publications | where: "category", category[0] | sort: "order" %}
{% if papers.size > 0 %}
## {{ category[1].title }}

{% for paper in papers %}
- {{ paper.authors }}. {% if paper.paperurl %}[*{{ paper.title }}*]({{ paper.paperurl }}){% else %}*{{ paper.title }}*{% endif %}. {% if paper.category != 'working' %}{{ paper.status }}. {% endif %}{{ paper.content | markdownify | strip_html | strip }}
{% endfor %}
{% endif %}
{% endfor %}

## Honors and Awards

- Kyobo Life Travel Scholarship, APRIA, 2026
- AI Factory Hackathon 2025, Innovation Award
- Future Financial Expert Scholarship, Epasskorea, 2024
- 2023 WorldQuant BRAIN Alphathon, Ajou University, Second Place

## Conference Presentations

{% assign talks = site.talks | sort: "order" %}
{% for talk in talks %}
- {{ talk.title }}, {{ talk.location }}{% unless talk.title contains talk.display_date %}, {{ talk.display_date }}{% endunless %}{% if talk.type %} [{{ talk.type }}]{% endif %}
{% endfor %}

