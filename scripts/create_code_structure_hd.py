import matplotlib.pyplot as plt
import os
os.makedirs("output", exist_ok=True)
from matplotlib.patches import FancyBboxPatch
from matplotlib.font_manager import FontProperties

font_b = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
font_m = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc')

BG = '#0b1626'
PANEL = '#12243a'
LINE = '#2f557a'
TXT = '#e8f1f8'
DIM = '#9db8cc'
CYAN = '#7fc4e8'
GREEN = '#35c4a0'

fig, ax = plt.subplots(figsize=(16, 7.4), dpi=300)
ax.set_xlim(0, 16)
ax.set_ylim(0, 7.4)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor(BG)

ax.text(8, 6.85, '三元计算机结构图', ha='center', va='center',
        fontproperties=font_b, fontsize=26, color=TXT)

centers = [2.3, 6.1, 9.9, 13.7]
panel_w = 3.5
panel_top, panel_bot = 5.7, 1.55

for cx in centers:
    box = FancyBboxPatch((cx - panel_w/2, panel_bot), panel_w, panel_top - panel_bot,
                         boxstyle='round,pad=0.08,rounding_size=0.12',
                         facecolor=PANEL, edgecolor=LINE, linewidth=1.4, zorder=0)
    ax.add_patch(box)

titles = ['比特', '布尔', '三元', '相加']
for cx, t in zip(centers, titles):
    ax.text(cx, 5.35, t, ha='center', va='center',
            fontproperties=font_b, fontsize=17, color=TXT)

# 颜色辅助
def code_text(x, y, left, right, color_right=CYAN, align='center', fs=13.5):
    ax.text(x, y, left, ha=align, va='center', fontproperties=font_m, fontsize=fs, color=TXT)

# ---- 比特栏 ----
bx = centers[0]
ax.text(bx, 4.55, '00 = 0', ha='center', va='center', fontproperties=font_m, fontsize=13.5, color=TXT)
ax.text(bx, 3.95, '01 = +1', ha='center', va='center', fontproperties=font_m, fontsize=13.5, color=TXT)
ax.text(bx, 3.35, '10 = -1', ha='center', va='center', fontproperties=font_m, fontsize=13.5, color=TXT)
ax.text(bx - 0.95, 2.75, '11', ha='center', va='center', fontproperties=font_m, fontsize=13.5, color=TXT)
ax.text(bx + 0.15, 2.75, '+1 — 01', ha='center', va='center', fontproperties=font_m, fontsize=12.5, color=CYAN)
ax.text(bx + 0.15, 2.25, '-1 — 10', ha='center', va='center', fontproperties=font_m, fontsize=12.5, color=CYAN)
ax.text(bx, 1.78, '→ 0 1 1 0', ha='center', va='center', fontproperties=font_b, fontsize=13.5, color=GREEN)

# ---- 布尔栏 ----
ux = centers[1]
bool_rows = [
    ('false,false', '00'),
    ('true,false', '10'),
    ('false,true', '01'),
    ('true,true', '11'),
]
ys = [4.55, 3.95, 3.35, 2.75]
for (l, r), y in zip(bool_rows, ys):
    ax.text(ux - 0.15, y, l, ha='center', va='center', fontproperties=font_m, fontsize=12.5, color=TXT)
    ax.text(ux + 1.05, y, r, ha='center', va='center', fontproperties=font_m, fontsize=12.5, color=CYAN)

# ---- 三元栏 ----
tx = centers[2]
tern = [
    ('-1', 'true,false', '1 , 0', 4.55),
    ('+1', 'false,true', '0 , 1', 3.55),
    ('0', 'false,false', '0 , 0', 2.55),
]
for sign, pair, bits, y in tern:
    ax.text(tx - 1.05, y, sign, ha='center', va='center', fontproperties=font_b, fontsize=15, color=TXT)
    ax.text(tx + 0.25, y + 0.12, pair, ha='center', va='center', fontproperties=font_m, fontsize=11.5, color=TXT)
    ax.text(tx + 0.25, y - 0.18, bits, ha='center', va='center', fontproperties=font_m, fontsize=11.5, color=DIM)

# ---- 相加栏 ----
ax_x = centers[3]
add = [
    ('+1 , +1 = +2', '绝对正确（归档）', 4.55),
    ('1 , +1 = 2', '明确的输出', 3.85),
    ('1 , -1 = 0', '待确定', 3.15),
    ('-1 , -1 = -2', '复用的归档', 2.45),
]
for expr, note, y in add:
    ax.text(ax_x, y + 0.13, expr, ha='center', va='center', fontproperties=font_m, fontsize=12.5, color=CYAN)
    ax.text(ax_x, y - 0.15, note, ha='center', va='center', fontproperties=font_m, fontsize=11.5, color=DIM)
ax.text(ax_x, 1.85, '— 两值同体时归档 —', ha='center', va='center',
        fontproperties=font_m, fontsize=10.5, color=DIM)

# 底部恒等式
ax.text(8, 0.75, '-1  ==  10  ==  十 + 一  ==  11', ha='center', va='center',
        fontproperties=font_b, fontsize=17, color=TXT)

out = 'output/三元计算机结构图_高清版.png'
plt.savefig(out, bbox_inches='tight', facecolor=BG, pad_inches=0.25)
print(out)
