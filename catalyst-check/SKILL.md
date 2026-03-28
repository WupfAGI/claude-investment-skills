---
name: catalyst-check
description: 快速催化剂速查。对任意股票查询14天内重要公告/研报/事件，一句话给出影响评估。支持 Telegram 触发（格式：催化 股票名）。
argument-hint: <股票名称> [代码] — 例：catalyst-check 欣旺达 或 catalyst-check 欣旺达 300207.XSHE
allowed-tools: Bash
---

催化剂速查。参数：$ARGUMENTS

## 执行步骤

### Step 1 — 解析参数

从 `$ARGUMENTS` 提取：
- 股票名称
- 股票代码（若未提供，从线索池或名称推断米筐格式）

若代码未知，先查：
```bash
/usr/bin/python3 -c "
import sys; sys.path.insert(0, '/Users/wupfagi/Cloude Code')
from chanlun.data import init_rq; init_rq()
import rqdatac as rq
results = rq.instruments('{股票名称}')
print(results)
"
```

---

### Step 2 — 公告查询（Alpha派）

```bash
/usr/bin/python3 /Users/wupfagi/.claude/skills/alphapai-research/scripts/alphapai_client.py \
  report --code {代码}
```

---

### Step 3 — Alpha派 Flash 速查

```bash
TODAY=$(date +%Y-%m-%d)
TWO_WEEKS_AGO=$(date -v-14d +%Y-%m-%d)

/usr/bin/python3 /Users/wupfagi/.claude/skills/alphapai-research/scripts/alphapai_client.py \
  qa --mode Flash \
  --question "{股票名称}（{代码}）过去两周有哪些重要信息？请分类列出：①业绩/财务 ②重大合同/客户 ③研报评级 ④监管/风险 ⑤股权/分红。每类若无则写'无'。" \
  --start ${TWO_WEEKS_AGO} --end ${TODAY}
```

---

### Step 4 — 输出催化剂速查报告

```
⚡ 催化剂速查 — {股票名称}（{代码}）
查询区间：{TWO_WEEKS_AGO} ~ {TODAY}

📊 公告摘要
  · [类型] {公告标题} — {一句话影响评估：正面/负面/中性}

📰 基本面信息
  · 业绩/财务：{内容或'无'}
  · 重大合同：{内容或'无'}
  · 研报评级：{内容或'无'}
  · 监管风险：{内容或'无'}
  · 股权分红：{内容或'无'}

🎯 综合评估
  [正面催化/负面风险/中性观察] — 一句话核心结论

  信号强度：⭐⭐⭐ / ⭐⭐ / ⚠️ / 中性
```

重点公告类型标注：
- 🟢 正面：业绩超预期、重大合同、股权激励、分红提升
- 🔴 负面：业绩预警、问询函、大股东减持、客户流失
- ⚪ 中性：常规披露、人事变动

---

声明：本分析仅供参考，不构成投资建议。
