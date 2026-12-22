import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

noncomputable section
open MeasureTheory Set Real Filter Topology
namespace Zhou
set_option maxHeartbeats 1500000

def tenTail (x : ℝ) := (5 / (5+x))^5
def tenDensity (x : ℝ) := (5 / (5+x))^6

theorem ten_derivative {x : ℝ} (hx : 0 ≤ x) :
    HasDerivAt (fun z => 1 - tenTail z) (tenDensity x) x := by
  have h := (((((hasDerivAt_id' x).const_add 5).inv (by positivity)).const_mul 5).pow 5).const_sub 1
  convert h using 1
  · simp [tenTail, div_eq_mul_inv]
  simp only [tenDensity, Pi.inv_apply, Nat.cast_ofNat, Nat.reduceSub]
  field_simp

theorem ten_integral {a : ℝ} (ha : 0 ≤ a) :
    (∫ x in Ioi a, tenDensity x) = tenTail a := by
  have z : Tendsto (fun x : ℝ => 5/(5+x)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_atTop_add_const_left _ _ tendsto_id)
  have lim : Tendsto (fun x => 1 - tenTail x) atTop (𝓝 1) := by
    simpa [tenTail] using (z.pow 5).const_sub 1
  rw [integral_Ioi_of_hasDerivAt_of_nonneg' (a := a)
    (fun x hx => ten_derivative (ha.trans hx))
    (fun x _ => show 0 ≤ tenDensity x from by unfold tenDensity; positivity) lim]
  ring

theorem ten_mass : (∫ x in Ioi (0:ℝ), tenDensity x) = 1 := by
  rw [ten_integral le_rfl]
  norm_num [tenTail]

theorem ten_anti : StrictAntiOn tenTail (Ici 0) := by
  intro x hx y _ h
  change 0 ≤ x at hx
  exact pow_lt_pow_left₀ (div_lt_div_of_pos_left (by norm_num) (by positivity)
    (add_lt_add_right h 5)) (by have : 0 ≤ y := hx.trans h.le; positivity) (by decide)

theorem srt_round {x : ℝ} (a : 7.015 ≤ x) (b : x ≤ 7.025) :
    0.01242 < tenTail x ∧ tenTail x < 0.01249 := by
  have l := ten_anti.antitoneOn (show x ∈ Ici (0:ℝ) from by exact le_trans (by norm_num) a)
    (show (7.025:ℝ) ∈ Ici 0 from by norm_num) b
  have u := ten_anti.antitoneOn (show (7.015:ℝ) ∈ Ici 0 from by norm_num)
    (show x ∈ Ici (0:ℝ) from by exact le_trans (by norm_num) a) a
  exact ⟨lt_of_lt_of_le (by norm_num [tenTail]) l, lt_of_le_of_lt u (by norm_num [tenTail])⟩

theorem quiet_round {x : ℝ} (a : 6.215 ≤ x) (b : x ≤ 6.225) :
    0.01753 < tenTail x ∧ tenTail x < 0.01762 := by
  have l := ten_anti.antitoneOn (show x ∈ Ici (0:ℝ) from by exact le_trans (by norm_num) a)
    (show (6.225:ℝ) ∈ Ici 0 from by norm_num) b
  have u := ten_anti.antitoneOn (show (6.215:ℝ) ∈ Ici 0 from by norm_num)
    (show x ∈ Ici (0:ℝ) from by exact le_trans (by norm_num) a) a
  exact ⟨lt_of_lt_of_le (by norm_num [tenTail]) l, lt_of_le_of_lt u (by norm_num [tenTail])⟩

/- F(1,12) in w = sqrt(x/(12+x)). -/
def area (w : ℝ) := (693/256:ℝ) *
  (w - 5/3*w^3 + 2*w^5 - 10/7*w^7 + 5/9*w^9 - 1/11*w^11)
def kernel (w : ℝ) := (693/256:ℝ) * (1-w^2)^5

theorem area_derivative (w : ℝ) : HasDerivAt area (kernel w) w := by
  have h := hasDerivAt_id' w
  have d := (((((h.sub ((h.pow 3).const_mul (5/3))).add
    ((h.pow 5).const_mul 2)).sub ((h.pow 7).const_mul (10/7))).add
    ((h.pow 9).const_mul (5/9))).sub ((h.pow 11).const_mul (1/11))).const_mul (693/256)
  convert d using 1
  · rfl
  unfold kernel
  norm_num
  ring

theorem area_integral (w : ℝ) : (∫ u in (0:ℝ)..w, kernel u) = area w := by
  have c : Continuous kernel := by unfold kernel; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => area_derivative u)
    (c.intervalIntegrable _ _)]
  norm_num [area]

theorem kernel_mass : (∫ u in (0:ℝ)..1, kernel u) = 1 := by
  rw [area_integral]
  norm_num [area]

theorem area_mono : StrictMonoOn area (Icc 0 1) := by
  refine strictMonoOn_of_deriv_pos (convex_Icc _ _) (by unfold area; fun_prop) ?_
  intro x hx
  rw [interior_Icc] at hx
  rw [(area_derivative x).deriv]
  have r : 0 < 1 - x^2 := by nlinarith [hx.1,hx.2]
  unfold kernel
  positivity

def coord (x : ℝ) := √(x/(12+x))
def tail12 (x : ℝ) := 1 - area (coord x)

theorem coord_mem {x : ℝ} (hx : 0 ≤ x) : coord x ∈ Icc (0:ℝ) 1 := by
  exact ⟨sqrt_nonneg _, sqrt_le_one.mpr ((div_le_iff₀ (by positivity)).mpr (by linarith))⟩

theorem tail_anti : StrictAntiOn tail12 (Ici 0) := by
  intro x hx y hy h
  change 0 ≤ x at hx
  change 0 ≤ y at hy
  apply sub_lt_sub_left
  apply area_mono (coord_mem hx) (coord_mem hy)
  exact sqrt_lt_sqrt (by positivity) ((div_lt_div_iff₀ (by positivity) (by positivity)).mpr
    (by nlinarith))

theorem LR2_cut : 0.0001 < tail12 32 := by
  have h : coord 32 ≤ 0.852803 := by
    unfold coord
    rw [sqrt_le_iff]
    norm_num
  have g := area_mono.monotoneOn (coord_mem (by norm_num : (0:ℝ) ≤ 32))
    (show (0.852803:ℝ) ∈ Icc 0 1 by norm_num) h
  have u : area 0.852803 < 0.9999 := by norm_num [area]
  unfold tail12
  linarith

theorem HR2_cut : tail12 2.5 < 0.1425 := by
  have h : 0.415227 ≤ coord 2.5 := by
    unfold coord
    exact (le_sqrt (by norm_num) (by norm_num)).mpr (by norm_num)
  have g := area_mono.monotoneOn (show (0.415227:ℝ) ∈ Icc 0 1 by norm_num)
    (coord_mem (by norm_num : (0:ℝ) ≤ 2.5)) h
  have u : 0.8575 < area 0.415227 := by norm_num [area]
  unfold tail12
  linarith

theorem nested_incompatible {base low high fl fh : ℝ}
    (lx : 0 ≤ fl) (hx : 0 ≤ fh) (lr : low ≤ 0.7535) (hr : 0.3245 ≤ high)
    (el : fl*(1-low) = 12*(low-base)) (eh : fh*(1-high) = 12*(high-base))
    (lp : tail12 fl < 0.0001) (hp : 0.1425 ≤ tail12 fh) : False := by
  have a : 32 < fl := by
    by_contra! h
    exact (not_lt.mpr ((tail_anti.antitoneOn lx (by norm_num : (32:ℝ) ∈ Ici 0) h).trans'
      LR2_cut.le)) lp
  have b : fh < 2.5 := by
    by_contra! h
    exact (not_lt.mpr hp) (lt_of_le_of_lt
      (tail_anti.antitoneOn (by norm_num : (2.5:ℝ) ∈ Ici 0) hx h) HR2_cut)
  nlinarith [mul_nonneg (sub_nonneg.mpr lr) lx, mul_nonneg (sub_nonneg.mpr hr) hx]
end Zhou
