import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


# ============================================================
# CONFIGURATION
# ============================================================

N_THETA = 180
N_X = 70

SIZE = 2.8

# Animation
TOTAL_FRAMES = 360
FPS_INTERVAL = 30


# ============================================================
# ROSE MATHEMATICS
# ============================================================

theta = np.linspace(-(20 / 9) * np.pi, 15 * np.pi, N_THETA)
x = np.linspace(0, 1, N_X)

THETA, X1 = np.meshgrid(theta, x, indexing="ij")


def square(a):
    return a * a


def mod2(a, b):
    c = np.mod(a, b)
    return np.where(c > 0, c, c + b)


# ------------------------------------------------------------
# Original mathematical rose
# ------------------------------------------------------------

phi = (np.pi / 2) * np.exp(-THETA / (8 * np.pi))


y1 = (
    1.9565284531299512
    * square(X1)
    * square(1.2768869870150188 * X1 - 1)
    * np.sin(phi)
)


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


r = X * (
    X1 * np.sin(phi)
    + y1 * np.cos(phi)
)


ROSE_Y = r * np.sin(THETA)
ROSE_X = r * np.cos(THETA)

ROSE_Z = X * (
    X1 * np.cos(phi)
    - y1 * np.sin(phi)
)


# ============================================================
# STEM / BRANCH
# ============================================================

STEM_POINTS = 180
STEM_ANGLE = np.linspace(0, 1, STEM_POINTS)

# Bottom → top
stem_z = -2.9 + STEM_ANGLE * 3.3

# Curved stem
stem_x = (
    0.32 * np.sin(STEM_ANGLE * np.pi * 1.3)
    + 0.10 * np.sin(STEM_ANGLE * np.pi * 4)
)

stem_y = (
    0.18 * np.cos(STEM_ANGLE * np.pi * 1.2)
)


# ============================================================
# CREATE A TUBE AROUND STEM
# ============================================================

tube_sides = 14

S, T = np.meshgrid(
    STEM_ANGLE,
    np.linspace(0, 2 * np.pi, tube_sides),
    indexing="ij"
)

center_x = (
    0.32 * np.sin(S * np.pi * 1.3)
    + 0.10 * np.sin(S * np.pi * 4)
)

center_y = (
    0.18 * np.cos(S * np.pi * 1.2)
)

center_z = -2.9 + S * 3.3


# Radius becomes slightly thinner toward top
radius = 0.075 - 0.035 * S


stem_surface_x = center_x + radius * np.cos(T)
stem_surface_y = center_y + radius * np.sin(T)
stem_surface_z = center_z


# ============================================================
# LEAF GENERATOR
# ============================================================

def create_leaf(
    attach_index,
    side=1,
    length=0.75,
    width=0.32
):

    # Position on stem
    s = STEM_ANGLE[attach_index]

    cx = (
        0.32 * np.sin(s * np.pi * 1.3)
        + 0.10 * np.sin(s * np.pi * 4)
    )

    cy = 0.18 * np.cos(s * np.pi * 1.2)

    cz = -2.9 + s * 3.3


    u = np.linspace(0, 1, 35)
    v = np.linspace(-1, 1, 25)

    U, V = np.meshgrid(u, v, indexing="ij")


    # Leaf grows outward
    direction_x = side * np.cos(0.55)
    direction_y = side * np.sin(0.55)


    # Leaf centerline
    LX = (
        cx
        + direction_x * length * U
    )

    LY = (
        cy
        + direction_y * length * U
    )


    # Leaf rises slightly
    LZ = (
        cz
        + 0.18 * U
    )


    # Leaf width
    width_profile = (
        np.sin(np.pi * U) ** 0.7
    )

    offset = (
        V
        * width
        * width_profile
    )


    # Perpendicular vector
    PX = -direction_y
    PY = direction_x


    LX = LX + PX * offset
    LY = LY + PY * offset


    # Slightly curved leaf surface
    LZ = (
        LZ
        + 0.12
        * (1 - V ** 2)
        * np.sin(np.pi * U)
    )


    return LX, LY, LZ


# Two leaves
leaf1 = create_leaf(
    70,
    side=-1,
    length=0.9,
    width=0.30
)

leaf2 = create_leaf(
    115,
    side=1,
    length=0.75,
    width=0.28
)


# ============================================================
# FIGURE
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

ax.set_xlim(-3.8, 3.8)
ax.set_ylim(-3.8, 3.8)
ax.set_zlim(-3.3, 3.5)

ax.set_axis_off()


# ============================================================
# EASING FUNCTIONS
# ============================================================

def ease_out(t):
    return 1 - (1 - t) ** 3


def smoothstep(t):
    return t * t * (3 - 2 * t)


def ease_in_out(t):
    return (
        3 * t ** 2
        - 2 * t ** 3
    )


# ============================================================
# ANIMATION
# ============================================================

def update(frame):

    ax.clear()

    ax.set_facecolor("black")
    ax.set_axis_off()

    ax.set_xlim(-3.8, 3.8)
    ax.set_ylim(-3.8, 3.8)
    ax.set_zlim(-3.3, 3.5)


    # ========================================================
    # GLOBAL PHASES
    # ========================================================

    # Stem grows during first 100 frames
    stem_progress = np.clip(
        frame / 100,
        0,
        1
    )

    stem_progress = ease_out(
        stem_progress
    )


    # Rose begins after stem starts growing
    rose_progress = np.clip(
        (frame - 55) / 125,
        0,
        1
    )

    rose_progress = ease_out(
        rose_progress
    )


    # Leaves appear after stem has formed
    leaf_progress = np.clip(
        (frame - 90) / 80,
        0,
        1
    )

    leaf_progress = ease_out(
        leaf_progress
    )


    # ========================================================
    # STEM
    # ========================================================

    stem_count = max(
        2,
        int(
            STEM_POINTS
            * stem_progress
        )
    )

    sx = stem_surface_x[:stem_count]
    sy = stem_surface_y[:stem_count]
    sz = stem_surface_z[:stem_count]


    # ========================================================
    # WIND / STEM MOTION
    # ========================================================

    wind = (
        0.025
        * np.sin(frame * 0.035)
    )

    sx = sx + wind


    # ========================================================
    # DRAW STEM
    # ========================================================

    ax.plot_surface(
        sx,
        sy,
        sz,
        color="#173d24",
        edgecolor="#255c34",
        linewidth=0.15,
        alpha=0.95,
        antialiased=True
    )


    # ========================================================
    # LEAVES
    # ========================================================

    def draw_leaf(leaf):

        LX, LY, LZ = leaf

        reveal = (
            leaf_progress
        )

        LX = LX * reveal
        LY = LY * reveal

        # Move leaf from stem position
        # during emergence
        LZ = (
            -2.0
            + (LZ + 2.0)
            * reveal
        )

        ax.plot_surface(
            LX,
            LY,
            LZ,
            color="#176b36",
            edgecolor="#2c8f4d",
            linewidth=0.15,
            alpha=0.95,
            antialiased=True
        )


    if leaf_progress > 0:

        draw_leaf(leaf1)
        draw_leaf(leaf2)


    # ========================================================
    # ROSE BLOOM
    # ========================================================

    # Overshoot
    bloom = (
        1
        + 0.10
        * np.sin(
            rose_progress * np.pi
        )
    )


    # ========================================================
    # CENTER → OUTWARD PETALS
    # ========================================================

    reveal = np.clip(
        (
            rose_progress
            - X1
        ) * 8,
        0,
        1
    )

    reveal = smoothstep(
        reveal
    )


    # ========================================================
    # PETAL RIPPLE
    # ========================================================

    ripple_strength = (
        0.035
        * smoothstep(
            rose_progress
        )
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
    # BREATHING
    # ========================================================

    breathing = (
        1
        + 0.015
        * np.sin(
            frame * 0.08
        )
        * rose_progress
    )


    # ========================================================
    # FINAL ROSE SCALE
    # ========================================================

    final_scale = (
        rose_progress
        * bloom
        * ripple
        * breathing
        * reveal
        * SIZE
    )


    # ========================================================
    # ROSE POSITION
    # ========================================================

    # Put flower at top of stem
    flower_x = (
        ROSE_X * final_scale
        + 0.05
    )

    flower_y = (
        ROSE_Y * final_scale
    )

    flower_z = (
        ROSE_Z * final_scale
        + 0.65
    )


    # ========================================================
    # ROTATION
    # ========================================================

    rotation = (
        -55
        + frame * 0.35
    )


    ax.view_init(
        elev=17,
        azim=rotation
    )


    # ========================================================
    # DRAW ROSE
    # ========================================================

    if rose_progress > 0:

        ax.plot_surface(
            flower_x,
            flower_y,
            flower_z,

            color="#ff0b61",

            edgecolor="#ff3b7d",

            linewidth=0.20,

            antialiased=True,

            alpha=0.96
        )


    # ========================================================
    # GROUNDLESS CINEMATIC LOOK
    # ========================================================

    ax.set_box_aspect(
        [1, 1, 1]
    )


    return []


# ============================================================
# START
# ============================================================

animation = FuncAnimation(
    fig,
    update,
    frames=TOTAL_FRAMES,
    interval=FPS_INTERVAL,
    blit=False
)


plt.show()