# A fixed torus can require arbitrarily large PL bordisms to a trivial end

**Q3961: no for every n>1, in both PL categories.** Fix n≥2. There is a family of maps on the same input manifold T^n, all admitting oriented null-bordisms, for which every unoriented PL bordism to a trivial end has at least 2g+n−1 simplices as g tends to infinity. The minimum complexity for this family is Θ_n(g). One may also use a single countably generated target group for the family.

**Source.** Jae Choon Cha and Geunho Lim, [*Quantitative bordism over acyclic groups and Cheeger–Gromov ρ-invariants*, Geometry & Topology 30 (2026), 1899–1929](https://doi.org/10.2140/gt.2026.30.1899), [Question 1.2, printed p.1900 (physical PDF p.3)](https://msp.org/gt/2026/30-5/gt-v30-n5-p05-s.pdf#page=3); [latest author version arXiv:2404.11885v3, Question 1.2, p.2](https://arxiv.org/pdf/2404.11885v3#page=2). Both versions specify “a constant depending only on n = dim M (independent of M, G and M → BG)”. The version of record and latest author version agree: this is the original group G, and the paper specifies both oriented and unoriented PL variants. The official PDF was checked November 29, 2026.

## Construction and existence
Let S_g be a compact oriented genus-g surface with one boundary circle, g≥1, and let
```
Y_g = S_g × T^(n−1).
```
It is a connected compact orientable PL (n+1)-manifold with boundary M_g=T^n. It is aspherical: S_g deformation retracts onto a bouquet of 2g circles and each factor is aspherical. Thus Y_g itself is a model of B G_g for G_g=F_(2g)×Z^(n−1). Give the fixed PL n-torus M=T^n the map f_g to Y_g identifying it with ∂Y_g and including the boundary. The identity of Y_g is an oriented PL null-bordism over G_g. If a nonempty trivial end is desired, remove an interior ball and first deform the identity map to be constant on that ball, keeping the boundary fixed (collapse a smaller ball radially within a larger coordinate ball).

## Lower bound valid even for unoriented W
Suppose W is any PL bordism from this M to a trivial end N over G_g. We may use the model Y_g for the classifying space: if another model is chosen, composing with a homotopy equivalence to Y_g and a relative boundary homotopy gives the same prescribed incoming map up to the usual collar adjustment. Work over F₂, so no orientability of W is needed. Replace the restriction of W→Y_g at N by the constant map to a point of ∂Y_g, along a path in the connected Y_g. This deformation extends over W while fixing M, by the homotopy extension property for the PL boundary collar. We now have a map of pairs
```
F:(W,∂W)→(Y_g,∂Y_g)
```
whose boundary restriction sends the mod-2 fundamental class of M to that of ∂Y_g and the positive-dimensional fundamental class of N to zero.

Let [W,∂W] be the mod-2 fundamental class summed over components. Naturality of the boundary homomorphisms gives
```
∂ F_*[W,∂W] = [∂Y_g] = ∂[Y_g,∂Y_g].
```
The relative top homology of Y_g is one-dimensional over F₂ and its boundary generator is nonzero, since ∂Y_g is a connected closed n-manifold. Therefore F_*[W,∂W]=[Y_g,∂Y_g].

For any nonzero α∈H¹(Y_g;F₂), Poincaré–Lefschetz duality gives β∈Hⁿ(Y_g,∂Y_g;F₂) with ⟨α∪β,[Y_g,∂Y_g]⟩=1. By naturality,
```
⟨F*α ∪ F*β,[W,∂W]⟩ = 1.
```
So F*α≠0 and H¹(Y_g;F₂) injects into H¹(W;F₂). Hence
```
dim H¹(W;F₂) ≥ dim H¹(Y_g;F₂) = 2g+n−1.
```
Any PL triangulation of W has at least that many edges, by its simplicial cochain dimension, so its total simplex count has the same lower bound. Even if complexity counted only top-dimensional simplices, each edge lies in a top simplex and the resulting lower bound would still tend to infinity. In contrast ∆(M)=∆(T^n) is fixed. This disproves a dimensional constant for each n≥2, in the unoriented category and hence also in the oriented category. For the matching O_n(g) bound on this family, give S_g a triangulation with O(g) simplices, for instance from its linear-size polygon or handle decomposition. The fixed triangulation on T^(n−1) and a simplicial prism subdivision of their product give O_n(g) simplices on Y_g, which itself supplies the oriented null-bordism.

## A single target group also suffices if countable generation is allowed
Let G_∞=F_∞×Z^(n−1), with a free basis extending the first 2g generators for every g. The inclusion i_g:G_g→G_∞ has a retraction r_g obtained by killing the other free generators. Compose f_g with B i_g. Existence follows by composing the explicit null-bordism with B i_g. Any proposed bordism over G_∞ to a trivial end would compose with B r_g to such a bordism over G_g with the same underlying manifold, so the same complexity lower bound holds. No analogous fixed finitely generated target is claimed.

## Status and comparison
The paper's own negative results in its §7 address dimension one. The main positive results allow special acyclic groups or enlargement; [Lim's later asphericalization result](https://arxiv.org/html/2609.25116v1) also changes the target and does not give a bound over the fixed original group. Our maps are even π₁-injective for g≥1, but our target groups are not acyclic and we do not allow enlargement. Scoped searches for higher-dimensional fixed-target counterexamples did not locate this construction. No priority certification or Lean formalization.
