import scrapy
from ..items import GetproxyItem
from bs4 import BeautifulSoup
import requests

class ProxySpider(scrapy.Spider):
    name = "proxy"
    allowed_domains = ["raw.githubusercontent.com"]
    start_urls = [
    "https://ghproxy.net/https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/all/data.txt"
]
    def parse(self, response):
        html=response.text
        for line in html.split("\n"):
            clean_line=line.strip()
            if not clean_line or "://" not in clean_line:
                continue
            try:
                item=GetproxyItem()
                proxy_type=clean_line.split("://")[0]
                ip_port=clean_line.split("://")[1]
                if proxy_type == "http":
                    item["type"]=proxy_type
                else:
                    item["type"]=proxy_type
                ip=ip_port.split(":")[0]
                port=ip_port.split(":")[1]
                item["ip"]=ip
                item["port"]=port
                yield item
            except Exception as e:
                print(f"无法获取{e}")
