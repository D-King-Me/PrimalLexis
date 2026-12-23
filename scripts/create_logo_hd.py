import matplotlib.pyplot as plt
import os
os.makedirs("output", exist_ok=True)
from matplotlib.patches import Polygon

fig, ax = plt.subplots(figsize=(12, 12), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

BLACK = '#000000'

# 左臂
left_arm = Polygon([
    (4.74, 8.0), (4.93, 8.0), (4.86, 5.90), (4.05, 4.10),
    (2.68, 3.10), (3.85, 5.50),
], closed=True, facecolor=BLACK, edgecolor=BLACK, zorder=3)
# 右臂
right_arm = Polygon([
    (5.26, 8.0), (5.07, 8.0), (5.14, 5.90), (5.95, 4.10),
    (7.32, 3.10), (6.15, 5.50),
], closed=True, facecolor=BLACK, edgecolor=BLACK, zorder=3)
# 底横条
base = Polygon([
    (4.05, 4.10), (5.95, 4.10), (7.32, 2.60), (2.68, 2.60),
], closed=True, facecolor=BLACK, edgecolor=BLACK, zorder=2)

for p in (left_arm, right_arm, base):
    ax.add_patch(p)

out = 'output/恒道三角标_logo_高清版.png'
plt.savefig(out, bbox_inches='tight', facecolor='white', pad_inches=0.3)
print(out)
