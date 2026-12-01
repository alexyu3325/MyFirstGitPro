# 1. 标准库
import json
import logging
import time

# 2. 第三方库
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

print("1. 依赖库导入成功！") # 加上这句

logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_data(url):

    print("2. 进入了 fetch_data 函数") # 加上这句

    session=requests.Session()
    retry_strategy=Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429,500,502,503,504]
    )
    adapter=HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    try:
        logging.info(f"正在请求： {url}")
        response=session.get(url,timeout=5)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        logging.error(f"请求超时了！")
    except requests.exceptions.HTTPError as e:
        logging.error(f"HTTP错误： {e}")
    except requests.exceptions.RequestException as e:
        logging.error(f"请求发生致命错误： {e}")

    return None

print("========== 进入了主程序 ==========")

if __name__=="__main__":
    target_url="https://httpbin.org/get"
    result=fetch_data(target_url)
       
    if result:
        with open("output.json","w",encoding="utf-8") as f:
            json.dump(result,f,ensure_ascii=False,indent=2)
            logging.info("数据已成功写入 output.json")
             
    else:
        logging.error("未能获取到数据")