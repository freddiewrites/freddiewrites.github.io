# Gives the topic pages (/tags/thoughts/ and so on) their own search title and
# description. jekyll-archives makes those pages, so they have no front matter
# to put them in. The text is in _config.yml, under `topics`.

module TopicPages
  class Generator < Jekyll::Generator
    # Run after jekyll-archives has created the pages
    priority :lowest

    def generate(site)
      site.pages.each do |page|
        next unless page.is_a?(Jekyll::Archives::Archive)

        topic = site.config.dig("topics", page.slug) || {}
        page.data["seo_title"] = topic["title"]
        page.data["description"] = topic["description"]
      end
    end
  end
end
