import json
import sqlite3
import os
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. 同样要加载模型（记得带上镜像环境变量，如果你上一部已经写死在里面了就不用管）
# os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
print("正在加载模型...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. 定义计算余弦相似度的函数（不用深究数学，就是算两个向量夹角的，越接近1越相似）
def cosine_similarity(vec1, vec2):
    v1 = np.array(vec1)
    v2 = np.array(vec2)
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

# 3. 连接数据库
conn = sqlite3.connect("repair_rag.db")
cursor = conn.cursor()

# 4. 读取你的测试集
with open("test_set.json", "r", encoding="utf-8") as f:
    test_set = json.load(f)

    # 5. 开始测试
print("\n--- 开始检索测试 ---")
correct_count = 0
total_count = len(test_set)

for test in test_set:
    question = test['question']
    expected_id  = test['expected_order_id']

    print(f"\n师傅提问: {question}")
    print(f"期望匹配的工单: {expected_id}")

    # 将问题也变成向量
    question_vector = model.encode(question).tolist()

    # 从数据库里把所有的工单拿出来比对
    cursor.execute("SELECT order_id, content,embedding FROM orders")
    orders = cursor.fetchall()

    best_match_id = None
    highest_score=-1.0

    for order in orders:
        order_id=order[0]
        content=order[1]
        order_vector=json.loads(order[2])  # 从 JSON 字符串转回列表

        # 算相似度得分
        score=cosine_similarity(question_vector, order_vector)

        if score>highest_score:
            highest_score=score
            best_match_id=order_id
            best_content=content

            # 打印结果
    print(f"系统找到最相似的工单: {best_match_id} (相似度: {highest_score:.4f})")
    print(f"工单内容摘要: {best_content[:50]}...")
    
    if best_match_id == expected_id:
        print("✅ 答对了！")
        correct_count += 1
    else:
        print("❌ 答错了！")

conn.close()

# 6. 输出最终成绩单
print("\n=================================")
print(f"检索测试结束，准确率: {correct_count}/{total_count} ({(correct_count/total_count)*100:.1f}%)")
print("=================================")


