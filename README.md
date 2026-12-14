# erdos-lean — machine-checked proofs of solved Erdős problems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011705.svg)](https://doi.org/10.5281/zenodo.25011705)

Complete Lean 4 / Mathlib proofs (no `sorry`, no `native_decide`, only the standard axioms
`propext`, `Classical.choice`, `Quot.sound`) of Erdős problems whose statements are taken
**verbatim** from [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures).
That dependency is pinned at commit `0c7d822e`.
For every problem, `ErdosLean/CheckNNN.lean` imports the *unmodified* official statement and checks
`theorem … : type_of% @ErdosNNN.erdos_NNN := …`, followed by `#print axioms`. CI builds everything
from scratch on every push.

| Problem | Statement (formal-conjectures) | Result | Proof idea | Lean |
|---|---|---|---|---|
| [#603](https://www.erdosproblems.com/603) | `Erdos603.erdos_603` | **No uniform bound** on the number of colours | Edge sets of countably infinite cliques in `K_κ`, `κ = (2^C)⁺`, pairwise meet in `C(m,2) ≠ 2` edges; the **Erdős–Rado** relation `(2^κ)⁺ → (κ⁺)²_κ` gives a monochromatic one (argument due to GPT-5.4 Pro, prompted by Chojecki). Erdős–Rado vendored from Cameron Freer's [vaught-conjecture-palomar](https://github.com/cameronfreer/vaught-conjecture-palomar) (Apache-2.0) | [`Erdos603.lean`](ErdosLean/Erdos603.lean) |
| [#833](https://www.erdosproblems.com/833) | `Erdos833.erdos_833` | **Yes**, with `c = 1/32` | A self-contained finite (counting) **Lovász Local Lemma** in the variable model: if `8r(D−1) ≤ 2^r` then every `r`-uniform hypergraph of max degree `D` is 2-colourable (Erdős–Lovász 1975) | [`Erdos833.lean`](ErdosLean/Erdos833.lean) |
| [#834](https://www.erdosproblems.com/834) (i) | `Erdos834.erdos_834.parts.i` | **No** (transversal criticality) | Weighted **Bollobás set-pairs inequality** `∑ 1/C(aᵢ+bᵢ,aᵢ) ≤ 1`, proved by induction on the ground set ⇒ at most 10 edges ⇒ min degree ≤ 6 (R. Li 2025) | [`Erdos834.lean`](ErdosLean/Erdos834.lean) |
| [#834](https://www.erdosproblems.com/834) (ii) | `Erdos834.erdos_834.parts.ii` | **Yes** (colour criticality) | R. Li's 9-vertex hypergraph, with kernel-checked (`decide +kernel`) criticality certificates | [`Erdos834.lean`](ErdosLean/Erdos834.lean) |

## Reproduce

```sh
git clone https://github.com/Frostbyrne/erdos-lean && cd erdos-lean
lake exe cache get   # Mathlib cache
lake build           # prints the axiom report for every Check*.lean
```

The [CI workflow](.github/workflows/build.yml) runs exactly this. Its log contains lines such as
`'erdos_833_official' depends on axioms: [propext, Classical.choice, Quot.sound]`.

## Scope and limitations

* These are formalizations of results that were **already proved on paper**: Erdős–Lovász (1975)
  for #833, R. Li (arXiv:2512.24850) for #834, and the erdosproblems.com argument for #603. What's new is the machine-checked proof of
  the official formal statements, together with reusable components: a finite Lovász Local Lemma
  for hypergraph 2-colouring, and the weighted Bollobás set-pairs inequality.
* **Not the first formal proofs.** Earlier complete Lean proofs of these statements exist in
  [plby/lean-proofs](https://github.com/plby/lean-proofs) (Aug 2026) and
  [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents). The proofs here
  were written independently, with different arguments (a finite counting Local Lemma; induction proof
  of weighted Bollobás). They are offered as alternative, self-contained proofs, not as priority claims.
* The constant `c = 1/32` in #833 is chosen for proof convenience. The paper bound is
  `2^(r−1)/(4r)`; ours is `2^r/(8r) + 1`.

## License

Apache-2.0. Statements © The Formal Conjectures Authors (Apache-2.0).

## Computational results on open problems

- **Erdős #677** (open): no same-length coincidence M(m,k)=M(n,k), m ≥ n+k, for n ≤ 10^7 and 3 ≤ k ≤ 40, with
  all m covered via Farhi's bound. See [`search/erdos677/`](search/erdos677/README.md).
- **Erdős #475** (Graham's rearrangement conjecture): verified exhaustively for all primes p ≤ 43 (104.3 billion orbit classes at p = 43), independently audited. The general case is proved only for sufficiently large p, with no explicit threshold. See [`search/erdos475/`](search/erdos475/README.md).
- **Erdős #699** (case i = 3): any counterexample needs 4 | n, an odd part of O(n^{1/3}) and n > 10^18; no counterexample for odd n, for n ≡ 2 (mod 4), or for any n ≤ 10^18. Proved and independently verified. See [`search/erdos699/`](search/erdos699/README.md).
