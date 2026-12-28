*===============================================================================
* 08_robustness.do —— 稳健性检验体系（配套 jqte-sensitivity）
*   组织原则：按"回应何种识别威胁"分类，而非无脑罗列。
*===============================================================================
use "$clean/analysis.dta", clear
global Y   rd_invest
global D   treat
global X   "size lev roa age soe"
global C   city_code               // ← 聚类层次 = 处理分配层次（政策按城市推行）；企业层面分配则改为 id

*--- A. 针对遗漏变量 / 内生性 -------------------------------------------------
* A1. 加更高维固定效应（行业×年份、省份×年份）
reghdfe $Y $D $X, absorb(id year ind_code#year prov_code#year) vce(cluster $C)
* A2. Oster (2019) δ 边界：观测变量选择问题严重时，评估不可观测选择
*     psacalc 只能接在 regress / areg / xtreg 之后，不支持 reghdfe；mcontrol() 放
*     每个回归都保留的控制（年份虚拟变量），不能放 $X
qui tab year, gen(_yr)
unab yrs : _yr*
xtset id year
xtreg $Y $D $X `yrs', fe vce(cluster $C)
local rmax = min(1.3 * e(r2), 1)         // Oster 经验法则 Rmax = 1.3×R²（此处为组内 R²）
psacalc delta $D, mcontrol(`yrs') rmax(`rmax')   // |δ|>1 表示结论对不可观测较稳健
drop _yr*

*--- B. 针对测量误差 / 变量定义 ----------------------------------------------
* B1. 替换被解释变量度量（如研发强度 ↔ 研发支出对数）
* B2. 替换核心解释变量度量

*--- C. 针对样本选择 ---------------------------------------------------------
* C1. 剔除直辖市 / 特殊样本
reghdfe $Y $D $X if !inlist(province,"北京","上海","天津","重庆"), absorb(id year) vce(cluster $C)
* C2. PSM 后再估（匹配可比样本）
* C3. 不同时间窗

*--- D. 针对估计方法 / 标准误 ------------------------------------------------
* D1. 双向聚类
reghdfe $Y $D $X, absorb(id year) vce(cluster $C year)
* D2. 少聚类（处理集中在少数簇 / 聚类数<~40）→ wild cluster bootstrap
*     （boottest 只允许吸收一组固定效应，年份改用虚拟变量）
reghdfe $Y $D $X i.year, absorb(id) vce(cluster $C)
boottest $D, reps(9999) cluster($C) seed(20260606)
* D3. 缩尾比例敏感性（1/99 → 5/95 → 不缩尾）

*--- E. DID 专属稳健性 ------------------------------------------------------
* E1. 安慰剂——随机化处理时点/对象 500 次，看真实系数是否在分布尾部
qui reghdfe $Y $D $X, absorb(id year) vce(cluster $C)
local b0 = _b[$D]                         // 真实系数
tempname M
postfile `M' double b using "$clean/placebo.dta", replace
forvalues i = 1/500 {
    preserve
        * 随机指派伪处理：在城市（$C）之间打乱 gvar，同一城市各行共用一个伪处理年份
        bys $C (id year): gen byte _tag = _n == 1
        gen double _u = runiform() if _tag
        egen _r = rank(_u), unique
        gsort -_tag $C                    // 每个城市一行，排在最前
        gen fake_gvar = gvar[_r] if _tag
        bys $C (_tag): replace fake_gvar = fake_gvar[_N]
        gen fake_treat = fake_gvar > 0 & year >= fake_gvar
        qui reghdfe $Y fake_treat $X, absorb(id year) vce(cluster $C)
        post `M' (_b[fake_treat])
    restore
}
postclose `M'
use "$clean/placebo.dta", clear
* 真实系数 b0 应落在安慰剂分布的极端尾部
qui count if abs(b) >= abs(`b0')
di "安慰剂 p 值 = " %6.4f (r(N) + 1) / (_N + 1)
histogram b, xline(`b0') xscale(range(`b0'))
graph export "$figs/placebo.png", replace width(2000)
use "$clean/analysis.dta", clear
* E2. 异质性稳健估计量（见 03_did_modern.do 的 csdid / did_imputation）
* E3. 排除同期其他政策干扰（加同期政策虚拟变量）

di as result "===== 08_robustness.do 完成 ====="
