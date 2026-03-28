---
name: chanlun-analyze-cowork
description: 用缠中说缠理论分析单只A股，给出笔/中枢/买卖点判断。使用 Tushare Pro 获取数据（无需本地米筐环境），适用于 Cowork 模式。当用户提到缠论、缠中说缠、笔、中枢、买卖点、背驰，或输入股票代码要求分析时触发。
argument-hint: <股票代码> [周期:1d/1w/1M/60m/30m]
---

## 使用说明

分析脚本路径（Mac 本机）：
`/Users/wupfagi/Cloude Code/scripts/analyze_ts.py`

Cowork 会话中通过挂载目录访问，调用方式：

```bash
# 在 Cowork 会话中，先找到挂载路径
SCRIPT=$(find /sessions -path "*/Cloude Code/scripts/analyze_ts.py" 2>/dev/null | head -1)
python3 "$SCRIPT" <股票代码> [周期]
```

---

## 判断参数格式

- 若参数**只有股票代码**（如 `600519`），执行**三周期联合分析**（月/周/日）
- 若参数**包含周期**（如 `600519 1w`），执行**单周期分析**

---

## 单周期分析模式

**Step 1：确认脚本路径**

```bash
SCRIPT=$(find /sessions -path "*/Cloude Code/scripts/analyze_ts.py" 2>/dev/null | head -1)
echo "脚本路径: $SCRIPT"
```

**Step 2：安装依赖（首次使用）**

```bash
pip install tushare czsc --break-system-packages -q
```

**Step 3：运行分析**

```bash
python3 "$SCRIPT" <股票代码> <周期>
```

基于输出，做如下深度解读：

1. **走势类型**：上涨/下跌/震荡，描述最近完整走势结构
2. **笔与线段**：最后一笔方向和意义，当前所在线段
3. **中枢分析**：最近中枢位置强度，价格与中枢关系
4. **买卖点判断**：信号类型（一/二/三类）及可靠性，背驰性质
5. **操作建议**：入场思路、止损位置

请用中文回答，结构清晰。声明：本分析仅供参考，不构成投资建议。

---

## 三周期联合分析模式（只有代码时）

依次运行三个周期：

```bash
SCRIPT=$(find /sessions -path "*/Cloude Code/scripts/analyze_ts.py" 2>/dev/null | head -1)
pip install tushare czsc --break-system-packages -q
python3 "$SCRIPT" <股票代码> 1M
python3 "$SCRIPT" <股票代码> 1w
python3 "$SCRIPT" <股票代码> 1d
```

获得三份原始数据后，按以下结构输出**多周期联合缠论分析报告**：

```
# [股票代码] [股票名称] 多周期缠论分析报告

## 一、月线级别（大趋势）
- 走势类型 / 笔数 / 中枢数
- 当前价格与中枢关系
- 买卖点信号

## 二、周线级别（中期结构）
- 走势类型 / 笔数 / 中枢数
- 当前价格与中枢关系
- 买卖点信号

## 三、日线级别（入场精度）
- 走势类型 / 笔数 / 中枢数
- 当前价格与中枢关系
- 买卖点信号（含背驰判断）

## 四、三周期共振判断
| 级别 | 走势 | 信号 | 价格位置 |
|------|------|------|---------|
| 月线 | ... | ... | ... |
| 周线 | ... | ... | ... |
| 日线 | ... | ... | ... |

**综合结论**：[顺势/逆势/中性] + 操作建议

## 五、操作建议
- 仓位建议（三线共振强 / 日线信号弱）
- 入场区间
- 止损位（日线笔低 / 周线中枢下沿）
- 目标位（日线ZG / 周线前高）
```

声明：本分析仅供参考，不构成投资建议。
