import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Resolution
# -----------------------------
N_THETA = 180
N_X = 70

theta = np.linspace(-(20/9) * np.pi, 15 * np.pi, N_THETA)
x = np.linspace(0, 1, N_X)

THETA, X1 = np.meshgrid(theta, x, indexing="ij")


# -----------------------------
# Helper functions
# -----------------------------
def square(a):
    return a * a


def mod2(a, b):
    c = np.mod(a, b)
    return np.where(c > 0, c, c + b)


# -----------------------------
# The actual rose equation
# -----------------------------

# phi(theta)
phi = (np.pi / 2) * np.exp(-THETA / (8 * np.pi))

# y1
y1 = (
    1.9565284531299512
    * square(X1)
    * square(1.2768869870150188 * X1 - 1)
    * np.sin(phi)
)

# Petal profile X(theta)
X = 1 - (
    square(
        1.25 * square(
            1 - mod2(3.6 * THETA, 2 * np.pi) / np.pi
        ) - 0.25
    )
    / 2
)

# Radius
r = X * (
    X1 * np.sin(phi)
    + y1 * np.cos(phi)
)

# -----------------------------
# Convert to 3D coordinates
# -----------------------------

Y = r * np.sin(THETA)
Z = r * np.cos(THETA)

HEIGHT = X * (
    X1 * np.cos(phi)
    - y1 * np.sin(phi)
)

# -----------------------------
# Plot
# -----------------------------

fig = plt.figure(
    figsize=(10, 10),
    facecolor="black"
)

ax = fig.add_subplot(
    111,
    projection="3d"
)

# IMPORTANT:
# Don't use plot_surface + dense wireframe together.
# The Instagram image is essentially a wireframe surface.

ax.plot_surface(
    Y,
    Z,
    HEIGHT,
    color="#ff0b61",
    edgecolor="#ff0b61",
    linewidth=0.25,
    antialiased=True,
    alpha=0.95
)

# Black background
ax.set_facecolor("black")
ax.set_axis_off()

# Camera
ax.view_init(
    elev=15,
    azim=-65
)

# Remove margins
plt.subplots_adjust(
    left=0,
    right=1,
    bottom=0,
    top=1
)

plt.show()