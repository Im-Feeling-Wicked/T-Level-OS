#-----------------------------------------------------------------------------------------------------------------
# Import Libraries
#-----------------------------------------------------------------------------------------------------------------
import matplotlib.pyplot as plt
import random as r
import numpy as np
from scipy.interpolate import make_interp_spline

#-----------------------------------------------------------------------------------------------------------------
# Generate Data
#-----------------------------------------------------------------------------------------------------------------
y = [r.randint(0,25) for i in range(25)]
x = np.arange(len(y))

y2 = [r.randint(0,25) for i in range(25)]
x2 = np.arange(len(y2))

#-----------------------------------------------------------------------------------------------------------------
# Figure Dimensions
#-----------------------------------------------------------------------------------------------------------------
plt.figure(figsize=(14,6))

#-----------------------------------------------------------------------------------------------------------------
# Plot Data
#-----------------------------------------------------------------------------------------------------------------
x_smooth = np.linspace(2, 24, 200)

smooth1 = make_interp_spline(x, y, k=2)
smooth2 = make_interp_spline(x2, y2, k=2)

plt.plot(x_smooth, smooth1(x_smooth), color='tab:blue', linewidth=2.5, label='Line1', zorder=1)
plt.plot(x_smooth, smooth2(x_smooth), color='tab:red', linewidth=2.5, label='Line2', zorder=1)

plt.scatter(x, y, marker='D', s=55, edgecolors='k', facecolors='tab:blue', label='Line1 Data', zorder=2)
plt.scatter(x2, y2, marker='o', s=55, edgecolors='k', facecolors='tab:red', label='Line2 Data', zorder=2)

#-----------------------------------------------------------------------------------------------------------------
# Shade Area Between Lines
#-----------------------------------------------------------------------------------------------------------------
plt.fill_between(x_smooth, smooth1(x_smooth), smooth2(x_smooth), where=smooth1(x_smooth)>smooth2(x_smooth), color='tab:blue', alpha=0.15)
plt.fill_between(x_smooth, smooth1(x_smooth), smooth2(x_smooth), where=smooth2(x_smooth)>smooth1(x_smooth), color='tab:red', alpha=0.15)

#-----------------------------------------------------------------------------------------------------------------
# Trend Lines
#-----------------------------------------------------------------------------------------------------------------
trend = np.polyfit(x, y, 3)
trend2 = np.polyfit(x2, y2, 3)

trend_line = np.poly1d(trend)
trend_line2 = np.poly1d(trend2)

plt.plot(x_smooth, trend_line(x_smooth), color='tab:blue', linestyle='--', label='TrendLine1')
plt.plot(x_smooth, trend_line2(x_smooth), color='tab:red', linestyle='--', label='TrendLine2')

#-----------------------------------------------------------------------------------------------------------------
# Average Lines
#-----------------------------------------------------------------------------------------------------------------
average = np.mean(y)
average2 = np.mean(y2)

plt.axhline(y=average, color='tab:blue', linestyle=':', label=f'Line Average ({average:.2f})')
plt.axhline(y=average2, color='tab:red', linestyle=':', label=f'Line Average 2 ({average2:.2f})')

#-----------------------------------------------------------------------------------------------------------------
# Grid
#-----------------------------------------------------------------------------------------------------------------
plt.minorticks_on()
plt.grid(True, which='major', color='k', linestyle='--', alpha=0.3, axis='y')
plt.grid(True, which='minor', color='k', linestyle='--', alpha=0.15, axis='y')

#-----------------------------------------------------------------------------------------------------------------
# Annotation
#-----------------------------------------------------------------------------------------------------------------
for i in range(len(y)):
    offset = 40 if i % 2 == 0 else 55
    plt.annotate(
        str(y[i]),
        [x[i], y[i]],
        textcoords="offset points",
        xytext=(0,offset),
        ha='center',
        fontsize=8,
        bbox=dict(
            boxstyle='round, pad=0.3',
            facecolor='white',
            edgecolor='tab:blue',
            alpha=0.6
        ),
        arrowprops=dict(
            arrowstyle=']-',
            color='tab:blue',
            alpha=0.6
        )
    )
for i in range(len(y2)):
    offset = 40 if i % 2 == 0 else 55
    plt.annotate(
        str(y2[i]),
        [x2[i], y2[i]],
        textcoords="offset points",
        xytext=(0,offset),
        ha='center',
        fontsize=8,
        bbox=dict(
            boxstyle='round, pad=0.3',
            facecolor='white',
            edgecolor='tab:red',
            alpha=0.6
        ),
        arrowprops=dict(
            arrowstyle=']-',
            color='tab:red',
            alpha=0.6
        )
    )
#-----------------------------------------------------------------------------------------------------------------
# Graph Spacing
#-----------------------------------------------------------------------------------------------------------------
plt.ylim(-5, 35)

#-----------------------------------------------------------------------------------------------------------------
# Labels
#-----------------------------------------------------------------------------------------------------------------
plt.legend(
    loc='upper center',
    bbox_to_anchor=(0.5, -0.12),
    ncol=4,
    fontsize=9,
    frameon=True
),
plt.xlabel('Index'),
plt.ylabel('Values'),
plt.title('Matplotlib Practice')

#-----------------------------------------------------------------------------------------------------------------
# Display
#-----------------------------------------------------------------------------------------------------------------
plt.tight_layout()
plt.show()
