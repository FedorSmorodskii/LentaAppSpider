from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class LentaPipeline:
    def __init__(self):
        self.seen_ids = set()

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)

        item_id = adapter.get("id")
        if item_id is not None:
            if item_id in self.seen_ids:
                raise DropItem(f"Дубликат товара с id={item_id}")
            self.seen_ids.add(item_id)

        name = adapter.get("name")
        if name is not None:
            clean_name = " ".join(str(name).split())
            adapter["name"] = clean_name

        brand = adapter.get("brand")
        if brand is not None:
            clean_brand = " ".join(str(brand).split())
            adapter["brand"] = clean_brand

        return item
