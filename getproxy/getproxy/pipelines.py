# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import json
import os

class GetproxyPipeline:
    def __init__(self):
        self.filename="data.json"
        self.list=[]
        self.proxy_set=set()

    def process_item(self, item, spider):
        proxy_dict={}
        proxy_type=item.get("type","").strip()
        ip=item.get("ip","").strip()
        port=item.get("port","").strip()
        try:
            if not all([proxy_type,ip,port]):
                spider.logger.warning(f"无效代理:{proxy_type} {ip} {port}")
                return item
            if proxy_type == "http":
                proxy_dict["http"]=f"{proxy_type}://{ip}:{port}"

            elif proxy_type == "socks4":
                proxy_dict["socks4"]=f"{proxy_type}://{ip}:{port}"
            else:
                spider.logger.warning(f"无效类型ip{proxy_type} 已跳过")
                return item
            if tuple(proxy_dict.items()) not in self.proxy_set:
                self.list.append(proxy_dict)
                return item
        except Exception as e:
            spider.logger.error(f"下载错误:{e},错误类型:{str(e)}")

    def close_spider(self,spider):
        cleaned_list=[item for item in self.list if item != {}]
        cleaned_list=[item for item in cleaned_list if ('http' in item) or ('socks4' in item)]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump({"ip":cleaned_list} , f ,ensure_ascii=False, indent=4)
            spider.logger.info(f"-------完成爬取------")
            spider.logger.info(f"原始数据有{len(self.list)}条")
            spider.logger.info(f"完成清洗有效{len(cleaned_list)}条")
            spider.logger.info(f"已清洗掉{len(self.list)-len(cleaned_list)}")
            spider.logger.info(f"数据已保存到{self.filename}")
