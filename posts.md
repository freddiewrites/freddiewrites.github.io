---
layout: default
title: Posts
description: "Everything I’ve written here since 2015, from app copy and freelancing to books and turning 30."
permalink: /posts/
---

{% include visible-posts.html %}
<h1 class="sentence">I’m <a href="/">Freddie Harrison</a>, and I’ve written {{ visible_posts.size }} posts here since {{ visible_posts.last.date | date: "%Y" }}.</h1>
{% include post-archive.html posts=visible_posts %}
<div class="closing"><p>That’s all of them. You can get <a href="/newsletter/">new ones by email</a>, or go <a href="/">back to the start</a>.</p></div>
