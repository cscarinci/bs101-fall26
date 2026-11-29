import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS101 · Lecture 3 · Matrices and linear transformations", css_file="lecturekit/style.css")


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
    return Figure, lk


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(3, "Matrices and linear transformations")
    return


@app.cell(hide_code=True)
def _(Figure):
    # Helpers of this lecture: bare sketches

    def blank(w, h, xlim, ylim):
        """A figure with one bare axis (no frame) for sketches."""
        fig = Figure(figsize=(w, h), layout="constrained")
        ax = fig.subplots()
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        return fig, ax

    return (blank,)


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap: the dot product, norm, angle, and standard basis
    lk.recap(
        r"""
        $$
        \begin{aligned}
        \vec{x} \cdot \vec{y} &= x^1 y^1 + x^2 y^2 + \dots + x^n y^n,\\[6pt]
        \lVert \vec{x} \rVert &= \sqrt{\vec{x} \cdot \vec{x}}, && (\text{norm / length})\\[6pt]
        \theta(\vec{x}, \vec{y}) &= \arccos\left( \frac{\vec{x} \cdot \vec{y}}{\lVert \vec{x} \rVert \lVert \vec{y} \rVert} \right). && (\text{angle})
        \end{aligned}
        $$
        """,
        title="Last time",
        topic=r"Dot product in $\mathbb{R}^n$ &nbsp; $\cdot : \mathbb{R}^n \times \mathbb{R}^n \longrightarrow \mathbb{R}$",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("MT 1.2, 1.3")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: orthogonal frames
    # section
    lk.section("Orthogonal projections")
    return


@app.cell(hide_code=True)
def _(blank, lk):
    # module: orthogonal frames
    # decomposition along an orthogonal basis, with the sketch of the orthogonal projection of x onto the u direction
    _fig, _ax = blank(2.6, 1.5, (-0.3, 3.6), (-0.5, 2.2))
    _ax.plot([2, 2], [0, 1.8], color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
    lk.arrow(_ax, (0, 0), (3, 0), lk.RED)
    lk.arrow(_ax, (0, 0), (2, 0), lk.GREEN)
    lk.arrow(_ax, (0, 0), (2, 1.8), lk.BLUE)
    _ax.text(2.08, 1.88, r"$\vec{x}$", color=lk.BLUE, fontsize=13, ha="left", va="bottom")
    _ax.text(3.1, 0, r"$\vec{u}$", color=lk.RED, fontsize=13, ha="left", va="center")
    _ax.text(1.0, -0.14, r"$a\vec{u}$", color=lk.GREEN, fontsize=13, ha="center", va="top")

    lk.prose(
        r"Given non-zero pairwise orthogonal $\vec{u}, \vec{v}, \vec{w} \in \mathbb{R}^3$, every $\vec{x} \in \mathbb{R}^3$ decomposes as",
        r"$$ \vec{x} = a\vec{u} + b\vec{v} + c\vec{w}, \qquad a = \frac{\vec{x} \cdot \vec{u}}{\lVert \vec{u} \rVert^2}, \quad b = \frac{\vec{x} \cdot \vec{v}}{\lVert \vec{v} \rVert^2}, \quad c = \frac{\vec{x} \cdot \vec{w}}{\lVert \vec{w} \rVert^2}. $$",
        lk.figure(_fig),
        r"Here $a\vec{u} = \dfrac{\vec{x} \cdot \vec{u}}{\lVert \vec{u} \rVert^2} \vec{u} = \mathrm{proj}_{\vec{u}}(\vec{x})$ is the **orthogonal projection** of $\vec{x}$ onto $\vec{u}$.",
        r"> $\Longrightarrow$ &nbsp; $\vec{x} = \mathrm{proj}_{\vec{u}}(\vec{x}) + \mathrm{proj}_{\vec{v}}(\vec{x}) + \mathrm{proj}_{\vec{w}}(\vec{x})$ &nbsp; (sum of orthogonal projections onto an orthogonal frame)",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: matrices
    # section
    lk.section("Matrices")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: matrices
    # definition: m x n matrix
    lk.definition(
        [
            r"Given $m, n \in \mathbb{Z}_{>0}$, an $m \times n$ **matrix** is an array of numbers with $m$ rows and $n$ columns",
            r"$$ A = \begin{bmatrix} A^1{}_1 & A^1{}_2 & \cdots & A^1{}_n \\ A^2{}_1 & A^2{}_2 & \cdots & A^2{}_n \\ \vdots & \vdots & \ddots & \vdots \\ A^m{}_1 & A^m{}_2 & \cdots & A^m{}_n \end{bmatrix}, \qquad A^i{}_j \in \mathbb{R} \quad \forall \ \begin{matrix} i = 1, \dots, m, \\ j = 1, \dots, n, \end{matrix} $$",
            r"where $A^i{}_j$ is the entry in row $i$, column $j$, and we write $A \in \mathrm{Mat}(m \times n)$ ($m$ rows, $n$ columns).",
        ],
        label="def-matrix",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: matrices
    # motivation: why matrices
    lk.prose(
        "Why are we interested in matrices?",
        r"> $\leadsto$ &nbsp; they generalize vectors, extending addition and multiplication; vectors are $n \times 1$ matrices",
        r"> $\leadsto$ &nbsp; they give the simplest examples of multivariable functions",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: matrices
    # definition: addition and multiplication by a scalar
    lk.definition(
        [
            r"Given $A \in \mathrm{Mat}(m \times n)$, $B \in \mathrm{Mat}(m \times n)$, $\alpha \in \mathbb{R}$",
            r"> $\leadsto$ &nbsp; $A + B \in \mathrm{Mat}(m \times n)$ has components",
            r"$$ (A + B)^i{}_j = A^i{}_j + B^i{}_j, \qquad (\text{componentwise addition}) $$",
            r"> $\leadsto$ &nbsp; $\alpha A \in \mathrm{Mat}(m \times n)$ has components",
            r"$$ (\alpha A)^i{}_j = \alpha A^i{}_j. \qquad (\text{componentwise scalar multiplication}) $$",
        ],
        label="def-sum",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: matrices
    # example: sum and multiple
    lk.example(
        r"""
        $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}, \ B = \begin{bmatrix} 6 & 4 & 2 \\ 5 & 3 & 1 \end{bmatrix} \in \mathrm{Mat}(2 \times 3)$

        > $\leadsto$ &nbsp; $A + B = \begin{bmatrix} 7 & 6 & 5 \\ 9 & 8 & 7 \end{bmatrix}, \quad 3A = \begin{bmatrix} 3 & 6 & 9 \\ 12 & 15 & 18 \end{bmatrix}$
        """,
        label="ex-sum",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: multiplication
    # section
    lk.section("Matrix multiplication")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: multiplication
    # definition: matrix product
    lk.definition(
        [
            r"Given $A \in \mathrm{Mat}(m \times p)$, $B \in \mathrm{Mat}(p \times n)$",
            r"> $\leadsto$ &nbsp; $AB \in \mathrm{Mat}(m \times n)$ has components",
            r"$$ (AB)^i{}_j = A^i{}_1 B^1{}_j + A^i{}_2 B^2{}_j + \dots + A^i{}_p B^p{}_j \qquad (\text{sum of products of corresponding components}). $$",
        ],
        label="def-product",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: multiplication
    # example: a 2 x 3 times a 3 x 2 matrix
    lk.example(
        [
            r"$A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \in \mathrm{Mat}(2 \times 3), \qquad B = \begin{bmatrix} 1 & 0 \\ 0 & 3 \\ 2 & 0 \end{bmatrix} \in \mathrm{Mat}(3 \times 2)$",
            r"inner sizes match: $3 = 3$, needed to define $AB$",
            r"""
            $$
            \begin{aligned}
            AB = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 3 \\ 2 & 0 \end{bmatrix} &= \begin{bmatrix} 1 \times 1 + 2 \times 0 + 3 \times 2 & 1 \times 0 + 2 \times 3 + 3 \times 0 \\ 4 \times 1 + 5 \times 0 + 6 \times 2 & 4 \times 0 + 5 \times 3 + 6 \times 0 \end{bmatrix}\\[6pt]
            &= \begin{bmatrix} 7 & 6 \\ 16 & 15 \end{bmatrix} \in \mathrm{Mat}(2 \times 2).
            \end{aligned}
            $$
            """,
        ],
        label="ex-product",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: multiplication
    # remark: when products are defined, and non-commutativity
    lk.remark(
        [
            r"Most times we cannot multiply two matrices. For $A \in \mathrm{Mat}(m \times q)$ and $B \in \mathrm{Mat}(p \times n)$:",
            lk.rows(
                [
                    (r"•", r"$AB$ can only be defined if $p = q$", r"$\Longrightarrow$", r"$AB \in \mathrm{Mat}(m \times n)$"),
                    (r"•", r"$BA$ can only be defined if $m = n$", r"$\Longrightarrow$", r"$BA \in \mathrm{Mat}(p \times q)$"),
                ],
                indent=1,
            ),
            r"$\leadsto$ &nbsp; $p = q$ and $m = n \ \not\Longrightarrow \ AB = BA$ &nbsp; ($AB \in \mathrm{Mat}(n \times n)$, $BA \in \mathrm{Mat}(p \times p)$); &nbsp; $p = q = m = n \ \not\Longrightarrow \ AB = BA$.",
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: multiplication
    # example: two square matrices that do not commute
    lk.example(
        [
            r"$A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}, \ B = \begin{bmatrix} 5 & 0 \\ 1 & 1 \end{bmatrix} \in \mathrm{Mat}(2 \times 2)$",
            r"$$ \Longrightarrow \quad AB = \begin{bmatrix} 11 & 1 \\ 3 & 3 \end{bmatrix} \neq BA = \begin{bmatrix} 10 & 5 \\ 2 & 4 \end{bmatrix}. $$",
            r"Matrix multiplication is non-commutative even for square matrices.",
        ],
        label="ex-noncommutative",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # section
    lk.section("Linear transformations")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # remark: matrices transform vectors
    lk.remark(
        r"""
        matrix multiplication can “transform” vectors into other vectors

        > $A \in \mathrm{Mat}(m \times n)$ and $\vec{x} \in \mathbb{R}^n \approx \mathrm{Mat}(n \times 1)$

        > > $\Longrightarrow$ &nbsp; $A\vec{x} \in \mathrm{Mat}(m \times 1) \approx \mathbb{R}^m$

        > > $\Longrightarrow$ &nbsp; $A : \mathbb{R}^n \longrightarrow \mathbb{R}^m$ is a multivariable function!
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # example: a 2 x 3 matrix acting on a vector of R^3
    lk.example(
        r"""
        $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \in \mathrm{Mat}(2 \times 3), \quad \vec{x} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \in \mathbb{R}^3 = \mathrm{Mat}(3 \times 1)$

        $$
        \Longrightarrow \quad A\vec{x} = \begin{bmatrix} 1 + 4 + 9 \\ 4 + 10 + 18 \end{bmatrix} = \begin{bmatrix} 14 \\ 32 \end{bmatrix} \in \mathbb{R}^2 = \mathrm{Mat}(2 \times 1)
        $$
        """,
        label="ex-Ax",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # motivation: matrix functions are linear
    lk.prose(r"$\leadsto$ &nbsp; matrix multiplication always defines a linear function, a very special property.")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # definition: linear function
    lk.definition(
        r"""
        A function $f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$ is called **linear** if $\forall \, \vec{x}, \vec{y} \in \mathbb{R}^n$ and $\forall \, \alpha, \beta \in \mathbb{R}$

        $$
        f(\alpha \vec{x} + \beta \vec{y}) = \alpha f(\vec{x}) + \beta f(\vec{y}).
        $$
        """,
        label="def-linear",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # theorem: matrices and linear functions
    lk.theorem(
        r"Every function defined by an $m \times n$ matrix via matrix multiplication is linear. Conversely, every linear function $\mathbb{R}^n \longrightarrow \mathbb{R}^m$ is defined by an $m \times n$ matrix!",
        title="Matrix Representation of Linear Functions",
        label="thm-linear",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # proof: columns, A x as a combination of the columns, linearity; then the converse through the standard basis
    _col = lambda k: r"\begin{bmatrix} A^1{}_" + k + r" \\ A^2{}_" + k + r" \\ \vdots \\ A^m{}_" + k + r" \end{bmatrix}"
    lk.proof(
        [
            r"$$ A = \begin{bmatrix} A^1{}_1 & A^1{}_2 & \cdots & A^1{}_n \\ \vdots & \vdots & \ddots & \vdots \\ A^m{}_1 & A^m{}_2 & \cdots & A^m{}_n \end{bmatrix} = \begin{bmatrix} \vec{A}_1 & \vec{A}_2 & \cdots & \vec{A}_n \end{bmatrix} \in \mathrm{Mat}(m \times n) $$",
            r"where $\vec{A}_1, \dots, \vec{A}_n \in \mathbb{R}^m$ are the column vectors of $A$.",
            r"""
            $$
            \begin{aligned}
            \vec{x} = \begin{bmatrix} x^1 \\ x^2 \\ \vdots \\ x^n \end{bmatrix} \in \mathbb{R}^n \quad \Longrightarrow \quad A\vec{x} &= \begin{bmatrix} A^1{}_1 x^1 + A^1{}_2 x^2 + \dots + A^1{}_n x^n \\ A^2{}_1 x^1 + A^2{}_2 x^2 + \dots + A^2{}_n x^n \\ \vdots \\ A^m{}_1 x^1 + A^m{}_2 x^2 + \dots + A^m{}_n x^n \end{bmatrix}\\[6pt]
            &= x^1 """
            + _col("1")
            + " + x^2 "
            + _col("2")
            + r" + \dots + x^n "
            + _col("n")
            + r"""\\[6pt]
            &= x^1 \vec{A}_1 + x^2 \vec{A}_2 + \dots + x^n \vec{A}_n.
            \end{aligned}
            $$
            """,
            r"""
            $$
            \begin{aligned}
            A(\alpha \vec{x} + \beta \vec{y}) &= (\alpha x^1 + \beta y^1) \vec{A}_1 + \dots + (\alpha x^n + \beta y^n) \vec{A}_n\\
            &= \alpha A\vec{x} + \beta A\vec{y}.
            \end{aligned}
            $$
            """,
            lk.gap(),
            "For the converse direction:",
            r"""
            > $f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$ linear, and $\vec{e}_1, \dots, \vec{e}_n$ the standard basis of $\mathbb{R}^n$:

            > $\Longrightarrow$ &nbsp; $f(\vec{x}) = f(x^1 \vec{e}_1 + x^2 \vec{e}_2 + \dots + x^n \vec{e}_n), \quad \forall \, \vec{x} \in \mathbb{R}^n$

            > <span class='lk-ghost'>$\Longrightarrow$ &nbsp;</span>$\phantom{f(\vec{x})} = x^1 f(\vec{e}_1) + x^2 f(\vec{e}_2) + \dots + x^n f(\vec{e}_n)$

            > <span class='lk-ghost'>$\Longrightarrow$ &nbsp;</span>$\phantom{f(\vec{x})} = A\vec{x},$

            where $A = \begin{bmatrix} f(\vec{e}_1) & f(\vec{e}_2) & \cdots & f(\vec{e}_n) \end{bmatrix} \in \mathrm{Mat}(m \times n)$ has columns $\vec{A}_i = f(\vec{e}_i) \in \mathbb{R}^m$.
            """,
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # consequences: why linear functions matter
    lk.prose(
        r"$\leadsto$ &nbsp; linear functions, or linear transformations, are the simplest non-trivial multivariable functions",
        r"$\leadsto$ &nbsp; later, we will introduce derivatives of more general multivariable functions as their best linear approximations",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear
    # remark: products are compositions
    lk.remark(
        [
            "Matrix multiplication is the same as composition of linear transformations",
            r"""
            $$
            \begin{aligned}
            A &\in \mathrm{Mat}(m \times p) &&\leftrightsquigarrow \quad A : \mathbb{R}^p \longrightarrow \mathbb{R}^m,\\
            B &\in \mathrm{Mat}(p \times n) &&\leftrightsquigarrow \quad B : \mathbb{R}^n \longrightarrow \mathbb{R}^p,\\
            AB &\in \mathrm{Mat}(m \times n) &&\leftrightsquigarrow \quad A \circ B : \mathbb{R}^n \longrightarrow \mathbb{R}^m.
            \end{aligned}
            $$
            """,
            r"> $\leadsto$ &nbsp; another way to see that matrix multiplication is non-commutative!",
        ]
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
    # exercise: matrix of a linear map
    lk.exercise(
        r"""
        Let $f : \mathbb{R}^2 \longrightarrow \mathbb{R}^2$ be linear, with

        $$
        f(1, 1) = \begin{bmatrix} 3 \\ 1 \end{bmatrix} \quad \text{and} \quad f(1, -1) = \begin{bmatrix} 1 \\ 3 \end{bmatrix}.
        $$

        Find the matrix representation of $f$, and compute $f(2, -1)$.
        """,
        label="ex-practice-1",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # exercise: AB and BA
    lk.exercise(
        r"""
        Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$.

        Compute $AB$ and $BA$.

        Then find all vectors $\vec{x} \in \mathbb{R}^2$ such that $AB\vec{x} = BA\vec{x}$.

        Conclude that

        > $AB \neq BA$ &nbsp; $\nRightarrow$ &nbsp; $AB\vec{x} \neq BA\vec{x} \quad \forall \, \vec{x} \in \mathbb{R}^2$.
        """,
        label="ex-practice-2",
    )
    return


if __name__ == "__main__":
    app.run()
