import json
import sqlite3
import os
from sentence_transformers import SentenceTransformer


# 1. 初始化模型（第一次运行会自动下载一个小型开源模型，大概 100MB）
# all-MiniLM-L6-v2 是目前最轻量、最适合入门的文本向量化模型
print("正在加载本地向量模型...")
model=SentenceTransformer('all-MiniLM-L6-v2')


db_path = "repair_rag.db"
if os.path.exists(db_path):
    os.remove(db_path)  # 每次测试重新建表，清空旧数据
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 建表：一个存工单详情，一个存测试题（实际生产中，向量通常存在专门的 pgvector 里）
cursor.execute('''
    CREATE TABLE orders (
        order_id TEXT PRIMARY KEY,
        content TEXT,
        embedding TEXT
    )
''')
conn.commit()

# 3. 读取你的业务数据
with open("mock_orders.json", "r", encoding="utf-8") as f:
    orders = json.load(f)

# 4. 遍历工单，生成向量并入库
for order in orders:
    # 把关键信息拼成一段话，这就是我们要检索的内容
    text_to_embed = f"型号: {order['device_model']}, 故障: {order['fault_desc']}, 维修: {order['repair_action']}"

    # 核心动作：文本变向量（这里会输出一个包含几百个数字的列表）
    vector = model.encode(text_to_embed).tolist()

    # 把向量转成 JSON 字符串存进数据库
    vector_json = json.dumps(vector)

    cursor.execute(
        "INSERT INTO orders (order_id,content,embedding) VALUES (?,?,?)",
        (order['order_id'],text_to_embed,vector_json)
    )
    print(f"工单 {order['order_id']} 已转化为向量并入库。")

    conn.commit()
conn.close()
print("所有工单向量化完成，数据库已保存！")