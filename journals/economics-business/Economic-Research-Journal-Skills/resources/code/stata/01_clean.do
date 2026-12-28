*===============================================================================
* 01_clean.do —— 数据清洗（原始 → 分析样本）
*
* 原则（er-reproducibility）：原始数据只读不改；所有样本筛选、变量构造、缩尾
*   都在代码里留痕，可追溯。最终产出 data/clean/analysis.dta。
*===============================================================================

*--- 1. 读入原始数据，合并 ----------------------------------------------------
use "$raw/firm_financials.dta", clear          // 主表（如 CSMAR 财务）
merge m:1 stkcd year using "$raw/governance.dta", keep(master match) nogen
merge m:1 city  year using "$raw/policy.dta",     keep(master match) nogen
* 合并键务必明确（此处 stkcd×year / city×year）；记录每次 merge 的匹配率
egen id = group(stkcd)                          // 数值型个体编号（stkcd 常为字符型，xtset 不接受）

*--- 2. 处理时点：首次受处理年份 gvar（交叠 DID 必备）------------------------
* 必须在删样本之前生成：若首个受处理年份的 Y 缺失，删样本后再算会把处理时点推后
* 政策按城市推行，故按城市取首年：按企业取，会把处理开始后才进入样本的企业误记为进入当年
* 才受处理。处理在企业层面分配则把 city 改为 id；迁过城市的企业须先固定为初始城市
bys city: egen _first = min(cond(treat==1, year, .))
gen gvar = cond(mi(_first), 0, _first)           // 从不处理者 gvar = 0
drop _first

*--- 3. 样本筛选（每一步留痕，便于在正文"数据"小节交代）---------------------
drop if industry == "金融业"                    // 剔除金融业
drop if regexm(stknm, "ST")                     // 剔除 ST / *ST
drop if mi(rd_invest) | mi(treat)               // 剔除关键变量缺失
* 形成非平衡 / 平衡面板；如需平衡：bys id: keep if _N == 期数
* （bacondecomp 要求平衡面板，03_did_modern.do 只在该步取平衡子样本）

*--- 4. 变量构造（给出公式与来源注释，对应变量定义表）-----------------------
gen     size = ln(asset)                         // 企业规模 = ln(总资产)，来源 CSMAR
gen     lev  = debt / asset                      // 资产负债率
gen     roa  = ni / asset                        // 总资产收益率
label var size "企业规模(资产对数)"
label var lev  "资产负债率"
label var roa  "总资产收益率"
* 字符型变量不能写进 absorb(a#b) 和 csdid 的 cluster()，先转数值编码（03、07–09 用）
egen city_code = group(city)
egen ind_code  = group(industry)
egen prov_code = group(province)
* 行业、省份虚拟变量 industry_* / province_*（06_dml.do 的高维控制）
qui tab industry, gen(industry_)
qui tab province, gen(province_)

*--- 5. 缩尾（winsorize），缓解极端值；比例在稳健性中做敏感性 ----------------
winsor2 rd_invest size lev roa, cuts(1 99) replace

*--- 6. 保存分析样本 ----------------------------------------------------------
compress
label data "分析样本，由 01_clean.do 生成，请勿手动修改"
save "$clean/analysis.dta", replace
di as result "===== 01_clean.do 完成，N = " _N " ====="
