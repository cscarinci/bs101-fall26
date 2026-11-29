import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS101 · Lecture 12 · The chain rule", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return (lk,)


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(12, "The chain rule")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap: differentiability of the four kinds of maps, and continuous partial derivatives
    lk.recap(
        r"• &nbsp; $f : \mathbb{R} \longrightarrow \mathbb{R}$ (single-variable scalar-valued) is differentiable at $x = a$ if",
        r"> $f'(a) = \displaystyle\lim_{x \to a} \frac{f(x) - f(a)}{x - a} \in \mathbb{R}$ is well-defined &nbsp; (slope of tangent line to $\mathrm{graph}(f)$ at $(a, f(a))$)",
        lk.gap(),
        r"• &nbsp; $f : \mathbb{R} \longrightarrow \mathbb{R}^m$ (path) with $f(x) = \begin{bmatrix} f^1(x) \\ \vdots \\ f^m(x) \end{bmatrix}$ is differentiable at $x = a$ if each component $f^i$ is differentiable at $x = a$:",
        r"> $\Longleftrightarrow$ &nbsp; $\displaystyle\lim_{x \to a} \frac{f(x) - f(a)}{x - a} = f'(a) = \begin{bmatrix} (f^1)'(a) \\ \vdots \\ (f^m)'(a) \end{bmatrix} \in \mathbb{R}^m$ &nbsp; (velocity vector of $f$ at $x = a$)",
        lk.gap(),
        r"• &nbsp; $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ (multivariable scalar-valued) is differentiable at $\vec{a} \in \mathbb{R}^n$ if",
        r"> $\displaystyle\lim_{\vec{x} \to \vec{a}} \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} = 0$, &nbsp; where $Df(\vec{a}) = \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\vec{a}) & \cdots & {\large\tfrac{\partial f}{\partial x^n}}(\vec{a}) \end{bmatrix} \in \mathrm{Mat}(1 \times n)$",
        lk.gap(),
        r"• &nbsp; $f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$ (multivariable vector-valued) with $f(\vec{x}) = \begin{bmatrix} f^1(\vec{x}) \\ \vdots \\ f^m(\vec{x}) \end{bmatrix}$ is differentiable at $\vec{a}$ if each component $f^i$ is differentiable at $\vec{a}$:",
        r"> $\Longleftrightarrow$ &nbsp; $\displaystyle\lim_{\vec{x} \to \vec{a}} \frac{\lVert f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a}) \rVert}{\lVert \vec{x} - \vec{a} \rVert} = 0$, &nbsp; where",
        r"""
        $$
        Df(\vec{a}) = \begin{bmatrix} Df^1(\vec{a}) \\ \vdots \\ Df^m(\vec{a}) \end{bmatrix} = \begin{bmatrix}
        {\large\tfrac{\partial f^1}{\partial x^1}}(\vec{a}) & {\large\tfrac{\partial f^1}{\partial x^2}}(\vec{a}) & \cdots & {\large\tfrac{\partial f^1}{\partial x^n}}(\vec{a})\\[6pt]
        {\large\tfrac{\partial f^2}{\partial x^1}}(\vec{a}) & {\large\tfrac{\partial f^2}{\partial x^2}}(\vec{a}) & \cdots & {\large\tfrac{\partial f^2}{\partial x^n}}(\vec{a})\\
        \vdots & \vdots & \ddots & \vdots\\
        {\large\tfrac{\partial f^m}{\partial x^1}}(\vec{a}) & {\large\tfrac{\partial f^m}{\partial x^2}}(\vec{a}) & \cdots & {\large\tfrac{\partial f^m}{\partial x^n}}(\vec{a})
        \end{bmatrix} \in \mathrm{Mat}(m \times n)
        $$
        """,
        r"> $\Longleftrightarrow$ &nbsp; $g(\vec{x}) = f(\vec{a}) + Df(\vec{a})(\vec{x} - \vec{a})$ is a good affine approximation to $f(\vec{x})$ near $\vec{a}$",
        lk.gap(),
        r"If all partial derivatives ${\large\tfrac{\partial f^i}{\partial x^j}}(\vec{x})$ are well-defined on an open ball around $\vec{a}$ and continuous at $\vec{a}$, then $f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$ is differentiable at $\vec{a}$.",
        title="So far",
        topic="Differentiability and the Jacobian matrix",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("MT 2.5, 2.6")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # section
    lk.section("The chain rule along a path")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: motivation
    # recall: the chain rule in one variable
    lk.recall(
        r"""
        By the single-variable chain rule, for $f, g : \mathbb{R} \longrightarrow \mathbb{R}$ with $f$ differentiable at $a$ and $g$ differentiable at $b = f(a)$, $g \circ f$ is differentiable at $a$ with

        $$
        (g \circ f)'(a) = g'(f(a)) \cdot f'(a).
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: motivation
    # prose: what we want to generalize, and where we start
    lk.prose(
        r"$\leadsto$ &nbsp; we want to generalize this to multivariable maps $f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$, $g : \mathbb{R}^m \longrightarrow \mathbb{R}^p$",
        r"$\leadsto$ &nbsp; start with a path $\gamma : \mathbb{R} \longrightarrow \mathbb{R}^n$ and a scalar-valued function $f : \mathbb{R}^n \longrightarrow \mathbb{R}$",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # theorem: chain rule for f o gamma
    lk.theorem(
        r"""
        If $\gamma : \mathbb{R} \longrightarrow \mathbb{R}^n$ is differentiable at $t = t_0$ and $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ is differentiable at $\vec{x} = \vec{a} = \gamma(t_0)$, then $g = f \circ \gamma : \mathbb{R} \longrightarrow \mathbb{R}$ is differentiable at $t = t_0$ with

        $$
        g'(t_0) = (f \circ \gamma)'(t_0) = \underbrace{Df(\gamma(t_0))}_{\mathbb{R}^n \to \mathbb{R}} \, \underbrace{(\gamma'(t_0))}_{\mathbb{R}^n}.
        $$
        """,
        title="Chain Rule Along Paths",
        label="thm-chain-path",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # proof: chain rule for f o gamma
    lk.proof(
        [
            r"Assuming $\gamma(t) \neq \gamma(t_0)$ near $t_0$:",
            r"""
            $$
            \begin{aligned}
            \frac{g(t) - g(t_0)}{t - t_0} &= \frac{f(\gamma(t)) - f(\gamma(t_0))}{t - t_0} = \frac{f(\gamma(t)) - f(\gamma(t_0))}{\lVert \gamma(t) - \gamma(t_0) \rVert} \cdot \frac{\lVert \gamma(t) - \gamma(t_0) \rVert}{t - t_0}\\[6pt]
            &= \underbrace{\frac{f(\gamma(t)) - f(\gamma(t_0)) - Df(\gamma(t_0))(\gamma(t) - \gamma(t_0))}{\lVert \gamma(t) - \gamma(t_0) \rVert}}_{\substack{\longrightarrow \, 0 \text{ since } \gamma \text{ continuous at } t_0\\ \text{and } f \text{ differentiable at } \vec{a} = \gamma(t_0)}} \cdot \underbrace{\frac{\lVert \gamma(t) - \gamma(t_0) \rVert}{t - t_0}}_{\mathclap{\substack{\longrightarrow \, \pm\lVert \gamma'(t_0) \rVert\\ \text{not } +\infty}}}\\[2.2em]
            &\qquad + \underbrace{Df(\gamma(t_0))}_{\mathclap{\text{constant matrix}}} \underbrace{\left( \frac{\gamma(t) - \gamma(t_0)}{t - t_0} \right)}_{\mathclap{\longrightarrow \, \gamma'(t_0)}}.
            \end{aligned}
            $$
            """,
            lk.gap(),
            r"""
            $$
            \begin{aligned}
            \Longrightarrow \quad \lim_{t \to t_0} \frac{g(t) - g(t_0)}{t - t_0} &= 0 + Df(\gamma(t_0))(\gamma'(t_0))\\[6pt]
            &= \begin{bmatrix} {\large\tfrac{\partial f}{\partial x^1}}(\gamma(t_0)) & \cdots & {\large\tfrac{\partial f}{\partial x^n}}(\gamma(t_0)) \end{bmatrix} \begin{bmatrix} (\gamma^1)'(t_0) \\ \vdots \\ (\gamma^n)'(t_0) \end{bmatrix}\\[6pt]
            &= \sum_{i=1}^{n} \frac{\partial f}{\partial x^i}(\gamma(t_0)) \, (\gamma^i)'(t_0).
            \end{aligned}
            $$
            """,
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # example: gamma(t) = (t^2, t^3), f = x^1 x^2
    lk.example(
        [
            r"""
            $\gamma(t) = \begin{bmatrix} t^2 \\ t^3 \end{bmatrix}$, &nbsp; $f(x^1, x^2) = x^1 x^2$

            $\gamma'(t_0) = \begin{bmatrix} 2t_0 \\ 3t_0^2 \end{bmatrix}$
            """,
            r"$Df(\vec{a}) = \begin{bmatrix} a^2 & a^1 \end{bmatrix}$, &nbsp; so at $\vec{a} = \gamma(t_0) = (t_0^2, t_0^3)$, &nbsp; $Df(\gamma(t_0)) = \begin{bmatrix} t_0^3 & t_0^2 \end{bmatrix}$",
            r"""
            > $\Longrightarrow$ &nbsp; $g(t) = (f \circ \gamma)(t) = f(t^2, t^3) = t^2 \cdot t^3 = t^5$

            > > also differentiable at $t = t_0$

            > > with $g'(t_0) = Df(\gamma(t_0))(\gamma'(t_0)) = \begin{bmatrix} t_0^3 & t_0^2 \end{bmatrix} \begin{bmatrix} 2t_0 \\ 3t_0^2 \end{bmatrix} = 2t_0^4 + 3t_0^4 = 5t_0^4$
            """,
        ],
        label="ex-chain-t5",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # example: helix and f = (x^2)^2 + (x^3)^2
    lk.example(
        r"""
        $\gamma(t) = \begin{bmatrix} t \\ \cos(t) \\ \sin(t) \end{bmatrix}$, &nbsp; $f(x^1, x^2, x^3) = (x^2)^2 + (x^3)^2$

        > $\Longrightarrow$ &nbsp; $(f \circ \gamma)(t) = 1$ &nbsp; $\Longrightarrow$ &nbsp; $(f \circ \gamma)'(t) = 0$

        $\gamma'(t) = \begin{bmatrix} 1 \\ -\sin(t) \\ \cos(t) \end{bmatrix}$, &nbsp; $Df(\vec{a}) = \begin{bmatrix} 0 & 2a^2 & 2a^3 \end{bmatrix}$

        > $\Longrightarrow$ &nbsp; $Df(\gamma(t))(\gamma'(t)) = \begin{bmatrix} 0 & 2\cos(t) & 2\sin(t) \end{bmatrix} \begin{bmatrix} 1 \\ -\sin(t) \\ \cos(t) \end{bmatrix}$

        > <span class='lk-ghost'>$\Longrightarrow$ &nbsp;</span>$\phantom{Df(\gamma(t))(\gamma'(t))} = 0 \cdot 1 + 2\cos(t)(-\sin(t)) + 2\sin(t)\cos(t) = 0.$
        """,
        label="ex-chain-helix",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule along a path
    # corollary: gradient perpendicular to level sets
    lk.corollary(
        [
            r"For $f : \mathbb{R}^n \longrightarrow \mathbb{R}$ differentiable at $\vec{a} \in \mathbb{R}^n$, $\vec{\nabla} f(\vec{a})$ is perpendicular to the level set through $\vec{a}$.",
            lk.gap(),
            r"$\leadsto$ &nbsp; suppose $f(\vec{a}) = b$ and $\gamma : \mathbb{R} \longrightarrow \mathbb{R}^n$ has $\gamma(t_0) = \vec{a}$ and $\mathrm{Im}(\gamma) \subseteq f^{-1}(b)$ (so $(f \circ \gamma)(t) = b$ for all $t$).",
            r"> $\Longrightarrow$ &nbsp; $\vec{\nabla} f(\vec{a}) \cdot \gamma'(t_0) = Df(\vec{a})(\gamma'(t_0)) = (f \circ \gamma)'(t_0) = 0$.",
        ],
        label="cor-gradient-level",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule
    # section
    lk.section("The general chain rule")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule
    # theorem: chain rule for g o f
    lk.theorem(
        [
            lk.rows(
                [
                    (r"$f : \mathbb{R}^n \longrightarrow \mathbb{R}^m$", r"differentiable at $\vec{a} \in \mathbb{R}^n$,"),
                    (r"$g : \mathbb{R}^m \longrightarrow \mathbb{R}^p$", r"differentiable at $\vec{b} = f(\vec{a}) \in \mathbb{R}^m$"),
                ]
            ),
            r"> $\Longrightarrow$ &nbsp; $g \circ f : \mathbb{R}^n \longrightarrow \mathbb{R}^p$ is differentiable at $\vec{a}$ with",
            r"""
            $$
            \underbrace{D(g \circ f)(\vec{a})}_{\mathrm{Mat}(p \times n)} = \underbrace{Dg(f(\vec{a}))}_{\mathrm{Mat}(p \times m)} \, \underbrace{Df(\vec{a})}_{\mathrm{Mat}(m \times n)} \qquad (\text{matrix multiplication!}).
            $$
            """,
        ],
        title="Chain Rule",
        label="thm-chain",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule
    # proof: chain rule for g o f
    lk.proof(
        [
            "Similar idea as the previous theorem:",
            r"""
            $$
            \begin{aligned}
            &\frac{(g \circ f)(\vec{x}) - (g \circ f)(\vec{a}) - Dg(f(\vec{a})) Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert}\\[4pt]
            &= \underbrace{\frac{(g \circ f)(\vec{x}) - (g \circ f)(\vec{a}) - Dg(f(\vec{a}))(f(\vec{x}) - f(\vec{a}))}{\lVert f(\vec{x}) - f(\vec{a}) \rVert}}_{\mathclap{\longrightarrow \, \vec{0}}} \, \underbrace{\frac{\lVert f(\vec{x}) - f(\vec{a}) \rVert}{\lVert \vec{x} - \vec{a} \rVert}}_{\mathclap{\substack{\text{does not go}\\ \text{to } +\infty}}}\\[1.8em]
            &\qquad + Dg(f(\vec{a})) \underbrace{\left( \frac{f(\vec{x}) - f(\vec{a}) - Df(\vec{a})(\vec{x} - \vec{a})}{\lVert \vec{x} - \vec{a} \rVert} \right)}_{\mathclap{\longrightarrow \, \vec{0}}}.
            \end{aligned}
            $$
            """,
            r"(This needs some care... not here!)",
            r"""
            > $\Longrightarrow$ &nbsp; $D(g \circ f)(\vec{a}) = Dg(f(\vec{a})) Df(\vec{a})$ defines a good affine approximation to $g \circ f$ at $\vec{a}$.
            """,
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: chain rule
    # example: g o f with f(x) = (x^1 x^2, x^1 + x^2), g(y) = (y^1)^2 - y^2
    lk.example(
        r"""
        $f(x^1, x^2) = \begin{bmatrix} x^1 x^2 \\ x^1 + x^2 \end{bmatrix}$, &nbsp; $g(y^1, y^2) = (y^1)^2 - y^2$

        > $\Longrightarrow$ &nbsp; $(g \circ f)(x^1, x^2) = g(x^1 x^2, x^1 + x^2) = (x^1 x^2)^2 - (x^1 + x^2)$

        $Df(\vec{x}) = \begin{bmatrix} x^2 & x^1 \\ 1 & 1 \end{bmatrix}$, &nbsp; $Dg(\vec{y}) = \begin{bmatrix} 2y^1 & -1 \end{bmatrix}$

        > $\Longrightarrow$ &nbsp; $Dg(f(\vec{x})) Df(\vec{x}) = \begin{bmatrix} 2x^1 x^2 & -1 \end{bmatrix} \begin{bmatrix} x^2 & x^1 \\ 1 & 1 \end{bmatrix}$

        > <span class='lk-ghost'>$\Longrightarrow$ &nbsp;</span>$\phantom{Dg(f(\vec{x})) Df(\vec{x})} = \begin{bmatrix} 2x^1 (x^2)^2 - 1 & 2(x^1)^2 x^2 - 1 \end{bmatrix}.$

        $D(g \circ f)(\vec{x}) = \begin{bmatrix} 2(x^1 x^2) x^2 - 1 & 2(x^1 x^2) x^1 - 1 \end{bmatrix}$
        """,
        label="ex-chain-matrices",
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
    # exercise: chain rule for an ellipse and a spiral
    lk.exercise(
        r"""
        Consider $\gamma(t) = \begin{bmatrix} 3\cos(t) \\ 2\sin(t) \end{bmatrix}$, &nbsp; $\sigma(t) = t\gamma(t) = \begin{bmatrix} 3t\cos(t) \\ 2t\sin(t) \end{bmatrix}$,

        $f(x^1, x^2) = {\large\tfrac{(x^1)^2}{9}} + {\large\tfrac{(x^2)^2}{4}}$, &nbsp; and &nbsp; $g(y^1, y^2) = \begin{bmatrix} y^1 \cos(y^2) \\ y^1 \sin(y^2) \end{bmatrix}$.

        a) Compute $\gamma'(t)$, $\sigma'(t)$, $\vec{\nabla} f(\vec{x})$, and $Dg(\vec{y})$

        b) Compute $(f \circ \gamma)'(t)$, $(f \circ \sigma)'(t)$, and $D(f \circ g)(\vec{y})$

        > i) via the chain rule

        > ii) directly as maps $f \circ \gamma : \mathbb{R} \longrightarrow \mathbb{R}$, $f \circ \sigma : \mathbb{R} \longrightarrow \mathbb{R}$, $f \circ g : \mathbb{R}^2 \longrightarrow \mathbb{R}$
        """,
        label="ex-practice",
    )
    return


if __name__ == "__main__":
    app.run()
