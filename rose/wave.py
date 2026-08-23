import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = np.linspace(-6, 6, 120)
y = np.linspace(-6, 6, 120)

X, Y = np.meshgrid(x, y)

fig = plt.figure(figsize=(10, 8), facecolor="black")
ax = fig.add_subplot(111, projection="3d")

def update(frame):
    ax.clear()

    t = frame * 0.08

    Z = (
        0.8 * np.sin(1.2 * X - t)
        * np.cos(0.8 * Y)
    )

    # second wave layered on top
    Z += (
        0.25
        * np.sin(2.4 * X + 1.5 * t)
        * np.cos(1.5 * Y)
    )

    ax.plot_surface(
        X, Y, Z,
        cmap="plasma",
        linewidth=0,
        antialiased=True
    )

    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_zlim(-1.5, 1.5)

    ax.set_axis_off()

    ax.view_init(
        elev=35,
        azim=-55
    )

    return []

animation = FuncAnimation(
    fig,
    update,
    frames=500,
    interval=30,
    blit=False
)

plt.show()