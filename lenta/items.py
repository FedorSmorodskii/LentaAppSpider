import scrapy


class LentaProductItem(scrapy.Item):
    id = scrapy.Field()
    name = scrapy.Field()
    regular_price = scrapy.Field()
    promo_price = scrapy.Field()
    brand = scrapy.Field()
