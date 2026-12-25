import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots()
ax.plot([0, 1], [0, 1]) # Como Redefinir isto para qualquer DataFrame que eu queira ???

# Get the ticks
xticks = ax.get_xticks()
yticks = ax.get_yticks()

# Draw the horizontal grid lines
for y in yticks:
    ax.axhline(y, color='red', linestyle='--', linewidth=0.5)

# Draw the vertical grid lines
for x in xticks:
    ax.axvline(x, color='blue', linestyle='--', linewidth=0.5)

plt.show()
