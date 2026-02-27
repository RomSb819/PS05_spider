import scrapy

class DivannewparsSpider(scrapy.Spider):
    name = "divannewpars_lamp"
    allowed_domains = ["https://divan.ru"]
    start_urls = ["https://www.divan.ru/category/svet"]
    # start_urls - это та ссылка, от которой начинается парсинг

    def parse(self, response):
        lamps = response.css('div.ProductCardMain_container__WXc_c')
        for lamp in lamps:
            yield {
                'name': lamp.css('div.Name_name__Wqn5R.ProductName.ActiveProduct::text').get(),
                'price': lamp.css('div.FullPrice_wrapper__ctzfz.MainInfo_prices__Z6YWQ span::text').get(),
                'url': lamp.css('a').attrib['href']

            }

