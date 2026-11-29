import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS101 · Lecture 1 · The Cartesian n-space", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, mo


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(1, "The Cartesian $n$-space")
    return


@app.cell(hide_code=True)
def _(Figure, lk, mo):
    # Helpers of this lecture: the spaces R^1, R^2, R^3 with a point or an arrow, coordinate planes, and
    # labelled vectors from the origin

    def column(ax, x, y, entries, color, dy=0.3, w=0.2):
        """A column vector drawn at (x, y): stacked entries between two square brackets."""
        n = len(entries)
        top, bot = y + dy * n / 2, y - dy * n / 2
        for k, e in enumerate(entries):
            ax.text(x, top - dy * (k + 0.5), e, color=color, fontsize=13, ha="center", va="center")
        for s in (-1, 1):
            ax.plot([x + s * (w - 0.07), x + s * w, x + s * w, x + s * (w - 0.07)], [top, top, bot, bot], color=color, lw=0.9)

    def spaces(arrows):
        """R^1 and R^2 (drawn flat) beside R^3 (a rotatable view), with a point (arrows=False) or the arrow from
        the origin to it (arrows=True)."""
        fig1 = Figure(figsize=(2.0, 2.2), layout="constrained")
        fig2 = Figure(figsize=(2.15, 2.2), layout="constrained")
        a1, a2 = fig1.subplots(), fig2.subplots()
        a1.set_xlim(-0.5, 2.75)
        a2.set_xlim(-0.5, 2.95)
        for ax in (a1, a2):
            ax.set_ylim(-0.6, 2.65)
            ax.set_aspect("equal")
            ax.axis("off")

        # n = 1
        lk.arrow(a1, (-0.5, 0), (2.4, 0), "black", lw=0.9)
        a1.text(2.5, 0, r"$x$" if arrows else r"$\mathbb{R}$", fontsize=13, va="center")
        if arrows:
            lk.arrow(a1, (0, 0), (1.35, 0), lk.BLUE)
            column(a1, 0.68, 0.42, ("$x$",), lk.BLUE)
        a1.plot(0, 0, "o", color="black", ms=5, zorder=4)
        a1.plot(1.35, 0, "o", color=lk.BLUE, ms=5, zorder=4)
        a1.text(0, -0.18, "$0$", fontsize=13, ha="center", va="top")
        a1.text(1.35, -0.18, "$x$", fontsize=13, ha="center", va="top")

        # n = 2
        p = (1.35, 1.45)
        lk.arrow(a2, (-0.5, 0), (2.45, 0), "black", lw=0.9)
        lk.arrow(a2, (0, -0.5), (0, 2.35), "black", lw=0.9)
        # points: the axes are copies of R; arrows (n-vectors): the axes are the components x^1, x^2
        a2.text(2.55, 0, r"$x^1$" if arrows else r"$\mathbb{R}$", fontsize=13, va="center")
        a2.text(0, 2.43, r"$x^2$" if arrows else r"$\mathbb{R}$", fontsize=13, ha="center", va="bottom")
        a2.text(0.08, -0.15, "$(0, 0)$", fontsize=12, ha="left", va="top")
        if arrows:
            lk.arrow(a2, (0, 0), p, lk.BLUE)
            column(a2, 1.3, 0.60, ("$x^1$", "$x^2$"), lk.BLUE)
            a2.text(p[0] + 0.1, p[1] + 0.06, "$(x^1, x^2)$", fontsize=12, ha="left", va="bottom")
        else:
            a2.plot([p[0], p[0], 0], [0, p[1], p[1]], color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
            a2.text(p[0] + 0.12, -0.15, "$x^1$", fontsize=13, ha="left", va="top")
            a2.text(-0.12, p[1], "$x^2$", fontsize=13, ha="right", va="center")
            a2.text(p[0] + 0.1, p[1] + 0.06, r"$\vec{x} = (x^1, x^2)$", fontsize=12, ha="left", va="bottom")
        a2.plot(0, 0, "o", color="black", ms=5, zorder=4)
        a2.plot(*p, "o", color=lk.BLUE, ms=5, zorder=4)

        # n = 3
        q = (1.0, 1.8, 1.6)
        names = ("x^1", "x^2", "x^3") if arrows else (r"\mathbb{R}",) * 3
        axes = [((-0.5, 0, 0), (2.1, 0, 0), names[0], -150), ((0, -0.4, 0), (0, 2.3, 0), names[1], 0), ((0, 0, -0.4), (0, 0, 2.1), names[2], 90)]
        dots = [((0, 0, 0), "#000000"), (q, lk.BLUE)]
        origin = ((0, 0, 0), "(0, 0, 0)", "#000000", -60, 12)
        if arrows:
            space = lk.panel(
                1.0,
                arrows=[((0, 0, 0), q, lk.BLUE)],
                points=dots,
                axes=axes,
                texts=[origin, (q, "(x^1, x^2, x^3)", "#000000", 30, 7), (tuple(0.55 * c for c in q), r"\begin{bmatrix} x^1 \\ x^2 \\ x^3 \end{bmatrix}", lk.BLUE, 95, 12)],
            )
            alt = "the arrow from the origin to the point (x1, x2, x3) in R3, written as a column vector"
        else:
            floor = (q[0], q[1], 0)
            guides = [(q, floor), (floor, (q[0], 0, 0)), (floor, (0, q[1], 0)), (q, (0, 0, q[2]))]
            space = lk.panel(
                1.0,
                lines=[([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], lk.GREY, 1.0, [4, 3]) for a, b in guides],
                points=dots,
                axes=axes,
                texts=[origin, (q, r"\vec{x} = (x^1, x^2, x^3)", "#000000", 30, 7), ((q[0], 0, 0), "x^1", "#000000", 150), ((0, q[1], 0), "x^2", "#000000", 60), ((0, 0, q[2]), "x^3", "#000000", 180)],
            )
            alt = "the real space R3: three axes through the origin and a point x = (x1, x2, x3), with dashed lines to its coordinates on the axes"
        view = lk.turntable(30, 22, alt, [space], height=220, width=270, zoom=0.92)

        def subcap(n, name):
            if arrows:
                return ""
            return f'<div style="text-align: center; line-height: 1.35; margin-top: 0.15rem;">{mo.md(f"$n = {n}$<br>{name}").text}</div>'

        base = "display: flex; flex-direction: column; align-items: center;"
        c1 = f"flex: 0 1 190px; min-width: 145px; margin-right: 0.5rem; {base}"
        c2 = f"flex: 0 1 205px; min-width: 165px; {base}"
        c3 = f"flex: 0 1 270px; min-width: 240px; margin-left: -14px; {base}"
        return mo.Html(
            '<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-end; gap: 0.5rem 0.25rem;">'
            f'<div style="{c1}">{mo.as_html(fig1).text}{subcap(1, "the real line")}</div>'
            f'<div style="{c2}">{mo.as_html(fig2).text}{subcap(2, "the real plane")}</div>'
            f'<div style="{c3}"><div style="width: 100%; margin-bottom: -14px;">{view.text}</div>{subcap(3, "the real space")}</div></div>'
        )

    def plane(ax, lim, ticks):
        """Style a 2D axis as a coordinate plane with range [-lim, lim]."""
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.axhline(0, color="black", lw=0.8)
        ax.axvline(0, color="black", lw=0.8)
        ax.grid(True, color=lk.LIGHT, lw=0.6)
        ax.set_axisbelow(True)
        ax.set_xticks(ticks, [f"${k}$" for k in ticks])
        ax.set_yticks(ticks, [f"${k}$" for k in ticks])

    def vector(ax, tip, color, name, away=None):
        """Arrow from the origin (a dot when the vector is zero), named beside its tip: beyond the tip, or to the
        side of the arrow away from the vector `away` (no box behind the name)."""
        if tip[0] == 0 and tip[1] == 0:
            ax.plot(0, 0, "o", color=color, ms=4, zorder=4)
        else:
            lk.arrow(ax, (0, 0), tip, color)
        d = tip if away is None else (-tip[1], tip[0])
        if away is not None and d[0] * away[0] + d[1] * away[1] > 0:
            d = (-d[0], -d[1])
        r = (d[0] ** 2 + d[1] ** 2) ** 0.5
        d = (d[0] / r, d[1] / r) if r else (0.7, 0.7)
        ax.annotate(name, tip, textcoords="offset points", xytext=(9 * d[0], 9 * d[1]), color=color, fontsize=13,
                    ha="left" if d[0] > 0.3 else "right" if d[0] < -0.3 else "center", va="bottom" if d[1] > 0.3 else "top" if d[1] < -0.3 else "center", zorder=5)

    return plane, spaces, vector


@app.cell(hide_code=True)
def _(lk):
    # Controls of the interactive figure of the two operations.
    x1 = lk.slider(-4, 4, step=0.5, value=3, label="$x^1$")
    x2 = lk.slider(-4, 4, step=0.5, value=1, label="$x^2$")
    y1 = lk.slider(-4, 4, step=0.5, value=1, label="$y^1$")
    y2 = lk.slider(-4, 4, step=0.5, value=2.5, label="$y^2$")
    alpha = lk.slider(-2, 2, step=0.25, value=2, label=r"$\alpha$")
    return alpha, x1, x2, y1, y2


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # references
    lk.references("MT 1.1, 1.5")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # section
    lk.section(r"Points and vectors in $\mathbb{R}^n$")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # recall: the two operations on R
    lk.recall(
        [
            r"The real line $\mathbb{R}$ has two algebraic operations",
            r"""
            $$
            \begin{gathered}
            \begin{aligned}
            {+} : \mathbb{R} \times \mathbb{R} &\longrightarrow \mathbb{R}\\
            (\alpha, \beta) &\longmapsto \alpha + \beta
            \end{aligned}\\[6pt]
            \text{addition}
            \end{gathered}
            \qquad\qquad
            \begin{gathered}
            \begin{aligned}
            {\cdot} : \mathbb{R} \times \mathbb{R} &\longrightarrow \mathbb{R}\\
            (\alpha, \beta) &\longmapsto \alpha \cdot \beta
            \end{aligned}\\[6pt]
            \text{multiplication}
            \end{gathered}
            $$
            """,
            r"$\leadsto$ &nbsp; allow us to perform calculations with real numbers and real-valued functions and, eventually, allow us to define Calculus",
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # motivation: the first goal
    lk.prose(r"$\leadsto$ &nbsp; our first goal is to extend $+$ and $\cdot$ from real numbers to collections of real numbers")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # definition: the Cartesian n-space
    lk.definition(
        [
            r"For each $n \in \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, we define the **Cartesian $n$-space** $\mathbb{R}^n$ as the set of all ordered lists of $n$ real numbers ($n$-tuples)",
            r"$$ \mathbb{R}^n = \left\{\, \vec{x} = (x^1, x^2, \dots, x^n) \;\middle|\; x^i \in \mathbb{R}, \ \forall\, i = 1, 2, \dots, n \,\right\}. $$",
        ],
        label="def-cartesian",
    )
    return



@app.cell(hide_code=True)
def _(lk, spaces):
    # module: Cartesian n-space
    # example: n = 1, 2, 3, with the sketch of the real line, plane and space
    lk.example(
        [
            r"$n = 1$ &nbsp; $\leadsto$ &nbsp; $\mathbb{R}^1 = \mathbb{R} \ni x = (x^1)$, &nbsp; list of a single number",
            r"$n = 2$ &nbsp; $\leadsto$ &nbsp; $\mathbb{R}^2 = \mathbb{R} \times \mathbb{R} \ni \vec{x} = (x^1, x^2)$, &nbsp; ordered pairs of numbers &nbsp; (order matters! $(x^1, x^2) \neq (x^2, x^1)$ unless $x^1 = x^2$)",
            r"$n = 3$ &nbsp; $\leadsto$ &nbsp; $\mathbb{R}^3 \ni \vec{x} = (x^1, x^2, x^3)$, &nbsp; ordered triples",
            r"$\vdots$",
            lk.figure(spaces(False)),
        ]
    )
    return



@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # comments: points in n-space, and the need for another way to think about them
    lk.prose(
        r"$\leadsto$ &nbsp; geometrically, elements in $\mathbb{R}^n$ are points in an “$n$-dimensional” space with $n$ “orthogonal axes” intersecting at a single point (the origin)",
        r"$\leadsto$ &nbsp; to extend $+$ and $\cdot$ to $\mathbb{R}^n$, we need yet another way to think about its elements!",
    )
    return


@app.cell(hide_code=True)
def _(lk, spaces):
    # module: Cartesian n-space
    # remark: points as arrows from the origin, with the sketch of the arrows
    lk.remark(
        [
            r"Every element $\vec{x} \in \mathbb{R}^n$ can be realized as a unique arrow from the origin $\vec{0} = (0, \dots, 0)$.",
            lk.figure(spaces(True)),
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # n-vectors, and points versus arrows
    lk.prose(
        r"We will denote this arrow by an **$n$-vector**, written as an $n \times 1$ column matrix:",
        r"""
        $$
        \vec{x} = \begin{bmatrix} x^1 \\ \vdots \\ x^n \end{bmatrix} \in \mathrm{Mat}(\overset{\substack{\mathclap{n \text{ rows}} \\ \downarrow \\ \rule{0pt}{2pt}}}{n} \times \underset{\substack{\rule{0pt}{4pt} \\ \uparrow \\ \mathclap{1 \text{ column}}}}{1}).
        $$
        """,
        r"$\leadsto$ &nbsp; in this course there is no fundamental difference between “points in space” and “arrows from the origin”",
        r"$\leadsto$ &nbsp; we can think of it as a change in perspective",
        r"$\leadsto$ &nbsp; when the distinction matters, we will use",
        r"""
        $$
        \begin{array}{ccc}
        \vec{x} = (x^1, \dots, x^n) & \qquad \text{and} \qquad & \vec{x} = \begin{bmatrix} x^1 \\ \vdots \\ x^n \end{bmatrix}\\[6pt]
        \text{for points} & & \text{for arrows from the origin}
        \end{array}
        $$
        """,
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: vector operations
    # section
    lk.section("Vector operations")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: vector operations
    # definition: vector addition and scalar-vector multiplication
    lk.definition(
        [
            r"On $\mathbb{R}^n$ we can define two operations",
            r"""
            $$
            \begin{array}{ccc}
            {+} : \mathbb{R}^n \times \mathbb{R}^n \longrightarrow \mathbb{R}^n & \qquad \text{and} \qquad & \cdot : \mathbb{R} \times \mathbb{R}^n \longrightarrow \mathbb{R}^n\\[2pt]
            \text{vector addition} & & \text{scalar-vector multiplication}
            \end{array}
            $$
            """,
            "via",
            r"""
            $$
            \begin{array}{cc}
            \begin{bmatrix} x^1 \\ x^2 \\ \vdots \\ x^n \end{bmatrix} + \begin{bmatrix} y^1 \\ y^2 \\ \vdots \\ y^n \end{bmatrix} = \begin{bmatrix} x^1 + y^1 \\ x^2 + y^2 \\ \vdots \\ x^n + y^n \end{bmatrix} & \qquad \alpha \cdot \begin{bmatrix} x^1 \\ x^2 \\ \vdots \\ x^n \end{bmatrix} = \begin{bmatrix} \alpha x^1 \\ \alpha x^2 \\ \vdots \\ \alpha x^n \end{bmatrix}\\[4pt]
            \text{componentwise addition} & \qquad \text{componentwise multiplication}
            \end{array}
            $$
            """,
        ],
        label="def-operations",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # comments: scalars and n-vectors, and why n-vectors
    lk.prose(
        r"$\leadsto$ &nbsp; note that multiplication is defined between real numbers (**scalars**) and elements in $\mathbb{R}^n$ (**$n$-vectors**)",
        r"$\leadsto$ &nbsp; and the reason to use $n$-vectors (arrows from origin) here, instead of $n$-tuples (points in $n$-space), has to do with geometric interpretation",
    )
    return


@app.cell(hide_code=True)
def _(Figure, alpha, lk, plane, vector, x1, x2, y1, y2):
    # module: Cartesian n-space
    # figure: the parallelogram of x + y, and alpha x
    _x = (x1.value, x2.value)
    _y = (y1.value, y2.value)
    _s = (_x[0] + _y[0], _x[1] + _y[1])
    _ax_ = (alpha.value * _x[0], alpha.value * _x[1])

    # two plots of the same size, each with its own sliders under it (fixed limits so dragging sliders never shifts the layout)
    _fig_l, _fig_r = Figure(figsize=(3.2, 3.2)), Figure(figsize=(3.2, 3.2))
    _left, _right = _fig_l.add_axes((0.14, 0.12, 0.78, 0.78)), _fig_r.add_axes((0.14, 0.12, 0.78, 0.78))
    _lim = 11
    for _a in (_left, _right):
        plane(_a, _lim, range(-8, 9, 4))
    _left.plot([_x[0], _s[0], _y[0]], [_x[1], _s[1], _y[1]], color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
    vector(_left, _s, lk.GREEN, r"$\vec{x}+\vec{y}$")
    vector(_left, _x, lk.BLUE, r"$\vec{x}$", away=_y)
    vector(_left, _y, lk.RED, r"$\vec{y}$", away=_x)
    if abs(alpha.value) <= 1:
        vector(_right, _x, lk.BLUE, r"$\vec{x}$", away=(_x[1], -_x[0]))
        vector(_right, _ax_, lk.GREEN, r"$\alpha \cdot \vec{x}$")
    else:
        vector(_right, _ax_, lk.GREEN, r"$\alpha \cdot \vec{x}$")
        vector(_right, _x, lk.BLUE, r"$\vec{x}$", away=(_x[1], -_x[0]))

    lk.prose(lk.interactive([(_fig_l, [(x1, x2), (y1, y2)]), (_fig_r, [alpha])]))
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # comments: arrows, and the properties they carry
    lk.prose(
        r"$\leadsto$ &nbsp; we can interpret the operations in terms of arrows from the origin, not points",
        r"$\leadsto$ &nbsp; these carry most of the properties of the usual addition and multiplication in $\mathbb{R}$",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # theorem: properties of the operations
    lk.proposition(
        [
            r"For every $\vec{x}, \vec{y}, \vec{z} \in \mathbb{R}^n$ and $\alpha, \beta \in \mathbb{R}$:",
            r"""
            $$
            \begin{aligned}
            \text{i)}\quad &\left\{\begin{aligned} (\vec{x} + \vec{y}) + \vec{z} &= \vec{x} + (\vec{y} + \vec{z}), \\ \alpha \cdot (\beta \cdot \vec{x}) &= (\alpha \beta) \cdot \vec{x}, \end{aligned}\right. && (\text{associativity})\\[10pt]
            \text{ii)}\quad &\left\{\begin{aligned} (\alpha + \beta) \cdot \vec{x} &= \alpha \cdot \vec{x} + \beta \cdot \vec{x}, \\ \alpha \cdot (\vec{x} + \vec{y}) &= \alpha \cdot \vec{x} + \alpha \cdot \vec{y}, \end{aligned}\right. \qquad && (\text{distributivity})\\[10pt]
            \text{iii)}\quad &\vec{x} + \vec{y} = \vec{y} + \vec{x}, && (\text{commutativity})\\[8pt]
            \text{iv)}\quad &\vec{x} + \vec{0} = \vec{x}, \quad 1 \cdot \vec{x} = \vec{x}, && (\text{neutral operations})\\[8pt]
            \text{v)}\quad &0 \cdot \vec{x} = \vec{0}, \quad \alpha \cdot \vec{0} = \vec{0}. && (\text{null operations})
            \end{aligned}
            $$
            """,
        ],
        title="Basic Properties",
        label="thm-operations",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Cartesian n-space
    # proof
    lk.proof("exercise!")
    return


if __name__ == "__main__":
    app.run()
