import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

noncomputable section
namespace Zhou
set_option maxHeartbeats 3000000

def adj (r : ℝ) := 1 - (1-r)*23/12

theorem HR1_sign {r : ℝ} (l : 0.4185 ≤ r) (u : r ≤ 0.4195) :
    -0.11455 < adj r ∧ adj r < -0.11262 := by unfold adj; constructor <;> linarith

theorem HR2_sign {r : ℝ} (l : 0.3245 ≤ r) (u : r ≤ 0.3255) :
    -0.29471 < adj r ∧ adj r < -0.29279 := by unfold adj; constructor <;> linarith

theorem sign_witnesses :
    (0.1135 < -adj 0.4189 ∧ -adj 0.4189 < 0.1145) ∧
    (0.2925 < -adj 0.3252 ∧ -adj 0.3252 < 0.2935) := by norm_num [adj]

theorem nested_identity {tot small large : ℝ} (a : 0 < tot) (b : 0 < large) :
    let r := 1-large/tot
    let base := 1-small/tot
    ((small-large)/(large/12))*(1-r) = 12*(r-base) := by
  dsimp
  field_simp
  ring

theorem partial_identity {tot small large : ℝ} (a : 0 < tot) (b : 0 < small) :
    ((1-large/tot)-(1-small/tot))/(1-(1-small/tot)) = 1-large/small := by
  rw [sub_sub_cancel]
  field_simp
  ring

theorem normalization_invariance {m peak gain : ℝ} (h : gain ≠ 0) :
    gain*m/(gain*peak) = m/peak := by
  exact mul_div_mul_left m peak h

theorem positive_scale_order {a b m : ℝ} (hm : 0 < m) :
    a / m < b / m ↔ a < b := div_lt_div_iff_of_pos_right hm

theorem paired_F {n mean sd : ℝ} (hn : 1 < n) (hs : 0 < sd) :
    (mean / (sd / Real.sqrt n))^2 =
    (n*mean^2/2) / (((n-1)*sd^2/2)/(n-1)) := by
  have hn' : 0 < n := by linarith
  have hd : n-1 ≠ 0 := by linarith
  rw [div_pow, div_pow, Real.sq_sqrt hn'.le]
  field_simp

theorem paired_sum {n s q : ℝ} (hn : 1 < n) (hv : 0 < n*q-s^2) :
    (n*(s/n)^2)/((q-s^2/n)/(n-1)) = (n-1)*s^2/(n*q-s^2) := by
  have nn : 0 < n := by linarith
  have nv : 0 < q-s^2/n := by
    rw [sub_pos, div_lt_iff₀ nn]
    nlinarith
  have dn : n-1 ≠ 0 := by linarith
  field_simp

theorem direct_mean (h c r : ℝ) : (h-c)-(r-c) = h-r := by ring

theorem direct_variance (a b : ℝ) : (a-b)^2 = a^2+b^2-2*a*b := by ring

theorem omnibus_ratio (a b c : ℝ) :
    (a-b)^2+(b-c)^2+(c-a)^2 =
    3*((a-(a+b+c)/3)^2+(b-(a+b+c)/3)^2+(c-(a+b+c)/3)^2) := by ring

/-- Six quiet-score differences within 0.525 points of the reconstructed centers. -/
theorem quiet_box {a b c d e f : ℝ}
    (a₁ : -1.35625 ≤ a) (a₂ : a ≤ -0.30625)
    (b₁ : 6.69375 ≤ b) (b₂ : b ≤ 7.74375)
    (c₁ : 22.225 ≤ c) (c₂ : c ≤ 23.275)
    (d₁ : 9.0125 ≤ d) (d₂ : d ≤ 10.0625)
    (e₁ : 9.975 ≤ e) (e₂ : e ≤ 11.025)
    (f₁ : 16.975 ≤ f) (f₂ : f ≤ 18.025) :
    let s := a+b+c+d+e+f
    let q := a^2+b^2+c^2+d^2+e^2+f^2
    9.185*(6*q-s^2) < 5*s^2 := by
  dsimp
  linarith only [a₁,b₁,c₂,d₁,e₁,f₂,
    sq_nonneg (a+b+c+d+e+f-66.675),
    mul_nonneg (sub_nonneg.mpr a₁) (sub_nonneg.mpr a₂),
    mul_nonneg (sub_nonneg.mpr b₁) (sub_nonneg.mpr b₂),
    mul_nonneg (sub_nonneg.mpr c₁) (sub_nonneg.mpr c₂),
    mul_nonneg (sub_nonneg.mpr d₁) (sub_nonneg.mpr d₂),
    mul_nonneg (sub_nonneg.mpr e₁) (sub_nonneg.mpr e₂),
    mul_nonneg (sub_nonneg.mpr f₁) (sub_nonneg.mpr f₂)]

theorem rule_out_print {s q : ℝ} (h : 9.185*(6*q-s^2) < 5*s^2)
    (v : 0 < 6*q-s^2) : 9.185 < 5*s^2/(6*q-s^2) := (lt_div_iff₀ v).mpr h

/-- Same individual totals and same response, with a different overlap and rank. -/
def total (x y : ℝ) := x+y
def dot (a b c d : ℝ) := a*c+b*d
def determinant (a b c d : ℝ) := a*d-b*c

theorem same_totals :
    total 1 0 = total 0 1 ∧ total 1 0 = 1 ∧
    dot 1 0 1 0 = 1 ∧ dot 1 0 0 1 = 0 ∧
    determinant 1 0 1 0 = 0 ∧ determinant 1 0 0 1 = 1 := by
  norm_num [total,dot,determinant]

def outcome (baseline mediation remapping : ℝ) := baseline+mediation+remapping

theorem mediation_ambiguity {c g : ℝ} (h : g ≠ 0) :
    outcome c g 0 = outcome c 0 g ∧ g ≠ 0 := by
  exact ⟨by simp [outcome], h⟩

theorem direct_unidentified :
    (1:ℝ)+3 = 3+1 ∧ (1:ℝ)^2+3^2=3^2+1^2 ∧
    ((2:ℝ)-1)^2+(4-3)^2 ≠ (2-3)^2+(4-1)^2 := by norm_num

theorem exact_floor {k : ℕ} (h : 2 ≤ k) : (0.05:ℝ) < (k:ℝ) / 2^5 := by
  have : (2:ℝ) ≤ k := by exact_mod_cast h
  linarith

theorem adjacent_conflict : ¬ (1:ℕ) + 1 < 2 := by decide

theorem greedy_example : (10:ℝ) > 9 ∧ (10:ℝ) + 1 < 9+9 := by norm_num
end Zhou
