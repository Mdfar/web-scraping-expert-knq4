import scrapy

class FoodProductItem(scrapy.Item): name = scrapy.Field() category = scrapy.Field() price = scrapy.Field() currency = scrapy.Field() unit = scrapy.Field() timestamp = scrapy.Field()