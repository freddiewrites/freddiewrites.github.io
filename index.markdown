---
layout: home
seo_title: "Freddie Harrison, writer and marketer"
---

{% include visible-posts.html %}{% assign older_count = visible_posts.size | minus: 2 %}

Hello, my name is [Freddie Harrison](/about/). I’m a [writer and (accidental) marketer](/about/), currently working on [Elyx](https://www.elyx.design) and [Sketch](https://www.sketch.com/). The last thing I wrote was [{{ visible_posts[0].title }}]({{ visible_posts[0].url }}). Before that, it was [{{ visible_posts[1].title }}]({{ visible_posts[1].url }}), and there are [{{ older_count }} more](/posts/) where those came from. You can find out [what I’m doing now](/now/), {::nomarkdown}{% include email-link.html %}{:/nomarkdown}, or get my [occasional newsletter](/newsletter/).
