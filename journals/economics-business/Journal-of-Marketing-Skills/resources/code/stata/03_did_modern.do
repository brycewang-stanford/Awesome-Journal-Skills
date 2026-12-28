*===============================================================================
* 03_did_modern.do —— Baseline DID + modern staggered DID + event study
*
* Reporting discipline (identification):
*   Staggered (multi-period) DID must NOT report only TWFE. The standard chain is
*     (1) TWFE baseline (a familiar starting point for readers)
*     (2) Goodman-Bacon (2021) decomposition, exposing "bad comparisons /
*         negative weights"
*     (3) A heterogeneity-robust estimator as the main result (at least one of:
*         CS / SA / dCDH / BJS)
*     (4) Event-study plot to check parallel trends and dynamic effects
*     (5) Placebo tests (see 08_robustness.do)
*
* Data assumptions: panel with variables id (unit), year, treat (currently
*   treated 0/1), gvar (first treated period; never-treated set to 0 or .,
*   per each command's requirement), Y (outcome), controls (control list).
*===============================================================================

use "$clean/analysis.dta", clear
global Y      Y                               // <- outcome variable
global X      "size lev roa age group"        // <- control variables
xtset id year

*-------------------------------------------------------------------------------
* (1) TWFE baseline -- two-way fixed effects (familiar start, but may be biased
*     under staggered adoption)
*-------------------------------------------------------------------------------
eststo twfe: reghdfe $Y treat $X, absorb(id year) vce(cluster id)

*-------------------------------------------------------------------------------
* (2) Goodman-Bacon decomposition -- diagnose the source of TWFE bias
*     (diagnostic only, not an estimator). Applies to staggered designs with no
*     covariates; used to expose "bad comparison" weights. bacondecomp stops on
*     an unbalanced panel, so only units observed in every year are kept here.
*-------------------------------------------------------------------------------
preserve
    qui levelsof year
    bys id (year): keep if _N == r(r)
    bacondecomp $Y treat, ddetail
    graph export "$figs/bacon_decomp.png", replace width(2000)
restore

*-------------------------------------------------------------------------------
* (3) Heterogeneity-robust estimators -- main result (pick one as primary, the
*     rest as robustness)
*-------------------------------------------------------------------------------

* --- 3a. Callaway & Sant'Anna (2021): group-time ATT, then aggregate ---
* gvar = first treated period; never-treated units gvar = 0
* Runs under csdid 2.x (on SSC in 2026-12) and 1.8x, whose defaults differ. notyet: compare with
* never- and not-yet-treated units in both. bal(pair): keep units that miss some years; 2.x
* would drop them, 1.8x always keeps them and ignores the option
csdid $Y $X, ivar(id) time(year) gvar(gvar) method(dripw) notyet bal(pair)
* dropmissing leaves out ATT(g,t) cells that cannot be estimated (without it 2.x stops with
* r(498)). If many cells are missing, or never-treated units are few, shorten $X: the
* propensity score overfits and the ATT can be far off
estat simple, dropmissing                      // overall ATT
* Pre-trend test (all pre-treatment effects are zero): 2.x prints it below the csdid table and
* refuses the next line. It over-rejects when cohorts or comparison groups are only a few units
cap noi estat pretrend
estat event, dropmissing                       // dynamic effects; csdid_plot draws the last estat, keep them together
csdid_plot
graph export "$figs/es_csdid.png", replace width(2000)
estat simple, post dropmissing                 // post first: eststo alone would store all ATT(g,t)
eststo cs_att

* --- 3b. Borusyak, Jaravel & Spiess (2024) imputation estimator (most efficient) ---
* Order: Y groupid timeid first_treat (never-treated first_treat set to missing .;
* passing gvar == 0 would count them as always treated and drop them)
gen first_treat = gvar if gvar > 0
did_imputation $Y id year first_treat, autosample minn(0)
eststo bjs_att

* --- 3c. Sun & Abraham (2021) interaction-weighted (IW) estimator ---
* Requires relative-time dummies and a never-treated / last-treated control group. Units
* never observed before treatment have no reference period and distort the estimates: drop them
* bys id (year): drop if gvar > 0 & gvar <= year[1]
* gen nevertreat = gvar == 0
* forvalues k = 10(-1)2 {                         // <- longest lead in your panel; g_m1 omitted
*     gen g_m`k' = gvar > 0 & year - gvar == -`k'
* }
* forvalues k = 0/9 {                             // <- longest lag in your panel
*     gen g_`k' = gvar > 0 & year - gvar == `k'
* }
* eventstudyinteract $Y g_*, cohort(first_treat) control_cohort(nevertreat) ///
*     absorb(i.id i.year) vce(cluster id)

* --- 3d. de Chaisemartin & D'Haultfoeuille: non-binary / reversible treatment ---
* did_multiplegt_dyn $Y id year treat, effects(5) placebo(3) cluster(id)

*-------------------------------------------------------------------------------
* (4) Event-study plot (TWFE version, for parallel-trends visualization;
*     dynamic main result uses 3a/3c)
*     Note: under staggered adoption the TWFE event study itself may be biased,
*     so the CS version is provided alongside (above).
*-------------------------------------------------------------------------------
cap drop rel
gen rel = year - gvar if gvar > 0
* Use the period just before treatment (rel == -1) as the omitted base group.
* The end dummies are binned (5+ years before / after); otherwise those periods
* would silently join the base group and bias every coefficient
gen lead5 = rel <= -5
forvalues k = 4(-1)2 {
    gen lead`k' = rel == -`k'
}
gen lead1 = 0                                   // base period
forvalues k = 0/4 {
    gen lag`k' = rel == `k'
}
gen lag5 = rel >= 5 & !mi(rel)                  // never-treated (rel missing) stay 0
reghdfe $Y lead5 lead4 lead3 lead2 lag0 lag1 lag2 lag3 lag4 lag5 $X, ///
    absorb(id year) vce(cluster id)
* coefplot draws 95% CI and a vertical dashed line at the treatment point (see 09_tables.do)

* Parallel-trends joint test: pre-treatment lead coefficients jointly zero. With
* heterogeneous effects the TWFE leads pick up post-treatment effects, so this can
* reject although parallel trends hold; report the pre-trend test in 3a as the main one
test lead5 lead4 lead3 lead2

di as result "===== 03_did_modern.do done; report the main result with CS / BJS ====="
