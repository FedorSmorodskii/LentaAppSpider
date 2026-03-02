# В моем мире большая часть этих настроек храниться в настройках базового паука и нашего паука

BOT_NAME = "lenta"

SPIDER_MODULES = ["lenta.spiders"]
NEWSPIDER_MODULE = "lenta.spiders"

ADDONS = {}

ROBOTSTXT_OBEY = False

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

ITEM_PIPELINES = {
    "lenta.pipelines.LentaPipeline": 300,
}

FEED_EXPORT_ENCODING = "utf-8"
FEED_EXPORT_INDENT = 2
