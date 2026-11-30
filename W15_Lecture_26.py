import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS101 · Lecture 26 · Gauss' theorem", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import math
    import sys

    import marimo as mo
    import numpy as np
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, math, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(26, "Gauss' theorem")
    return


@app.cell(hide_code=True)
def _(Figure, lk, math, np):
    # Helpers of this lecture: 2D sketches (bare axes, names beside points)

    def drawing(xlim, ylim, width):
        """A figure with one bare axis (no frame) filling it, its height set by the ranges."""
        fig = Figure(figsize=(width, width * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0])))
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        return fig, ax

    def beside(ax, at, angle, text, color, w, h, gap=4, fontsize=13):
        """Name centred beside the point `at`, in the direction `angle` (degrees), far enough for a
        w x h box (points) to clear it."""
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        d = w / 2 * abs(c) + h / 2 * abs(s) + gap
        ax.annotate(text, at, textcoords="offset points", xytext=(d * c, d * s), ha="center", va="center", color=color, fontsize=fontsize, zorder=8)

    def plane(xlim, ylim, width, names=("$x$", "$y$"), fontsize=13):
        """A drawing of a coordinate plane: the two axes as arrows, named at their tips."""
        fig, ax = drawing(xlim, ylim, width)
        lk.arrow(ax, (xlim[0] + 0.1, 0), (xlim[1] - 0.3, 0), "black", lw=0.9)
        lk.arrow(ax, (0, ylim[0] + 0.1), (0, ylim[1] - 0.3), "black", lw=0.9)
        beside(ax, (xlim[1] - 0.3, 0), 0, names[0], "black", 10, 12, fontsize=fontsize)
        beside(ax, (0, ylim[1] - 0.3), 90, names[1], "black", 10, 12, fontsize=fontsize)
        return fig, ax

    return beside, drawing, plane


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"""
        For a $z$-simple region

        $$
        W = \lbrace (x, y, z) \mid (x, y) \in D, \ \eta_1(x, y) \leqslant z \leqslant \eta_2(x, y) \rbrace,
        $$

        $$
        \iiint_W f \, dV = \iint_D \left( \int_{\eta_1(x, y)}^{\eta_2(x, y)} f(x, y, z) \, dz \right) dxdy.
        $$
        """,
        title="Last time",
        topic=r"Triple integrals over regions in $\mathbb{R}^3$",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("MT 5.5, 8.4")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: triple integral examples
    # section
    lk.section("Triple integral examples")
    return


@app.cell(hide_code=True)
def _(beside, lk, np, plane):
    # module: triple integral examples
    # example: cylinder
    _a = np.linspace(0, 2 * np.pi, 200)
    _fd, _ad = plane((-2.9, 3.3), (-2.9, 3.3), 2.7, fontsize=15)
    _ad.fill(2 * np.cos(_a), 2 * np.sin(_a), color="#f7e3e3", lw=0, zorder=0)
    _ad.plot(2 * np.cos(_a), 2 * np.sin(_a), color=lk.RED, lw=1.8)
    _r0, _th0 = 1.45, 0.72
    _px, _py = _r0 * np.cos(_th0), _r0 * np.sin(_th0)
    _ad.plot([0, _px], [0, _py], color=lk.GREEN, lw=1.6)
    _ad.plot([_px, _px], [0, _py], color=lk.GREEN, lw=1.1, ls="--")
    _ad.plot([0, _px], [_py, _py], color=lk.GREEN, lw=1.1, ls="--")
    _arc = np.linspace(0, _th0, 30)
    _ad.plot(0.55 * np.cos(_arc), 0.55 * np.sin(_arc), color=lk.GREEN, lw=1.2)
    _ad.text(0.82 * np.cos(_th0 / 2), 0.82 * np.sin(_th0 / 2), r"$\theta$", color=lk.GREEN, fontsize=13, ha="center", va="center")
    beside(_ad, (_px, 0), -90, "$x$", lk.GREEN, 12, 12, gap=3, fontsize=13)
    beside(_ad, (0, _py), 180, "$y$", lk.GREEN, 12, 12, gap=3, fontsize=13)
    beside(_ad, (2, 0), -55, "$2$", lk.RED, 12, 14, gap=3, fontsize=13)
    beside(_ad, (-2, 0), -125, "$-2$", lk.RED, 22, 14, gap=3, fontsize=13)
    beside(_ad, (0, 2), 35, "$2$", lk.RED, 12, 14, gap=3, fontsize=13)
    beside(_ad, (0, -2), -35, "$-2$", lk.RED, 22, 14, gap=3, fontsize=13)
    _ad.text(-2.2, 2.2, "$D$", color=lk.RED, fontsize=15, ha="center", va="center")

    _z, _q = np.meshgrid(np.linspace(-2, 2, 13), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _rr, _qq = np.meshgrid(np.linspace(0, 2, 7), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _c = np.linspace(0, 2 * np.pi, 160)
    _fig3 = lk.turntable(
        32,
        18,
        "the solid cylinder x^2 + y^2 <= 4, -2 <= z <= 2",
        [
            lk.panel(
                1.0,
                surfaces=[
                    lk.sheet(2 * np.cos(_q), 2 * np.sin(_q), _z, alpha=0.22, tone=lk.RED),
                    lk.sheet(_rr * np.cos(_qq), _rr * np.sin(_qq), np.full_like(_rr, 2.0), alpha=0.28, tone=lk.RED),
                    lk.sheet(_rr * np.cos(_qq), _rr * np.sin(_qq), np.full_like(_rr, -2.0), alpha=0.28, tone=lk.RED),
                ],
                lines=[
                    (2 * np.cos(_c), 2 * np.sin(_c), np.full_like(_c, 2.0), lk.RED, 1.8),
                    (2 * np.cos(_c), 2 * np.sin(_c), np.full_like(_c, -2.0), lk.RED, 1.8),
                    (2 * np.cos(_c), 2 * np.sin(_c), 0 * _c, lk.RED, 1.0, [4, 3]),
                ],
                axes=[((0, 0, 0), (3.0, 0, 0), "x", -150), ((0, 0, 0), (0, 3.0, 0), "y", -20), ((0, 0, 0), (0, 0, 2.9), "z", 90)],
                texts=[
                    ((0, 0, 2.0), "2", lk.RED, 30, 8),
                    ((0, 0, -2.0), "-2", lk.RED, 180, 10),
                    ((0, 2.0, 0), "2", lk.RED, -70, 8),
                    ((2.0, 0, 0), "2", lk.RED, -150, 8),
                ],
                box=((-2.3, 2.3), (-2.3, 2.3), (-2.3, 2.5)),
            )
        ],
        height=290,
        width=330,
        key="L26-cylinder",
    )
    lk.example(
        [
            r"""
            $W = \lbrace (x, y, z) \mid x^2 + y^2 \leqslant 4, \ -2 \leqslant z \leqslant 2 \rbrace$, &nbsp; $f(x, y, z) = x^2 + y^2 + 2z$.

            $$
            \begin{aligned}
            \iiint_W f \, dV &= \iint_D \left( \int_{-2}^2 (x^2 + y^2 + 2z) \, dz \right) dxdy \\
            &= \iint_D 4(x^2 + y^2) \, dxdy = \int_0^{2\pi} \left( \int_0^2 4r^2 \cdot r \, dr \right) d\theta \\
            &= 2\pi \cdot 4 \cdot \frac{2^4}{4} = 32\pi.
            \end{aligned}
            $$
            """,
            lk.side(_fd, _fig3),
        ],
        label="ex-cylinder-triple",
    )
    return


@app.cell(hide_code=True)
def _(beside, lk, np, plane):
    # module: triple integral examples
    # example: paraboloid bowl
    _a = np.linspace(0, 2 * np.pi, 200)
    _z0 = 0.42
    _rz = np.sqrt(_z0)
    _fd, _ad = plane((-1.45, 1.65), (-1.45, 1.65), 2.7, fontsize=15)
    _ad.fill(np.cos(_a), np.sin(_a), color="#f7e3e3", lw=0, zorder=0)
    _ad.plot(np.cos(_a), np.sin(_a), color=lk.RED, lw=1.8)
    _ad.fill(_rz * np.cos(_a), _rz * np.sin(_a), color="#e2f2e4", lw=0, zorder=1)
    _ad.plot(_rz * np.cos(_a), _rz * np.sin(_a), color=lk.GREEN, lw=1.6, zorder=2)
    _ad.plot([0, _rz * np.cos(0.75)], [0, _rz * np.sin(0.75)], color=lk.GREEN, lw=1.3, zorder=3)
    beside(_ad, (1.0, 0), -55, "$1$", lk.RED, 12, 12, gap=3, fontsize=13)
    beside(_ad, (-1.0, 0), -125, "$-1$", lk.RED, 22, 12, gap=3, fontsize=13)
    beside(_ad, (0, 1.0), 35, "$1$", lk.RED, 12, 12, gap=3, fontsize=13)
    beside(_ad, (0, -1.0), -35, "$-1$", lk.RED, 22, 12, gap=3, fontsize=13)
    _ad.text(0.42 * _rz, 0.72 * _rz, r"$\sqrt{z}$", color=lk.GREEN, fontsize=11, ha="center", va="center", zorder=4)
    _ad.text(-1.12, 1.12, "$D$", color=lk.RED, fontsize=14, ha="center", va="center")
    _ad.text(-0.28, -0.28, "$D_z$", color=lk.GREEN, fontsize=13, ha="center", va="center")

    _rr, _qq = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _rs, _qs = np.meshgrid(np.linspace(0, _rz, 7), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _c = np.linspace(0, 2 * np.pi, 160)
    _fig3 = lk.turntable(
        30,
        20,
        "the paraboloid region x^2 + y^2 <= z <= 1 with a horizontal disk slice D_z at height z",
        [
            lk.panel(
                1.0,
                surfaces=[
                    lk.sheet(_rr * np.cos(_qq), _rr * np.sin(_qq), _rr**2, alpha=0.35),
                    lk.sheet(_rs * np.cos(_qs), _rs * np.sin(_qs), np.full_like(_rs, _z0), alpha=0.55, tone=lk.GREEN),
                ],
                lines=[
                    (np.cos(_c), np.sin(_c), np.ones_like(_c), lk.BLUE, 1.8),
                    (_rz * np.cos(_c), _rz * np.sin(_c), np.full_like(_c, _z0), lk.GREEN, 1.8),
                ],
                axes=[((0, 0, 0), (1.45, 0, 0), "x", -150), ((0, 0, 0), (0, 1.45, 0), "y", -20), ((0, 0, 0), (0, 0, 1.45), "z", 90)],
                texts=[
                    ((0, 0, 1.0), "1", lk.BLUE, 150, 8),
                    ((0, 0, _z0), "z", lk.RED, 160, 8),
                    ((0, _rz, _z0), "D_z", lk.GREEN, 20, 10),
                ],
                box=((-1.2, 1.2), (-1.2, 1.2), (0.0, 1.3)),
            )
        ],
        height=290,
        width=330,
        key="L26-paraboloid",
    )
    lk.example(
        [
            r"""
            $W = \lbrace (x, y, z) \mid x^2 + y^2 \leqslant z \leqslant 1 \rbrace$, &nbsp; $f(x, y, z) = e^{z^2}$.

            Treating $W$ as $z$-simple over $D = \lbrace (x, y) \mid x^2 + y^2 \leqslant 1 \rbrace$ gives

            $$
            \iiint_W e^{z^2} \, dV = \iint_D \Big( \int_{x^2 + y^2}^1 \;\underbrace{e^{z^2}}_{\substack{\text{no elementary}\\\text{antiderivative}}}\,dz \Big) dxdy.
            $$

            Instead, slice horizontally at height $z \in [0, 1]$, where $D_z = \lbrace (x, y) \mid x^2 + y^2 \leqslant z \rbrace$ is $y$-simple:

            $$
            \begin{aligned}
            \iiint_W e^{z^2} \, dV &= \int_0^1 \left( \iint_{D_z} e^{z^2} \, dxdy \right) dz \\
            &= \int_0^1 \left[ \int_{-\sqrt{z}}^{\sqrt{z}} \left( \int_{-\sqrt{z - x^2}}^{\sqrt{z - x^2}} e^{z^2} \, dy \right) dx \right] dz \\
            &= \int_0^1 \left[ \int_0^{2\pi} \left( \int_0^{\sqrt{z}} e^{z^2} \, r \, dr \right) d\theta \right] dz = \int_0^1 2\pi \, \frac{(\sqrt{z})^2}{2} \, e^{z^2} \, dz \\
            &= \pi \int_0^1 z e^{z^2} \, dz = \frac{\pi}{2}(e - 1).
            \end{aligned}
            $$
            """,
            lk.side(_fd, _fig3),
        ],
        label="ex-paraboloid-triple",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: green normal form
    # section
    lk.section("Flux across a plane curve and Green's theorem")
    return


@app.cell(hide_code=True)
def _(beside, drawing, lk, np):
    # module: green normal form
    # prose: tangential vs normal component along a curve
    _fig, _ax = drawing((-0.3, 4.4), (-0.4, 2.7), 3.4)
    _t = np.linspace(0.2, 3.9, 200)
    _y = 0.75 + 0.35 * np.sin(1.45 * (_t - 0.5)) + 0.16 * (_t - 0.5)
    _ax.plot(_t, _y, color="black", lw=1.8)
    _t0 = 1.45
    _y0 = 0.75 + 0.35 * np.sin(1.45 * (_t0 - 0.5)) + 0.16 * (_t0 - 0.5)
    _dy0 = 0.35 * 1.45 * np.cos(1.45 * (_t0 - 0.5)) + 0.16
    _u = np.array([1.0, _dy0])
    _u = _u / np.linalg.norm(_u)
    _n = np.array([-_u[1], _u[0]])
    _p = np.array([_t0, _y0])
    _ft, _fn = 0.85, 1.25
    _F = _ft * _u + _fn * _n
    _g = 1.35 * _u
    _ax.plot(*_p, "o", color="black", ms=4.5, zorder=6)
    lk.arrow(_ax, _p, _p + _g, lk.RED, lw=1.8)
    lk.arrow(_ax, _p, _p + _F, lk.BLUE, lw=1.8)
    lk.arrow(_ax, _p, _p + _ft * _u, lk.GREEN, lw=2.0)
    lk.arrow(_ax, _p, _p + _fn * _n, lk.GREEN, lw=2.0)
    _ax.plot([_p[0] + _ft * _u[0], _p[0] + _F[0]], [_p[1] + _ft * _u[1], _p[1] + _F[1]], color=lk.BLUE, lw=1.1, ls="--")
    _ax.plot([_p[0] + _fn * _n[0], _p[0] + _F[0]], [_p[1] + _fn * _n[1], _p[1] + _F[1]], color=lk.BLUE, lw=1.1, ls="--")
    beside(_ax, _p, -100, r"$\gamma(t)$", lk.RED, 28, 14, gap=6, fontsize=12.5)
    beside(_ax, _p + _g, 15, r"$\gamma'(t)$", lk.RED, 28, 14, gap=5, fontsize=12.5)
    beside(_ax, _p + _F, 45, r"$\vec{F}(\gamma(t))$", lk.BLUE, 48, 16, gap=5, fontsize=12.5)
    beside(_ax, _p + 0.65 * _fn * _n, 160, "normal", lk.GREEN, 42, 14, gap=6, fontsize=12)
    beside(_ax, _p + 0.72 * _ft * _u, -65, "tangent", lk.GREEN, 44, 14, gap=8, fontsize=12)

    lk.prose(
        r"""
        Today: **Gauss' theorem** relates triple integrals over regions to surface integrals over boundaries.

        Recall **Green's theorem** in $\mathbb{R}^2$: for $\vec{C} = \mathrm{Bd}(D)$ with $D \subseteq \mathbb{R}^2$ simple and $\vec{F} = \begin{bmatrix} P \\ Q \end{bmatrix}$,

        $$
        \int_{\vec{C}} \vec{F} \cdot d\vec{s} = \iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dxdy.
        $$

        Writing the integrand in terms of the unit tangent $\vec{u}(t) = \dfrac{\gamma'(t)}{\lVert \gamma'(t) \rVert}$ of $\vec{C}$ at $\gamma(t)$,

        $$
        \vec{F}(\gamma(t)) \cdot \gamma'(t) \, dt = \underbrace{\vec{F}(\gamma(t)) \cdot \frac{\gamma'(t)}{\lVert \gamma'(t) \rVert}}_{\substack{\text{component of } \vec{F} \\ \text{tangent to } \vec{C} \text{ at } \gamma(t)}} \lVert \gamma'(t) \rVert \, dt.
        $$

        $\Longrightarrow$ &nbsp; the line integral of $\vec{F}$ along $\vec{C}$ is the integral of its tangential component:

        $$
        \int_{\vec{C}} \vec{F} \cdot d\vec{s} = \int_C \vec{F} \cdot \vec{u} \, ds.
        $$
        """,
        lk.figure(_fig),
        r"""
        Can we integrate the **normal** component of $\vec{F}$ across $\vec{C}$?

        Let $\gamma(t) = \begin{bmatrix} x(t) \\ y(t) \end{bmatrix}$ be a parameterization of $\vec{C}$ compatible with its orientation. Then

        $$
        \begin{aligned}
        \vec{u}(t) &= \frac{1}{\lVert \gamma'(t) \rVert} \begin{bmatrix} x'(t) \\ y'(t) \end{bmatrix} && \text{(unit tangent at } \gamma(t)\text{)}, \\[6pt]
        \vec{n}(t) &= \frac{1}{\lVert \gamma'(t) \rVert} \begin{bmatrix} y'(t) \\ -x'(t) \end{bmatrix} && \text{(outward unit normal at } \gamma(t)\text{)}.
        \end{aligned}
        $$
        """,
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: green normal form
    # definition: flux across a plane curve
    lk.definition(
        r"""
        The **flux** of $\vec{F}$ across $\vec{C} = \mathrm{Bd}(D)$ is

        $$
        \int_C \vec{F} \cdot \vec{n} \, ds,
        $$

        where $\vec{n}$ is the unit normal pointing away from $D$.
        """,
        label="def-flux-2d",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: green normal form
    # theorem: tangential and normal forms of Green's theorem
    lk.theorem(
        r"""
        Let $\vec{C} = \mathrm{Bd}(D)$ for a simple region $D \subseteq \mathbb{R}^2$, and $\vec{F} = \begin{bmatrix} P \\ Q \end{bmatrix}$.

        - **Tangential form of Green:**

        $$
        \underbrace{\int_{\vec{C}} \vec{F} \cdot d\vec{s} = \int_C \vec{F} \cdot \vec{u} \, ds}_{\text{line integral}} = \underbrace{\iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dxdy}_{\text{double integral of scalar curl}}.
        $$

        - **Normal form of Green:**

        $$
        \underbrace{\int_C \vec{F} \cdot \vec{n} \, ds}_{\text{flux}} = \underbrace{\iint_D \left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \right) dxdy = \iint_D (\vec{\nabla} \cdot \vec{F}) \, dxdy}_{\text{double integral of the divergence}}.
        $$
        """,
        title="Green's Theorem (Tangential and Normal Forms)",
        label="thm-green-forms",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: green normal form
    # proof of normal form
    lk.proof(
        r"""
        $$
        \begin{aligned}
        \int_C \vec{F} \cdot \vec{n} \, ds &= \int_I \vec{F}(\gamma(t)) \cdot \vec{n}(t) \, \lVert \gamma'(t) \rVert \, dt \\[4pt]
        &= \int_I \begin{bmatrix} P(\gamma(t)) \\ Q(\gamma(t)) \end{bmatrix} \cdot \begin{bmatrix} y'(t) \\ -x'(t) \end{bmatrix} dt \\[4pt]
        &= \int_I \begin{bmatrix} -Q(\gamma(t)) \\ P(\gamma(t)) \end{bmatrix} \cdot \begin{bmatrix} x'(t) \\ y'(t) \end{bmatrix} dt \\[4pt]
        &= \iint_D \left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \right) dxdy.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: green normal form
    # comparison of Stokes and Gauss
    lk.prose(
        r"""
        In $\mathbb{R}^3$, the two forms of Green's theorem generalize to Stokes' theorem and Gauss' theorem:

        $$
        \begin{aligned}
        &\text{\textbf{Stokes' theorem}} \quad (\vec{C} = \mathrm{Bd}(\vec{S})): && \int_{\vec{C}} \vec{F} \cdot d\vec{s} = \iint_{\vec{S}} (\vec{\nabla} \times \vec{F}) \cdot d\vec{A}, \\[6pt]
        &\text{\textbf{Gauss' theorem}} \quad (\vec{S} = \mathrm{Bd}(W)): && \iint_{\vec{S}} \vec{F} \cdot d\vec{A} = \iiint_W (\vec{\nabla} \cdot \vec{F}) \, dV.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: gauss theorem
    # section
    lk.section("Gauss' theorem")
    return


@app.cell(hide_code=True)
def _(lk, np):
    # module: gauss theorem
    # definition: boundary of a bounded region in R^3
    _s, _t = np.meshgrid(np.linspace(0, np.pi, 25), np.linspace(0, 2 * np.pi, 55), indexing="ij")
    _th = np.linspace(0, 2 * np.pi, 160)
    _dirs = [
        (0, 0, 1),
        (0, 0, -1),
        (0.75, 0.45, 0.48),
        (-0.75, 0.45, 0.48),
        (0.6, -0.65, -0.46),
        (-0.6, -0.65, -0.46),
        (0.0, 0.92, -0.39),
    ]
    _arrows = []
    for _d in _dirs:
        _v = np.array(_d, float)
        _v = _v / np.linalg.norm(_v)
        _arrows.append((tuple(_v), tuple(1.55 * _v), lk.RED, 1.8))
    _fig_sphere = lk.turntable(
        28,
        18,
        "a ball W of radius R with its spherical boundary Bd(W) and outward unit normals",
        [
            lk.panel(
                1.0,
                surfaces=[lk.sheet(np.sin(_s) * np.cos(_t), np.sin(_s) * np.sin(_t), np.cos(_s), alpha=0.35)],
                outlines=[("sphere", (0, 0, 0), 1.0, lk.BLUE, 1.3)],
                lines=[(np.cos(_th), np.sin(_th), 0 * _th, lk.GREY, 1.0, [4, 3])],
                arrows=_arrows,
                texts=[((0.0, 0.0, 1.62), r"\vec{n}", lk.RED, 90, 6), ((0.35, -0.35, 0.35), "W", lk.BLUE, 0, 0)],
                box=((-1.6, 1.6), (-1.6, 1.6), (-1.6, 1.6)),
            )
        ],
        height=270,
        width=310,
        key="L26-ball",
    )

    _u, _v = np.meshgrid(np.linspace(-0.85, 0.85, 13), np.linspace(-0.75, 0.75, 13), indexing="ij")
    _ztop = 1.15 + 0.16 * np.sin(2.0 * _u) * np.cos(1.8 * _v)
    _zbot = 0.25 + 0.12 * np.cos(2.0 * _u)
    _zbase = np.full_like(_u, -0.55)
    _e1 = np.linspace(-0.85, 0.85, 30)
    _e2 = np.linspace(-0.75, 0.75, 30)
    _edges = [
        (_e1, np.full_like(_e1, -0.75), 1.15 + 0.16 * np.sin(2.0 * _e1) * np.cos(-1.35), lk.BLUE, 1.6),
        (_e1, np.full_like(_e1, 0.75), 1.15 + 0.16 * np.sin(2.0 * _e1) * np.cos(1.35), lk.BLUE, 1.6),
        (np.full_like(_e2, -0.85), _e2, 1.15 + 0.16 * np.sin(-1.7) * np.cos(1.8 * _e2), lk.BLUE, 1.6),
        (np.full_like(_e2, 0.85), _e2, 1.15 + 0.16 * np.sin(1.7) * np.cos(1.8 * _e2), lk.BLUE, 1.6),
        (_e1, np.full_like(_e1, -0.75), 0.25 + 0.12 * np.cos(2.0 * _e1), lk.BLUE, 1.6),
        (_e1, np.full_like(_e1, 0.75), 0.25 + 0.12 * np.cos(2.0 * _e1), lk.BLUE, 1.6),
        (np.full_like(_e2, -0.85), _e2, np.full_like(_e2, 0.25 + 0.12 * np.cos(-1.7)), lk.BLUE, 1.6),
        (np.full_like(_e2, 0.85), _e2, np.full_like(_e2, 0.25 + 0.12 * np.cos(1.7)), lk.BLUE, 1.6),
        ([-0.85, 0.85, 0.85, -0.85, -0.85], [-0.75, -0.75, 0.75, 0.75, -0.75], [-0.55] * 5, lk.GREY, 1.3),
    ]
    for _cx, _cy in ((-0.85, -0.75), (0.85, -0.75), (0.85, 0.75), (-0.85, 0.75)):
        _zt = 1.15 + 0.16 * np.sin(2.0 * _cx) * np.cos(1.8 * _cy)
        _zb = 0.25 + 0.12 * np.cos(2.0 * _cx)
        _edges.append(([_cx, _cx], [_cy, _cy], [_zb, _zt], lk.BLUE, 1.5))
    _n_zsimple = [
        ((0, 0, 1.15), (-0.15, 0, 1.63), lk.RED, 1.8),
        ((0, 0, 0.37), (0, 0, -0.10), lk.RED, 1.8),
        ((0.85, 0, 0.70), (1.35, 0, 0.70), lk.GREEN, 1.8),
        ((-0.85, 0, 0.70), (-1.35, 0, 0.70), lk.GREEN, 1.8),
        ((0, 0.75, 0.70), (0, 1.25, 0.70), lk.BLUE, 1.8),
        ((0, -0.75, 0.70), (0, -1.25, 0.70), lk.BLUE, 1.8),
    ]
    _fig_zsimple = lk.turntable(
        32,
        20,
        "a z-simple region W above its base D with outward normals on the top, bottom and side faces",
        [
            lk.panel(
                1.0,
                surfaces=[
                    lk.sheet(_u, _v, _ztop, alpha=0.45),
                    lk.sheet(_u, _v, _zbot, alpha=0.35),
                    lk.sheet(_u, _v, _zbase, alpha=0.18, tone=lk.GREY),
                ],
                lines=_edges,
                arrows=_n_zsimple,
                texts=[
                    ((0, 0, 1.65), r"\vec{S}_{\mathrm{top}}", lk.RED, 90, 8),
                    ((0.85, 0.75, -0.55), "D", lk.GREY, -25, 10),
                    ((-0.7, -0.7, 1.25), "W", lk.BLUE, 150, 8),
                ],
                box=((-1.4, 1.4), (-1.3, 1.3), (-0.7, 1.7)),
            )
        ],
        height=270,
        width=310,
        key="L26-zsimple",
    )

    lk.definition(
        [
            r"""
            Given a bounded region $W \subseteq \mathbb{R}^3$, the **boundary** of $W$ is the closed surface $\vec{S} = \mathrm{Bd}(W)$ which encloses $W$, with the orientation pointing **away from $W$** (outward).
            """,
            r"""
            - For a ball $W = \lbrace (x, y, z) \mid x^2 + y^2 + z^2 \leqslant R^2 \rbrace$, the boundary is the sphere $\mathrm{Bd}(W) = \lbrace (x, y, z) \mid x^2 + y^2 + z^2 = R^2 \rbrace$ oriented outward.
            - For a $z$-simple region $W = \lbrace (x, y, z) \mid a \leqslant x \leqslant b, \ \varphi_1(x) \leqslant y \leqslant \varphi_2(x), \ \eta_1(x, y) \leqslant z \leqslant \eta_2(x, y) \rbrace$,

            $$
            \mathrm{Bd}(W) = \vec{S}_{\mathrm{top}} \cup \vec{S}_{\mathrm{bottom}} \cup \vec{S}_{\mathrm{sides}},
            $$

            with $\vec{S}_{\mathrm{top}} = \mathrm{graph}(\eta_2)$, $\vec{S}_{\mathrm{bottom}} = \mathrm{graph}(\eta_1)^{\mathrm{op}}$, and $\vec{S}_{\mathrm{sides}} = \vec{S}_{\mathrm{front}} \cup \vec{S}_{\mathrm{back}} \cup \vec{S}_{\mathrm{left}} \cup \vec{S}_{\mathrm{right}}$, e.g.

            $$
            \begin{aligned}
            \vec{S}_{\mathrm{front}} &= \lbrace (x, y, z) \mid x = b, \ \varphi_1(b) \leqslant y \leqslant \varphi_2(b), \\
            &\qquad\qquad\qquad\quad \eta_1(b, y) \leqslant z \leqslant \eta_2(b, y) \rbrace, \\[4pt]
            \vec{S}_{\mathrm{right}} &= \lbrace (x, y, z) \mid a \leqslant x \leqslant b, \ y = \varphi_2(x), \\
            &\qquad\qquad\qquad\quad \eta_1(x, \varphi_2(x)) \leqslant z \leqslant \eta_2(x, \varphi_2(x)) \rbrace.
            \end{aligned}
            $$
            """,
            lk.side(_fig_sphere, _fig_zsimple),
        ],
        label="def-boundary-3d",
    )
    return


@app.cell(hide_code=True)
def _(lk, np):
    # module: gauss theorem
    # example: boundary of the tetrahedron
    _O, _X, _Y, _Z = (np.array(v, float) for v in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
    _faces = [
        lk.patch([_X, _Y, _Z, _Z], lk.RED, 0.22),
        lk.patch([_O, _X, _Z, _Z], lk.LIGHT, 0.35),
        lk.patch([_O, _Y, _Z, _Z], lk.LIGHT, 0.35),
        lk.patch([_O, _X, _Y, _Y], lk.LIGHT, 0.35),
    ]
    _edges = [([_p[0], _q[0]], [_p[1], _q[1]], [_p[2], _q[2]], lk.RED, 1.8) for _p, _q in ((_X, _Y), (_Y, _Z), (_Z, _X))]
    _axes_e = [([_O[0], _q[0]], [_O[1], _q[1]], [_O[2], _q[2]], lk.BLUE, 1.2) for _q in (_X, _Y, _Z)]
    _n_arrows = [
        ((0.0, 0.3, 0.3), (-0.42, 0.3, 0.3), lk.GREEN, 1.8),
        ((0.3, 0.0, 0.3), (0.3, -0.42, 0.3), lk.GREEN, 1.8),
        ((0.3, 0.3, 0.0), (0.3, 0.3, -0.42), lk.GREEN, 1.8),
        ((1 / 3, 1 / 3, 1 / 3), (1 / 3 + 0.32, 1 / 3 + 0.32, 1 / 3 + 0.32), lk.GREEN, 1.8),
    ]
    _fig = lk.turntable(
        35,
        22,
        "the tetrahedron W = {x, y, z >= 0, x + y + z <= 1} with the outward unit normal on each of its four faces",
        [
            lk.panel(
                1.0,
                surfaces=_faces,
                lines=_edges + _axes_e,
                arrows=_n_arrows,
                axes=[((0, 0, 0), (1.45, 0, 0), "x", -150), ((0, 0, 0), (0, 1.45, 0), "y", -20), ((0, 0, 0), (0, 0, 1.45), "z", 90)],
                texts=[
                    ((1, 0, 0), "1", "#000000", -60, 8),
                    ((0, 1, 0), "1", "#000000", -60, 8),
                    ((0, 0, 1), "1", "#000000", 160, 8),
                    ((0.68, 0.68, 0.68), r"\vec{n}", lk.GREEN, 45, 8),
                ],
                box=((-0.45, 1.35), (-0.45, 1.35), (-0.45, 1.35)),
            )
        ],
        height=lk.H3D,
        key="L26-tetrahedron",
    )
    lk.example(
        [
            r"""
            For the tetrahedron

            $$
            \begin{aligned}
            W &= \lbrace (x, y, z) \mid x, y, z \geqslant 0, \ x + y + z \leqslant 1 \rbrace \\
            &= \lbrace (x, y, z) \mid 0 \leqslant x \leqslant 1, \ 0 \leqslant y \leqslant 1 - x, \ 0 \leqslant z \leqslant 1 - x - y \rbrace,
            \end{aligned}
            $$

            the boundary $\mathrm{Bd}(W)$ consists of four faces with outward unit normals:

            $$
            \begin{aligned}
            \mathrm{Bd}(W) &= \lbrace x = 0, \ 0 \leqslant y \leqslant 1, \ 0 \leqslant z \leqslant 1 - y \rbrace && \text{with } \vec{n} = \begin{bmatrix} -1 \\ 0 \\ 0 \end{bmatrix} \\[4pt]
            &\quad \cup \lbrace y = 0, \ 0 \leqslant x \leqslant 1, \ 0 \leqslant z \leqslant 1 - x \rbrace && \text{with } \vec{n} = \begin{bmatrix} 0 \\ -1 \\ 0 \end{bmatrix} \\[4pt]
            &\quad \cup \lbrace z = 0, \ 0 \leqslant x \leqslant 1, \ 0 \leqslant y \leqslant 1 - x \rbrace && \text{with } \vec{n} = \begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix} \\[4pt]
            &\quad \cup \lbrace z = 1 - x - y, \ 0 \leqslant x \leqslant 1, \ 0 \leqslant y \leqslant 1 - x \rbrace && \text{with } \vec{n} = \frac{1}{\sqrt{3}} \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}.
            \end{aligned}
            $$
            """,
            lk.figure(_fig),
        ],
        label="ex-tetrahedron-bd",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: gauss theorem
    # theorem: Gauss' theorem
    lk.theorem(
        r"""
        Given a bounded region $W \subseteq \mathbb{R}^3$ with boundary $\vec{S} = \mathrm{Bd}(W)$ and a vector field $\vec{F}$,

        $$
        \underbrace{\iint_{\vec{S}} \vec{F} \cdot d\vec{A}}_{\text{flux out of } W} = \underbrace{\iiint_W (\vec{\nabla} \cdot \vec{F}) \, dV}_{\text{total divergence in } W}.
        $$
        """,
        title="Gauss' Theorem",
        label="thm-gauss",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: gauss theorem
    # remark: opposite orientation
    lk.remark(
        r"""
        If we use the orientation $\vec{S}^{\mathrm{op}}$ pointing **into** $W$,

        $$
        \underbrace{\iint_{\vec{S}^{\mathrm{op}}} \vec{F} \cdot d\vec{A}}_{\text{flux into } W} = -\iint_{\vec{S}} \vec{F} \cdot d\vec{A} = -\iiint_W (\vec{\nabla} \cdot \vec{F}) \, dV.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk, np):
    # module: gauss theorem
    # example: verifying Gauss on the paraboloid
    _rr, _qq = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _rt, _qt = np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    _c = np.linspace(0, 2 * np.pi, 160)
    _na = [((0, 0, 1.0), (0, 0, 1.48), lk.RED, 1.8)]
    for _ang in (0.4, 2.5, 4.6):
        _r0 = 0.72
        _p = np.array([_r0 * np.cos(_ang), _r0 * np.sin(_ang), _r0**2])
        _v = np.array([2 * _p[0], 2 * _p[1], -1.0])
        _v = 0.45 * _v / np.linalg.norm(_v)
        _na.append((tuple(_p), tuple(_p + _v), lk.GREEN, 1.6))
    _fig = lk.turntable(
        30,
        18,
        "the closed paraboloid bowl Bd(W) = S_top union S_bottom with outward normals",
        [
            lk.panel(
                1.0,
                surfaces=[
                    lk.sheet(_rr * np.cos(_qq), _rr * np.sin(_qq), _rr**2, alpha=0.4),
                    lk.sheet(_rt * np.cos(_qt), _rt * np.sin(_qt), np.ones_like(_rt), alpha=0.32, tone=lk.RED),
                ],
                lines=[(np.cos(_c), np.sin(_c), np.ones_like(_c), lk.RED, 1.8)],
                arrows=_na,
                texts=[
                    ((0, 0, 1.48), r"\vec{S}_{\mathrm{top}}", lk.RED, 90, 8),
                    ((0.8, 0.5, 0.25), r"\vec{S}_{\mathrm{bottom}}", lk.GREEN, 0, 10),
                ],
                box=((-1.3, 1.3), (-1.3, 1.3), (-0.2, 1.55)),
            )
        ],
        height=280,
        width=340,
        key="L26-paraboloid-flux",
    )
    lk.example(
        [
            r"""
            Let $W = \lbrace (x, y, z) \mid x^2 + y^2 \leqslant z \leqslant 1 \rbrace$ and $\vec{F}(x, y, z) = \begin{bmatrix} xe^{z^2} \\ ye^{z^2} \\ 0 \end{bmatrix}$.

            Compute the outward flux directly:

            $$
            \iint_{\mathrm{Bd}(W)} \vec{F} \cdot d\vec{A} = \iint_{\vec{S}_{\mathrm{top}}} \vec{F} \cdot d\vec{A} + \iint_{\vec{S}_{\mathrm{bottom}}} \vec{F} \cdot d\vec{A}.
            $$

            - Top cap: $\vec{S}_{\mathrm{top}} = \lbrace (x, y, z) \mid z = 1, \ x^2 + y^2 \leqslant 1 \rbrace = \mathrm{graph}(\eta_2)$ with $\eta_2(x, y) = 1$, parameterized by $\Phi^{\mathrm{top}}(x, y) = \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$ for $x^2 + y^2 \leqslant 1$:

            $$
            \iint_{\vec{S}_{\mathrm{top}}} \vec{F} \cdot d\vec{A} = \iint_{\lbrace x^2 + y^2 \leqslant 1 \rbrace} \underbrace{\begin{bmatrix} xe \\ ye \\ 0 \end{bmatrix}}_{\vec{F}(\Phi(x, y))} \cdot \underbrace{\begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}}_{\Phi_x \times \Phi_y} dxdy = 0.
            $$

            - Paraboloid bowl: $\vec{S}_{\mathrm{bottom}} = \lbrace (x, y, z) \mid z = x^2 + y^2, \ x^2 + y^2 \leqslant 1 \rbrace = \mathrm{graph}(\eta_1)^{\mathrm{op}}$ with $\eta_1(x, y) = x^2 + y^2$, parameterized by $\Phi^{\mathrm{bottom}}(x, y) = \begin{bmatrix} x \\ y \\ x^2 + y^2 \end{bmatrix}$ for $x^2 + y^2 \leqslant 1$, with outward normal $-(\Phi_x \times \Phi_y) = \begin{bmatrix} 2x \\ 2y \\ -1 \end{bmatrix}$:

            $$
            \begin{aligned}
            \iint_{\vec{S}_{\mathrm{bottom}}} \vec{F} \cdot d\vec{A} &= \iint_{\lbrace x^2 + y^2 \leqslant 1 \rbrace} \begin{bmatrix} xe^{(x^2 + y^2)^2} \\ ye^{(x^2 + y^2)^2} \\ 0 \end{bmatrix} \cdot \begin{bmatrix} 2x \\ 2y \\ -1 \end{bmatrix} dxdy \\
            &= \iint_{\lbrace x^2 + y^2 \leqslant 1 \rbrace} 2(x^2 + y^2) e^{(x^2 + y^2)^2} \, dxdy \\
            &= \int_0^{2\pi} \int_0^1 2r^2 e^{r^4} \, r \, dr \, d\theta = \left. 2\pi \cdot \frac{2}{4}\,e^{r^4} \right|_{r=0}^{r=1} \\
            &= \pi(e - 1).
            \end{aligned}
            $$

            Comparing with our earlier triple integral, since $\vec{\nabla} \cdot \vec{F} = 2e^{z^2}$:

            $$
            \iint_{\mathrm{Bd}(W)} \vec{F} \cdot d\vec{A} = \pi(e - 1) = 2 \iiint_W e^{z^2} \, dV = \iiint_W (\vec{\nabla} \cdot \vec{F}) \, dV.
            $$
            """,
            lk.figure(_fig),
        ],
        label="ex-paraboloid-flux",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # section
    lk.section("Practice")
    return


@app.cell(hide_code=True)
def _(lk, np):
    # module: practice
    # exercise: flux through upper hemisphere
    _s, _t = np.meshgrid(np.linspace(0, np.pi / 2, 16), np.linspace(0, 2 * np.pi, 65), indexing="ij")
    _c = np.linspace(0, 2 * np.pi, 160)
    _fig = lk.turntable(
        30,
        18,
        "the upper hemisphere S = {x^2 + y^2 + z^2 = 1, z >= 0} oriented upward (not closed)",
        [
            lk.panel(
                1.0,
                surfaces=[lk.sheet(np.sin(_s) * np.cos(_t), np.sin(_s) * np.sin(_t), np.cos(_s), alpha=0.45)],
                lines=[(np.cos(_c), np.sin(_c), 0 * _c, lk.RED, 1.8, [4, 3])],
                arrows=[((0, 0, 1.0), (0, 0, 1.45), lk.GREEN, 1.8), ((0.6, 0.5, 0.62), (0.88, 0.73, 0.91), lk.GREEN, 1.6)],
                texts=[((0.0, 0.0, 1.48), r"\vec{n}", lk.GREEN, 90, 6), ((0.85, -0.75, 0.5), r"\vec{S}", lk.BLUE, 0, 0), ((0.0, 1.05, 0.0), r"\text{not closed!}", lk.RED, -20, 10)],
                box=((-1.2, 1.2), (-1.2, 1.2), (-0.1, 1.55)),
            )
        ],
        height=250,
        width=320,
        key="L26-hemisphere",
    )
    lk.exercise(
        [
            r"""
            Consider the upper hemisphere

            $$
            \vec{S} = \lbrace (x, y, z) \mid x^2 + y^2 + z^2 = 1, \ z \geqslant 0 \rbrace
            $$

            with the upward orientation (not closed), and let

            $$
            \vec{F}(x, y, z) = \begin{bmatrix} ye^z \\ x\cos(z) \\ z + 1 \end{bmatrix}.
            $$

            Compute the flux of $\vec{F}$ through $\vec{S}$:

            $$
            \iint_{\vec{S}} \vec{F} \cdot d\vec{A}.
            $$

            *Hint:* choose another oriented surface $\vec{D}$ such that $\vec{S} \cup \vec{D}$ encloses a bounded region, then use Gauss' theorem.
            """,
            lk.figure(_fig),
        ],
        label="ex-hemisphere-flux",
    )
    return


if __name__ == "__main__":
    app.run()
