import json
from copy import deepcopy
from datetime import datetime
import scrapy
from scrapy import Request
from lenta.items import LentaProductItem
import sys
from pathlib import Path
import lenta_config as cfg

_project_root = Path(__file__).resolve().parent.parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))


class LentaCategorySpider(scrapy.Spider):
    name = "lenta_category"

    custom_settings = {
        'ROBOTSTXT_OBEY': False,
        'DOWNLOAD_TIMEOUT': 30,
        'RETRY_TIMES': 5,
        'RETRY_HTTP_CODES': [429, 500, 502, 503],
        'CONCURRENT_REQUESTS': 5,
        'CONCURRENT_REQUESTS_PER_DOMAIN': 5,
        'DOWNLOAD_DELAY': 0.5,
    }

    def __init__(self, category_id=None, city=None, session_token=None, device_id=None,
                 qrator_token=None, timestamp=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not category_id:
            raise ValueError("Параметр category_id обязателен")
        self.category_id = int(category_id)
        self.city = city or getattr(cfg, 'DEFAULT_CITY', None)
        city_cfg = getattr(cfg, 'CITY_CONFIGS', {}).get(self.city) or {}
        self.session_token = session_token or city_cfg.get('SESSION_TOKEN') or getattr(cfg, 'SESSION_TOKEN', None)
        self.device_id = device_id or city_cfg.get('DEVICE_ID') or getattr(cfg, 'DEVICE_ID', None) or cfg.generate_device_id()
        self.qrator_token = qrator_token or city_cfg.get('QRATOR_TOKEN') or getattr(cfg, 'QRATOR_TOKEN', None)
        self.timestamp = timestamp or city_cfg.get('TIMESTAMP') or getattr(cfg, 'TIMESTAMP', None)
        self.local_time = city_cfg.get('LOCAL_TIME') or getattr(cfg, 'LOCAL_TIME', None)

    def start_requests(self):
        if not self.session_token:
            raise ValueError("Не задан SessionToken для выбранного города")
        yield from self._request_listing()

    def _request_listing(self, offset=cfg.START_OFFSET):
        body = deepcopy(cfg.PL_API_BODY)
        body['categoryId'] = self.category_id
        body['limit'] = cfg.ITEMS_PER_PAGE_MAX
        body['offset'] = offset
        headers = self._catalog_headers()
        yield Request(
            url=cfg.ITEMS_API_URL,
            method='POST',
            headers=headers,
            body=json.dumps(body),
            callback=self.parse_listing,
            dont_filter=True,
            cb_kwargs={'offset': offset},
            meta={'handle_httpstatus_list': [200, 401, 403]},
        )

    def _catalog_headers(self):
        headers = deepcopy(cfg.API_HEADERS_CATALOG)
        headers['SessionToken'] = self.session_token
        headers['DeviceId'] = self.device_id
        headers['X-Device-ID'] = self.device_id
        headers['Timestamp'] = self.timestamp or str(int(datetime.now().timestamp()))
        if self.local_time:
            headers['LocalTime'] = self.local_time
        if self.qrator_token:
            headers['Qrator-Token'] = self.qrator_token
        return headers

    def _build_item_from_json(self, jo):
        item_id = jo.get('id')
        if not item_id:
            return None
        raw_name = jo.get('name', '') or ''
        name = raw_name
        name_lower = raw_name.lower()
        prices = jo.get('prices', {})
        try:
            regular_price = int(prices.get('priceRegular', 0)) / 100
        except (TypeError, ValueError):
            regular_price = 0.0
        try:
            promo_price_raw = prices.get('price')
            promo_price = int(promo_price_raw) / 100 if promo_price_raw is not None else None
        except (TypeError, ValueError):
            promo_price = None
        attr_brand = ''
        for attr in jo.get('attributes', []):
            if attr.get('alias') == 'brand':
                attr_brand = attr.get('value', '')
                break
        filter_brand = ''
        for bf in getattr(self, 'brand_filter_names', []):
            bf_clean = (bf or '').strip()
            if bf_clean and bf_clean.lower() in name_lower:
                filter_brand = bf_clean
                break
        brand = filter_brand or attr_brand
        return LentaProductItem(
            id=str(item_id).zfill(6),
            name=name,
            regular_price=regular_price,
            promo_price=promo_price,
            brand=brand,
        )

    def parse_listing(self, response, offset=0):
        if response.status in (401, 403):
            self.logger.error("Код %s при запросе catalog/items", response.status)
            return
        try:
            jo = response.json()
        except json.JSONDecodeError:
            self.logger.error("Некорректный JSON в ответе catalog/items: %s", response.url)
            return
        if not hasattr(self, 'brand_filter_names'):
            self.brand_filter_names = []
            filters = jo.get('filters', {}) or {}
            for f in filters.get('multicheckbox', []) or []:
                if f.get('key') == 'brand':
                    for val in f.get('values', []) or []:
                        name = (val.get('value') or '').strip()
                        if name:
                            self.brand_filter_names.append(name)
        items = jo.get('items', []) or []
        for product in items:
            item = self._build_item_from_json(product)
            if item:
                yield item
        if len(items) >= cfg.ITEMS_PER_PAGE_MAX:
            next_offset = offset + cfg.ITEMS_PER_PAGE_MAX
            body_bytes = response.request.body
            body = json.loads(body_bytes.decode('utf-8') if isinstance(body_bytes, bytes) else body_bytes)
            body['offset'] = next_offset
            body['limit'] = cfg.ITEMS_PER_PAGE_MAX
            headers = {k: v for k, v in response.request.headers.to_unicode_dict().items()}
            yield Request(
                url=cfg.ITEMS_API_URL,
                method='POST',
                headers=headers,
                body=json.dumps(body),
                callback=self.parse_listing,
                dont_filter=True,
                cb_kwargs={'offset': next_offset},
            )

