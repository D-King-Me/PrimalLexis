# 恒道三元系统 · PrimalLexis

> 以正、零、负为基础关系的三元计算体系概念库：线上展示门户 + 图解脚本 + 解读文稿归档。

## 在线门户

https://d-king-me.github.io/PrimalLexis/

## 核心口径

### 四组比特编码
- `00 = 0`
- `01 = +1`
- `10 = -1`
- `11`：正负共存的复合状态（同时包含 +1 与 -1，可分叉或转化），不是普通二进制真值，也不是错误码。

### 三值判定
- `-1 → true,false（1,0）`
- `+1 → false,true（0,1）`
- `0 → false,false（0,0）`

### 组合结果（相加四档）
- `+1, +1 = +2`：绝对正确，正式归档
- `1, +1 = 2`：明确输出
- `1, -1 = 0`：待确定（正负相遇、抵消）
- `-1, -1 = -2`：负向结果，复用归档

### 三个自闭环
1. 输入闭环：输入 → 扰动 → 输出 → 输入
2. 陈述闭环：陈述 → 总结 → 发掘 → 陈述
3. 推演闭环：推演 → 归档 → 执行 → 推演

### L0—L4 双向层级阵列
- 正向：L0(4) → L1 → L2 → L3 → L4(0)
- 回流：L4(0) → L3 → L2 → L1 → L0(4)

## 目录结构

- `index.html`：三三元计算机工作原理图 · 七国语言对照门户（中 / 英 / 日 / 阿 / 德 / 俄 / 法）
- `scripts/`：matplotlib 高清图解绘图脚本，运行后图片输出到 `output/`
- `docs/恒道三元系统解读总结.md`：编码、闭环、层级与工程链路解读
- 旧版「啊呜」演示页保留在提交历史中，可通过 index.html 的历史版本回溯

### 运行图解脚本
依赖 Python 3、matplotlib，以及 Noto Sans CJK 中文字体；脚本会自动创建 `output/` 目录：

```bash
pip install matplotlib
python3 scripts/create_code_structure_hd.py   # 三元计算机结构图
python3 scripts/create_model_hd.py            # 三环一体模型
python3 scripts/create_matrix_hd.py           # 三环一体与层级矩阵
python3 scripts/create_logo_hd.py             # 恒道三角标 logo
```

## 边界说明

当前材料为概念模型、编码规则、结构链路与工程化设想；硬件实现、专利与公开标准仍需电路图、状态表、测试数据和工程资料进一步验证。MAGI 等参考画面仅作类比，不能作为历史来源或技术证明。本体系不是传统三进制。
