/-
Copyright 2026 Frostbyrne. Released under the Apache License 2.0.
-/
import Mathlib
import FormalConjecturesForMathlib.Combinatorics.Hypergraph.Finite

/-!
# Erdős Problem 834 (Erdős–Lovász), both interpretations

Following R. Li, *On an Erdős–Lovász problem: 3-critical 3-graphs of minimum degree 7*
(arXiv:2512.24850):

* (i) transversal criticality: no `3`-uniform hypergraph with `τ = 3`, `τ(H - e) ≤ 2` for all
  edges, has minimum degree `≥ 7`. We prove the weighted **Bollobás set-pairs inequality**
  `∑ 1 / C(|Aᵢ|+|Bᵢ|, |Aᵢ|) ≤ 1` (by induction on the ground set), which gives `|E| ≤ 10`.
* (ii) colour criticality: Li's explicit 9-vertex hypergraph, checked by kernel computation.
-/

open Finset

namespace ErdosLean.Bollobas

variable {α ι : Type*} [DecidableEq α] [DecidableEq ι]

private theorem choose_identity (a b : ℕ) (hb : 1 ≤ b) :
    (b : ℝ) / ((a + (b - 1)).choose a) = (a + b : ℝ) / ((a + b).choose a) := by
  obtain ⟨b', rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  have h := Nat.choose_mul_succ_eq (a + b') a
  have h' : ((a + b').choose a : ℝ) * (a + b' + 1) = ((a + b' + 1).choose a) * (b' + 1) := by
    have e1 : a + b' + 1 - a = b' + 1 := by omega
    rw [e1] at h
    exact_mod_cast h
  have p1 : (0 : ℝ) < (a + b').choose a := by exact_mod_cast Nat.choose_pos (by omega)
  have p2 : (0 : ℝ) < (a + (b' + 1)).choose a := by exact_mod_cast Nat.choose_pos (by omega)
  rw [div_eq_div_iff p1.ne' p2.ne']
  have e2 : a + (b' + 1) = a + b' + 1 := by omega
  rw [e2] at p2 ⊢
  push_cast
  linarith

/-- **Bollobás set-pairs inequality** (weighted form). -/
theorem bollobas : ∀ (X : Finset α) (I : Finset ι) (A B : ι → Finset α),
    (∀ i ∈ I, A i ⊆ X) → (∀ i ∈ I, B i ⊆ X) →
    (∀ i ∈ I, Disjoint (A i) (B i)) →
    (∀ i ∈ I, ∀ j ∈ I, i ≠ j → (A i ∩ B j).Nonempty) →
    ∑ i ∈ I, (1 : ℝ) / (((A i).card + (B i).card).choose (A i).card) ≤ 1 := by
  suffices h : ∀ N : ℕ, ∀ (X : Finset α), X.card = N → ∀ (I : Finset ι) (A B : ι → Finset α),
      (∀ i ∈ I, A i ⊆ X) → (∀ i ∈ I, B i ⊆ X) →
      (∀ i ∈ I, Disjoint (A i) (B i)) →
      (∀ i ∈ I, ∀ j ∈ I, i ≠ j → (A i ∩ B j).Nonempty) →
      ∑ i ∈ I, (1 : ℝ) / (((A i).card + (B i).card).choose (A i).card) ≤ 1 from
    fun X => h X.card X rfl
  intro N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
  intro X hXN I A B hA hB hdisj hcross
  have hterm : ∀ i ∈ I, (1 : ℝ) / (((A i).card + (B i).card).choose (A i).card) ≤ 1 := by
    intro i _
    have : (1 : ℝ) ≤ (((A i).card + (B i).card).choose (A i).card) := by
      exact_mod_cast Nat.choose_pos (by omega)
    rw [div_le_one (by linarith)]
    exact this
  by_cases hI : I.card ≤ 1
  · calc ∑ i ∈ I, (1 : ℝ) / (((A i).card + (B i).card).choose (A i).card)
        ≤ I.card • (1 : ℝ) := Finset.sum_le_card_nsmul _ _ _ hterm
      _ ≤ 1 := by rw [nsmul_eq_mul, mul_one]; exact_mod_cast hI
  push_neg at hI
  -- every `A i`, `B i` is nonempty
  have hother : ∀ i ∈ I, ∃ j ∈ I, j ≠ i := by
    intro i hi
    by_contra hc
    push_neg at hc
    have : I ⊆ {i} := fun j hj => Finset.mem_singleton.mpr (hc j hj)
    have := Finset.card_le_card this
    rw [Finset.card_singleton] at this
    omega
  have hBne : ∀ i ∈ I, 1 ≤ (B i).card := by
    intro i hi
    obtain ⟨j, hj, hji⟩ := hother i hi
    obtain ⟨y, hy⟩ := hcross j hj i hi hji
    exact Finset.card_pos.mpr ⟨y, (Finset.mem_inter.mp hy).2⟩
  have hAne : ∀ i ∈ I, (A i).Nonempty := by
    intro i hi
    obtain ⟨j, hj, hji⟩ := hother i hi
    obtain ⟨y, hy⟩ := hcross i hi j hj (Ne.symm hji)
    exact ⟨y, (Finset.mem_inter.mp hy).1⟩
  obtain ⟨i0, hi0⟩ : I.Nonempty := Finset.card_pos.mp (by omega)
  obtain ⟨x0, hx0⟩ := hAne i0 hi0
  have hNpos : 0 < N := by
    rw [← hXN]; exact Finset.card_pos.mpr ⟨x0, hA i0 hi0 hx0⟩
  -- weights after deleting a vertex `x`
  set w : ι → α → ℝ := fun i x =>
    if x ∉ A i then (1 : ℝ) / (((A i).card + ((B i).erase x).card).choose (A i).card) else 0
    with hw
  -- the induction hypothesis, for every `x ∈ X`
  have hstep : ∀ x ∈ X, ∑ i ∈ I, w i x ≤ 1 := by
    intro x hx
    have := ih (X.erase x).card (by rw [Finset.card_erase_of_mem hx, hXN]; omega) (X.erase x) rfl
      (I.filter (fun i => x ∉ A i)) A (fun i => (B i).erase x)
      (by
        intro i hi
        obtain ⟨hiI, hxA⟩ := Finset.mem_filter.mp hi
        intro y hy
        exact Finset.mem_erase.mpr ⟨fun h => hxA (h ▸ hy), hA i hiI hy⟩)
      (by
        intro i hi
        exact Finset.erase_subset_erase _ (hB i (Finset.mem_filter.mp hi).1))
      (by
        intro i hi
        exact Finset.disjoint_of_subset_right (Finset.erase_subset _ _)
          (hdisj i (Finset.mem_filter.mp hi).1))
      (by
        intro i hi j hj hij
        obtain ⟨hiI, hxA⟩ := Finset.mem_filter.mp hi
        obtain ⟨y, hy⟩ := hcross i hiI j (Finset.mem_filter.mp hj).1 hij
        obtain ⟨hyA, hyB⟩ := Finset.mem_inter.mp hy
        refine ⟨y, Finset.mem_inter.mpr ⟨hyA, Finset.mem_erase.mpr ⟨?_, hyB⟩⟩⟩
        rintro rfl
        exact hxA hyA)
    rw [Finset.sum_filter] at this
    simpa [hw] using this
  -- each pair contributes exactly `N / C(a+b, a)` in total
  have hinner : ∀ i ∈ I, ∑ x ∈ X, w i x =
      (N : ℝ) * ((1 : ℝ) / (((A i).card + (B i).card).choose (A i).card)) := by
    intro i hi
    set a := (A i).card
    set b := (B i).card
    set u : ℝ := (1 : ℝ) / ((a + (b - 1)).choose a)
    set v : ℝ := (1 : ℝ) / ((a + b).choose a)
    have hpt : ∀ x ∈ X, w i x = (if x ∈ B i then u else 0) +
        (v - if x ∈ A i ∪ B i then v else 0) := by
      intro x _
      by_cases hxA : x ∈ A i
      · have hxB : x ∉ B i := Finset.disjoint_left.mp (hdisj i hi) hxA
        simp [hw, hxA, hxB]
      · by_cases hxB : x ∈ B i
        · simp [hw, hxA, hxB, Finset.card_erase_of_mem hxB, u, a, b]
        · have : (B i).erase x = B i := Finset.erase_eq_self.mpr hxB
          simp [hw, hxA, hxB, this, v, a, b]
    rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      Finset.sum_ite_mem, Finset.sum_ite_mem, Finset.inter_eq_right.mpr (hB i hi),
      Finset.inter_eq_right.mpr (Finset.union_subset (hA i hi) (hB i hi))]
    simp only [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
    have hU : ((A i ∪ B i).card : ℝ) = a + b := by
      have h1 := Finset.card_union_add_card_inter (A i) (B i)
      rw [Finset.disjoint_iff_inter_eq_empty.mp (hdisj i hi), Finset.card_empty, add_zero] at h1
      exact_mod_cast h1
    rw [hU, hXN]
    have hid := choose_identity a b (hBne i hi)
    have hbu : (b : ℝ) * u = (a + b) * v := by
      simp only [u, v, mul_one_div]
      exact hid
    linear_combination hbu
  have htotal : ∑ x ∈ X, ∑ i ∈ I, w i x ≤ N := by
    have := Finset.sum_le_card_nsmul X (fun x => ∑ i ∈ I, w i x) 1 hstep
    rw [nsmul_eq_mul, mul_one, hXN] at this
    exact this
  rw [Finset.sum_comm, Finset.sum_congr rfl hinner, ← Finset.mul_sum] at htotal
  have hN : (0 : ℝ) < N := by exact_mod_cast hNpos
  by_contra hc
  push_neg at hc
  nlinarith

end ErdosLean.Bollobas

namespace ErdosLean

open ErdosLean.Bollobas

/-- Sum of degrees equals the sum of edge sizes. -/
theorem sum_degree {n : ℕ} (H : Finset (Finset (Fin n))) :
    ∑ v : Fin n, H.hypergraphDegree v = ∑ e ∈ H, e.card := by
  unfold Finset.hypergraphDegree
  simp only [Finset.card_eq_sum_ones, Finset.sum_filter]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun e _ => ?_)
  rw [← Finset.sum_filter]
  congr 1
  ext v
  simp

/-- **Erdős Problem 834, part (i)** (transversal interpretation): no such hypergraph. -/
theorem erdos_834_i :
    ¬ ∃ (n : ℕ) (H : Finset (Finset (Fin n))),
    H.IsUniform 3 ∧ (H : Set (Finset (Fin n))).HasFiniteTransversal 3 ∧
      ¬ (H : Set (Finset (Fin n))).HasFiniteTransversal 2 ∧
      (∀ e ∈ H, (H.erase e : Set (Finset (Fin n))).HasFiniteTransversal 2) ∧
      ∀ v : Fin n, 7 ≤ H.hypergraphDegree v := by
  rintro ⟨n, H, hu, -, hnot, hcrit, hdeg⟩
  choose! S hScard hShit using hcrit
  -- `S e` misses `e`
  have hdisj : ∀ e ∈ H, Disjoint e (S e) := by
    intro e he
    rw [Finset.disjoint_left]
    intro y hye hyS
    apply hnot
    refine ⟨S e, hScard e he, ?_⟩
    intro f hf
    by_cases hfe : f = e
    · exact ⟨y, hyS, hfe ▸ hye⟩
    · exact hShit e he f (by simpa [Finset.coe_erase, hfe] using hf)
  have hcross : ∀ e ∈ H, ∀ f ∈ H, e ≠ f → (e ∩ S f).Nonempty := by
    intro e he f hf hef
    obtain ⟨y, hyS, hye⟩ := hShit f hf e (by simpa [Finset.coe_erase, hef] using he)
    exact ⟨y, Finset.mem_inter.mpr ⟨hye, hyS⟩⟩
  have hB := bollobas (Finset.univ : Finset (Fin n)) H id S (fun _ _ => Finset.subset_univ _)
    (fun _ _ => Finset.subset_univ _) hdisj hcross
  -- each term is at least `1/10`
  have hcardH : (H.card : ℝ) ≤ 10 := by
    have hlow : ∀ e ∈ H, (1 : ℝ) / 10 ≤ 1 / (((id e).card + (S e).card).choose (id e).card) := by
      intro e he
      have h3 : (id e).card = 3 := hu e he
      have h2 := hScard e he
      rw [h3]
      have hc : ((3 + (S e).card).choose 3 : ℝ) ≤ 10 := by
        interval_cases h : (S e).card <;> norm_num [Nat.choose]
      have hp : (0 : ℝ) < ((3 + (S e).card).choose 3) := by
        exact_mod_cast Nat.choose_pos (by omega)
      exact one_div_le_one_div_of_le hp hc
    have := Finset.card_nsmul_le_sum H _ _ hlow
    rw [nsmul_eq_mul] at this
    linarith
  -- degree sum
  have hsum := sum_degree H
  have hsum3 : ∑ e ∈ H, e.card = 3 * H.card := by
    rw [Finset.sum_congr rfl hu, Finset.sum_const, smul_eq_mul, mul_comm]
  have hlow : 7 * n ≤ ∑ v : Fin n, H.hypergraphDegree v := by
    have := Finset.card_nsmul_le_sum (Finset.univ : Finset (Fin n)) _ _ (fun v _ => hdeg v)
    simpa [mul_comm] using this
  have hH10 : H.card ≤ 10 := by exact_mod_cast hcardH
  have hn4 : n ≤ 4 := by omega
  -- on at most 4 vertices two vertices hit every triple
  apply hnot
  by_cases hn2 : n < 2
  · refine ⟨∅, by simp, ?_⟩
    intro e he
    have h3 : e.card = 3 := hu e he
    have : e.card ≤ n := by
      calc e.card ≤ (Finset.univ : Finset (Fin n)).card := Finset.card_le_univ e
        _ = n := Finset.card_fin n
    omega
  push_neg at hn2
  refine ⟨{⟨0, by omega⟩, ⟨1, by omega⟩}, Finset.card_le_two, ?_⟩
  intro e he
  have h3 : e.card = 3 := hu e he
  by_contra hc
  push_neg at hc
  have hsub : e ⊆ Finset.univ \ {⟨0, by omega⟩, ⟨1, by omega⟩} := by
    intro y hy
    simp only [Finset.mem_sdiff, Finset.mem_univ, true_and]
    intro hy'
    exact hc y hy' hy
  have := Finset.card_le_card hsub
  rw [Finset.card_sdiff (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin,
    Finset.card_pair (by simp [Fin.ext_iff])] at this
  omega

/-! ## Part (ii): Li's hypergraph -/

instance decProper {V C : Type*} [DecidableEq C] (H : Finset (Finset V)) (c : V → C) :
    Decidable (H.IsProperHypergraphColoring c) :=
  inferInstanceAs (Decidable (∀ e ∈ H, ∃ x ∈ e, ∃ y ∈ e, c x ≠ c y))

/-- R. Li's critically 3-chromatic 3-uniform hypergraph on 9 vertices (0-indexed). -/
def LiH : Finset (Finset (Fin 9)) :=
  {{0, 1, 2}, {0, 1, 8}, {0, 2, 7}, {0, 3, 5}, {0, 3, 7}, {0, 3, 8}, {0, 4, 6}, {0, 4, 7},
   {0, 4, 8}, {0, 5, 6}, {1, 2, 5}, {1, 2, 6}, {1, 3, 8}, {1, 4, 8}, {1, 5, 6}, {2, 3, 7},
   {2, 4, 7}, {2, 5, 6}, {3, 5, 7}, {3, 5, 8}, {4, 6, 7}, {4, 6, 8}}

/-- Witness 2-colourings: `EW i` has the `i`-th edge as its unique monochromatic edge. -/
def EW : Fin 22 → Fin 9 → Fin 2 :=
  ![![0, 0, 0, 0, 0, 1, 1, 1, 1],
  ![0, 0, 1, 1, 1, 0, 1, 0, 0],
  ![0, 1, 0, 1, 1, 0, 1, 0, 0],
  ![0, 0, 1, 0, 0, 0, 1, 1, 1],
  ![0, 0, 1, 0, 1, 1, 0, 0, 1],
  ![0, 1, 0, 0, 1, 1, 0, 1, 0],
  ![0, 0, 1, 0, 0, 1, 0, 1, 1],
  ![0, 0, 1, 1, 0, 0, 1, 0, 1],
  ![0, 1, 0, 1, 0, 0, 1, 1, 0],
  ![0, 1, 1, 1, 1, 0, 0, 0, 0],
  ![0, 1, 1, 1, 1, 1, 0, 0, 0],
  ![0, 1, 1, 1, 1, 0, 1, 0, 0],
  ![0, 1, 0, 1, 0, 0, 1, 1, 1],
  ![0, 1, 0, 0, 1, 1, 0, 1, 1],
  ![0, 1, 0, 0, 0, 1, 1, 1, 1],
  ![0, 0, 1, 1, 0, 0, 1, 1, 1],
  ![0, 0, 1, 0, 1, 1, 0, 1, 1],
  ![0, 0, 1, 0, 0, 1, 1, 1, 1],
  ![0, 1, 0, 1, 1, 1, 0, 1, 0],
  ![0, 0, 1, 1, 1, 1, 0, 0, 1],
  ![0, 1, 0, 1, 1, 0, 1, 1, 0],
  ![0, 0, 1, 1, 1, 0, 1, 0, 1]]

/-- Witness 2-colourings for vertex deletion: every monochromatic edge of `VW v` contains `v`. -/
def VW : Fin 9 → Fin 9 → Fin 2 :=
  ![![0, 0, 0, 0, 0, 1, 1, 1, 1],
  ![0, 0, 0, 0, 0, 1, 1, 1, 1],
  ![0, 0, 0, 0, 0, 1, 1, 1, 1],
  ![0, 0, 1, 0, 0, 0, 1, 1, 1],
  ![0, 0, 1, 0, 0, 1, 0, 1, 1],
  ![0, 0, 1, 0, 0, 0, 1, 1, 1],
  ![0, 0, 1, 0, 0, 1, 0, 1, 1],
  ![0, 0, 1, 0, 1, 1, 0, 0, 1],
  ![0, 0, 1, 1, 1, 0, 1, 0, 0]]

theorem liH_uniform : LiH.IsUniform 3 := by
  unfold Finset.IsUniform
  decide +kernel

theorem liH_degree : ∀ v : Fin 9, 7 ≤ LiH.hypergraphDegree v := by
  decide +kernel

theorem liH_three : LiH.HypergraphColorable 3 :=
  ⟨![0, 0, 1, 0, 0, 1, 2, 1, 1], by decide +kernel⟩

theorem liH_not_two : ¬ LiH.HypergraphColorable 2 := by
  rintro ⟨c, hc⟩
  have key : ∀ b0 b1 b2 b3 b4 b5 b6 b7 b8 : Fin 2,
      ¬ LiH.IsProperHypergraphColoring ![b0, b1, b2, b3, b4, b5, b6, b7, b8] := by
    decide +kernel
  have hc' : c = ![c 0, c 1, c 2, c 3, c 4, c 5, c 6, c 7, c 8] := by
    funext i
    fin_cases i <;> rfl
  rw [hc'] at hc
  exact key _ _ _ _ _ _ _ _ _ hc

theorem liH_edge_crit_aux : ∀ e ∈ LiH, ∃ i : Fin 22, (LiH.erase e).IsProperHypergraphColoring (EW i) := by
  decide +kernel

theorem liH_vertex_crit_aux : ∀ v : Fin 9, (LiH.filter (fun e ↦ v ∉ e)).IsProperHypergraphColoring (VW v) := by
  decide +kernel

theorem colorable_mono {V : Type*} [DecidableEq V] (H : Finset (Finset V)) {j k : ℕ} (hjk : j ≤ k)
    (h : H.HypergraphColorable j) : H.HypergraphColorable k := by
  obtain ⟨c, hc⟩ := h
  refine ⟨fun v => Fin.castLE hjk (c v), ?_⟩
  intro e he
  obtain ⟨x, hx, y, hy, hxy⟩ := hc e he
  exact ⟨x, hx, y, hy, fun h => hxy (Fin.castLE_injective hjk h)⟩

/-- **Erdős Problem 834, part (ii)** (chromatic interpretation): such a hypergraph exists. -/
theorem erdos_834_ii :
    ∃ (n : ℕ) (H : Finset (Finset (Fin n))),
    H.IsUniform 3 ∧ H.HasHypergraphChromaticNumber 3 ∧
      (∀ e ∈ H, (H.erase e).HypergraphColorable 2) ∧
      (∀ v : Fin n, (H.filter (fun e ↦ v ∉ e)).HypergraphColorable 2) ∧
      ∀ v : Fin n, 7 ≤ H.hypergraphDegree v := by
  refine ⟨9, LiH, liH_uniform, ⟨liH_three, ?_⟩, ?_, ?_, liH_degree⟩
  · intro j hj hcol
    exact liH_not_two (colorable_mono LiH (by omega) hcol)
  · intro e he
    obtain ⟨i, hi⟩ := liH_edge_crit_aux e he
    exact ⟨EW i, hi⟩
  · intro v
    exact ⟨VW v, liH_vertex_crit_aux v⟩

end ErdosLean
