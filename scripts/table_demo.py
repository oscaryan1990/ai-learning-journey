import pandas as pd

# 1. 构造数据
data = [
    {
        "title": "A Light in the Attic",
        "url": 
"https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
        "price": "£51.77",
        "stock": 22,
        "risk": "演示站点，数据不可信"
    }
]

# 2. 生成表格对象
df = pd.DataFrame(data)

# 3. 查看全部内容
print("=== 表格数据 ===")
print(df)

# 4. 简单筛选：风险标记为“演示站点，数据不可信”的行
print("\n=== 筛选风险条目 ===")
risk_df = df[df["risk"] == "演示站点，数据不可信"]
print(risk_df)

# 5. 新增一列：备注
df["remark"] = "已完成Agent四角色流水线"

# 6. 导出成 csv 文件（可以直接用 Numbers / Excel 打开）
df.to_csv("book_result.csv", index=False, encoding="utf-8-sig")
print("\n✅ 已导出 book_result.csv")

