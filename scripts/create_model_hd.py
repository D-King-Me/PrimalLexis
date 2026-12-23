import matplotlib.pyplot as plt
import os
os.makedirs("output", exist_ok=True)
from matplotlib.patches import Circle, FancyArrowPatch, Polygon
from matplotlib.font_manager import FontProperties

font = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
font_regular = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc')

fig, ax = plt.subplots(figsize=(12, 14.4), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

# 大三角外框
outer = Polygon([(5, 10.7), (1.05, 2.2), (8.95, 2.2)], closed=True,
                fill=False, edgecolor='#D8E5F2', linewidth=20, joinstyle='round', zorder=0)
ax.add_patch(outer)

ax.text(5, 11.55, '三环一体模型', ha='center', va='center',
        fontproperties=font, fontsize=30, color='#173B63')

def arrow_between(p1, p2, color, radius=0.44, rad=0.18):
    x1, y1 = p1; x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    length = (dx*dx + dy*dy)**0.5
    ux, uy = dx/length, dy/length
    start = (x1 + ux*radius, y1 + uy*radius)
    end = (x2 - ux*radius, y2 - uy*radius)
    arr = FancyArrowPatch(start, end, connectionstyle=f'arc3,rad={rad}',
                          arrowstyle='-|>', mutation_scale=20,
                          linewidth=3.4, color=color, zorder=2,
                          shrinkA=0, shrinkB=0)
    ax.add_patch(arr)

def node(x, y, text, color, text_color='white', r=0.62):
    c = Circle((x, y), r, facecolor=color, edgecolor='white', linewidth=3.5, zorder=4)
    ax.add_patch(c)
    ax.text(x, y, text, ha='center', va='center', fontproperties=font,
            fontsize=19, color=text_color, zorder=5)

# 顶部：输入—扰动—输出
top = {'输入': (5, 9.75), '扰动': (3.25, 8.15), '输出': (6.75, 8.15)}
for a, b in [('输入', '扰动'), ('扰动', '输出'), ('输出', '输入')]:
    arrow_between(top[a], top[b], '#2869A8')
for text, pos in top.items():
    node(*pos, text, '#245E96')

# 左下：陈述—总结—发掘
left = {'陈述': (2.45, 5.35), '总结': (1.25, 3.35), '发掘': (3.55, 3.35)}
for a, b in [('陈述', '总结'), ('总结', '发掘'), ('发掘', '陈述')]:
    arrow_between(left[a], left[b], '#278A9B')
for text, pos in left.items():
    node(*pos, text, '#1E788A')

# 右下：推演—归档—执行
right = {'推演': (7.55, 5.35), '归档': (6.45, 3.35), '执行': (8.75, 3.35)}
for a, b in [('推演', '归档'), ('归档', '执行'), ('执行', '推演')]:
    arrow_between(right[a], right[b], '#27A58E')
for text, pos in right.items():
    node(*pos, text, '#20967F')

ax.text(5, 5.55, '三个自闭环', ha='center', va='center',
        fontproperties=font, fontsize=24, color='#315675')
ax.text(5, 4.95, '共同构成整体大三角', ha='center', va='center',
        fontproperties=font_regular, fontsize=15, color='#60788D')

lines = [
    '第一闭环：输入 → 扰动 → 输出',
    '第二闭环：陈述 → 总结 → 发掘',
    '第三闭环：推演 → 归档 → 执行',
]
for i, line in enumerate(lines):
    ax.text(5, 0.72 - i*0.42, line, ha='center', va='center',
            fontproperties=font_regular, fontsize=15, color='#34495E')

out = 'output/三环一体模型_高清版.png'
plt.savefig(out, bbox_inches='tight', facecolor='white', pad_inches=0.25)
print(out)
