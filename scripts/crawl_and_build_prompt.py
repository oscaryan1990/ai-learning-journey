# 抓取网页 + 自动拼接简报提示词脚本（半自动化）
# ========== 【配置区，只改这里】 ==========
url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
save_raw = "raw.md"
save_prompt = "ready_prompt.md"
# =========================================

import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}
resp = requests.get(url, headers=headers, timeout=15)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

title_tag = soup.find("h1")
title = title_tag.get_text(strip=True) if title_tag else "无标题"
ps = soup.find_all("p")
content = "\n".join([p.get_text(strip=True) for p in ps])

# 保存原始素材
raw_text = f"# {title}\n\n原文链接：{url}\n\n{content}"
with open(save_raw, "w", encoding="utf-8") as f:
    f.write(raw_text)

# 简报模板
brief_template = """你是专业资讯简报助理，请基于下面的素材，生成一份结构化简报，严格遵守下面4个板块，不要额外增加无关板块：
【素材】：{raw_content}
【要求】
1. 摘要：控制在100字以内，浓缩核心事实、背景、影响，直白精炼
2. 重点清单：使用无序列表，逐条客观列出关键信息，每条简短，只写事实
3. 延伸问题：3～4个，是看完简报之后适合进一步调研、思考的问题
4. 需要核实的疑点：列出信息不确定、缺少权威来源、存在矛盾的地方，标注清楚风险

写作规则：
- 不要抒情、不要多余开场白和结束语
- 区分事实和推测，推测内容放到疑点里
- 不要编造数据、案例；没有可靠信息就如实说明
"""
# 填充素材
final_prompt = brief_template.format(raw_content=raw_text)
with open(save_prompt, "w", encoding="utf-8") as f:
    f.write(final_prompt)

print("✅ 完成！")
print(f"原始素材：{save_raw}")
print(f"已经拼接好、可直接复制发送的提示词：{save_prompt}")
