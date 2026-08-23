import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


# ============================================================
# SETTINGS
# ============================================================

SIZE = 2.7

TOTAL_FRAMES = 420
INTERVAL = 30

N_THETA = 220
N_X = 90


# ============================================================
# EASING
# ============================================================

def smoothstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = np.clip(t, 0, 1)
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


# ============================================================
# MATHEMATICAL ROSE
# ============================================================

theta = np.linspace(
    -(20 / 9) * np.pi,
    15 * np.pi,
    N_THETA
)

x = np.linspace(0, 1, N_X)

THETA, X1 = np.meshgrid(
    theta,
    x,
    indexing="ij"
)


def square(a):
    return a * a


def mod2(a, b):
    c = np.mod(a, b)
    return np.where(c > 0, c, c + b)


# ------------------------------------------------------------
# φ(θ)
# ------------------------------------------------------------

phi = (
    np.pi / 2
) * np.exp(
    -THETA / (8 * np.pi)
)


# ------------------------------------------------------------
# Inner deformation
# ------------------------------------------------------------

y1 = (
    1.9565284531299512
    * square(X1)
    * square(
        1.2768869870150188 * X1 - 1
    )
    * np.sin(phi)
)


# ------------------------------------------------------------
# Petal profile
# ------------------------------------------------------------

X = 1 - (
    square(
        1.25
        * square(
            1
            - mod2(
                3.6 * THETA,
                2 * np.pi
            ) / np.pi
        )
        - 0.25
    )
    / 2
)


# ------------------------------------------------------------
# Radius
# ------------------------------------------------------------

r = X * (
    X1 * np.sin(phi)
    + y1 * np.cos(phi)
)


# ------------------------------------------------------------
# Base coordinates
# ------------------------------------------------------------

ROSE_X = r * np.cos(THETA)
ROSE_Y = r * np.sin(THETA)

ROSE_Z = X * (
    X1 * np.cos(phi)
    - y1 * np.sin(phi)
)


# ============================================================
# STEM
# ============================================================

STEM_POINTS = 180
STEM_SIDES = 18

s = np.linspace(0, 1, STEM_POINTS)

# Curved centerline
stem_center_x = (
    0.28 * np.sin(s * np.pi * 1.15)
    + 0.08 * np.sin(s * np.pi * 3.5)
)

stem_center_y = (
    0.16 * np.cos(s * np.pi * 1.2)
)

stem_center_z = (
    -3.1 + 3.15 * s
)


# ------------------------------------------------------------
# Tangent
# ------------------------------------------------------------

dx = np.gradient(stem_center_x)
dy = np.gradient(stem_center_y)
dz = np.gradient(stem_center_z)

length = np.sqrt(
    dx * dx +
    dy * dy +
    dz * dz
)

dx /= length
dy /= length
dz /= length


# ------------------------------------------------------------
# Build tube
# ------------------------------------------------------------

tube_angle = np.linspace(
    0,
    2 * np.pi,
    STEM_SIDES
)

stem_X = np.zeros(
    (STEM_POINTS, STEM_SIDES)
)

stem_Y = np.zeros(
    (STEM_POINTS, STEM_SIDES)
)

stem_Z = np.zeros(
    (STEM_POINTS, STEM_SIDES)
)


for i in range(STEM_POINTS):

    # Taper
    radius = (
        0.115
        - 0.060 * s[i]
    )

    # Approximate perpendicular frame
    nx = -dy[i]
    ny = dx[i]
    nz = 0

    bx = (
        dy[i] * nz
        - dz[i] * ny
    )

    by = (
        dz[i] * nx
        - dx[i] * nz
    )

    bz = (
        dx[i] * ny
        - dy[i] * nx
    )

    norm = np.sqrt(
        bx * bx +
        by * by +
        bz * bz
    )

    if norm > 0:
        bx /= norm
        by /= norm
        bz /= norm

    for j, a in enumerate(tube_angle):

        ca = np.cos(a)
        sa = np.sin(a)

        stem_X[i, j] = (
            stem_center_x[i]
            + radius * (
                nx * ca +
                bx * sa
            )
        )

        stem_Y[i, j] = (
            stem_center_y[i]
            + radius * (
                ny * ca +
                by * sa
            )
        )

        stem_Z[i, j] = (
            stem_center_z[i]
            + radius * (
                nz * ca +
                bz * sa
            )
        )


# ============================================================
# LEAF GENERATOR
# ============================================================

def make_leaf(
    stem_index,
    side,
    length,
    width
):

    # Attachment point
    cx = stem_center_x[stem_index]
    cy = stem_center_y[stem_index]
    cz = stem_center_z[stem_index]

    u = np.linspace(
        0,
        1,
        50
    )

    v = np.linspace(
        -1,
        1,
        25
    )

    U, V = np.meshgrid(
        u,
        v,
        indexing="ij"
    )

    # Direction
    angle = (
        side * 0.72
    )

    direction_x = np.cos(angle)
    direction_y = np.sin(angle)

    perpendicular_x = -direction_y
    perpendicular_y = direction_x

    # Leaf length
    centerline = (
        length * U
    )

    # Leaf width
    profile = (
        np.sin(
            np.pi * U
        ) ** 0.75
    )

    width_offset = (
        V
        * width
        * profile
    )

    LX = (
        cx
        + direction_x * centerline
        + perpendicular_x * width_offset
    )

    LY = (
        cy
        + direction_y * centerline
        + perpendicular_y * width_offset
    )

    # Pointed / curved leaf
    LZ = (
        cz
        + 0.12 * U
        + 0.18
        * profile
        * (1 - V ** 2)
    )

    return (
        LX,
        LY,
        LZ,
        cx,
        cy,
        cz
    )


leaf1 = make_leaf(
    72,
    -1,
    0.95,
    0.30
)

leaf2 = make_leaf(
    112,
    1,
    0.85,
    0.28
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


# ============================================================
# DRAW LEAF
# ============================================================

def draw_leaf(
    leaf,
    progress
):

    LX, LY, LZ, cx, cy, cz = leaf

    p = smoothstep(
        progress
    )

    # Grow from attachment point
    LX = (
        cx
        + (LX - cx) * p
    )

    LY = (
        cy
        + (LY - cy) * p
    )

    LZ = (
        cz
        + (LZ - cz) * p
    )

    ax.plot_surface(
        LX,
        LY,
        LZ,

        color="#176b35",

        edgecolor="#2d8b4d",

        linewidth=0.15,

        antialiased=True,

        alpha=0.95
    )


# ============================================================
# ANIMATION
# ============================================================

def update(frame):

    ax.clear()

    ax.set_facecolor(
        "black"
    )

    ax.set_axis_off()

    # Camera range
    ax.set_xlim(
        -3.8,
        3.8
    )

    ax.set_ylim(
        -3.8,
        3.8
    )

    ax.set_zlim(
        -3.3,
        3.8
    )

    ax.set_box_aspect(
        [1, 1, 1]
    )


    # ========================================================
    # PHASE 1 — STEM
    # ========================================================

    stem_progress = np.clip(
        frame / 110,
        0,
        1
    )

    stem_progress = ease_out(
        stem_progress
    )

    stem_count = max(
        3,
        int(
            STEM_POINTS
            * stem_progress
        )
    )


    # Wind
    wind = (
        0.025
        * np.sin(
            frame * 0.035
        )
    )


    sx = (
        stem_X[:stem_count]
        + wind
    )

    sy = stem_Y[
        :stem_count
    ]

    sz = stem_Z[
        :stem_count
    ]


    ax.plot_surface(
        sx,
        sy,
        sz,

        color="#164c2b",

        edgecolor="#28763f",

        linewidth=0.12,

        antialiased=True,

        alpha=0.98
    )


    # ========================================================
    # PHASE 2 — LEAVES
    # ========================================================

    leaf_progress = np.clip(
        (frame - 65) / 90,
        0,
        1
    )

    if leaf_progress > 0:

        draw_leaf(
            leaf1,
            leaf_progress
        )

        draw_leaf(
            leaf2,
            leaf_progress
        )


    # ========================================================
    # PHASE 3 — ROSE START
    # ========================================================

    rose_progress = np.clip(
        (frame - 80) / 150,
        0,
        1
    )

    rose_progress = ease_out(
        rose_progress
    )


    # ========================================================
    # PETAL OPENING
    # ========================================================

    opening = smoothstep(
        rose_progress
    )


    # Closed → open
    #
    # Initially petals are compressed.
    # Gradually they spread outward.

    radial_open = (
        0.20
        + 0.80 * opening
    )

    vertical_open = (
        0.38
        + 0.62 * opening
    )


    # ========================================================
    # CENTER → OUTER PETAL REVEAL
    # ========================================================

    reveal = np.clip(
        (
            rose_progress
            - X1
        ) * 7,
        0,
        1
    )

    reveal = smoothstep(
        reveal
    )


    # ========================================================
    # BLOOM OVERSHOOT
    # ========================================================

    bloom = (
        1
        + 0.09
        * np.sin(
            rose_progress
            * np.pi
        )
    )


    # ========================================================
    # PETAL RIPPLE
    # ========================================================

    ripple_strength = (
        0.035
        * opening
    )

    ripple = (
        1
        + ripple_strength
        * np.sin(
            3.6 * THETA
            - frame * 0.085
        )
    )


    # ========================================================
    # BREATHING
    # ========================================================

    breathing = (
        1
        + 0.015
        * np.sin(
            frame * 0.075
        )
        * opening
    )


    # ========================================================
    # FINAL SCALE
    # ========================================================

    final_scale = (
        SIZE
        * rose_progress
        * bloom
        * ripple
        * breathing
        * reveal
    )


    # ========================================================
    # PETAL OPENING TRANSFORMATION
    # ========================================================

    flower_x = (
        ROSE_X
        * final_scale
        * radial_open
    )

    flower_y = (
        ROSE_Y
        * final_scale
        * radial_open
    )

    flower_z = (
        ROSE_Z
        * final_scale
        * vertical_open
    )


    # ========================================================
    # FLOWER POSITION
    # ========================================================

    flower_z += 0.35


    # ========================================================
    # ROTATION
    # ========================================================

    rotation = (
        -55
        + frame * 0.32
    )


    # Slight camera movement
    camera_elevation = (
        17
        + 2
        * np.sin(
            frame * 0.012
        )
    )

    ax.view_init(
        elev=camera_elevation,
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

            color="#f30b5f",

            edgecolor="#ff3b79",

            linewidth=0.18,

            rstride=3,
            cstride=3,

            antialiased=True,

            alpha=0.97
        )


    return []


# ============================================================
# RUN
# ============================================================

animation = FuncAnimation(

    fig,

    update,

    frames=TOTAL_FRAMES,

    interval=INTERVAL,

    blit=False
)


plt.show()