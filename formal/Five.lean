import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

/-!
# Central F(1, 5) upper tail in the coordinate u = √(x / 5)

The starting law has density 16 / (3π (1 + u²)³) on u > 0. The statistic
is 5u². The proofs check the total mass, closed survival function and
strict monotonicity. The choice of reference law for any study result is
an external statistical assumption.
-/

noncomputable section
open MeasureTheory Set Real Filter Topology

namespace Zhou

def fiveDensity (u : ℝ) : ℝ := 16 / (3 * π * (1 + u ^ 2) ^ 3)

def fivePrimitive (u : ℝ) : ℝ :=
  (2 / π) * (arctan u + u / (1 + u ^ 2) + (2 / 3) * (u / (1 + u ^ 2) / (1 + u ^ 2)))

def fiveTail (x : ℝ) : ℝ := 1 - fivePrimitive (√(x / 5))

theorem fiveDensity_pos (u : ℝ) : 0 < fiveDensity u := by
  unfold fiveDensity
  positivity

theorem fivePrimitive_zero : fivePrimitive 0 = 0 := by simp [fivePrimitive]

theorem fivePrimitive_derivative (u : ℝ) :
    HasDerivAt fivePrimitive (fiveDensity u) u := by
  have hud : 1 + u ^ 2 ≠ 0 := by positivity
  have hi := hasDerivAt_id' u
  have hd := (hi.pow 2).const_add 1
  have hq := hi.div hd hud
  have hq2 := hq.div hd hud
  have h := (((hasDerivAt_arctan u).add hq).add
    (hq2.const_mul (2 / 3))).const_mul (2 / π)
  convert h using 1
  · rfl
  simp only [fiveDensity, Pi.div_apply, Pi.pow_apply, Nat.cast_ofNat, Nat.reduceSub, pow_one]
  field_simp
  ring

theorem fivePrimitive_strictMono : StrictMono fivePrimitive :=
  strictMono_of_hasDerivAt_pos fivePrimitive_derivative fiveDensity_pos

theorem fivePrimitive_integral (u : ℝ) :
    (∫ v in (0 : ℝ)..u, fiveDensity v) = fivePrimitive u := by
  have hc : Continuous fiveDensity := by
    unfold fiveDensity
    fun_prop (disch := intro u; positivity)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun v _ => fivePrimitive_derivative v) (hc.intervalIntegrable 0 u),
    fivePrimitive_zero, sub_zero]

theorem fivePrimitive_limit : Tendsto fivePrimitive atTop (𝓝 1) := by
  have hq : Tendsto (fun u : ℝ => u / (1 + u ^ 2)) atTop (𝓝 0) := by
    have hinv : Tendsto (fun u : ℝ => 1 / u) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop tendsto_id
    refine squeeze_zero' ?_ ?_ hinv
    · filter_upwards [eventually_gt_atTop (0 : ℝ)] with u hu using by positivity
    · filter_upwards [eventually_gt_atTop (0 : ℝ)] with u hu
      rw [div_le_div_iff₀ (by positivity) hu]
      nlinarith
  have hd : Tendsto (fun u : ℝ => 1 + u ^ 2) atTop atTop :=
    tendsto_atTop_add_const_left _ _ (tendsto_pow_atTop (by decide))
  have ha : Tendsto arctan atTop (𝓝 (π / 2)) :=
    tendsto_arctan_atTop.mono_right nhdsWithin_le_nhds
  have h := ((ha.add hq).add ((hq.div_atTop hd).const_mul (2 / 3))).const_mul (2 / π)
  have hm : (2 / π) * (π / 2 + 0 + (2 / 3) * 0) = 1 := by field_simp; ring
  rw [hm] at h
  exact h

theorem fiveTail_integral (x : ℝ) :
    fiveTail x = ∫ u in Ioi (√(x / 5)), fiveDensity u :=
  (integral_Ioi_of_hasDerivAt_of_nonneg' (fun u _ => fivePrimitive_derivative u)
    (fun u _ => (fiveDensity_pos u).le) fivePrimitive_limit).symm

theorem fiveTail_complement (x : ℝ) :
    fiveTail x = 1 - ∫ u in (0 : ℝ)..√(x / 5), fiveDensity u := by
  rw [fivePrimitive_integral, fiveTail]

theorem fiveDensity_mass : (∫ u in Ioi (0 : ℝ), fiveDensity u) = 1 := by
  rw [integral_Ioi_of_hasDerivAt_of_nonneg' (fun u _ => fivePrimitive_derivative u)
    (fun u _ => (fiveDensity_pos u).le) fivePrimitive_limit, fivePrimitive_zero, sub_zero]

theorem fiveTail_strictAntiOn : StrictAntiOn fiveTail (Ici 0) := by
  intro x hx y _ hxy
  exact sub_lt_sub_left (fivePrimitive_strictMono
    (sqrt_lt_sqrt (div_nonneg hx (by norm_num)) (div_lt_div_of_pos_right hxy (by norm_num)))) 1

theorem fiveTail_event (x : ℝ) :
    fiveTail x = ∫ u in {u : ℝ | 0 < u ∧ x < 5 * u ^ 2}, fiveDensity u := by
  have hset : {u : ℝ | 0 < u ∧ x < 5 * u ^ 2} = Ioi (√(x / 5)) := by
    ext u
    change 0 < u ∧ x < 5 * u ^ 2 ↔ √(x / 5) < u
    constructor
    · rintro ⟨hu, hx⟩
      rw [Real.sqrt_lt' hu, div_lt_iff₀ (by norm_num), mul_comm]
      exact hx
    · intro h
      have hu := lt_of_le_of_lt (Real.sqrt_nonneg _) h
      rw [Real.sqrt_lt' hu, div_lt_iff₀ (by norm_num), mul_comm] at h
      exact ⟨hu, h⟩
  rw [hset, fiveTail_integral]

theorem fiveTail_bounds (x : ℝ) : 0 < fiveTail x ∧ fiveTail x ≤ 1 := by
  unfold fiveTail
  have h : fivePrimitive 0 ≤ fivePrimitive (√(x / 5)) :=
    fivePrimitive_strictMono.monotone (Real.sqrt_nonneg _)
  rw [fivePrimitive_zero] at h
  exact ⟨sub_pos.mpr (fivePrimitive_strictMono.gt_of_tendsto fivePrimitive_limit _),
    sub_le_self _ h⟩

theorem fiveTail_zero : fiveTail 0 = 1 := by simp [fiveTail, fivePrimitive_zero]

theorem fiveTail_limit : Tendsto fiveTail atTop (𝓝 0) := by
  have ht : Tendsto (fun x : ℝ => √(x / 5)) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp (tendsto_id.atTop_div_const (by norm_num : (0 : ℝ) < 5))
  have h := (fivePrimitive_limit.comp ht).const_sub 1
  rw [sub_self] at h
  exact h

/-- The original statistic has support x > 0. -/
def fiveStatDensity (x : ℝ) : ℝ :=
  8 / (3 * π * √(5 * x) * (1 + x / 5) ^ 3)

theorem fiveStat_derivative {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fun y : ℝ => fivePrimitive (√(y / 5))) (fiveStatDensity x) x := by
  have hs : √(5 * x) = 5 * √(x / 5) := by
    calc
      _ = √((5 : ℝ) ^ 2 * (x / 5)) := by congr 1; ring
      _ = _ := by
        rw [Real.sqrt_mul (by positivity), Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 5)]
  have hd := ((hasDerivAt_id' x).div_const 5).sqrt (by positivity)
  have h := (fivePrimitive_derivative _).comp x hd
  convert h using 1
  · rfl
  unfold fiveStatDensity fiveDensity
  rw [hs, Real.sq_sqrt (by positivity)]
  field_simp
  norm_num

theorem fiveTail_statIntegral {a : ℝ} (ha : 0 ≤ a) :
    fiveTail a = ∫ x in Ioi a, fiveStatDensity x := by
  have hcont : Continuous (fun x : ℝ => fivePrimitive (√(x / 5))) :=
    (show Continuous fivePrimitive from continuous_iff_continuousAt.mpr
      (fun u => (fivePrimitive_derivative u).continuousAt)).comp
      ((continuous_id.div_const 5).sqrt)
  have ht : Tendsto (fun x : ℝ => √(x / 5)) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp (tendsto_id.atTop_div_const (by norm_num : (0 : ℝ) < 5))
  refine (integral_Ioi_of_hasDerivAt_of_nonneg (a := a)
    hcont.continuousWithinAt (fun x hx => fiveStat_derivative (ha.trans_lt hx)) ?_
    (fivePrimitive_limit.comp ht)).symm
  intro x hx
  unfold fiveStatDensity
  have h : 0 < x := ha.trans_lt hx
  positivity

theorem fiveStatDensity_mass : (∫ x in Ioi (0 : ℝ), fiveStatDensity x) = 1 := by
  rw [← fiveTail_statIntegral le_rfl, fiveTail_zero]

end Zhou
