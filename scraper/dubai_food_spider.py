import scrapy from playwright.async_api import async_playwright from scraper.items import FoodProductItem

class DubaiFoodSpider(scrapy.Spider): name = "dubai_food_intel" allowed_domains = ["dubaisupplier.ae"] # Example domain start_urls = ["https://dubaisupplier.ae/categories"]

def __init__(self, *args, **kwargs):
    super(DubaiFoodSpider, self).__init__(*args, **kwargs)

async def parse(self, response):
    """
    Extracts product categories and navigates to product lists.
    """
    categories = response.css('.category-link::attr(href)').getall()
    for category_url in categories:
        yield response.follow(category_url, self.parse_products)

async def parse_products(self, response):
    """
    Extracts specific product details including prices and units.
    """
    for product in response.css('.product-card'):
        item = FoodProductItem()
        item['name'] = product.css('.title::text').get().strip()
        item['category'] = response.css('.breadcrumb-active::text').get()
        item['price'] = product.css('.price-value::text').get()
        item['currency'] = "AED"
        item['unit'] = product.css('.uom-label::text').get() # e.g. "Kg", "Box", "Ltr"
        item['timestamp'] = response.meta.get('timestamp')
        
        yield item