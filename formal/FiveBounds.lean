import Five
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Rational bounds on the F(1,5) upper tail

Use the signs of the derivatives of the fifth and seventh degree arctangent
remainders. For u ≥ 1, reduce the angle by π/4 first. All decimal constants
in the statements denote exact rational numbers in ℝ.
-/
noncomputable section
open Set Real

namespace Zhou

def atanUpper5 (u : ℝ) : ℝ := u - u ^ 3 / 3 + u ^ 5 / 5

def atanLower7 (u : ℝ) : ℝ := atanUpper5 u - u ^ 7 / 7

theorem atanUpper5_deriv (u : ℝ) :
    HasDerivAt atanUpper5 (1 - u ^ 2 + u ^ 4) u := by
  have hu := hasDerivAt_id' u
  convert (hu.sub ((hu.pow 3).div_const 3)).add ((hu.pow 5).div_const 5) using 1
  · rfl
  norm_num

theorem atanUpper5_bound {u : ℝ} (hu : 0 ≤ u) : arctan u ≤ atanUpper5 u := by
  have hd (t : ℝ) :
      HasDerivAt (fun v => atanUpper5 v - arctan v) (t ^ 6 / (1 + t ^ 2)) t := by
    convert (atanUpper5_deriv t).sub (hasDerivAt_arctan t) using 1
    field_simp
    ring
  have h := monotone_of_hasDerivAt_nonneg hd (fun t => by positivity) hu
  simpa [atanUpper5, sub_nonneg] using h

theorem atanLower7_bound {u : ℝ} (hu : 0 ≤ u) : atanLower7 u ≤ arctan u := by
  have hd (t : ℝ) :
      HasDerivAt (fun v => arctan v - atanLower7 v) (t ^ 8 / (1 + t ^ 2)) t := by
    convert (hasDerivAt_arctan t).sub
      ((atanUpper5_deriv t).sub (((hasDerivAt_id' t).pow 7).div_const 7)) using 1
    · rfl
    norm_num
    field_simp
    ring
  have h := monotone_of_hasDerivAt_nonneg hd (fun t => by positivity) hu
  simpa [atanLower7, atanUpper5, sub_nonneg] using h

theorem fiveAtan_shift {u : ℝ} (hu : 1 ≤ u) :
    arctan u = π / 4 + arctan ((u - 1) / (u + 1)) := by
  have hp : 0 < u + 1 := by linarith
  have hs : 1 * ((u - 1) / (u + 1)) < 1 := by
    rw [one_mul, div_lt_iff₀ hp]
    linarith
  rw [← arctan_one, arctan_add hs]
  congr 1
  rw [eq_div_iff (sub_pos.mpr hs).ne']
  field_simp
  ring

theorem fiveTail_enclose {x a b l r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hax : 5 * a ^ 2 ≤ x) (hxb : x ≤ 5 * b ^ 2)
    (hleft : 2 * (arctan b + b / (1 + b ^ 2) +
      (2 / 3) * (b / (1 + b ^ 2) / (1 + b ^ 2))) < (1 - l) * π)
    (hright : (1 - r) * π < 2 * (arctan a + a / (1 + a ^ 2) +
      (2 / 3) * (a / (1 + a ^ 2) / (1 + a ^ 2)))) :
    l < fiveTail x ∧ fiveTail x < r := by
  have hu : a ≤ √(x / 5) := by
    rw [Real.le_sqrt ha (div_nonneg (by nlinarith) (by norm_num))]
    linarith
  have hv : √(x / 5) ≤ b := by rw [Real.sqrt_le_iff]; exact ⟨hb, by linarith⟩
  have h1 : fivePrimitive b < 1 - l := by
    rw [fivePrimitive, div_mul_eq_mul_div, div_lt_iff₀ Real.pi_pos]
    exact hleft
  have h2 : 1 - r < fivePrimitive a := by
    rw [fivePrimitive, div_mul_eq_mul_div, lt_div_iff₀ Real.pi_pos]
    exact hright
  unfold fiveTail
  exact ⟨lt_sub_comm.mpr ((fivePrimitive_strictMono.monotone hv).trans_lt h1),
    sub_lt_comm.mpr (h2.trans_le (fivePrimitive_strictMono.monotone hu))⟩

/- Each input interval covers both the closed half-unit rounding interval
and the entire unit truncation interval. We even include the right endpoint
of the latter for the enclosure. -/

theorem five_918_enclosure {x : ℝ} (hx : x ∈ Icc 9.175 9.19) :
    0.02902 < fiveTail x ∧ fiveTail x < 0.02912 := by
  apply fiveTail_enclose (a := 1.3546) (b := 1.3558) (by norm_num) (by norm_num)
  · exact le_trans (by norm_num) hx.1
  · exact le_trans hx.2 (by norm_num)
  · rw [fiveAtan_shift (by norm_num)]
    have h := atanUpper5_bound
      (u := (1.3558 - 1) / (1.3558 + 1)) (by norm_num)
    norm_num [atanUpper5] at h ⊢
    linarith only [h, Real.pi_gt_d6]
  · rw [fiveAtan_shift (by norm_num)]
    have h := atanLower7_bound
      (u := (1.3546 - 1) / (1.3546 + 1)) (by norm_num)
    norm_num [atanLower7, atanUpper5] at h ⊢
    linarith only [h, Real.pi_lt_d6]

theorem five_0943_enclosure {x : ℝ} (hx : x ∈ Icc 0.9425 0.944) :
    0.3755 < fiveTail x ∧ fiveTail x < 0.3764 := by
  apply fiveTail_enclose (a := 0.4341) (b := 0.4346) (by norm_num) (by norm_num)
  · exact le_trans (by norm_num) hx.1
  · exact le_trans hx.2 (by norm_num)
  · have h := atanUpper5_bound (u := 0.4346) (by norm_num)
    norm_num [atanUpper5] at h ⊢
    linarith only [h, Real.pi_gt_d6]
  · have h := atanLower7_bound (u := 0.4341) (by norm_num)
    norm_num [atanLower7, atanUpper5] at h ⊢
    linarith only [h, Real.pi_lt_d6]

theorem five_1076_enclosure {x : ℝ} (hx : x ∈ Icc 10.755 10.77) :
    0.0219 < fiveTail x ∧ fiveTail x < 0.02198 := by
  apply fiveTail_enclose (a := 1.4666) (b := 1.4677) (by norm_num) (by norm_num)
  · exact le_trans (by norm_num) hx.1
  · exact le_trans hx.2 (by norm_num)
  · rw [fiveAtan_shift (by norm_num)]
    have h := atanUpper5_bound
      (u := (1.4677 - 1) / (1.4677 + 1)) (by norm_num)
    norm_num [atanUpper5] at h ⊢
    linarith only [h, Real.pi_gt_d6]
  · rw [fiveAtan_shift (by norm_num)]
    have h := atanLower7_bound
      (u := (1.4666 - 1) / (1.4666 + 1)) (by norm_num)
    norm_num [atanLower7, atanUpper5] at h ⊢
    linarith only [h, Real.pi_lt_d6]

theorem five_0733_enclosure {x : ℝ} (hx : x ∈ Icc 0.7325 0.734) :
    0.4305 < fiveTail x ∧ fiveTail x < 0.4313 := by
  apply fiveTail_enclose (a := 0.3827) (b := 0.3832) (by norm_num) (by norm_num)
  · exact le_trans (by norm_num) hx.1
  · exact le_trans hx.2 (by norm_num)
  · have h := atanUpper5_bound (u := 0.3832) (by norm_num)
    norm_num [atanUpper5] at h ⊢
    linarith only [h, Real.pi_gt_d6]
  · have h := atanLower7_bound (u := 0.3827) (by norm_num)
    norm_num [atanLower7, atanUpper5] at h ⊢
    linarith only [h, Real.pi_lt_d6]

/-- The input may have been rounded to nearest (either endpoint allowed)
or truncated. The step is one unit in its last displayed place. -/
def fiveDisplay (f step x : ℝ) : Prop :=
  x ∈ Icc (f - step / 2) (f + step / 2) ∨ x ∈ Ico f (f + step)

/-- Closed nearest bin, so exclusion is independent of how ties are assigned. -/
def fiveNearest (p q : ℝ) : Prop := q ∈ Icc (p - 0.005) (p + 0.005)

/-- Truncation to two places for nonnegative probabilities. -/
def fiveTrunc (p q : ℝ) : Prop := q ∈ Ico p (p + 0.01)

theorem five_918_classification {x : ℝ} (hx : fiveDisplay 9.18 0.01 x) :
    ¬ fiveNearest 0.02 (fiveTail x) ∧ fiveTrunc 0.02 (fiveTail x) := by
  obtain ⟨hl, hr⟩ := five_918_enclosure (x := x) (by
    rcases hx with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith)
  simp only [fiveNearest, fiveTrunc, mem_Icc, mem_Ico]
  constructor
  · rintro ⟨_, hu⟩
    linarith
  · constructor <;> linarith

theorem five_0943_classification {x : ℝ} (hx : fiveDisplay 0.943 0.001 x) :
    ¬ fiveNearest 0.37 (fiveTail x) ∧ fiveTrunc 0.37 (fiveTail x) := by
  obtain ⟨hl, hr⟩ := five_0943_enclosure (x := x) (by
    rcases hx with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith)
  simp only [fiveNearest, fiveTrunc, mem_Icc, mem_Ico]
  constructor
  · rintro ⟨_, hu⟩
    linarith
  · constructor <;> linarith

theorem five_1076_classification {x : ℝ} (hx : fiveDisplay 10.76 0.01 x) :
    fiveNearest 0.02 (fiveTail x) ∧ fiveTrunc 0.02 (fiveTail x) := by
  obtain ⟨hl, hr⟩ := five_1076_enclosure (x := x) (by
    rcases hx with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith)
  simp only [fiveNearest, fiveTrunc, mem_Icc, mem_Ico]
  constructor
  · constructor <;> linarith
  · constructor <;> linarith

theorem five_0733_classification {x : ℝ} (hx : fiveDisplay 0.733 0.001 x) :
    fiveNearest 0.43 (fiveTail x) ∧ fiveTrunc 0.43 (fiveTail x) := by
  obtain ⟨hl, hr⟩ := five_0733_enclosure (x := x) (by
    rcases hx with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith)
  simp only [fiveNearest, fiveTrunc, mem_Icc, mem_Ico]
  constructor
  · constructor <;> linarith
  · constructor <;> linarith

end Zhou
