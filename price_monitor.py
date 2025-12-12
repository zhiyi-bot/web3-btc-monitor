import requests
import time
import csv
import os
from datetime import datetime

# --- 配置区 ---
URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
FILE_NAME = 'btc_prices.csv'
# 这里你可以自己改阈值，比如 90500
SELL_THRESHOLD = 90500  
BUY_THRESHOLD = 90150   

# --- 初始化: 创建CSV文件(如果不存在) ---
# 这一步会自动在你的文件夹里生成一个 .csv 表格文件
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Price (USD)", "Action_Signal"])
    print(f">>> 系统初始化: 数据库 {FILE_NAME} 已创建")

def get_btc_price():
    try:
        response = requests.get(URL)
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if response.status_code == 200:
            data = response.json()
            price = data['bitcoin']['usd']
            
            # 1. 智能判断
            signal = "HOLD"
            if price >= SELL_THRESHOLD:
                signal = "SELL"
                print(f"[{timestamp}] 🔴 警报: BTC ${price} -> 触顶！建议卖出！")
            elif price <= BUY_THRESHOLD:
                signal = "BUY"
                print(f"[{timestamp}] 🟢 警报: BTC ${price} -> 抄底机会！建议买入！")
            else:
                print(f"[{timestamp}] ⚪ 监控中: BTC ${price}")

            # 2. 写入数据库 (关键步骤)
            with open(FILE_NAME, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow([timestamp, price, signal])
            
            return 20  # 正常冷却 20秒

        elif response.status_code == 429:
            print(f"[{timestamp}] ⚠️ 警告: 请求过快 (429)。战术冷却 60 秒...")
            return 60

        else:
            print(f"[{timestamp}] 请求失败，状态码: {response.status_code}")
            return 20

    except Exception as e:
        print(f"发生系统错误: {e}")
        return 20

# --- 主循环 ---
print("--- Web3 资产监控终端 V2.0 启动 ---")
print(f"当前策略: 卖出 > {SELL_THRESHOLD} | 买入 < {BUY_THRESHOLD}")

while True:
    sleep_time = get_btc_price()
    time.sleep(sleep_time)