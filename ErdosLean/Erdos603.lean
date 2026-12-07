/-
Copyright 2026 Frostbyrne. Released under the Apache License 2.0.

# Erdős Problem 603

For every cardinal `C` there is a family `F` of countably infinite sets, pairwise intersecting in
a number of elements different from `2`, such that every colouring of `⋃₀ F` with `C` colours
makes some member of `F` monochromatic.

Construction (GPT-5.4 Pro, erdosproblems.com/603): let `κ = max C ℵ₀` and let `S` be a
well-ordered set of cardinality `(2 ^ κ)⁺`. The ground set `V` is the set of edges
(pairs `a < b`) of the complete graph on `S`, and `F` consists of the edge sets `E X` of the
complete graphs on countably infinite `X ⊆ S`. Then `E X ∩ E Y = E (X ∩ Y)`, and the edge set of a
complete graph never has exactly `2` edges. Monochromatic members come from the Erdős–Rado
theorem `(2 ^ κ)⁺ → (κ⁺)²_κ` (vendored from cameronfreer/vaught-conjecture-palomar).
-/
import Mathlib
import ErdosLean.Vendor.PairErdosRadoGeneral

open Cardinal

namespace ErdosLean.E603

open FirstOrder.Combinatorics.PairERGen

/-- Edges of the complete graph on a linear order: ordered pairs `a < b`. -/
abbrev Edge (S : Type) [LinearOrder S] : Type := {p : S × S // p.1 < p.2}

/-- The edge set of the complete graph on `X`. -/
def E {S : Type} [LinearOrder S] (X : Set S) : Set (Edge S) := {p | p.1.1 ∈ X ∧ p.1.2 ∈ X}

variable {S : Type} [LinearOrder S]

theorem E_inter (X Y : Set S) : E X ∩ E Y = E (X ∩ Y) := by
  ext p
  simp only [E, Set.mem_inter_iff, Set.mem_setOf_eq]
  tauto

/-- Among two distinct edges of a complete graph there is a third one. -/
theorem third {Z : Set S} {a b c d : S} (hab : a < b) (hcd : c < d) (ha : a ∈ Z) (hb : b ∈ Z)
    (hc : c ∈ Z) (hd : d ∈ Z) (hne : (a, b) ≠ (c, d)) :
    ∃ e f, e < f ∧ e ∈ Z ∧ f ∈ Z ∧ (e, f) ≠ (a, b) ∧ (e, f) ≠ (c, d) := by
  rcases lt_trichotomy a c with h | rfl | h
  · by_cases hdb : d = b
    · subst hdb
      exact ⟨a, c, h, ha, hc, by simp [hcd.ne], by simp [h.ne]⟩
    · exact ⟨a, d, h.trans hcd, ha, hd, by simp [hdb], by simp [h.ne]⟩
  · rcases lt_trichotomy b d with h | rfl | h
    · exact ⟨b, d, h, hb, hd, by simp [hab.ne'], by simp [hab.ne']⟩
    · exact absurd rfl hne
    · exact ⟨d, b, h, hd, hb, by simp [hcd.ne'], by simp [hcd.ne']⟩
  · by_cases hbd : b = d
    · subst hbd
      exact ⟨c, a, h, hc, ha, by simp [h.ne], by simp [hab.ne]⟩
    · exact ⟨c, b, h.trans hab, hc, hb, by simp [h.ne], by simp [hbd]⟩

/-- The edge set of a complete graph never has exactly two elements. -/
theorem mk_E_ne_two (Z : Set S) : Cardinal.mk (E Z) ≠ 2 := by
  intro h
  obtain ⟨p, q, hpq, huniv⟩ := Cardinal.mk_eq_two_iff.mp h
  have key : ∀ r : E Z, r = p ∨ r = q := fun r => by
    have : r ∈ ({p, q} : Set (E Z)) := huniv ▸ Set.mem_univ r
    simpa using this
  obtain ⟨⟨⟨a, b⟩, hab⟩, ha, hb⟩ := p
  obtain ⟨⟨⟨c, d⟩, hcd⟩, hc, hd⟩ := q
  have hne : (a, b) ≠ (c, d) := fun h' => hpq (by
    simp only [Prod.mk.injEq] at h'
    obtain ⟨rfl, rfl⟩ := h'
    rfl)
  obtain ⟨e, f, hef, he, hf, h1, h2⟩ := third hab hcd ha hb hc hd hne
  rcases key ⟨⟨(e, f), hef⟩, he, hf⟩ with h' | h'
  · exact h1 (congrArg (fun r : E Z => r.1.1) h')
  · exact h2 (congrArg (fun r : E Z => r.1.1) h')

theorem mk_E [WellFoundedLT S] (X : Set S) (hc : X.Countable) (hi : X.Infinite) :
    Cardinal.mk (E X) = ℵ₀ := by
  have hcount : (E X).Countable := (hc.prod hc).preimage Subtype.val_injective
  have hinf : (E X).Infinite := by
    obtain ⟨a, haX, hmin⟩ : ∃ a ∈ X, ∀ y ∈ X, a ≤ y :=
      ⟨wellFounded_lt.min X hi.nonempty, wellFounded_lt.min_mem _ _,
        fun y hy => not_lt.mp (wellFounded_lt.not_lt_min _ _ hy)⟩
    have hi' : (X \ {a}).Infinite := hi.diff (Set.finite_singleton a)
    haveI := hi'.to_subtype
    refine Set.infinite_of_injective_forall_mem
      (f := fun y : ↥(X \ {a}) =>
        (⟨(a, y.1), lt_of_le_of_ne (hmin _ y.2.1) (fun h => y.2.2 h.symm)⟩ : Edge S)) ?_ ?_
    · intro y z h
      exact Subtype.ext (congrArg (fun p : Edge S => p.1.2) h)
    · intro y
      exact ⟨haX, y.2.1⟩
  haveI := hcount.to_subtype
  haveI := hinf.to_subtype
  exact Cardinal.mk_eq_aleph0 _

theorem pairEmbed_apply {x y : S} (h : x < y) : (pairEmbed h) 0 = x ∧ (pairEmbed h) 1 = y := by
  constructor
  · first | rfl | simp [pairEmbed]
  · first | rfl | simp [pairEmbed]

end ErdosLean.E603

namespace ErdosLean

open E603 FirstOrder.Combinatorics.PairERGen

theorem erdos_603 :
    ∀ C : Cardinal.{0}, ∃ (V : Type) (F : Set (Set V)),
    (∀ A ∈ F, Cardinal.mk A = ℵ₀) ∧
    F.Pairwise (fun (A B : Set V) ↦ Cardinal.mk ↥(A ∩ B) ≠ 2) ∧
    ⋃₀ F = Set.univ ∧
    ∀ c : V → C.out, ∃ A ∈ F, ∀ x ∈ A, ∀ y ∈ A, c x = c y := by
  intro C
  obtain ⟨κ, hκdef⟩ : ∃ κ : Cardinal.{0}, κ = max C ℵ₀ := ⟨_, rfl⟩
  have hκ : ℵ₀ ≤ κ := hκdef ▸ le_max_right _ _
  have hC : Cardinal.mk C.out ≤ κ := by
    rw [Cardinal.mk_out, hκdef]; exact le_max_left _ _
  haveI hSinf : Infinite (Source κ) :=
    Cardinal.infinite_iff.mpr (by rw [mk_source]; exact aleph0_le_succ_two_power hκ)
  refine ⟨Edge (Source κ),
    {A | ∃ X : Set (Source κ), X.Countable ∧ X.Infinite ∧ A = E X}, ?_, ?_, ?_, ?_⟩
  · rintro A ⟨X, hc, hi, rfl⟩
    exact mk_E X hc hi
  · rintro A ⟨X, -, -, rfl⟩ B ⟨Y, -, -, rfl⟩ -
    rw [E_inter]
    exact mk_E_ne_two _
  · apply Set.eq_univ_of_forall
    rintro ⟨⟨a, b⟩, hab⟩
    rw [Set.mem_sUnion]
    let g : ℕ ↪ Source κ := Infinite.natEmbedding (Source κ)
    refine ⟨E (insert a (insert b (Set.range g))), ⟨_, ?_, ?_, rfl⟩, ?_⟩
    · exact ((Set.countable_range g).insert b).insert a
    · exact (Set.infinite_range_of_injective g.injective).mono
        (fun x hx => Or.inr (Or.inr hx))
    · exact ⟨Or.inl rfl, Or.inr (Or.inl rfl)⟩
  · intro c
    haveI : Infinite (Order.succ κ).ord.ToType :=
      Cardinal.infinite_iff.mpr (by
        rw [Cardinal.mk_ord_toType]; exact hκ.trans (Order.le_succ κ))
    obtain ⟨f, b, hf⟩ := pairErdosRado_general κ hκ hC
      (fun e : Fin 2 ↪o Source κ => c ⟨(e 0, e 1), e.strictMono (by decide)⟩)
    let g : ℕ ↪ (Order.succ κ).ord.ToType := Infinite.natEmbedding _
    refine ⟨E (Set.range fun n => f (g n)), ⟨_, Set.countable_range _,
      Set.infinite_range_of_injective (f.injective.comp g.injective), rfl⟩, ?_⟩
    have H : ∀ p ∈ E (Set.range fun n => f (g n)), c p = b := by
      rintro ⟨⟨u, v⟩, huv⟩ ⟨hu, hv⟩
      obtain ⟨i, rfl⟩ : ∃ i, f (g i) = u := hu
      obtain ⟨j, rfl⟩ : ∃ j, f (g j) = v := hv
      have hij : g i < g j := f.lt_iff_lt.mp huv
      have hp := pairEmbed_apply (f.strictMono hij)
      calc c ⟨(f (g i), f (g j)), huv⟩
          = c ⟨((pairEmbed (f.strictMono hij)) 0, (pairEmbed (f.strictMono hij)) 1),
              (pairEmbed (f.strictMono hij)).strictMono (by decide)⟩ := by
            congr 1
            exact Subtype.ext (Prod.ext hp.1.symm hp.2.symm)
        _ = b := hf hij
    intro x hx y hy
    rw [H x hx, H y hy]

end ErdosLean
