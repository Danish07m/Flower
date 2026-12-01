import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

FRAMES = 150

def stem_points(growth):
    t = np.linspace(0, 1, 70)
    z = 3.7 * t * growth
    x = 0.06 * np.sin(2.5 * t) * growth
    y = 0.04 * np.sin(3.2 * t) * growth
    return x, y, z


def make_leaf(angle, growth, length=1.35, width=0.22):
    u = np.linspace(0, 1, 28)
    v = np.linspace(-1, 1, 13)
    U, V = np.meshgrid(u, v)

    L = length * growth
    W = width * growth * np.sin(np.pi * U) ** 0.8

    radial = 0.12 + L * U
    side = W * V

    X = radial * np.cos(angle) - side * np.sin(angle)
    Y = radial * np.sin(angle) + side * np.cos(angle)

    Z = (0.55 + 1.45 * U + 0.12 * np.sin(np.pi * U)) * growth
    Z += 0.10 * (1 - V**2) * np.sin(np.pi * U)

    return X, Y, Z


def make_petal(angle, openness, scale=1.0):
    u = np.linspace(0.015, 1, 38)
    v = np.linspace(-1, 1, 23)
    U, V = np.meshgrid(u, v)

    length = 1.30 * scale * openness

    width = 0.40 * scale * np.sin(np.pi * U) ** 0.72
    width *= (0.78 + 0.22 * U)

    radial = 0.10 + length * U
    side = width * V

    X = radial * np.cos(angle) - side * np.sin(angle)
    Y = radial * np.sin(angle) + side * np.cos(angle)

    Z = 3.72 + 0.48 * U**2
    Z += 0.17 * np.cos(V * np.pi / 2) * np.sin(np.pi * U)
    Z -= 0.24 * U * (1 - openness)

    return X, Y, Z


def add_flower(ax, openness):

    for i in range(6):
        angle = i * np.pi / 3

        X, Y, Z = make_petal(angle, openness)

        ax.plot_surface(
            X, Y, Z,
            color="#fff0f2",
            edgecolor="#f4b7c6",
            linewidth=0.22,
            antialiased=True,
            shade=True,
            alpha=0.98
        )

        # Pink spots on petals
        rng = np.random.default_rng(100 + i)

        count = 34
        u = rng.uniform(0.30, 0.91, count)
        v = rng.uniform(-0.62, 0.62, count)

        width = 0.40 * np.sin(np.pi * u) ** 0.72
        width *= (0.78 + 0.22 * u)

        radial = 0.10 + 1.30 * openness * u
        side = width * v

        xs = radial * np.cos(angle) - side * np.sin(angle)
        ys = radial * np.sin(angle) + side * np.cos(angle)

        zs = 3.72 + 0.48 * u**2
        zs += 0.17 * np.cos(v * np.pi / 2) * np.sin(np.pi * u)

        ax.scatter(
            xs, ys, zs + 0.012,
            s=5,
            c="#d85d83",
            alpha=0.8,
            depthshade=False
        )

    # Flower centre
    ax.scatter(
        [0], [0], [3.79],
        s=42,
        c="#e7a33b"
    )

    # Stamens
    for j in range(5):
        a = j * 2 * np.pi / 5

        x = 0.22 * np.cos(a)
        y = 0.22 * np.sin(a)

        ax.plot(
            [0, x], [0, y], [3.78, 4.03],
            color="#f4d17a",
            lw=1.5
        )

        ax.scatter(
            [x], [y], [4.03],
            s=13,
            c="#e8a33b"
        )


# Main animation

fig = plt.figure(figsize=(8, 9), facecolor="#03040b")

ax = fig.add_subplot(111, projection="3d")

fig.subplots_adjust(
    left=0,
    right=1,
    bottom=0,
    top=1
)


def draw(frame):

    ax.clear()

    ax.set_facecolor("#03040b")

    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-2.0, 2.0)
    ax.set_zlim(0, 4.7)

    ax.set_box_aspect((1, 1, 1.25))

    ax.view_init(
        elev=19,
        azim=-48 + frame * 0.10
    )

    ax.set_axis_off()

    t = frame / (FRAMES - 1)

    # Growth stages
    stem_growth = np.clip(t / 0.48, 0, 1)

    leaf_growth = np.clip(
        (t - 0.12) / 0.48, 0, 1
    )

    bloom = np.clip(
        (t - 0.40) / 0.52, 0.035, 1
    )

    # Stem
    sx, sy, sz = stem_points(stem_growth)

    ax.plot(
        sx, sy, sz,
        color="#39894d",
        lw=4.0,
        solid_capstyle="round"
    )

    # Leaves
    if leaf_growth > 0:

        for angle, attach in [
            (0.25, 0.25),
            (2.55, 0.43),
            (4.45, 0.60)
        ]:

            X, Y, Z = make_leaf(
                angle,
                leaf_growth
            )

            Z = Z * 0.75 + attach

            ax.plot_surface(
                X, Y, Z,
                color="#247b3e",
                edgecolor="#58a45e",
                linewidth=0.25,
                antialiased=True,
                shade=True,
                alpha=0.98
            )

    # Green sepals
    if stem_growth > 0.88:

        for i in range(6):

            a = i * np.pi / 3

            x = [0, 0.34 * np.cos(a)]
            y = [0, 0.34 * np.sin(a)]
            z = [3.67, 3.48]

            ax.plot(
                x, y, z,
                color="#3b914c",
                lw=2.0
            )

    # Blooming flower
    if t > 0.39:
        add_flower(ax, bloom)

    return []


animation = FuncAnimation(
    fig,
    draw,
    frames=FRAMES,
    interval=45,
    blit=False
)

plt.show()

























# """
# MAGIC BLOOM — animated 3D flowering plant
# Install:  pip install numpy matplotlib pillow
# Run:      python magic_bloom.py

# Set EXPORT_GIF = True to save the animation as magic_bloom.gif.
# """

# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.animation import FuncAnimation, PillowWriter

# FRAMES = 240
# FPS = 30
# EXPORT_GIF = True

# # ---------- Geometry ----------

# def rotate_xy(x, y, angle):
#     return (x*np.cos(angle) - y*np.sin(angle),
#             x*np.sin(angle) + y*np.cos(angle))


# def stem_curve(growth, z_end=6.0):
#     t = np.linspace(0, 1, 100)
#     z = z_end * t * growth
#     x = (0.10*np.sin(2.2*np.pi*t) + 0.035*np.sin(7*t)) * growth
#     y = (0.08*np.sin(1.7*np.pi*t)) * growth
#     return x, y, z


# def leaf_surface(angle, attach_z, growth, side=1, length=1.45):
#     u = np.linspace(0.01, 1, 30)
#     v = np.linspace(-1, 1, 15)
#     U, V = np.meshgrid(u, v)

#     L = length * growth
#     width = 0.24 * growth * np.sin(np.pi*U)**0.85
#     width *= (0.85 + 0.15*U)

#     radial = 0.08 + L*U
#     lateral = width*V
#     # Leaves sweep outward and slightly upward.
#     X0 = radial
#     Y0 = lateral
#     X, Y = rotate_xy(X0, Y0, angle)
#     Z = attach_z + growth*(0.42*U + 0.34*np.sin(np.pi*U))
#     Z += 0.10*(1-V**2)*np.sin(np.pi*U)
#     return X, Y, Z


# def petal_surface(angle, openness, length=1.0, width_scale=1.0):
#     u = np.linspace(0.015, 1, 28)
#     v = np.linspace(-1, 1, 19)
#     U, V = np.meshgrid(u, v)

#     L = length * openness
#     W = width_scale * 0.36*np.sin(np.pi*U)**0.78
#     W *= (0.78 + 0.22*U)
#     radial = 0.035 + L*U
#     lateral = W*V

#     X, Y = rotate_xy(radial, lateral, angle)
#     # Slightly cupped petal, lifted and curled at its tip.
#     Z = 0.13 + 0.48*U**2
#     Z += 0.16*(1-V**2)*np.sin(np.pi*U)
#     Z += 0.10*np.cos(V*np.pi/2)*np.sin(np.pi*U)
#     return X, Y, Z


# def draw_blossom(ax, center, size, bloom, rotation=0.0, seed=1):
#     cx, cy, cz = center
#     if bloom <= 0:
#         return

#     # Green sepals beneath the flower.
#     for k in range(5):
#         a = rotation + k*2*np.pi/5
#         u = np.linspace(0, 1, 18)
#         r = 0.42*size*bloom*u
#         x, y = rotate_xy(r, 0.055*np.sin(np.pi*u), a)
#         ax.plot(cx+x, cy+y, cz-0.05-0.20*u,
#                 color="#3c914b", lw=1.6, alpha=0.95)

#     # Six broad outer petals and three smaller inner petals.
#     for k in range(6):
#         a = rotation + k*np.pi/3
#         X, Y, Z = petal_surface(a, bloom, length=1.02*size)
#         ax.plot_surface(
#             cx+X, cy+Y, cz+Z*size,
#             color="#fff1f3", edgecolor="#e9a7b9",
#             linewidth=0.22, antialiased=True, shade=True,
#             alpha=0.99
#         )

#         # Pink freckles near the throat of each petal.
#         rng = np.random.default_rng(seed*100+k)
#         uu = rng.uniform(0.20, 0.66, 18)
#         vv = rng.uniform(-0.58, 0.58, 18)
#         ww = 0.36*np.sin(np.pi*uu)**0.78*(0.78+0.22*uu)
#         rr = 0.035 + 1.02*size*bloom*uu
#         lx, ly = rotate_xy(rr, ww*vv, a)
#         lz = 0.13 + 0.48*uu**2 + 0.16*(1-vv**2)*np.sin(np.pi*uu)
#         ax.scatter(cx+lx, cy+ly, cz+lz*size+0.012,
#                    s=5, c="#d45a83", alpha=0.9, depthshade=False)

#     for k in range(3):
#         a = rotation + np.pi/6 + k*2*np.pi/3
#         X, Y, Z = petal_surface(a, bloom, length=0.72*size, width_scale=0.78)
#         ax.plot_surface(
#             cx+X, cy+Y, cz+Z*size+0.025,
#             color="#fff8f7", edgecolor="#f0c0ca",
#             linewidth=0.15, antialiased=True, shade=True,
#             alpha=0.98
#         )

#     # Golden centre and curved stamens.
#     ax.scatter([cx], [cy], [cz+0.18*size], s=35, c="#e8a33c", depthshade=True)
#     for k in range(5):
#         a = rotation + k*2*np.pi/5
#         ex = cx + 0.18*size*np.cos(a)
#         ey = cy + 0.18*size*np.sin(a)
#         ez = cz + 0.42*size
#         ax.plot([cx, ex], [cy, ey],
#                 [cz+0.15*size, ez], color="#f2cf79", lw=1.25)
#         ax.scatter([ex], [ey], [ez], s=10, c="#e6a03b")


# def draw_bud(ax, center, scale, openness, angle):
#     x, y, z = center
#     # Tapered closed bud, which shrinks away as the flower opens.
#     u = np.linspace(0, 1, 18)
#     v = np.linspace(0, 2*np.pi, 24)
#     U, V = np.meshgrid(u, v)
#     radius = scale*(0.10 + 0.23*np.sin(np.pi*U))*(1-openness*0.88)
#     X0 = radius*np.cos(V)
#     Y0 = radius*np.sin(V)
#     X, Y = rotate_xy(X0, Y0, angle)
#     Z = z + scale*(0.15 + 0.75*U)
#     ax.plot_surface(x+X, y+Y, Z, color="#d7a0a8",
#                     edgecolor="#6e9a59", linewidth=0.15,
#                     shade=True, alpha=max(0.05, 1-openness))


# # ---------- Scene ----------

# fig = plt.figure(figsize=(7, 9), dpi=100, facecolor="#02030a")
# ax = fig.add_subplot(111, projection="3d")
# fig.subplots_adjust(0, 0, 1, 1)

# # Create the star field once so it stays stable between frames.
# _star_rng = np.random.default_rng(77)
# STAR_X = _star_rng.uniform(-1.8, 1.8, 38)
# STAR_Y = _star_rng.uniform(-1.5, 1.5, 38)
# STAR_Z = _star_rng.uniform(0.2, 6.7, 38)
# STAR_PHASE = np.arange(38, dtype=float)

# # Blossoms are placed at different heights like a flowering lily stem.
# FLOWERS = [
#     # x, y, z, size, bloom_start, bloom_duration, rotation
#     (0.00, 0.00, 5.75, 1.00, 0.43, 0.39, 0.10),
#     (-0.63, 0.02, 4.55, 0.72, 0.57, 0.34, 0.65),
#     (0.61, -0.04, 3.55, 0.66, 0.68, 0.30, 1.25),
# ]

# def smoothstep(x):
#     x = np.clip(x, 0, 1)
#     return x*x*(3-2*x)


# def draw(frame):
#     ax.clear()
#     ax.set_facecolor("#02030a")
#     ax.set_xlim(-2.25, 2.25)
#     ax.set_ylim(-1.9, 1.9)
#     ax.set_zlim(0, 7.0)
#     ax.set_box_aspect((1, 1, 1.55))
#     phase = frame / (FRAMES - 1)
#     # Gentle, continuous camera drift (no sudden camera jumps).
#     ax.view_init(elev=17 + 0.7*np.sin(2*np.pi*phase),
#                  azim=-48 + 2.2*np.sin(2*np.pi*phase))
#     ax.set_axis_off()

#     t = phase
#     stem_growth = smoothstep(t/0.58)

#     # A faint halo of tiny drifting lights.
#     twinkle = 0.4 + 0.6*(0.5+0.5*np.sin(2*np.pi*phase*2 + STAR_PHASE))
#     ax.scatter(STAR_X, STAR_Y, STAR_Z, s=2+4*twinkle,
#                c="#a8b9e8", alpha=0.30, depthshade=False)

#     # Stem grows from the bottom upward.
#     sx, sy, sz = stem_curve(stem_growth, 6.0)
#     ax.plot(sx, sy, sz, color="#36834a", lw=3.2,
#             solid_capstyle="round")

#     # Leaves emerge in sequence along the stem.
#     leaf_specs = [
#         (0.18, 0.35,  2.8, 1.45),
#         (0.31, 1.15, -0.5, 1.55),
#         (0.44, 2.00,  2.5, 1.35),
#         (0.56, 2.80, -0.6, 1.40),
#         (0.68, 3.65,  2.7, 1.20),
#         (0.78, 4.35, -0.4, 1.05),
#     ]
#     for idx, (start, attach, angle, length) in enumerate(leaf_specs):
#         g = smoothstep((t-start)/0.24)
#         if g > 0.01:
#             X, Y, Z = leaf_surface(angle, attach, g, length=length)
#             ax.plot_surface(X, Y, Z, color="#23753c",
#                             edgecolor="#64a967", linewidth=0.22,
#                             antialiased=True, shade=True, alpha=0.98)
#             # Central leaf vein.
#             uu = np.linspace(0, 1, 30)
#             rr = 0.08 + length*g*uu
#             vx, vy = rotate_xy(rr, np.zeros_like(rr), angle)
#             vz = attach + g*(0.42*uu + 0.34*np.sin(np.pi*uu)) + 0.012
#             ax.plot(vx, vy, vz, color="#8fbd75", lw=0.65, alpha=0.85)

#     # Flowers and buds open one after another.
#     for idx, (x, y, z, size, start, duration, rot) in enumerate(FLOWERS):
#         bloom = smoothstep((t-start)/duration)
#         # Short branch from main stem to side flowers.
#         if idx > 0:
#             branch_g = smoothstep((t-(start-0.12))/0.20)
#             bx = np.linspace(0, x, 25)
#             by = np.linspace(0, y, 25)
#             bz = np.linspace(z-0.25, z, 25)
#             ax.plot(bx*branch_g, by*branch_g, bz,
#                     color="#39884a", lw=2.0, alpha=branch_g)
#         draw_bud(ax, (x, y, z), size, bloom, rot)
#         if bloom > 0.025:
#             draw_blossom(ax, (x, y, z), size, bloom, rot, seed=idx+3)

#     # Small glowing ground point.
#     ax.scatter([0], [0], [0.04], s=22, c="#72a66c", alpha=0.8)
#     return []


# ani = FuncAnimation(
#     fig, draw, frames=FRAMES, interval=1000/FPS,
#     blit=False, repeat=True, cache_frame_data=False
# )

# if EXPORT_GIF:
#     print("Rendering smooth 30 FPS GIF... this may take a little while.")
#     ani.save("magic_bloom.gif", writer=PillowWriter(fps=FPS), dpi=100)

# plt.show()