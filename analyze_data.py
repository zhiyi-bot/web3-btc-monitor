import pandas as pd

# 1. 读取你的 700 行战利品
file_name = 'btc_prices.csv'
try:
    # names=['Time', 'Price', 'Signal'] 是为了防止你的CSV没有表头，强制加上
    # header=0 表示如果第一行是表头就跳过
    df = pd.read_csv(file_name, names=['Time', 'Price', 'Signal'], header=0)
    
    # 打印前5行看看长什么样
    print("--- 数据预览 (Top 5) ---")
    print(df.head())
    print("\n----------------------")

    # 2. 数据清洗 (把价格里的 '90248' 这种数字提取出来，确保它是数字类型)
    # 你的CSV里存的可能是纯数字，也可能没问题，但为了保险：
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

    # 3. 计算核心指标
    max_price = df['Price'].max()
    min_price = df['Price'].min()
    avg_price = df['Price'].mean()
    volatility = max_price - min_price

    # 4. 生成分析报告
    print(f"📊 [Web3 市场分析报告]")
    print(f"-----------------------")
    print(f"🕒 样本数量: {len(df)} 条")
    print(f"📈 最高价格: ${max_price}")
    print(f"📉 最低价格: ${min_price}")
    print(f"🌊 波动幅度: ${volatility}")
    print(f"⚖️ 平均价格: ${avg_price:.2f}")
    
    # 5. 看看你的智能体触发了多少次警报
    sell_count = df[df['Signal'] == 'SELL'].shape[0]
    buy_count = df[df['Signal'] == 'BUY'].shape[0]
    print(f"-----------------------")
    print(f"🔴 卖出信号触发: {sell_count} 次")
    print(f"🟢 买入信号触发: {buy_count} 次")

except FileNotFoundError:
    print(f"错误: 找不到文件 {file_name}，请确认文件名是否正确。")
except Exception as e:
    print(f"分析失败: {e}")