class NewsNormalizer:

    def normalize(self, raw_article):

        return {
            "headline": raw_article.get("title", ""),
            "summary": raw_article.get("description", ""),
            "source": raw_article.get("source", {}).get("name", ""),
            "published_date": raw_article.get("publishedAt", ""),
            "url": raw_article.get("url", "")
        }