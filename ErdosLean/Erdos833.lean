/-
Copyright 2026 Frostbyrne. Released under the Apache License 2.0.

# Erdős Problem 833 (Erdős–Lovász 1975)

Every `r`-uniform hypergraph with (weak) chromatic number `3` has a vertex of degree at least
`(1 + c)^r` for an absolute constant `c > 0`.  We prove this with `c = 1/32`.

The proof is a self-contained, purely finite (counting) version of the symmetric
Lovász Local Lemma in the "variable model", specialised to 2-colourings of hypergraphs:
if every edge has `r` vertices and every vertex lies in at most `D` edges, and
`8 r (D - 1) ≤ 2^r`, then the hypergraph is 2-colourable.
-/
import Mathlib
import FormalConjecturesForMathlib.Combinatorics.Hypergraph.Finite

open Finset

namespace ErdosLean.LLL

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The colouring `x` is constant on `e`. -/
def Mono (e : Finset V) (x : V → Bool) : Prop := ∀ a ∈ e, ∀ b ∈ e, x a = x b

instance (e : Finset V) : DecidablePred (Mono e) := fun x => by
  unfold Mono; infer_instance

/-- The colourings in which no edge of `S` is monochromatic. -/
def good (S : Finset (Finset V)) : Finset (V → Bool) :=
  univ.filter (fun x => ∀ f ∈ S, ¬ Mono f x)

/-- A set of colourings that does not depend on the colours of the vertices of `e`. -/
def Invariant (e : Finset V) (B : Finset (V → Bool)) : Prop :=
  ∀ x y : V → Bool, (∀ v, v ∉ e → x v = y v) → (x ∈ B ↔ y ∈ B)

section independence

variable (e : Finset V)

/-- Extend a colouring of the vertices outside `e` by `false` on `e`. -/
def ext (z : {v // v ∉ e} → Bool) : V → Bool := fun v => if h : v ∈ e then false else z ⟨v, h⟩

/-- Counting a predicate that splits along `e` / outside `e`. -/
theorem card_filter_split (B : Finset (V → Bool)) (hB : Invariant e B)
    (P : (V → Bool) → Prop) [DecidablePred P]
    (P' : ({v // v ∈ e} → Bool) → Prop) [DecidablePred P']
    (hP : ∀ x, P x ↔ P' (fun a => x a)) :
    (B.filter P).card =
      Fintype.card {y // P' y} * Fintype.card {z : {v // v ∉ e} → Bool // ext e z ∈ B} := by
  classical
  have h1 : (B.filter P).card = Fintype.card {x : V → Bool // P x ∧ x ∈ B} := by
    rw [Fintype.card_subtype]
    congr 1
    ext x
    simp [and_comm]
  rw [h1]
  let E := Equiv.piEquivPiSubtypeProd (fun v => v ∈ e) (fun _ => Bool)
  have h2 : ∀ x : V → Bool, (P x ∧ x ∈ B) ↔ (P' (E x).1 ∧ ext e (E x).2 ∈ B) := by
    intro x
    have hx : x ∈ B ↔ ext e (fun a => x a) ∈ B := by
      apply hB
      intro v hv
      simp [ext, hv]
    rw [hP x, hx]
    rfl
  rw [Fintype.card_congr (Equiv.subtypeEquiv (p := fun x => P x ∧ x ∈ B)
    (q := fun p : ({v // v ∈ e} → Bool) × ({v // v ∉ e} → Bool) => P' p.1 ∧ ext e p.2 ∈ B) E h2)]
  first
  | exact (Fintype.card_congr (Equiv.subtypeProdEquivProd (p := P') (q := fun z => ext e z ∈ B))).trans
      (Fintype.card_prod _ _)
  | exact (Fintype.card_congr (@Equiv.subtypeProdEquivProd _ _ P' (fun z => ext e z ∈ B))).trans
      (Fintype.card_prod _ _)
  | exact (Fintype.card_congr (@Equiv.subtypeProdEquivProd _ _ P' (fun z => ext e z ∈ B) _ _)).trans
      (Fintype.card_prod _ _)

theorem card_mono_subtype (he : e.Nonempty) :
    Fintype.card {y : {v // v ∈ e} → Bool // ∀ a b, y a = y b} = 2 := by
  obtain ⟨a0, ha0⟩ := he
  let F : Bool ≃ {y : {v // v ∈ e} → Bool // ∀ a b, y a = y b} :=
    { toFun := fun b => ⟨fun _ => b, fun _ _ => rfl⟩
      invFun := fun y => y.1 ⟨a0, ha0⟩
      left_inv := fun b => rfl
      right_inv := fun y => by
        apply Subtype.ext
        funext a
        exact y.2 _ _ }
  rw [← Fintype.card_congr F]
  simp

/-- Independence: the proportion of colourings in `B` that are monochromatic on `e` is
exactly `2 / 2^|e|`, provided `B` does not depend on the colours on `e`. -/
theorem card_filter_mono_mul (he : e.Nonempty) (B : Finset (V → Bool)) (hB : Invariant e B) :
    (B.filter (Mono e)).card * 2 ^ e.card = 2 * B.card := by
  classical
  have hM := card_filter_split e B hB (Mono e) (fun y => ∀ a b, y a = y b) (by
    intro x
    constructor
    · intro h a b
      exact h a a.2 b b.2
    · intro h a ha b hb
      exact h ⟨a, ha⟩ ⟨b, hb⟩)
  have hT := card_filter_split e B hB (fun _ => True) (fun _ => True) (fun _ => Iff.rfl)
  rw [Finset.filter_true_of_mem (fun _ _ => trivial)] at hT
  rw [hM, hT, card_mono_subtype e he]
  have : Fintype.card {y : {v // v ∈ e} → Bool // True} = 2 ^ e.card := by
    rw [Fintype.card_congr (Equiv.subtypeUnivEquiv (fun _ => trivial))]
    simp
  rw [this]
  ring

end independence

theorem card_filter_split_not {α : Type*} (s : Finset α) (p : α → Prop) [DecidablePred p] :
    (s.filter p).card + (s.filter (fun x => ¬ p x)).card = s.card := by
  first
  | exact Finset.filter_card_add_filter_neg_card_eq_card p
  | exact Finset.card_filter_add_card_filter_not p
  | exact Finset.card_filter_add_card_filter_neg p
  | (rw [← Finset.card_union_of_disjoint (Finset.disjoint_filter_filter_neg s s p),
        Finset.filter_union_filter_neg_eq])
  | (rw [← Finset.card_union_eq_card_add_card.mpr (Finset.disjoint_filter_filter_neg s s p),
        Finset.filter_union_filter_neg_eq])

theorem good_insert (e : Finset V) (S : Finset (Finset V)) :
    good (insert e S) = (good S).filter (fun x => ¬ Mono e x) := by
  ext x
  simp only [good, mem_filter, mem_univ, true_and, forall_mem_insert]
  tauto

theorem good_anti {S T : Finset (Finset V)} (h : S ⊆ T) : good T ⊆ good S := by
  intro x hx
  simp only [good, mem_filter, mem_univ, true_and] at hx ⊢
  exact fun f hf => hx f (h hf)

theorem invariant_good (e : Finset V) (S : Finset (Finset V)) (hS : ∀ f ∈ S, Disjoint f e) :
    Invariant e (good S) := by
  intro x y hxy
  have key : ∀ f ∈ S, (Mono f x ↔ Mono f y) := by
    intro f hf
    have hf' : ∀ v ∈ f, x v = y v := fun v hv =>
      hxy v (Finset.disjoint_left.mp (hS f hf) hv)
    constructor
    · intro h a ha b hb
      rw [← hf' a ha, ← hf' b hb]
      exact h a ha b hb
    · intro h a ha b hb
      rw [hf' a ha, hf' b hb]
      exact h a ha b hb
  simp only [good, mem_filter, mem_univ, true_and]
  constructor
  · intro h f hf
    rw [← key f hf]
    exact h f hf
  · intro h f hf
    rw [key f hf]
    exact h f hf

/-- The core inductive estimate of the Local Lemma. -/
theorem claim (H : Finset (Finset V)) (d : ℕ) (q y : ℝ) (hy0 : 0 ≤ y) (hyd : y * d ≤ 1)
    (hqy : q ≤ y * (1 - y * d))
    (hind : ∀ e ∈ H, ∀ B, Invariant e B →
      ((B.filter (Mono e)).card : ℝ) ≤ q * B.card)
    (hdeg : ∀ e ∈ H, (H.filter (fun f => f ≠ e ∧ ¬ Disjoint f e)).card ≤ d) :
    ∀ n : ℕ, ∀ S ⊆ H, S.card = n → ∀ e ∈ H,
      (((good S).filter (Mono e)).card : ℝ) ≤ y * (good S).card := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro S hS hn e he
  by_cases heS : e ∈ S
  · have : (good S).filter (Mono e) = ∅ := by
      apply Finset.filter_false_of_mem
      intro x hx
      simp only [good, mem_filter, mem_univ, true_and] at hx
      exact hx e heS
    rw [this, Finset.card_empty, Nat.cast_zero]
    positivity
  set S2 := S.filter (fun f => Disjoint f e) with hS2
  set S1 := S.filter (fun f => ¬ Disjoint f e) with hS1
  have hsub : good S ⊆ good S2 := good_anti (Finset.filter_subset _ _)
  have hinv : Invariant e (good S2) := invariant_good e S2 (fun f hf => (mem_filter.mp hf).2)
  have h1 : ((good S).filter (Mono e)).card ≤ ((good S2).filter (Mono e)).card :=
    card_le_card (Finset.filter_subset_filter _ hsub)
  have h2 := hind e he (good S2) hinv
  -- every colouring good for `S2` is good for `S` or monochromatic on some edge of `S1`
  have hcover : good S2 ⊆ good S ∪ S1.biUnion (fun f => (good S2).filter (Mono f)) := by
    intro x hx
    by_cases hall : ∀ f ∈ S1, ¬ Mono f x
    · apply Finset.mem_union_left
      have hx' := hx
      simp only [good, mem_filter, mem_univ, true_and] at hx' ⊢
      intro f hf
      by_cases hd : Disjoint f e
      · exact hx' f (mem_filter.mpr ⟨hf, hd⟩)
      · exact hall f (mem_filter.mpr ⟨hf, hd⟩)
    · push_neg at hall
      obtain ⟨f, hf, hmf⟩ := hall
      apply Finset.mem_union_right
      exact Finset.mem_biUnion.mpr ⟨f, hf, mem_filter.mpr ⟨hx, hmf⟩⟩
  have hb : ((good S2).card : ℝ) ≤ (good S).card +
      ∑ f ∈ S1, (((good S2).filter (Mono f)).card : ℝ) := by
    have := (card_le_card hcover).trans (card_union_le _ _)
    have h3 := card_biUnion_le (s := S1) (t := fun f => (good S2).filter (Mono f))
    exact_mod_cast this.trans (Nat.add_le_add_left h3 _)
  have hS1d : S1.card ≤ d := by
    refine le_trans (card_le_card ?_) (hdeg e he)
    intro f hf
    obtain ⟨hfS, hfd⟩ := mem_filter.mp hf
    refine mem_filter.mpr ⟨hS hfS, ?_, hfd⟩
    rintro rfl
    exact heS hfS
  have hsum : ∑ f ∈ S1, (((good S2).filter (Mono f)).card : ℝ) ≤
      S1.card * (y * (good S2).card) := by
    rcases Finset.eq_empty_or_nonempty S1 with h0 | hne
    · rw [h0]
      simp
    · have hlt : S2.card < n := by
        have hsplit := card_filter_split_not S (fun f => Disjoint f e)
        have : 0 < S1.card := Finset.card_pos.mpr hne
        have e1 : S2.card = (S.filter (fun f => Disjoint f e)).card := rfl
        have e2 : S1.card = (S.filter (fun x => ¬ (fun f => Disjoint f e) x)).card := rfl
        omega
      have := Finset.sum_le_card_nsmul S1 (fun f => (((good S2).filter (Mono f)).card : ℝ))
        (y * (good S2).card) (by
          intro f hf
          exact ih S2.card hlt S2 ((Finset.filter_subset _ _).trans hS) rfl f
            (hS (mem_filter.mp hf).1))
      simpa [nsmul_eq_mul] using this
  have hG2 : (0 : ℝ) ≤ (good S2).card := by positivity
  have hd1 : (S1.card : ℝ) ≤ d := by exact_mod_cast hS1d
  have key : (1 - y * d) * (good S2).card ≤ (good S).card := by
    have : (S1.card : ℝ) * (y * (good S2).card) ≤ d * (y * (good S2).card) :=
      mul_le_mul_of_nonneg_right hd1 (by positivity)
    nlinarith
  have h1' : (((good S).filter (Mono e)).card : ℝ) ≤ ((good S2).filter (Mono e)).card := by
    exact_mod_cast h1
  calc (((good S).filter (Mono e)).card : ℝ) ≤ q * (good S2).card := h1'.trans h2
    _ ≤ (y * (1 - y * d)) * (good S2).card := mul_le_mul_of_nonneg_right hqy hG2
    _ = y * ((1 - y * d) * (good S2).card) := by ring
    _ ≤ y * (good S).card := mul_le_mul_of_nonneg_left key hy0

theorem good_pos (H : Finset (Finset V)) (y : ℝ) (hy1 : y < 1)
    (hcl : ∀ S ⊆ H, ∀ e ∈ H, (((good S).filter (Mono e)).card : ℝ) ≤ y * (good S).card) :
    ∀ S ⊆ H, 0 < (good S).card := by
  intro S
  induction S using Finset.induction_on with
  | empty =>
    intro _
    have : good (∅ : Finset (Finset V)) = univ := by
      apply Finset.filter_true_of_mem
      intro x _ f hf
      simp at hf
    rw [this]
    exact Finset.univ_nonempty.card_pos
  | @insert e S heS ih =>
    intro hsub
    have hS : S ⊆ H := (Finset.subset_insert _ _).trans hsub
    have he : e ∈ H := hsub (Finset.mem_insert_self _ _)
    have hpos := ih hS
    have hc := hcl S hS e he
    have hsplit := card_filter_split_not (good S) (Mono e)
    rw [good_insert]
    have hR : (0 : ℝ) < ((good S).filter (fun x => ¬ Mono e x)).card := by
      have hsplit' : (((good S).filter (Mono e)).card : ℝ) +
          ((good S).filter (fun x => ¬ Mono e x)).card = (good S).card := by
        exact_mod_cast hsplit
      have hp : (0 : ℝ) < (good S).card := by exact_mod_cast hpos
      nlinarith
    exact_mod_cast hR

/-- **Finite symmetric Lovász Local Lemma for hypergraph 2-colouring.** -/
theorem colorable_of_maxDegree (H : Finset (Finset V)) (r D : ℕ) (hr : 2 ≤ r)
    (hu : H.IsUniform r) (hD : ∀ v, H.hypergraphDegree v ≤ D)
    (hcond : 8 * r * (D - 1) ≤ 2 ^ r) : H.HypergraphColorable 2 := by
  set d := r * (D - 1) with hd
  set t : ℝ := (2 : ℝ) ^ r with ht
  have ht0 : 0 < t := by positivity
  have ht4 : (4 : ℝ) ≤ t := by
    have : (2 : ℝ) ^ 2 ≤ 2 ^ r := pow_le_pow_right₀ (by norm_num) hr
    rw [ht]; nlinarith
  have h8d : (8 : ℝ) * d ≤ t := by
    rw [ht, hd]
    have : 8 * (r * (D - 1)) ≤ 2 ^ r := by rw [← mul_assoc]; exact hcond
    exact_mod_cast this
  set q : ℝ := 2 / t with hq
  have hq0 : 0 ≤ q := by positivity
  have hqt : q * t = 2 := by rw [hq]; field_simp
  -- degree bound
  have hdeg : ∀ e ∈ H, (H.filter (fun f => f ≠ e ∧ ¬ Disjoint f e)).card ≤ d := by
    intro e he
    have hsub : H.filter (fun f => f ≠ e ∧ ¬ Disjoint f e) ⊆
        e.biUnion (fun v => (H.filter (fun f => v ∈ f)).erase e) := by
      intro f hf
      obtain ⟨hfH, hfe, hdis⟩ := mem_filter.mp hf
      rw [Finset.not_disjoint_iff] at hdis
      obtain ⟨v, hvf, hve⟩ := hdis
      exact Finset.mem_biUnion.mpr ⟨v, hve, Finset.mem_erase.mpr ⟨hfe, mem_filter.mpr ⟨hfH, hvf⟩⟩⟩
    refine (card_le_card hsub).trans ((card_biUnion_le).trans ?_)
    have : ∀ v ∈ e, ((H.filter (fun f => v ∈ f)).erase e).card ≤ D - 1 := by
      intro v hv
      rw [Finset.card_erase_of_mem (mem_filter.mpr ⟨he, hv⟩)]
      have := hD v
      unfold Finset.hypergraphDegree at this
      omega
    refine (Finset.sum_le_card_nsmul _ _ _ this).trans ?_
    rw [smul_eq_mul, hu e he]
  -- independence
  have hind : ∀ e ∈ H, ∀ B, Invariant e B → ((B.filter (Mono e)).card : ℝ) ≤ q * B.card := by
    intro e he B hB
    have hne : e.Nonempty := by
      rw [← Finset.card_pos, hu e he]; omega
    have h := card_filter_mono_mul e hne B hB
    rw [hu e he] at h
    have h' : ((B.filter (Mono e)).card : ℝ) * t = 2 * B.card := by
      rw [ht]; exact_mod_cast h
    have : ((B.filter (Mono e)).card : ℝ) = q * B.card := by
      rw [hq]; field_simp; linarith
    exact this.le
  -- choose the parameter `y`
  obtain ⟨y, hy0, hyd, hqy, hy1⟩ : ∃ y : ℝ, 0 ≤ y ∧ y * d ≤ 1 ∧ q ≤ y * (1 - y * d) ∧ y < 1 := by
    rcases Nat.eq_zero_or_pos d with h0 | hpos
    · refine ⟨q, hq0, ?_, ?_, ?_⟩
      · rw [h0]; simp
      · rw [h0]; simp
      · rw [hq, div_lt_one ht0]; linarith
    · refine ⟨2 * q, by positivity, ?_, ?_, ?_⟩
      · have : (2 * q) * d * t = 4 * d := by
          calc (2 * q) * d * t = 2 * d * (q * t) := by ring
            _ = 4 * d := by rw [hqt]; ring
        have h' : (2 * q) * d * t ≤ t / 2 := by rw [this]; linarith
        nlinarith
      · have hdq : (2 * q) * d ≤ 1 / 2 := by
          have : (2 * q) * d * t = 4 * d := by
            calc (2 * q) * d * t = 2 * d * (q * t) := by ring
              _ = 4 * d := by rw [hqt]; ring
          by_contra hc
          push_neg at hc
          have : (1 / 2 : ℝ) * t < (2 * q) * d * t := mul_lt_mul_of_pos_right hc ht0
          linarith
        nlinarith
      · have hd1 : (1 : ℝ) ≤ d := by exact_mod_cast hpos
        have : (8 : ℝ) ≤ t := by linarith
        have : 2 * q * t = 4 := by linarith
        nlinarith
  have hcl := claim H d q y hy0 hyd hqy hind hdeg
  have hpos := good_pos H y hy1 (fun S hS e he => hcl S.card S hS rfl e he) H subset_rfl
  obtain ⟨x, hx⟩ := Finset.card_pos.mp hpos
  simp only [good, mem_filter, mem_univ, true_and] at hx
  refine ⟨fun v => if x v then 1 else 0, ?_⟩
  intro e he
  have := hx e he
  unfold Mono at this
  push_neg at this
  obtain ⟨a, ha, b, hb, hab⟩ := this
  refine ⟨a, ha, b, hb, ?_⟩
  cases hxa : x a <;> cases hxb : x b <;> simp_all

end ErdosLean.LLL

namespace ErdosLean

open ErdosLean.LLL

private theorem nat_lt_two_pow (k : ℕ) : k < 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ]; omega

/-- The arithmetic step: `2^r < 8 r (D-1)` forces `D ≥ 2^(⌊r/16⌋+1)`. -/
theorem degree_arith (r D : ℕ) (hr : 2 ≤ r) (h : 2 ^ r < 8 * r * (D - 1)) :
    2 ^ (r / 16 + 1) ≤ D := by
  have hD2 : 2 ≤ D := by
    by_contra hc
    push_neg at hc
    have : D - 1 = 0 := by omega
    rw [this, mul_zero] at h
    exact absurd h (Nat.not_lt_zero _)
  set k := r / 16 with hk
  rcases Nat.eq_zero_or_pos k with h0 | hkpos
  · rw [h0]; simpa using hD2
  by_contra hc
  push_neg at hc
  have hk1 : k + 1 ≤ 2 ^ k := nat_lt_two_pow k
  have hr16 : r < 2 ^ (k + 4) := by
    have h1 : r < 16 * (k + 1) := by omega
    have h2 : 16 * (k + 1) ≤ 16 * 2 ^ k := Nat.mul_le_mul_left _ hk1
    have h3 : (16 : ℕ) * 2 ^ k = 2 ^ (k + 4) := by ring
    omega
  have hD1 : D - 1 ≤ 2 ^ (k + 1) := by omega
  have hpow : 2 ^ (2 * k + 8) ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) (by omega)
  have : 8 * r * (D - 1) < 2 ^ r := by
    calc 8 * r * (D - 1) ≤ 8 * r * 2 ^ (k + 1) := Nat.mul_le_mul_left _ hD1
      _ = r * 2 ^ (k + 4) := by ring
      _ < 2 ^ (k + 4) * 2 ^ (k + 4) :=
          Nat.mul_lt_mul_of_pos_right hr16 (by positivity)
      _ = 2 ^ (2 * k + 8) := by ring
      _ ≤ 2 ^ r := hpow
  omega

theorem real_arith (r : ℕ) : (33 / 32 : ℝ) ^ r ≤ 2 ^ (r / 16 + 1) := by
  have h16 : (33 / 32 : ℝ) ^ 16 ≤ 2 := by norm_num
  have hmod : (33 / 32 : ℝ) ^ (r % 16) ≤ 2 :=
    (pow_le_pow_right₀ (by norm_num) (Nat.mod_lt r (by norm_num)).le).trans h16
  calc (33 / 32 : ℝ) ^ r = ((33 / 32 : ℝ) ^ 16) ^ (r / 16) * (33 / 32 : ℝ) ^ (r % 16) := by
        rw [← pow_mul, ← pow_add, Nat.div_add_mod]
    _ ≤ 2 ^ (r / 16) * 2 := by
        apply mul_le_mul (pow_le_pow_left₀ (by positivity) h16 _) hmod (by positivity)
          (by positivity)
    _ = 2 ^ (r / 16 + 1) := by rw [pow_succ]

/-- **Erdős Problem 833** (answer: yes, with `c = 1/32`). -/
theorem erdos_833 :
    ∃ c : ℝ, 0 < c ∧ ∀ r : ℕ, 2 ≤ r →
    ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
      H.IsUniform r → H.HasHypergraphChromaticNumber 3 →
        ∃ v : Fin n, (1 + c) ^ r ≤ (H.hypergraphDegree v : ℝ) := by
  refine ⟨1 / 32, by norm_num, ?_⟩
  intro r hr n H hu hchi
  have hnot : ¬ H.HypergraphColorable 2 := hchi.2 2 (by norm_num)
  set D := (Finset.univ : Finset (Fin n)).sup H.hypergraphDegree with hDdef
  have hD : ∀ v, H.hypergraphDegree v ≤ D := fun v => Finset.le_sup (Finset.mem_univ v)
  have hcond : 2 ^ r < 8 * r * (D - 1) := by
    by_contra hc
    push_neg at hc
    exact hnot (colorable_of_maxDegree H r D hr hu hD hc)
  have hbig := degree_arith r D hr hcond
  have hDpos : 0 < D := lt_of_lt_of_le (by positivity) hbig
  have hne : (Finset.univ : Finset (Fin n)).Nonempty := by
    by_contra h0
    rw [Finset.not_nonempty_iff_eq_empty] at h0
    rw [hDdef, h0, Finset.sup_empty] at hDpos
    exact lt_irrefl _ hDpos
  obtain ⟨v, -, hv⟩ := Finset.exists_mem_eq_sup _ hne H.hypergraphDegree
  refine ⟨v, ?_⟩
  rw [← hv, ← hDdef]
  have : (1 + 1 / 32 : ℝ) = 33 / 32 := by norm_num
  rw [this]
  refine (real_arith r).trans ?_
  exact_mod_cast hbig

end ErdosLean
