# DSGE：动态系统、参数来源与计算边界

## 先列对象再求根
把偏好/技术、状态与控制、lead/lag、预期、资本运动、财政资源约束及冲击过程联立。静态稳态方程去掉时间变化后可用来找根；它的Jacobian不能仅靠切行就产生完整动态状态转移或IRF。冲击当期impact不是跨期路径。先确定变量顺序、单位、冲击尺度和观测方程，再选择近似/解法并检查动态稳定性。

教程1625的静态草图遗漏部分参数/函数与动态实现，不当作可执行DSGE模板。政府支出已进入声明模型时，资源约束不得静默改成无政府的版本。这里未运行MATLAB/Dynare/Julia，也未核Sims MATLAB原文件签名；不能把别种语言文档当原代码复现。

## 从效用核Euler，不以稳态掩盖动态不一致
CRRA边际效用为C^(-sigma)，sigma=2不能换成1/C。自拟确定性两期算术例C0=2、C1=4、beta=.99、gross return=4/.99：正确Euler残差为0，而套对数效用的残差为-.5。仅验证这一边际条件反例，不是完整均衡、估计或求解性能复现。内点等式也不替代角点所需条件。

## dsgenl：固定、估计、求解各有证据
官方文档的solve在给定初值构造模型解，没有同一次估计的标准误；from()单独给初值不等于固定参数。参数来源应分外部固定/约束、校准、统计估计和仅用于敏感性求解。非线性方程输入仍在确定性稳态附近线性或log-linear近似，不因此得到全局非线性动态解。不要将教程1531带solve的参数改变称为重新估计，也不从其文字与代码不一致的折旧值推导通用效应。

每次交付保留稳态/动态残差、近似阶数、参数来源、稳定性、观测映射与未用矩验证；GDP增长率、水平与偏差单位需要明确桥梁，默认去均值本身不是这种桥梁。允许教学假设和参数探索，结果要明确其条件，不据未读IRF图声称经济方向已复现。

## 从书面模型到候选解：分别查错式与假收敛

- **先核方程，再看数值。** 让未写该求解块的审查者从原稿列出“式号或条件名 → 代码位置 → 适用状态”；核对时点、符号、乘子和边界的来源。审查者只报差异，不边查边改。对关键条件，从原式独立写出检验式，代入保存的候选解，不调用被审代码的残差函数。两个实现若共用同一错式，结果一致也不能排错。
- **记录停在哪里，也记录哪条式子不成立。** 对迭代得到的网格解，分别记相邻迭代的增量、各经济方程残差的单位/尺度、容许误差、最大违反值及所在状态。按状态画残差，特别检查约束切换处和边界；均值会掩盖局部尖峰。在原稿的连续时间例子中，采用迎风差分时对照状态漂移核方向；采用显式格式时核适用的稳定性限制。不把示例中的边界波动率为零当成一般条件。
- **自拟算例（非作者模型）。** 资源约束为 `Y−C−G=0`，取 `Y=1, G=0.2`。漏掉 `G` 的方程在 `C=1` 报零，按原式却是 `−0.2`。即使方程正确，从 `C=1` 按 `C_new=C+10⁻⁶(Y−C−G)` 更新，增量绝对值仅 `0.0000002`，新点的原式残差绝对值仍为 `0.1999998`。前者小于示例阈值 `0.000001` 不能证明后者合格；这里用同一产出单位作比较，不据此指定通用阈值。
- **交代基准与改动。** 加入杠杆约束时，从新增乘子追踪到受影响的最优条件、预算、清算与状态运动；逐项说明改了哪条式、为何改、哪些不受影响。若仅改杠杆上限，保留方程与数值设置，列参数名、旧值→新值、单位和来源，重新求解并比较约束在哪些状态绑定；参数实验不等于重新估计。若连格式或容差也改，另列并用原设置作可比对照，不能把差异全归于约束。

来源：[Quentin Vandeweyer, *Best Practices for Using Claude Code in Structural Economic Modeling*](https://faculty.chicagobooth.edu/-/media/faculty/quentin-vandeweyer/papers/claude_code_guide.pdf)。§§2–4（pp. 2–3）说明错式、遗漏与改模漂移；§§5–7（pp. 3–5）给出独立分工、逐式核查和标注；§§8–10（pp. 5–7）区分状态残差图、迭代比较与预设停止规则，并要求研究者把关。上面的算例和改动记录格式是本参考的自拟落实方式，不出自原稿。原稿针对连续时间一般均衡；独立审查不必配备固定数量的代理，定量复现已发表图表须有同模型可比基准。没有时注明缺项，可用解析特例检验，不称已复现。

### 原源与阅读边界

- [dsgenl — Nonlinear dynamic stochastic general equilibrium models](https://www.stata.com/manuals/dsgedsgenl.pdf)：Options Main/Maximization与Methods and formulas, pp.2–5。版本/范围：在线官方PDF版权1985–2025，未推断Stata精确release；仅相关段落/静态文档核查，非全证明或软件运行。
- [Dynare model file: model declaration, steady state and stochastic simulation](https://www.dynare.org/manual/the-model-file.html)：§4.5 RBC例、§4.10.3、§4.13.1开头。版本/范围：在线页标注Dynare7.2；非本机安装版本；仅相关段落/静态文档核查，非全证明或软件运行。
- [DSGE.jl: Solving the Model](https://frbny-dsge.github.io/DSGE.jl/latest/solving/)：The gensys routine：canonical representation及transition/measurement。版本/范围：页面生成2022-06-30、Julia1.5.4；不代表最新运行环境；仅相关段落/静态文档核查，非全证明或软件运行。

二手阅读背景：[1970](https://www.lianxh.cn/details/1970.html)、[1971](https://www.lianxh.cn/details/1971.html)、[1965](https://www.lianxh.cn/details/1965.html)、[1966](https://www.lianxh.cn/details/1966.html)、[1961](https://www.lianxh.cn/details/1961.html)、[1755](https://www.lianxh.cn/details/1755.html)、[1625](https://www.lianxh.cn/details/1625.html)、[1531](https://www.lianxh.cn/details/1531.html)。这些是相应组文字正文阅读记录；不是所有图片已读。相关组图像未完整查看；本次只审报告、逐条台账及承重原源选段，不重新爬取文章、重做全部证明或运行来源程序。
