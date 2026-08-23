import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


# ============================================================
# 1. ROSE RESOLUTION
# ============================================================

N_THETA = 180
N_X = 70

theta = np.linspace(-(20 / 9) * np.pi, 15 * np.pi, N_THETA)
x = np.linspace(0, 1, N_X)

THETA, X1 = np.meshgrid(theta, x, indexing="ij")


# ============================================================
# 2. ROSE MATHEMATICS
# ============================================================

def square(a):
    return a * a


def mod2(a, b):
    c = np.mod(a, b)
    return np.where(c > 0, c, c + b)


# Phi
phi = (np.pi / 2) * np.exp(-THETA / (8 * np.pi))


# Inner petal deformation
y1 = (
    1.9565284531299512
    * square(X1)
    * square(1.2768869870150188 * X1 - 1)
    * np.sin(phi)
)


# Petal profile
X = 1 - (
    square(
        1.25
        * square(
            1 - mod2(3.6 * THETA, 2 * np.pi) / np.pi
        )
        - 0.25
    )
    / 2
)


# Radius
r = X * (
    X1 * np.sin(phi)
    + y1 * np.cos(phi)
)


# Base 3D coordinates
Y = r * np.sin(THETA)
Z = r * np.cos(THETA)

HEIGHT = X * (
    X1 * np.cos(phi)
    - y1 * np.sin(phi)
)


# ============================================================
# 3. FIGURE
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

# Camera / viewport
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-1.5, 2)

ax.set_axis_off()


# ============================================================
# 4. EASING FUNCTIONS
# ============================================================

def ease_out(t):
    """
    Smooth movement:
    starts fast and gently settles.
    """
    return 1 - (1 - t) ** 3


def smoothstep(t):
    """
    Very smooth 0 -> 1 transition.
    """
    return t * t * (3 - 2 * t)


# ============================================================
# 5. ANIMATION
# ============================================================

def update(frame):

    ax.clear()

    ax.set_facecolor("black")
    ax.set_axis_off()

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_zlim(-2, 3)

    # --------------------------------------------------------
    # GLOBAL TIME
    # --------------------------------------------------------

    # Main bloom happens during first 120 frames
    progress = np.clip(frame / 120, 0, 1)

    # Smooth global growth
    growth = ease_out(progress)


    # ========================================================
    # FEATURE 3
    # OVERSHOOT / BLOOM
    # ========================================================

    # Small overshoot around the end of the growth
    bloom = (
        1
        + 0.10
        * np.sin(progress * np.pi)
    )

    scale = growth * bloom


    # ========================================================
    # FEATURE 7
    # CENTER -> OUTWARD PETAL EMERGENCE
    # ========================================================

    # X1 = 0  -> center
    # X1 = 1  -> outer edge

    # As progress increases,
    # more and more of the outer petals are released.

    reveal = np.clip(
        (progress - X1) * 8,
        0,
        1
    )

    # Smooth the reveal
    reveal = smoothstep(reveal)


    # ========================================================
    # FEATURE 6
    # PETAL RIPPLE
    # ========================================================

    # Ripple starts becoming visible after the rose forms.

    ripple_strength = (
        0.045
        * smoothstep(progress)
    )

    ripple = (
        1
        + ripple_strength
        * np.sin(
            3.6 * THETA
            - frame * 0.10
        )
    )


    # ========================================================
    # SUBTLE BREATHING
    # ========================================================

    breath = (
        1
        + 0.018
        * np.sin(frame * 0.08)
        * smoothstep(progress)
    )


    # ========================================================
    # COMBINE EVERYTHING
    # ========================================================

    SIZE = 4.0

    final_scale = (
    scale
    * ripple
    * breath
    * SIZE
)


    # Center -> outward reveal
    final_scale = final_scale * reveal


    # Final coordinates
    y = Y * final_scale
    z = Z * final_scale
    h = HEIGHT * final_scale


    # ========================================================
    # ROTATION
    # ========================================================

    rotation = (
        -65
        + frame * 0.45
    )

    ax.view_init(
        elev=18,
        azim=rotation
    )


    # ========================================================
    # DRAW ROSE
    # ========================================================

    ax.plot_surface(
        y,
        z,
        h,

        color="#ff0b61",

        edgecolor="#ff2b78",

        linewidth=0.22,

        antialiased=True,

        alpha=0.96
    )

    return []


# ============================================================
# 6. START ANIMATION
# ============================================================

animation = FuncAnimation(
    fig,

    update,

    frames=300,

    interval=30,

    blit=False
)


plt.show()