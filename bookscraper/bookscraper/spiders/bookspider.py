import scrapy
from bookscraper.items import BookscraperItem


class BookspiderSpider(scrapy.Spider):
    name = "bookspider"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    def parse(self, response):
        books = response.css("article.product_pod")

        for book in books:
            item = BookscraperItem()

            item["title"] = book.css("h3 a::attr(title)").get()
            item["price"] = book.css("p.price_color::text").get()

            # rating class looks like "star-rating Three" -> we need the word part
            rating_class = book.css("p.star-rating::attr(class)").get()
            item["rating"] = rating_class.replace("star-rating ", "") if rating_class else None

            item["stock"] = book.css("p.instock.availability::text").getall()[-1].strip()

            yield item

        # follow pagination
        next_page = response.css("li.next a::attr(href)").get()
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)