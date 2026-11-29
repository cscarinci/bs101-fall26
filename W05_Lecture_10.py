import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS101 · Lecture 10 · Properties and interpretations of differentiable functions", css_file="lecturekit/style.css")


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
    return Figure, lk, math, mo, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(10, "Properties and interpretations of differentiable functions")
    return


@app.cell(hide_code=True)
def _(Figure, lk, math):
    # Helpers of this lecture: a bare sketch, bare coordinate axes, an arrow with its name

    def blank(w, h, xlim, ylim):
        """A figure with one bare axis (no frame) for sketches."""
        fig = Figure(figsize=(w, h), layout="constrained")
        ax = fig.subplots()
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        return fig, ax

    def cross_axes(ax, xr, yr, xlabel=None, ylabel=None):
        """A bare pair of coordinate axes through the origin, drawn over the ranges xr and yr."""
        lk.arrow(ax, (xr[0], 0), (xr[1], 0), "black", lw=0.9)
        lk.arrow(ax, (0, yr[0]), (0, yr[1]), "black", lw=0.9)
        if xlabel:
            ax.annotate(xlabel, (xr[1], 0), textcoords="offset points", xytext=(0, -6), ha="right", va="top", fontsize=13)
        if ylabel:
            ax.annotate(ylabel, (0, yr[1]), textcoords="offset points", xytext=(6, 0), ha="left", va="top", fontsize=13)

    def vector(ax, tail, tip, color, label=None, turn=0, r=15):
        """Arrow from `tail` to `tip` (a dot when it has zero length), labelled beyond its tip; `turn` (degrees)
        rotates the label about the tip. No box behind the label."""
        dx, dy = tip[0] - tail[0], tip[1] - tail[1]
        if dx == 0 and dy == 0:
            ax.plot(*tip, "o", color=color, ms=4, zorder=4)
            d = math.radians(45 + turn)
        else:
            lk.arrow(ax, tail, tip, color)
            d = math.atan2(dy, dx) + math.radians(turn)
        if label:
            ax.annotate(label, tip, textcoords="offset points", xytext=(r * math.cos(d), r * math.sin(d)), ha="center", va="center", color=color, fontsize=13, zorder=5)

    return blank, cross_axes, vector


@app.cell(hide_code=True)
def _(lk):
    # Controls of the interactive figures. They are shown inside their figures, so modules can be moved freely.
    ga1 = lk.slider(-1.5, 1.5, step=0.1, value=1, label="$a^1$")
    ga2 = lk.slider(-1.5, 1.5, step=0.1, value=0.6, label="$a^2$")
    return ga1, ga2


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap: differentiability and the derivative for f : R^2 -> R
    lk.recap(
        r"$f : \mathbb{R}^2 \longrightarrow \mathbb{R}$ is differentiable at $\vec{a} = (a^1, a^2)$ if:",
        r"""
        > 1\. &nbsp; has well-defined partial derivatives

        $$
        \begin{aligned}
        \frac{\partial f}{\partial x^1}(\vec{a}) &= \lim_{t \to 0} \frac{f(a^1 + t, a^2) - f(a^1, a^2)}{t} = \frac{d}{dt} f(\vec{a} + t\vec{e}_1)\Big|_{t=0},\\[6pt]
        \frac{\partial f}{\partial x^2}(\vec{a}) &= \lim_{t \to 0} \frac{f(a^1, a^2 + t) - f(a^1, a^2)}{t} = \frac{d}{dt} f(\vec{a} + t\vec{e}_2)\Big|_{t=0}.
        \end{aligned}
        $$

        > 2\. &nbsp; has well-defined directional derivatives $\forall \, \vec{v} = \begin{bmatrix} v^1 \\ v^2 \end{bmatrix}$

        $$
        Df(\vec{a})(\vec{v}) = \lim_{t \to 0} \frac{f(a^1 + t v^1, a^2 + t v^2) - f(a^1, a^2)}{t} = \frac{d}{dt} f(\vec{a} + t\vec{v})\Big|_{t=0}.
        $$

        > 3\. &nbsp; the map $Df(\vec{a}) : \mathbb{R}^2 \longrightarrow \mathbb{R}$, $\vec{v} \longmapsto Df(\vec{a})(\vec{v})$ is linear:

        $$
        Df(\vec{a})(\vec{v}) = v^1 \frac{\partial f}{\partial x^1}(\vec{a}) + v^2 \frac{\partial f}{\partial x^2}(\vec{a}) = \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\vec{a}) & {\large\tfrac{\partial f}{\partial x^2}}(\vec{a}) \end{bmatrix} \begin{bmatrix} v^1 \\ v^2 \end{bmatrix} \qquad (\text{matrix of partial derivatives}).
        $$

        > 4\. &nbsp; $Df(\vec{a})(\vec{x} - \vec{a})$ is a linear approximation to $f(\vec{x}) - f(\vec{a})$:

        $$
        \lim_{\vec{x} \to \vec{a}} \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} = 0.
        $$
        """,
        r"In this case, $Df(\vec{a}) : \mathbb{R}^2 \longrightarrow \mathbb{R}$ is the **derivative** of $f$ at $\vec{a}$.",
        title="Last time",
        topic="Differentiability and the derivative",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("MT 2.3, 2.6")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: differentiability
    # section
    lk.section("Differentiability and continuity")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: differentiability
    # remark: the linear approximation implies the other conditions
    lk.remark(
        r"""
        (4) &nbsp; $\Longrightarrow$ &nbsp; (3) &nbsp; $\Longrightarrow$ &nbsp; (2) &nbsp; $\Longrightarrow$ &nbsp; (1)

        > $\leadsto$ &nbsp; we could define differentiability by requiring only the existence of a linear approximation! Other conditions follow as a consequence!
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: differentiability
    # example: directional derivatives at 0 that are not linear
    lk.example(
        r"""
        $f(x^1, x^2) = \begin{cases} \dfrac{(x^1)^2 x^2}{\lVert \vec{x} \rVert^2}, & \vec{x} \neq \vec{0},\\[8pt] 0, & \vec{x} = \vec{0} \end{cases}$

        For $\vec{v} \neq \vec{0}$:

        $$
        \begin{aligned}
        Df(\vec{0})(\vec{v}) &= \lim_{t \to 0} \frac{f(t v^1, t v^2) - f(0, 0)}{t}\\[6pt]
        &= \lim_{t \to 0} \frac{\dfrac{t^3 (v^1)^2 v^2}{t^2 \lVert \vec{v} \rVert^2} - 0}{t} = \frac{(v^1)^2 v^2}{\lVert \vec{v} \rVert^2},
        \end{aligned}
        $$

        and $Df(\vec{0})(\vec{0}) = 0$.

        > • &nbsp; $Df(\vec{0})(\vec{v})$ is defined $\forall \, \vec{v} \in \mathbb{R}^2$, but not linear in $\vec{v}$

        > $\Longrightarrow$ &nbsp; $f$ is not differentiable at $\vec{0}$.
        """,
        label="ex-not-linear",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: differentiability
    # remark: differentiability for n > 2
    lk.remark(
        [
            r"Generalization to $n > 2$, still with $m = 1$: &nbsp; $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ is differentiable at $\vec{a} = (a^1, \dots, a^n)$ if",
            r"> • &nbsp; the matrix of partial derivatives $Df(\vec{a}) = \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\vec{a}) & \cdots & {\large\tfrac{\partial f}{\partial x^n}}(\vec{a}) \end{bmatrix} : \mathbb{R}^n \longrightarrow \mathbb{R}$ is well-defined (in particular, it is linear),",
            r"""
            > • &nbsp; $Df(\vec{a})(\vec{x} - \vec{a})$ is a linear approximation to $f(\vec{x}) - f(\vec{a})$:

            $$
            \lim_{\vec{x} \to \vec{a}} \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} = 0.
            $$
            """,
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: continuity
    # theorem: differentiable implies continuous
    lk.proposition(
        r"""
        If $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ is differentiable at $\vec{x} = \vec{a}$

        > then $\displaystyle\lim_{\vec{x} \to \vec{a}} \big( f(\vec{x}) - f(\vec{a}) \big) = 0$

        $\leadsto$ &nbsp; $f$ is continuous at $\vec{x} = \vec{a}$!
        """,
        label="thm-continuous",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: continuity
    # proof: differentiable implies continuous
    lk.proof(
        [
            r"""
            For $\vec{x} \neq \vec{a}$:

            $$
            f(\vec{x}) - f(\vec{a}) = \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} \, \lVert \vec{x} - \vec{a} \rVert + Df(\vec{a})(\vec{x} - \vec{a}).
            $$
            """,
            r"""
            $$
            \begin{aligned}
            \Longrightarrow \quad \lim_{\vec{x} \to \vec{a}} \big( f(\vec{x}) - f(\vec{a}) \big) &= \underbrace{\lim_{\vec{x} \to \vec{a}} \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} \, \lVert \vec{x} - \vec{a} \rVert}_{= \, 0 \, \cdot \, 0} + \underbrace{\lim_{\vec{x} \to \vec{a}} Df(\vec{a})(\vec{x} - \vec{a})}_{\begin{array}{c} \scriptstyle = \, 0 \\ \scriptstyle \text{(linear maps are continuous)} \end{array}}\\[26pt]
            &= 0.
            \end{aligned}
            $$
            """,
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: continuity
    # example: not continuous, so not differentiable
    lk.example(
        [
            r"$f(x^1, x^2) = \begin{cases} \dfrac{(x^1)^2}{\lVert \vec{x} \rVert^2}, & \vec{x} \neq \vec{0},\\[8pt] b, & \vec{x} = \vec{0} \end{cases}$",
            r"> is not differentiable at $\vec{0}$, no matter the value of $b \in \mathbb{R}$:",
            r"""
            > > $\displaystyle\lim_{t \to 0} f(t, 0) = 1$, &nbsp; $\displaystyle\lim_{t \to 0} f(0, t) = 0$

            > > > $\Longrightarrow$ &nbsp; $f$ cannot be continuous!

            > > > $\Longrightarrow$ &nbsp; $f$ cannot be differentiable!
            """,
        ],
        label="ex-not-continuous",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: C1-smooth
    # section
    lk.section(r"$C^1$-smooth functions")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: C1-smooth
    # theorem: continuous partial derivatives imply differentiable
    lk.theorem(
        [
            r"If $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ has partial derivatives on an open ball around $\vec{a}$ and they are continuous at $\vec{a}$, then $f$ is differentiable at $\vec{a}$!",
            r"$\leadsto$ &nbsp; gives an easier criterion for differentiability (sufficient, but not necessary!):",
            r"""
            > 1\. &nbsp; compute partial derivatives near $\vec{a}$,

            > 2\. &nbsp; check continuity at $\vec{a}$.
            """,
        ],
        title="Sufficient Condition for Differentiability",
        label="thm-c1",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: C1-smooth
    # definition: C1-smooth
    lk.definition(
        r"""
        $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ with continuous partials at $\vec{a}$ is called **$C^1$-smooth** at $\vec{a}$.

        $\leadsto$ &nbsp; the previous two results give

        > $C^1$-smooth &nbsp; $\Longrightarrow$ &nbsp; differentiable &nbsp; $\Longrightarrow$ &nbsp; continuous
        """,
        label="def-c1",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: C1-smooth
    # example: elementary functions are C1-smooth
    lk.example(
        r"Any function $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ given by sums, products, quotients, and compositions of elementary functions (powers, roots, exponentials, logarithms, trigonometric functions) of $x^1, \dots, x^n$ is $C^1$-smooth where the formula and its partials are well-defined!",
        label="ex-elementary",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: C1-smooth
    # example: where a quotient of elementary functions is C1-smooth
    lk.example(
        [
            r"""
            $f(x^1, x^2) = \dfrac{e^{x^1} + \sqrt{x^2}}{\sin(x^1)}$

            > is $C^1$-smooth for $x^1 \neq k\pi$, $k \in \mathbb{Z}$, and $x^2 > 0$:
            """,
            r"""
            $$
            \begin{aligned}
            \frac{\partial f}{\partial x^1} &= \frac{e^{x^1} \sin(x^1) - (e^{x^1} + \sqrt{x^2}) \cos(x^1)}{(\sin(x^1))^2},\\[6pt]
            \frac{\partial f}{\partial x^2} &= \frac{1}{2} \, \frac{1}{\sqrt{x^2} \, \sin(x^1)},
            \end{aligned}
            $$
            """,
            r"which are both continuous for $x^1 \neq k\pi$, $k \in \mathbb{Z}$, and $x^2 > 0$.",
            r"""
            $\leadsto$ &nbsp; in our course, we will mostly be dealing with this type of function

            $\leadsto$ &nbsp; so checking if and where a function is differentiable will generally be a problem of finding its domain and the domains of its partials
            """,
        ],
        label="ex-quotient",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: derivative and gradient
    # section
    lk.section("The derivative and the gradient")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: derivative and gradient
    # definition: derivative, differential, Jacobian matrix
    lk.definition(
        [
            r"Given $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ differentiable at $\vec{a}$, the $1 \times n$ matrix",
            r"""
            $$
            Df(\vec{a}) = \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\vec{a}) & {\large\tfrac{\partial f}{\partial x^2}}(\vec{a}) & \cdots & {\large\tfrac{\partial f}{\partial x^n}}(\vec{a}) \end{bmatrix} \in \mathrm{Mat}(1 \times n),
            $$
            """,
            r"representing the linear map $Df(\vec{a}) : \mathbb{R}^n \longrightarrow \mathbb{R}$, is called the **derivative**, **differential**, or **Jacobian matrix** of $f$ at $\vec{a}$.",
        ],
        label="def-derivative",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: derivative and gradient
    # definition: gradient
    lk.definition(
        [
            r"We define the **gradient** of $f$ at $\vec{a}$ as the column vector",
            r"""
            $$
            \vec{\nabla} f(\vec{a}) = \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\vec{a}) \\[4pt] {\large\tfrac{\partial f}{\partial x^2}}(\vec{a}) \\ \vdots \\ {\large\tfrac{\partial f}{\partial x^n}}(\vec{a}) \end{bmatrix} \in \mathbb{R}^n.
            $$
            """,
            r"$\leadsto$ &nbsp; the derivative $Df(\vec{a}) \in \mathrm{Mat}(1 \times n)$ is the linear map that calculates directional derivatives: $Df(\vec{a}) : \vec{v} \longmapsto Df(\vec{a})(\vec{v})$.",
            r"$\leadsto$ &nbsp; the gradient $\vec{\nabla} f(\vec{a}) \in \mathrm{Mat}(n \times 1)$ is a vector, carrying equivalent information in a very different way.",
        ],
        label="def-gradient",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: derivative and gradient
    # example: derivative versus gradient of the squared norm
    lk.example(
        r"""
        $f(x^1, x^2) = \lVert \vec{x} \rVert^2 = (x^1)^2 + (x^2)^2$, &nbsp; $\vec{a} = (1, 1)$

        > $\Longrightarrow$ &nbsp; $Df(\vec{a}) = \begin{bmatrix} 2 & 2 \end{bmatrix} : \mathbb{R}^2 \longrightarrow \mathbb{R}$, &nbsp; $\begin{bmatrix} v^1 \\ v^2 \end{bmatrix} \longmapsto \underbrace{\begin{bmatrix} 2 & 2 \end{bmatrix} \begin{bmatrix} v^1 \\ v^2 \end{bmatrix}}_{= \, 2v^1 + 2v^2}\rule[-1.6em]{0pt}{0pt}$

        > vs

        > $\vec{\nabla} f(\vec{a}) = \begin{bmatrix} 2 \\ 2 \end{bmatrix} = 2\vec{a} \in \mathbb{R}^2$
        """,
        label="ex-derivative-gradient",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: derivative and gradient
    # remark: derivative and gradient through the dot product
    lk.remark(
        r"""
        $Df(\vec{a})$ and $\vec{\nabla} f(\vec{a})$ are related via the dot product

        $$
        \begin{aligned}
        Df(\vec{a})(\vec{v}) &= v^1 \frac{\partial f}{\partial x^1}(\vec{a}) + v^2 \frac{\partial f}{\partial x^2}(\vec{a}) + \dots + v^n \frac{\partial f}{\partial x^n}(\vec{a})\\[4pt]
        &= \big( \vec{\nabla} f(\vec{a}) \big) \cdot \vec{v}\\[4pt]
        &= \lVert \vec{\nabla} f(\vec{a}) \rVert \, \lVert \vec{v} \rVert \cos\big( \theta(\vec{\nabla} f(\vec{a}), \vec{v}) \big).
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: steepest ascent
    # theorem: the gradient points in the direction of steepest ascent
    lk.proposition(
        r"If $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ is differentiable at $\vec{a}$ with $\vec{\nabla} f(\vec{a}) \neq \vec{0}$, then $\vec{\nabla} f(\vec{a})$ points in the direction at $\vec{a}$ where $f$ grows fastest (direction of steepest ascent).",
        label="thm-steepest",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: steepest ascent
    # proof: the gradient points in the direction of steepest ascent
    lk.proof(
        r"""
        If we keep $\lVert \vec{v} \rVert = 1$, $Df(\vec{a})(\vec{v})$ is largest when $\theta(\vec{\nabla} f(\vec{a}), \vec{v}) = 0$

        > $\Longrightarrow$ &nbsp; $\vec{\nabla} f(\vec{a})$ points in the direction of largest growth of $f$ at $\vec{a}$!

        > $\Longrightarrow$ &nbsp; $\vec{\nabla} f(\vec{a})$ is the direction of steepest ascent of $f$ at $\vec{a}$!
        """
    )
    return


@app.cell(hide_code=True)
def _(blank, cross_axes, ga1, ga2, lk, math, np, vector):
    # module: steepest ascent
    # example: f = (x^1)^2 + (x^2)^2, its gradient 2a, steepest descent and the directions with no ascent / descent
    # figure 1: the level sets f^{-1}(r^2), f^{-1}(R^2), a and the gradient 2a
    _R, _r, _phi = 1.3, 0.45, math.radians(40)
    _fig1, _ax = blank(3.6, 2.7, (-1.75, 3.9), (-1.6, 2.85))
    cross_axes(_ax, (-1.7, 3.5), (-1.55, 2.75), "$x^1$", "$x^2$")
    _th = np.linspace(0, 2 * np.pi, 200)
    _ax.plot(_R * np.cos(_th), _R * np.sin(_th), color=lk.BLUE, lw=1.4)
    _ax.plot(_r * np.cos(_th), _r * np.sin(_th), color=lk.RED, lw=1.4)
    _a = (_R * math.cos(_phi), _R * math.sin(_phi))
    lk.arrow(_ax, _a, (3 * _a[0], 3 * _a[1]), lk.GREEN)
    lk.arrow(_ax, (0, 0), _a, "black")
    _ax.plot(*_a, "o", color="black", ms=3.5, zorder=4)
    _ax.text(0.55, 0.62, r"$\vec{a}$", fontsize=13, ha="right", va="bottom")
    _ax.text(2.0, 1.25, r"$\vec{\nabla} f(\vec{a}) = 2\vec{a}$", color=lk.GREEN, fontsize=13, ha="left", va="top")
    _ax.text(0.95, -0.95, r"$f^{-1}(R^2)$", color=lk.BLUE, fontsize=12, ha="left", va="top")
    _ax.text(0.4, -0.3, r"$f^{-1}(r^2)$", color=lk.RED, fontsize=12, ha="left", va="top")

    # figure 2: a on the level set f^{-1}(R^2), the gradient and a vector v orthogonal to it
    _a = (round(ga1.value, 10) + 0.0, round(ga2.value, 10) + 0.0)
    _Ra = math.hypot(*_a)
    _grad = (2 * _a[0], 2 * _a[1])
    _v = (-_a[1] + 0.0, _a[0])  # one vector orthogonal to the gradient
    _ext = max(abs(_grad[0] + _a[0]), abs(_grad[1] + _a[1]), abs(_a[0] + _v[0]), abs(_a[1] + _v[1]))
    _lim = next(_l for _e, _l in ((0.375, 0.475), (0.75, 0.95), (1.5, 1.9), (3, 3.8), (math.inf, 5.6)) if _ext <= _e)  # the frame follows the drawing
    _fig2, _bx = blank(3.0, 3.0, (-_lim, _lim), (-_lim, _lim))
    for _rr in np.arange(1, 7) * min(1, _lim / 3.8):  # other level sets, as many across the frame at every zoom
        _bx.plot(_rr * np.cos(_th), _rr * np.sin(_th), color=lk.LIGHT, lw=0.8)
    cross_axes(_bx, (-_lim, _lim), (-_lim, _lim), "$x^1$", "$x^2$")
    if _Ra > 0:
        _bx.plot(_Ra * np.cos(_th), _Ra * np.sin(_th), color=lk.BLUE, lw=1.4)
        _t, _u = (-_a[1] / _Ra, _a[0] / _Ra), (_a[0] / _Ra, _a[1] / _Ra)
        _q = min(0.055 * _lim, 0.3 * _Ra)  # right-angle mark between v and the gradient
        _bx.plot([_a[0] + _q * _t[0], _a[0] + _q * (_t[0] + _u[0]), _a[0] + _q * _u[0]], [_a[1] + _q * _t[1], _a[1] + _q * (_t[1] + _u[1]), _a[1] + _q * _u[1]], color=lk.GREY, lw=0.8)
        vector(_bx, _a, (_a[0] + _grad[0], _a[1] + _grad[1]), lk.GREEN)
        _gap = 27 * abs(_u[1]) + 9 * abs(_u[0]) + 3  # its name beside the arrow, near its tip, on its left (the side of v)
        _bx.annotate(r"$\vec{\nabla} f(\vec{a})$", (2.5 * _a[0], 2.5 * _a[1]), textcoords="offset points", xytext=(-_gap * _u[1], _gap * _u[0]), ha="center", va="center", color=lk.GREEN, fontsize=13, zorder=5)
        vector(_bx, _a, (_a[0] + _v[0], _a[1] + _v[1]), lk.RED, r"$\vec{v}$", -35, r=14)  # its name beyond the tip, turned away from the circle
        _crowded = _Ra < 0.13 * _lim  # a very short a: its name would pile up on the others
        vector(_bx, (0, 0), _a, "black", None if _crowded else r"$\vec{a}$", -45, r=16)
        _c, _s = -_u[0], -_u[1]  # the circle's name on the side opposite a, just outside it
        _gap = 23 * abs(_c) + 8 * abs(_s) + 4
        _bx.annotate("$f^{-1}(R^2)$", (_Ra * _c, _Ra * _s), textcoords="offset points", xytext=(_gap * _c, _gap * _s), ha="center", va="center", color=lk.BLUE, fontsize=12, zorder=5)
    else:
        vector(_bx, (0, 0), _a, "black", r"$\vec{a}$", 0)

    lk.example(
        [
            r"$f(x^1, x^2) = (x^1)^2 + (x^2)^2$",
            r"> $\vec{\nabla} f(a^1, a^2) = \begin{bmatrix} 2a^1 \\ 2a^2 \end{bmatrix}$, so $f(\vec{x})$ increases fastest along the radial direction.",
            r"""
            > > $f^{-1}(r^2)$: &nbsp; $(x^1)^2 + (x^2)^2 = r^2$, &nbsp; $f^{-1}(R^2)$: &nbsp; $(x^1)^2 + (x^2)^2 = R^2$
            """,
            lk.figure(_fig1),
            lk.gap(),
            r"Direction of steepest descent, i.e., fastest decrease, of $f$ at $\vec{a}$:",
            r"""
            > $\leadsto$ &nbsp; $-\vec{\nabla} f(\vec{a}) = \begin{bmatrix} -2a^1 \\ -2a^2 \end{bmatrix}$
            """,
            lk.gap(),
            r"""
            Directions with no ascent or descent:

            > $\leadsto$ &nbsp; $\vec{v} = \begin{bmatrix} v^1 \\ v^2 \end{bmatrix}$ such that $\vec{\nabla} f(\vec{a}) \cdot \vec{v} = 0$ &nbsp; $\Longleftrightarrow$ &nbsp; $Df(\vec{a})(\vec{v}) = 0$

            > > $\vec{\nabla} f(\vec{a}) \cdot \vec{v} = 2a^1 v^1 + 2a^2 v^2 = 0$
            """,
            r"> > > $\Longleftrightarrow$ &nbsp; $v^2 = -{\large\tfrac{a^1}{a^2}} \, v^1$, assuming $a^2 \neq 0$.",
            r"> > $\vec{v} = \begin{bmatrix} v^1 \\ v^2 \end{bmatrix} \in \big( \vec{\nabla} f(\vec{a}) \big)^{\perp}$, the orthogonal complement of $\vec{\nabla} f(\vec{a})$, tangent to $f^{-1}(R^2) = \big\{ (x^1, x^2) \;\big|\; (x^1)^2 + (x^2)^2 = R^2 \big\}$.",
            lk.interactive(_fig2, controls=[ga1, ga2]),
        ],
        label="ex-steepest",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: level sets
    # section
    lk.section("Level sets and the gradient")
    return


@app.cell(hide_code=True)
def _(blank, lk, np):
    # module: level sets
    # theorem: the gradient is perpendicular to the level set
    _fig, _ax = blank(3.6, 2.0, (-2.3, 2.9), (-1.05, 1.85))
    _x = np.linspace(-2.1, 2.1, 100)
    _ax.plot(_x, -0.12 * _x**2 - 0.15 * _x, color=lk.BLUE, lw=1.4)
    _n = np.array([0.15, 1.0]) / np.hypot(0.15, 1.0)
    _tv = np.array([1.0, -0.15]) / np.hypot(0.15, 1.0)
    _sq = np.array([0.2 * _tv, 0.2 * _tv + 0.2 * _n, 0.2 * _n])
    _ax.plot(_sq[:, 0], _sq[:, 1], color=lk.GREY, lw=0.8)
    lk.arrow(_ax, (0, 0), tuple(1.4 * _n), lk.GREEN)
    _ax.plot(0, 0, "o", color="black", ms=4, zorder=4)
    _ax.text(0.38, 1.4, r"$\vec{\nabla} f(\vec{a})$", color=lk.GREEN, fontsize=13, ha="left", va="center")
    _ax.text(2.0, -0.55, r"$f^{-1}(b)$", color=lk.BLUE, fontsize=13, ha="left", va="bottom")
    _ax.text(-0.08, -0.1, r"$\vec{a}$", fontsize=13, ha="right", va="top")

    lk.proposition(
        [
            r"""
            Given $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ differentiable at $\vec{a}$ with $f(\vec{a}) = b$ and $\vec{\nabla} f(\vec{a}) \neq \vec{0}$, then

            > $\vec{\nabla} f(\vec{a})$ is perpendicular to $f^{-1}(b)$

            > $\vec{\nabla} f(\vec{a}) \perp f^{-1}(b)$
            """,
            lk.figure(_fig),
        ],
        label="thm-level-set",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # section
    lk.section("Practice")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # exercise: f = ln(x^1 x^2)
    lk.exercise(
        r"""
        $f(x^1, x^2) = \ln(x^1 x^2)$

        a) Compute $\dfrac{\partial f}{\partial x^1}$, $\dfrac{\partial f}{\partial x^2}$

        b) Where is $f$ $C^1$-smooth?

        c) For $\vec{a} = (1, 2)$, write the derivative and the gradient of $f$ at $\vec{a}$

        d) Find all $\vec{v} = \begin{bmatrix} v^1 \\ v^2 \end{bmatrix}$ for which $Df(\vec{a})(\vec{v}) = 0$

        e) Sketch $f^{-1}(\ln(2))$ and draw $\vec{\nabla} f(\vec{a})$ at $\vec{a}$
        """,
        label="ex-practice",
    )
    return


if __name__ == "__main__":
    app.run()
