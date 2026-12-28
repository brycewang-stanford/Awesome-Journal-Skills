*===============================================================================
* 08_robustness.do —— Robustness check system (companion to robustness guidance)
*   Organizing principle: classify by "which identification threat it answers",
*   not a mindless list.
*===============================================================================
use "$clean/analysis.dta", clear
global Y   Y
global D   treat
global X   "size lev roa age group"

*--- A. Against omitted variables / endogeneity ------------------------------
* A1. Add higher-dimensional fixed effects (industry x year, area x year)
reghdfe $Y $D $X, absorb(id year industry#year area#year) vce(cluster id)
* A2. Oster (2019) delta bound: when selection on observables is severe, assess
*     selection on unobservables
*     psacalc runs after regress / areg / xtreg, not after reghdfe. mcontrol() takes
*     the nuisance controls kept in every regression (year dummies), not $X
qui tab year, gen(_yr)
unab yrs : _yr*
xtset id year
xtreg $Y $D $X `yrs', fe vce(cluster id)
local rmax = min(1.3 * e(r2), 1)         // Oster's rule of thumb: Rmax = 1.3 x R2 (within R2 here)
psacalc delta $D, mcontrol(`yrs') rmax(`rmax')   // delta>1 means the result is robust to unobservables
drop _yr*

*--- B. Against measurement error / variable definition ----------------------
* B1. Replace the outcome measure (e.g., intensity <-> log level)
* B2. Replace the core regressor measure

*--- C. Against sample selection ---------------------------------------------
* C1. Drop special subsamples
reghdfe $Y $D $X if special_flag == 0, absorb(id year) vce(cluster id)
* C2. Re-estimate after PSM (comparable matched sample)
* C3. Alternative time windows

*--- D. Against estimation method / standard errors --------------------------
* D1. Two-way clustering
reghdfe $Y $D $X, absorb(id year) vce(cluster id year)
* D2. Few clusters (treatment concentrated in few clusters / #clusters < ~40) -> wild cluster bootstrap
*     (boottest accepts only one absorbed fixed effect, so year enters as dummies)
reghdfe $Y $D $X i.year, absorb(id) vce(cluster id)
boottest $D, reps(9999) cluster(id) seed(20260606)
* D3. Winsorization-share sensitivity (1/99 -> 5/95 -> none)

*--- E. DID-specific robustness ----------------------------------------------
* E1. Placebo -- randomize the treatment timing/units 500 times, check whether
*     the real coefficient lies in the tail of the distribution
qui reghdfe $Y $D $X, absorb(id year) vce(cluster id)
local b0 = _b[$D]                         // real coefficient
tempname M
postfile `M' double b using "$clean/placebo.dta", replace
forvalues i = 1/500 {
    preserve
        * Randomly assign a fake treatment: shuffle gvar across units, so each unit
        * keeps one adoption year for all its rows
        bys id (year): gen byte _tag = _n == 1
        gen double _u = runiform() if _tag
        egen _r = rank(_u), unique
        gsort -_tag id                    // one row per unit on top
        gen fake_gvar = gvar[_r] if _tag
        bys id (_tag): replace fake_gvar = fake_gvar[_N]
        gen fake_treat = fake_gvar > 0 & year >= fake_gvar
        qui reghdfe $Y fake_treat $X, absorb(id year) vce(cluster id)
        post `M' (_b[fake_treat])
    restore
}
postclose `M'
use "$clean/placebo.dta", clear
* The real coefficient b0 should fall in the extreme tail of the placebo distribution
qui count if abs(b) >= abs(`b0')
di "Placebo p-value = " %6.4f (r(N) + 1) / (_N + 1)
histogram b, xline(`b0') xscale(range(`b0'))
graph export "$figs/placebo.png", replace width(2000)
use "$clean/analysis.dta", clear
* E2. Heterogeneity-robust estimators (see csdid / did_imputation in 03_did_modern.do)
* E3. Rule out concurrent policy interference (add a concurrent-policy dummy)

di as result "===== 08_robustness.do done ====="
