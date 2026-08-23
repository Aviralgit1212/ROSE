import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# =============================
# PARAMETERS
# =============================

N_THETA = 180
N_X = 70

theta = np.linspace(-(20/9) * np.pi, 15 * np.pi, N_THETA)
x = np.linspace(0, 1, N_X)

THETA, X1 = np.meshgrid(theta, x, indexing="ij")


# =============================
# ROSE EQUATION
# =============================

def square(a):
    return a * a

def mod2(a, b):
    c = np.mod(a, b)
    return np.where(c > 0, c, c + b)


phi = (np.pi / 2) * np.exp(-THETA / (8 * np.pi))

y1 = (
    1.9565284531299512
    * square(X1)
    * square(1.2768869870150188 * X1 - 1)
    * np.sin(phi)
)

X = 1 - (
    square(
        1.25 * square(
            1 - mod2(3.6 * THETA, 2 * np.pi) / np.pi
        ) - 0.25
    ) / 2
)

r = X * (
    X1 * np.sin(phi)
    + y1 * np.cos(phi)
)

Y = r * np.sin(THETA)
Z = r * np.cos(THETA)

HEIGHT = X * (
    X1 * np.cos(phi)
    - y1 * np.sin(phi)
)


# =============================
# FIGURE
# =============================

fig = plt.figure(figsize=(10, 10), facecolor="black")
ax = fig.add_subplot(111, projection="3d")

ax.set_facecolor("black")
ax.set_axis_off()

ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_zlim(-1.5, 2.5)

ax.view_init(elev=18, azim=-65)


# =============================
# ANIMATION
# =============================

def ease_out(t):
    return 1 - (1 - t) ** 3


def update(frame):

    progress = min(frame / 80, 1)

    scale = 1 + 0.08 * np.sin(progress * np.pi)

    SIZE = 2.5

    ax.clear()

    ax.set_facecolor("black")
    ax.set_axis_off()

    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-1.2, 2)

    rotation = -65 + frame * 0.7

    ax.view_init(
        elev=18,
        azim=rotation
    )

    y = Y * scale * SIZE
    z = Z * scale * SIZE
    h = HEIGHT * scale * SIZE

    ax.plot_surface(
        y,
        z,
        h,
        color="#ff0b61",
        edgecolor="#ff2b78",
        linewidth=0.25,
        antialiased=True,
        alpha=0.95
    )

    return []


# =============================
# START ANIMATION
# =============================

animation = FuncAnimation(
    fig,
    update,
    frames=180,
    interval=30,
    blit=False
)

plt.show()