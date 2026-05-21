import scrapy
from scrapy import cmdline


class ProductdataSpider(scrapy.Spider):

    name = "productdata"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = [
        "https://quotes.toscrape.com"
    ]
    def parse(self,response):
        quotes = response.xpath("//div[@class='quote']")
        print("="*50)
        print(f"{response.url} processed")

        for quote in quotes:
            title = quote.xpath(".//span[@itemprop='text']/text()").get()
            author = quote.xpath(".//small[@itemprop='author']/text()").get()
            link = response.urljoin(quote.xpath(".//a/@href").get())
            tags = {
                t.xpath("./text()").get():
                response.urljoin(t.xpath("./@href").get())
                for t in quote.xpath(".//div[@class='tags']/a")
            }
            yield {
                "title":title,
                "author":author,
                "link":link,
                "tags":tags
                }
        next_page = response.xpath("//li[@class='next']/a/@href").get()
        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse
            )
if __name__ == "__main__":
    cmdline.execute("scrapy crawl productdata".split())