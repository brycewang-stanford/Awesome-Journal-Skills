*===============================================================================
* 02_descriptive.do —— 描述性统计、变量定义表、（DID 处理组）平衡性
*   配套技能：jqte-tables-figures、jqte-measurement
*===============================================================================
use "$clean/analysis.dta", clear
global Y      rd_invest
global X      "size lev roa age soe"

*--- 1. 描述性统计表（均值/标准差/分位数/N）；导出为三线表 -------------------
estpost summarize $Y treat $X, detail
esttab using "$tables/t1_sumstats.rtf", replace ///
    cells("count(fmt(0)) mean(fmt(3)) sd(fmt(3)) min(fmt(3)) p50(fmt(3)) max(fmt(3))") ///
    nonumber noobs label ///
    title("表1 描述性统计") ///
    addnotes("注：连续变量已在 1% 与 99% 分位缩尾。数据来源见变量定义表。")

*--- 2. 处理组 vs 控制组的均值差异（DID 设计的"准随机"佐证）------------------
* 在首批处理前一年比较两组的可观测特征（从不处理者没有自己的处理年份）
* 样本首年即已受处理者没有处理前年份，不参与比较
gen treated_ever = gvar > 0
qui sum year
qui sum gvar if gvar > r(min)
estpost ttest $X if year == r(min) - 1 & treat == 0, by(treated_ever)
esttab using "$tables/t_balance.rtf", replace ///
    cells("mu_1(fmt(3) label(控制组)) mu_2(fmt(3) label(处理组)) b(star fmt(3) label(差值：控制组-处理组)) se(fmt(3) label(标准误))") ///
    label title("控制组与处理组处理前特征比较")

*--- 3. 相关系数矩阵（可选，放附录）-----------------------------------------
* pwcorr $Y treat $X, star(0.05)

di as result "===== 02_descriptive.do 完成 ====="
