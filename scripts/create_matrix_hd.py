import matplotlib.pyplot as plt
import os
os.makedirs("output", exist_ok=True)
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, FancyBboxPatch
from matplotlib.font_manager import FontProperties

# 高清放大版：figsize / dpi / 字号 / 节点 / 线宽同比上调
font = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
font_reg = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc')

fig, ax = plt.subplots(figsize=(12, 16.8), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 14)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

# 顶部大三角
outer = Polygon([(5, 12.85), (1.15, 9.45), (8.85, 9.45)], closed=True,
                fill=False, edgecolor='#D8E5F2', linewidth=18, joinstyle='round', zorder=0)
ax.add_patch(outer)
ax.text(5, 13.55, '三环一体与层级矩阵模型', ha='center', va='center',
        fontproperties=font, fontsize=28, color='#173B63')

def arrow(p1, p2, color, radius=0.5, rad=0.16, lw=3.2):
    x1, y1 = p1; x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    L = (dx*dx + dy*dy)**0.5
    ux, uy = dx/L, dy/L
    a = (x1 + ux*radius, y1 + uy*radius)
    b = (x2 - ux*radius, y2 - uy*radius)
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f'arc3,rad={rad}',
                 arrowstyle='-|>', mutation_scale=18, linewidth=lw, color=color, zorder=2))

def node(x, y, text, color, r=0.58, fs=19):
    ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor='white', linewidth=3.5, zorder=4))
    ax.text(x, y, text, ha='center', va='center', fontproperties=font, fontsize=fs, color='white', zorder=5)

# 三个闭环
top = {'输入': (5, 12.15), '扰动': (3.45, 10.85), '输出': (6.55, 10.85)}
for a, b in [('输入', '扰动'), ('扰动', '输出'), ('输出', '输入')]:
    arrow(top[a], top[b], '#2869A8')
for t, p in top.items():
    node(*p, t, '#245E96')

left = {'陈述': (2.55, 8.85), '总结': (1.45, 7.65), '发掘': (3.65, 7.65)}
for a, b in [('陈述', '总结'), ('总结', '发掘'), ('发掘', '陈述')]:
    arrow(left[a], left[b], '#278A9B')
for t, p in left.items():
    node(*p, t, '#1E788A')

right = {'推演': (7.45, 8.85), '归档': (6.35, 7.65), '执行': (8.55, 7.65)}
for a, b in [('推演', '归档'), ('归档', '执行'), ('执行', '推演')]:
    arrow(right[a], right[b], '#27A58E')
for t, p in right.items():
    node(*p, t, '#20967F')

ax.text(5, 9.05, '三个自闭环', ha='center', va='center', fontproperties=font, fontsize=22, color='#315675')
ax.text(5, 8.55, '共同构成整体大三角', ha='center', va='center', fontproperties=font_reg, fontsize=14, color='#60788D')

# 层级矩阵标题
ax.text(5, 6.85, 'L0—L4 双向层级阵列', ha='center', va='center', fontproperties=font, fontsize=24, color='#173B63')

box = FancyBboxPatch((1.25, 2.05), 7.5, 4.15, boxstyle='round,pad=0.12,rounding_size=0.18',
                     facecolor='#F7FAFD', edgecolor='#C9D9E8', linewidth=2.2, zorder=0)
ax.add_patch(box)

left_x = 2.55
right_x = 7.45
ys = [5.55, 4.72, 3.89, 3.06]
labels = ['L0(4)', 'L1', 'L2', 'L3', 'L4(0)']

# 顶部横向
for i in range(4):
    arrow((left_x + i*1.22, ys[0]), (left_x + (i+1)*1.22, ys[0]), '#2869A8', radius=0.4, rad=0, lw=2.8)
for i, t in enumerate(labels):
    color = '#245E96' if i in [0, 4] else '#4C8BC2'
    node(left_x + i*1.22, ys[0], t, color, r=0.42, fs=14)

# 左列：L0 -> L1 -> L2 -> L3 -> L4
for i in range(3):
    arrow((left_x, ys[i]), (left_x, ys[i+1]), '#278A9B', radius=0.4, rad=0, lw=2.8)
arrow((left_x, ys[3]), (left_x, 2.48), '#278A9B', radius=0.4, rad=0, lw=2.8)
node(left_x, 2.48, 'L4(0)', '#1E788A', r=0.42, fs=14)

# 右列：L4 -> L3 -> L2 -> L1
for i in range(3):
    arrow((right_x, ys[i]), (right_x, ys[i+1]), '#27A58E', radius=0.4, rad=0, lw=2.8)
node(right_x, ys[3], 'L1', '#20967F', r=0.42, fs=14)

# 底部横向：L4(0)->L3->L2->L1->L0(4)
bottom_y = 2.48
for i in range(4):
    x1 = right_x - i*1.22
    x2 = right_x - (i+1)*1.22
    arrow((x1, bottom_y), (x2, bottom_y), '#27A58E', radius=0.4, rad=0, lw=2.8)

ax.text(5, 4.05, '正向：L0(4)→L1→L2→L3→L4(0)', ha='center', va='center',
        fontproperties=font_reg, fontsize=14, color='#34495E')
ax.text(5, 3.55, '回流：L4(0)→L3→L2→L1→L0(4)', ha='center', va='center',
        fontproperties=font_reg, fontsize=14, color='#34495E')

ax.text(5, 1.35, '三个三角闭环形成顶层结构；L0—L4 阵列形成双向层级循环。',
        ha='center', va='center', fontproperties=font_reg, fontsize=15, color='#52677A')

out = 'output/三环一体与层级矩阵_高清版.png'
plt.savefig(out, bbox_inches='tight', facecolor='white', pad_inches=0.25)
print(out)
