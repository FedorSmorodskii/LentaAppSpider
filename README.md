# Lenta APP Spider

Паук для парсинга категории мобильного приложения Ленты.
## Установка окружения (Windows)

```bash
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Аргументы:

- `category_id` — id категории в каталоге Ленты
- `city` — код города (например, `spb`, `msk`)
 
По умолчанию паук использует город **Санкт-Петербург** (`city=spb`).


### Примеры категорий:
- `id=144` — овощи и фрукты
- `id=754` — колбаса, сосиски
- `id=1439` — бытовая техника

## Примеры запуска

```bash
scrapy crawl lenta_category -a category_id=144 -a city=msk -o products.json
```
```bash
scrapy crawl lenta_category -a category_id=144 -a city=spb -o veg_fruit_spb.json
```
```bash
scrapy crawl lenta_category -a category_id=754 -a city=spb -o sausages_spb.json
````
