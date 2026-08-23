import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# PARAMETRIC HEART
# ============================================================

u = np.linspace(0, 2 * np.pi, 120)
v = np.linspace(0, 2 * np.pi, 80)

U, V = np.meshgrid(u, v)


# Classic heart curve
heart_x = 16 * np.sin(U) ** 3

heart_y = (
    13 * np.cos(U)
    - 5 * np.cos(2 * U)
    - 2 * np.cos(3 * U)
    - np.cos(4 * U)
)


# ============================================================
# TURN 2D HEART INTO 3D
# ============================================================

X = heart_x * np.cos(V)

Y = heart_y

Z = heart_x * np.sin(V)


# Scale down
X *= 0.08
Y *= 0.08
Z *= 0.08


# ============================================================
# PLOT
# ============================================================

fig = plt.figure(
    figsize=(10, 10),
    facecolor="black"
)

ax = fig.add_subplot(
    111,
    projection="3d"
)

ax.set_facecolor("black")


# Wireframe
ax.plot_wireframe(
    X,
    Y,
    Z,

    rstride=3,
    cstride=3,

    color="#ff2b6d",

    linewidth=0.6
)


ax.set_axis_off()

ax.set_box_aspect(
    [1, 1, 1]
)


# Camera
ax.view_init(
    elev=10,
    azim=0
)


plt.show()