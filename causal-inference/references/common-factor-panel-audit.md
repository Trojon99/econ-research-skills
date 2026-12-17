# 共同因子、组级依赖与非线性FE审计

六篇连享会完整文字正文及原源指定章节/help记录经审阅综合。未安装软件、运行估计或读取研究数据，1496原论文只有元数据/材料目录；图片及证明未全核。允许探索因子数、滞后、FE与W，但留支持、约束和选择轨迹，不以最大p值挑设计。

## 1. 全局因子与局部空间相关不同
共同冲击×异质载荷可与X相关，导致系数偏误，不只SE问题；年份FE仅吸收共同截距。静态/动态CCE的外生性、秩和N/T条件不同，动态通常需均值滞后，不能从静态小T结果推广。cr_lags(2)为当期及两阶滞后不是前导；partialling-out是投影不是删观测；pooled指定相等系数限制，比较命令前对齐约束、归一化与样本。

来源：[1520](https://www.lianxh.cn/details/1520.html)、[1496](https://www.lianxh.cn/details/1496.html)；[Ditzen作者讲义](https://www.stata.com/meeting/uk19/slides/uk19_ditzen.pdf) CCE/dynamic/pooled段；[Saadaoui博文](https://www.jamelsaadaoui.com/illustrating-the-consequences-of-not-modeling-common-factors/)。1496教育回报与样本数仅二手，不认证能力测量或一般教育ATE。

## 2. 识别、相关结构和少簇分开
高层X重复到微观并不增加独立分配信息。全国X_t被完整年份FE吸收；Exposure_i*X_t是差异暴露目标不是全国平均效应。省年聚类不允许同省跨年相关；需要何种残余依赖由赋值/抽样/冲击决定，已吸收纯加性年份冲击不能再作唯一理由。少簇、杠杆与有效变化簇数另报，wild bootstrap/CR2不修复外生性或保证任意极少处理簇。

来源：[1873](https://www.lianxh.cn/details/1873.html)；[Cameron–Miller作者稿](https://cameron.econ.ucdavis.edu/research/Cameron_Miller_JHR_2015_February.pdf) Moulton/聚类相关段。简化膨胀公式不是通用修正乘数，未运行教程模拟。

## 3. FE和不是条件均值，FE偏误校正非识别升级
ppmlhdfe d(fe_sum)保存FE和，ppml_fe_bias lambda()需要逐观测条件均值，不能直接lambda(fe_sum)。先锁原e(sample)、原实际保留回归量和系数，再预测同次估计条件均值；后处理覆盖e()需防护。

三维引力有限T结果针对特定模型/渐近，点估计一致不意味分布已居中或SE无偏。校正对象、方向/时间/配对FE、exact/twoway语义与版本分开；文档阈值1000/其他版本1500冲突不猜当前事实。singleton/separation/缺失和convergence逐项留账；保留零值不等于每个零都保留，也不自动运输到原总体。乘法DID反事实见did-target-sensitivity，不重复当新识别。

来源：[1807](https://www.lianxh.cn/details/1807.html)、[1813](https://www.lianxh.cn/details/1813.html)；[ppmlhdfe官方help](https://scorreia.com/help/ppmlhdfe.html) d/predict/Stored results；[bias作者help](http://fmwww.bc.edu/repec/bocode/p/ppml_fe_bias.sthlp) lambda/options；[Weidner–Zylkin](https://arxiv.org/pdf/1909.01327)定向理论段。另回查官方d语义，未审ado/复现SE差异和样本倍数问题，two-way后续新作仅主页元数据。

## 4. Moran针对W和零假设，不识别溢出
先声明W来源、邻居/距离/归一化、原变量还是残差，以及随机化/近似基准。HH/LL象限不是局部显著性；全局I不决定唯一模型，局部多检验另处理。pow是距离衰减不是邻接阶数；wvar改变权重而非回归控制；ties行为有原文公式不一致，未查实现不认证。非显著也不排除依赖。

来源：[1877](https://www.lianxh.cn/details/1877.html)；[Kondo DP2025-03](https://www.rieb.kobe-u.ac.jp/academic/ra/dp/English/DP2025-03.pdf) 指定方法/选项段。作者本机报错或日志不是普遍软件缺陷；未运行moransi。

## 把组内斜率和组间构成分开报告

健康饮食提醒的例子中，自选高频提醒的人平均可能吃得较差，但同一人收到较多提醒时可能吃得较好。先画每人的均值点，再将每人各次观测按自己的均值平移；两张图的横纵轴分别是人际水平和相对自身均值的偏离。若用线性随机截距模型同时纳入 `X_it−X̄_i` 与 `X̄_i`，前一系数对应组内对比，后一系数对应组间对比。若实际纳入的是原始 `X_it` 与 `X̄_i`，均值项系数则是**组间斜率减组内斜率**，不是组间斜率本身（代入展开即可）。均值最好在同一有效样本、同一权重定义上重建；组间斜率和时间不变协变量的系数不因组内对比存在而获因果解释。时间变化的共同原因仍可混杂组内斜率。

来源：[The Effect，第16章 §§16.1.3、16.3.3，图16.4–7](https://theeffectbook.net/ch-FixedEffects.html)；两种参数化关系是线性代数，不是非线性模型的通用等价或应用复现。

谁主导组内斜率？仅含个人截距和一个解释变量的无权最小二乘回归中，令 `S_i = Σ_t (X_it − X̄_i)²`。个人的组内交叉乘积等于 `S_i` 乘以个人斜率，所以合并斜率按 `S_i / Σ_j S_j` 加权，并非每人一票。报告这些份额；`S_i=0` 的人没有可估的个人斜率。即使各人观测期数相同，波动幅度也会改变权重。加入日期固定效应或其他控制后，令 `Ẍ_it` 为 X 对个人截距、日期效应及全部控制回归后的残差。`Σ_t Ẍ_it²` 只是残差变异份额，不是个人斜率的权重。若结果对 X 线性、个人斜率 `β_i` 跨期不变、固定效应与控制可加且系数共同，合并系数等于 `Σ_i ω_i β_i`，其中 `ω_i = Σ_t Ẍ_it X_it / Σ_{j,s} Ẍ_js²`；权重和为 1，但个人权重可以为负。例如三人三期，X 分别为 (0,1,2)、(0,3,6)、(0,2,4)，个人斜率为 1、0、0：双向固定效应下残差变异份额为 1/2、1/2、0，斜率权重却是 −1/2、3/2、0，合并系数为 −1/2。报告 `ω_i` 的分布和负权重合计。斜率与 `ω_i` 在人群中不相关时，合并系数等于各人斜率的简单平均；否则不能读作代表性个人的斜率。有回归权重时，令 `a_it` 为权重、`r_it` 为同权重回归得到的原尺度残差，则 `ω_i = Σ_t a_it r_it X_it / Σ_{j,s} a_js r_js²`：交叉乘积与分母都要加权。只给残差加权会错：两人两期仅含个人截距，X 均为 (0,1)，斜率 2 与 −1，权重 1 与 4，正确权重 (1/5, 4/5)、合并系数 −2/5，漏加权得 (1/2, 1/2)、+1/2，两者权重和都为 1。以上是无误差时的恒等式；有误差时样本系数另加 `Σ a_it r_it u_it / Σ a_it r_it²`，斜率加权和只对应其条件期望。用实际估计样本（含非平衡面板）计算。
