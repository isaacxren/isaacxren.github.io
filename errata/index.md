---
layout: with-nav
title: Errata
---

<link rel="stylesheet" href="https://fred-wang.github.io/MathFonts/TeXGyreSchola/mathfonts.css" />
<!-- <link rel="stylesheet" href="https://fred-wang.github.io/MathFonts/LatinModern/mathfonts.css" /> -->

Here is a list of errors in my [publications](/#papers) that have been reported
to me or that I have spotted.

_Note: This page uses MathML to render mathematical expressions._

### Koszul complexes and relative homological algebra of functors over posets

[Link to paper](https://doi.org/10.1007/s10208-024-09660-z)

1. Thank you to Tada Shunsuke for pointing out the following mistake.

    In &sect;4.4, we write that a functor <math><mi>F</mi><mo>:</mo><mi>J</mi><mo>&rightarrow;</mo><msub><ms>vect</ms><mi>K</mi></msub></math> is isomorphic to a subfunctor of <math><msub><mi>K</mi><mi>J</mi></msub></math> if, and only if, <math><mi>F</mi></math> is a filtration and <math><ms>dim</ms><mo>&#x2061;</mo><mo stretchy="false">(</mo><mi>a</mi><mo stretchy="false">)</mo><mo>&le;</mo><mn>1</mn></math> for every <math><mi>a</mi></math> in <math><mi>J</mi></math>. This does not hold in all generality: consider the functor <math><mi>F</mi></math> defined by
    <math display="block">
      <mtable>
        <mtr>
          <mtd><mi>K</mi></mtd>
          <mtd><mover><mo>&rightarrow;</mo><mn>1</mn></mover></mtd>
          <mtd><mi>K</mi></mtd>
        </mtr>
        <mtr>
          <mtd><mn class="mlabel">1</mn><mo>&downarrow;</mo></mtd>
          <mtd></mtd>
          <mtd><mo>&uparrow;</mo><mi class="mlabel">λ</mi></mtd>
        </mtr>
        <mtr>
          <mtd><mi>K</mi></mtd>
          <mtd><munder><mo>&leftarrow;</mo><mn>1</mn></munder></mtd>
          <mtd><mi>K</mi></mtd>
        </mtr>
      </mtable>
    </math>
    where <math><mi>λ</mi><mo>&isin;</mo><mi>K</mi><mo rspace="0pt">&setminus;</mo><mo stretchy="false">{</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="false">}</mo></math>. Then <math><mi>F</mi></math> is a filtration with pointwise dimension at most <math><mn>1</mn></math>, but is not isomorphic to a subfunctor of <math><msub><mi>K</mi><mi>J</mi></msub></math>. As a correction, we restrict the claim to the case where <math><mi>J</mi></math> is an upper semilattice. There is no impact on the rest of the paper.
2. In Proposition 5.13, we need the additional assumption that the nonzero values of the parameterization functor <math><ms>𝒯</ms><mo>:</mo><msup><mi>J</mi><ms>op</ms></msup><mo>&rightarrow;</mo><ms>Fun</ms><mo>&#x2061;</mo><mo stretchy="false">(</mo><mi>I</mi><mo>,</mo><msub><ms>vect</ms><mi>K</mi></msub><mo stretchy="false">)</mo></math> are all distinct. This assumption is needed for the rest of the paper. We may amend this error by adding the assumption to the definition of thin parameterization functors in &sect;5.8; we also check that the assumption holds for all of the examples in the paper.