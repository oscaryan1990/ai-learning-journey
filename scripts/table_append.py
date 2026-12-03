import pandas as pd
import os

csv_path = "book_result.csv"

# 新的一行数据
new_row = {
    "title": "Test Book 2",
    "url": "https://books.toscrape.com/test",
    "price": "£30.00",
    "stock": 10,
    "risk": "演示站点，数据不可信",
    "remark": "测试追加数据"
}

# 判断文件是否存在，存在就读取，不存在就新建
if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
else:
    df = pd.DataFrame([new_row])

df.to_csv(csv_path, index=False, encoding="utf-8-sig")
print("✅ 追加完成")

