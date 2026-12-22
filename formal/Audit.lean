import Design
import FiveBounds
import Laws

noncomputable section
open Set
namespace Zhou

theorem srt_display {x : ℝ} (hx : fiveDisplay 7.02 0.01 x) :
    fiveNearest 0.01 (tenTail x) ∧ fiveTrunc 0.01 (tenTail x) := by
  have hx' : 7.015 ≤ x ∧ x ≤ 7.03 := by
    rcases hx with ⟨h,k⟩|⟨h,k⟩ <;> constructor <;> linarith
  have lo := ten_anti.antitoneOn (show x ∈ Ici (0:ℝ) from le_trans (by norm_num) hx'.1)
    (show (7.03:ℝ) ∈ Ici 0 by norm_num) hx'.2
  have up := ten_anti.antitoneOn (show (7.015:ℝ) ∈ Ici 0 by norm_num)
    (show x ∈ Ici (0:ℝ) from le_trans (by norm_num) hx'.1) hx'.1
  have l : 0.01 < tenTail 7.03 := by norm_num [tenTail]
  have u : tenTail 7.015 < 0.015 := by norm_num [tenTail]
  simp only [fiveNearest,fiveTrunc,mem_Icc,mem_Ico]
  constructor <;> constructor <;> linarith

theorem quiet_display {x : ℝ} (hx : fiveDisplay 6.22 0.01 x) :
    ¬ fiveNearest 0.01 (tenTail x) ∧ fiveTrunc 0.01 (tenTail x) := by
  have hx' : 6.215 ≤ x ∧ x ≤ 6.23 := by
    rcases hx with ⟨h,k⟩|⟨h,k⟩ <;> constructor <;> linarith
  have lo := ten_anti.antitoneOn (show x ∈ Ici (0:ℝ) from le_trans (by norm_num) hx'.1)
    (show (6.23:ℝ) ∈ Ici 0 by norm_num) hx'.2
  have up := ten_anti.antitoneOn (show (6.215:ℝ) ∈ Ici 0 by norm_num)
    (show x ∈ Ici (0:ℝ) from le_trans (by norm_num) hx'.1) hx'.1
  have l : 0.015 < tenTail 6.23 := by norm_num [tenTail]
  have u : tenTail 6.215 < 0.02 := by norm_num [tenTail]
  simp only [fiveNearest,fiveTrunc,mem_Icc,mem_Ico]
  constructor
  · rintro ⟨_,h⟩
    linarith
  · constructor <;> linarith

theorem quiet_six {a b c d e f : ℝ}
    (a₁ : -1.35625 ≤ a) (a₂ : a ≤ -0.30625)
    (b₁ : 6.69375 ≤ b) (b₂ : b ≤ 7.74375)
    (c₁ : 22.225 ≤ c) (c₂ : c ≤ 23.275)
    (d₁ : 9.0125 ≤ d) (d₂ : d ≤ 10.0625)
    (e₁ : 9.975 ≤ e) (e₂ : e ≤ 11.025)
    (f₁ : 16.975 ≤ f) (f₂ : f ≤ 18.025) :
    let s := a+b+c+d+e+f
    let q := a^2+b^2+c^2+d^2+e^2+f^2
    0 < 6*q-s^2 → 9.185 < (6*(s/6)^2)/((q-s^2/6)/(6-1)) := by
  intro s q v
  rw [paired_sum (by norm_num : (1:ℝ) < 6) v]
  rw [show (6:ℝ)-1 = 5 by norm_num]
  exact rule_out_print (quiet_box a₁ a₂ b₁ b₂ c₁ c₂ d₁ d₂ e₁ e₂ f₁ f₂) v

end Zhou
