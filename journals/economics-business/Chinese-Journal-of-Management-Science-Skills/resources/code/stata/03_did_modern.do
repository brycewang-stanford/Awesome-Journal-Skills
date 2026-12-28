*===============================================================================
* 03_did_modern.do —— 基准 DID + 现代交叠 DID + 事件研究
*
* 投稿口径（cjms-empirical-validation）：
*   交叠（多时点）DID 不能只报 TWFE。标准流程为
*     (1) TWFE 基准（读者熟悉的起点）
*     (2) Goodman-Bacon (2021) 分解，展示"坏比较 / 负权重"问题
*     (3) 异质性稳健估计量做主结果（至少一种：CS / SA / dCDH / BJS）
*     (4) 事件研究图检验平行趋势与动态效应
*     (5) 安慰剂检验（见 08_robustness.do）
*
* 数据假设：面板，变量 id（个体）year（年份）treat（当期是否受处理 0/1）
*           gvar（首次受处理年份；从不受处理者设为 0 或 .，按各命令要求）
*           Y（结果）controls（控制变量列表）
*===============================================================================

use "$clean/analysis.dta", clear
global Y      rd_invest                       // ← 结果变量
global X      "size lev roa age soe"          // ← 控制变量
global C      city_code                       // ← 聚类层次 = 处理分配层次（政策按城市推行）；企业层面分配则改为 id
xtset id year

*-------------------------------------------------------------------------------
* (1) TWFE 基准——双向固定效应（读者熟悉的起点，但交叠下可能有偏）
*-------------------------------------------------------------------------------
eststo twfe: reghdfe $Y treat $X, absorb(id year) vce(cluster $C)

*-------------------------------------------------------------------------------
* (2) Goodman-Bacon 分解——诊断 TWFE 偏误来源（仅诊断，非估计量）
*     仅适用于 staggered 且无协变量的简单设定；用于说明"坏比较"权重
*-------------------------------------------------------------------------------
preserve
    * 该命令要求平衡面板，否则报错 r(459)：此处只取全期都在的个体
    qui levelsof year
    bys id (year): keep if _N == r(r)
    bacondecomp $Y treat, ddetail
    graph export "$figs/bacon_decomp.png", replace width(2000)
restore

*-------------------------------------------------------------------------------
* (3) 异质性稳健估计量——主结果（任选其一为主，其余作稳健性）
*-------------------------------------------------------------------------------

* --- 3a. Callaway & Sant'Anna (2021)：group-time ATT 再聚合 ---
* gvar = 首次受处理年份；从不受处理者 gvar = 0
* csdid 2.x（SSC 现行版，2026-12）与 1.8x 默认设定不同，写明以下选项后两版都能运行。
* notyet：对照组含从不处理者与尚未处理者；bal(pair)：每个 2×2 比较各取两期都在的企业
* （2.x 默认会删掉所有缺过年份的企业；1.8x 本来就按两期配对，忽略此选项）
csdid $Y $X, ivar(id) time(year) gvar(gvar) method(dripw) cluster($C) notyet bal(pair)
* dropmissing：略去估计不出的 ATT(g,t)，否则 2.x 报错 r(498)。从不处理者少时倾向得分易过拟合，
* 缺失的 ATT(g,t) 较多就精简 $X
estat simple, dropmissing                      // 总体 ATT
* 平行趋势看 estat event 的处理前各期系数与置信带。处理前各 ATT(g,t) 联合为 0 的 Wald 检验
* （2.x 印在 csdid 结果表下方，1.8x 用 estat pretrend）在聚类数不远多于这些 ATT(g,t) 的个数时
* 过度拒绝（模拟：约 55 个城市、19 个约束，趋势平行也几乎必拒），聚类少时不要据此下结论
estat event, dropmissing                        // 动态效应（事件研究式）；csdid_plot 画最近一次 estat 的结果，两行须相连
csdid_plot                                      // 2.x 版不接受 title()
graph export "$figs/es_csdid.png", replace width(2000)
estat simple, post dropmissing                 // post 后才能把总体 ATT 存入 e()
eststo cs_att

* --- 3b. Borusyak, Jaravel & Spiess (2024) 插补估计量（最有效率）---
* 顺序：Y groupid timeid first_treat（从不处理者 first_treat 设为缺失 .）
gen ei = gvar if gvar > 0                      // 从不处理者为缺失；直接传 gvar = 0 会被当作早已受处理
did_imputation $Y id year ei, autosample minn(0) cluster($C)
eststo bjs_att

* --- 3c. Sun & Abraham (2021) 交互加权（IW）---
* 相对时间虚拟变量用下方 (4) 生成的 lead* / lag*（不含 lead1），须移到 (4) 之后运行
* 没有处理前观测的企业（样本首年已受处理，或处理后才进入样本）缺基准期，会扭曲估计，先剔除
* bys id (year): drop if gvar > 0 & gvar <= year[1]
* gen nevertreat = gvar == 0
* eventstudyinteract $Y lead5 lead4 lead3 lead2 lag0 lag1 lag2 lag3 lag4 lag5, ///
*     cohort(gvar) control_cohort(nevertreat) absorb(i.id i.year) vce(cluster $C)

* --- 3d. de Chaisemartin & D'Haultfœuille：可处理非二值 / 可逆处理 ---
* did_multiplegt_dyn $Y id year treat, effects(5) placebo(3) cluster($C)

*-------------------------------------------------------------------------------
* (4) 事件研究图（TWFE 版，用于平行趋势可视化；动态主结果用 3a/3c）
*     注意：交叠设定下 TWFE 事件研究本身可能有偏，故同时给出 CS 版（见上）
*-------------------------------------------------------------------------------
cap drop rel
gen rel = year - gvar if gvar > 0
* 以处理前一期 (rel == -1) 为基准组，遗漏之；两端归并（≤-5、≥5），否则更远期会混入基准组
forvalues k = 5(-1)2 {
    gen lead`k' = rel == -`k'
}
gen lead1 = 0                                   // 基准期
forvalues k = 0/5 {
    gen lag`k' = rel == `k'
}
replace lead5 = 1 if rel < -5
replace lag5  = 1 if rel > 5 & !mi(rel)
reghdfe $Y lead5 lead4 lead3 lead2 lag0 lag1 lag2 lag3 lag4 lag5 $X, ///
    absorb(id year) vce(cluster $C)
* coefplot 画 95% CI、处理时点垂直虚线（见 09_tables.do 的绘图段）

* 平行趋势联合检验：处理前各 lead 系数联合为 0。处理效应有异质性时，TWFE 的 lead 会混入
* 处理后效应，平行趋势成立也可能被拒绝；正文以 3a 的动态效应图为主
test lead5 lead4 lead3 lead2

di as result "===== 03_did_modern.do 完成；主结果建议以 CS / BJS 报告 ====="
