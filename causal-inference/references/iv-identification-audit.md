# IV：目标、强度、分配与诊断的分工

六篇连享会文字正文已由本轮阅读任务读完，本文审阅其原源核验记录后综合；原论文仅指定章节/help，未全证明审核、未运行Stata/R。允许透明规格和工具候选探索，但不从最大F、最显著系数或不拒绝J检验反推有效性。

## 1. 强度不是排除限制，稳健VCE不是弱识别稳健

分别写工具分配、工具到处理的边际、对结果的其他渠道；2SLS系数不自动是ATE。F>10不通用，零相关检验与偏误/尺寸准则不同。一般KP统计量不能机械套Stock–Yogo临界值；多内生变量须匹配协方差与目标。强度预检验后切换推断本身也影响整体尺寸。AR/CLR等置信集可能无界、分段或为空，不能只报常规有限区间。

单工具、单内生变量时，“F>10后看|t|>1.96”不是5%检验：真正5%水平要求F>104.7，保留F>10门槛则临界值须升到3.43。这两条门槛控制的是“F过门槛且|t|超过临界值才拒绝”的整体概率，前提是事先承诺F未过门槛时置信集为整个实数轴；未过门槛后改用其他方法或删除该规格，或低F用AR、高F用1.96，都不在这一保证内（弱工具渐近模型中这种切换的拒绝率可达约13%）。门槛也不保证过门槛后的条件拒绝率：第一阶段标准化均值为2、相关为0.9时，F>10且|t|>3.43的整体拒绝率约2.3%，但F>10只发生约12%，过门槛后的条件拒绝率约19%。可改用随观测F调整临界值的tF程序（调整因子分95%和99%两张表，不可混用），或用恰好识别时不受工具强度影响的AR检验。两者的95%区间当且仅当F>3.84（=1.96²）时有界；否则AR集为全实轴或两条射线之并，说明信息不足，不是计算失败。第一阶段F与2SLS标准误用同一类方差（异方差稳健、聚类等）。按F挑选或丢弃规格本身会扭曲覆盖率，整个规格搜索都要写明。来源：[Lee–McCrary–Moreira–Porter, arXiv 2010.05058摘要](https://arxiv.org/abs/2010.05058)；[NBER w29124（2021年8月版）](https://www.nber.org/system/files/working_papers/w29124/revisions/w29124.rev0.pdf) 引言与脚注7；切换与条件拒绝率为独立模拟。tF调整因子表值本次未核，使用时查原文表。

`weakivtest2`为偏误准则强度检验，不是beta弱稳健置信集；当前help与旧教程默认不同须记录渠道版本。LIML、GMM与2SLS是不同估计器。来源：[1504](https://www.lianxh.cn/details/1504.html)、[1351](https://www.lianxh.cn/details/1351.html)；[Lewis–Mertens 2022作者稿](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1020.pdf) 模型/步骤；[作者help](http://fmwww.bc.edu/RePEc/bocode/w/weakivtest2.sthlp)；[Stata后估计](https://www.stata.com/manuals/rivregresspostestimation.pdf?public=1) firststage/weakrobust。最终修订证明未全对照，1351原论文只作者元数据/摘要。

## 2. Formula/shift-share：冲击与暴露的识别路线分开

冲击外生性包含条件分配与经济排除限制；预定但非随机的份额不自动外生。明确采用冲击识别还是份额识别，写分配支持、条件冲击均值、份额和、集中与依赖、有效冲击数量。再中心化z-E[z|w]可恢复相应期望矩，但仍需相关性和一致性/推断条件；地区数不等于独立冲击数。模拟条件均值应取平均不是未归一化求和；置换须保留可信可交换组和限制。控制预期暴露与再中心化不是有限样本系数/显著性必相同的定理。

来源：[1398](https://www.lianxh.cn/details/1398.html)；[Borusyak–Hull作者发表版](https://www.dropbox.com/scl/fi/4e24ujdhzd8ne618sgxnw/recenteredIV.pdf?rlkey=2tejlz7zfr7ma45ql1dz381tb&raw=1) §§3.1–3.3；[Hull 2024讲义](https://www.stata.com/symposiums/economics24/presentations/Econ24_Hull.pdf) identification/ADH。未审GPS全部证明或高铁实际分配有效性。

版本审计：[2026-05-31作者勘误](https://www.dropbox.com/scl/fi/vdpmnrszmlry6mjew5dgx/table_ii_corrected.pdf?rlkey=ttvk29vgrrzwvcdhwnxt5xkln&st=5yu5opwj&raw=1)一页已独立回读；Table II未调整市场可达性被地理解释的R²由82%改为33%（0.332），不是Table I就业处理效应勘误。不以旧数值宣传方法。

## 3. 好IV可能是坏控制：只在指定线性机制内

有效相关Z在X中贡献外生变异；常数斜率线性模型下把Z当普通OLS控制会缩小处理残差方差而保留内生协方差，可能放大总体偏误。这不是任意非线性/异质模型、每个有限样本或MSE结论；处理已外生时偏误可同为零。该Z与上节用于调整的预期暴露不是同一对象。

来源：[1271](https://www.lianxh.cn/details/1271.html)；[DiTraglia原博客](https://www.econometrics.blog/post/a-good-instrument-is-a-bad-control/) 模型与总体偏误推导。未逐图核查全部DAG，未运行模拟。

## 4. IV–OLS差距先拆目标和权重

同样本/控制下审计协变量权重、处理边际权重和被识别边际效应差异；不可观测效应异质时分解余项不能直接叫纯内生性偏误。基函数选择影响非线性近似；DID/RD专门实现不是一个选项创造设计。教程把rdd输出称DID、舍入差称分解失效等不能当一般定理。

来源：[1129](https://www.lianxh.cn/details/1129.html)；[Ishimaru v3](https://arxiv.org/html/2101.04346v3) 式4–5/分解/扩展；[作者help](http://fmwww.bc.edu/repec/bocode/i/ivolsdec.sthlp)、[FAQ](https://sites.google.com/view/ishimaru/home/ivolsdec)。未复现数值，发表版与v3未全文逐条比较。

## 5. Overid与内生性检验是诊断而非认证

阶条件、满秩条件与恰足/过度识别分开；DWH零假设为被检验变量外生。J考察同一参数下联合矩限制，不拒绝不证明每个工具有效，拒绝也不自动定位坏工具；异质工具可能不识别共同斜率。比较手工/自动检验前统一样本、控制、工具和VCE，不将不同样本的结果差归因于robust选项。

来源：[988](https://www.lianxh.cn/details/988.html)、1351；[官方后估计](https://www.stata.com/manuals/rivregresspostestimation.pdf?public=1) overid/endogenous。教程变量/样本不一致为静态发现，修正后的数值未执行。


## 基础对象：分派、经济排除、矩与依从类型

将工具分派与相关潜在变量的独立/均值限制、Y(d,z)=Y(d)的经济排除、总体相关/秩及强度分开。对线性Y=D′β+X′γ+u，在同一X残差化后需适当有效矩及rank E[Ztilde Dtilde′]=K；排除工具数L≥K只是必要阶条件，逐个FS非零不保证满列秩。这是线性矩框架的整理，不推广为任意非线性识别定理。

单工具、同控制/样本/权重的线性IV满足Cov(Ztilde,Ytilde)/Cov(Ztilde,Dtilde)=RF/FS，分母非零；二元无控制基准化为差均值Wald。手工拟合值第二步可给同一点估计，常规OLS SE却不自动正确，正式IV推断使用结构残差并匹配实际VCE。弱分母还可能放大违反排除/分派的影响，不由robust选项修复。

核对只改处理定义的回归表时，逐列用第一阶段系数乘以 2SLS 系数。在线性模型中，若只有一个内生变量和一个排除工具，第一阶段非零，且结果、工具及其单位、样本键、权重和控制投影固定，乘积应还原同一个样本简约式系数。第一阶段同号时，第二阶段方向一致并非独立的机制证据。换了工具就不再要求乘积相同。

若按最近值舍入，给两个印刷系数各加减其末位单位的一半，取四种端点乘积的最小值和最大值。各列范围没有公共交集时，先核对设定、单位和制表；有交集只说明这项检查未发现矛盾，不是置信区间或识别检验。截断显示须另定范围。

二元Z,D在一致性、独立性、排除、非零FS及D(1)≥D(0)下，Wald识别{D(1)=1,D(0)=0}的LATE，不是观测D=1者ATT或总体ATE；负向单调先重标。允许defiers时比率为[P(C)τ_C−P(F)τ_F]/[P(C)−P(F)]，可离开两类效应区间；正FS不排除defiers。连续剂量、多工具及线性控制要另审边际/权重，不照搬二元口诀。分解权重和为1不保证非负，也未必是complier人口比例。

即使 Wald 比率相同，联合分布也可能给出不同判断。对结局可完整观测的二元 Z、D，按 Z 分组，以各组全体为分母算 `p_z(d,B) = Pr(D=d, Y∈B | Z=z)`。若 Z 与全部潜在处理和潜在结局联合独立，且满足一致性、排除限制和上述正向单调性，则对任意可测集合 B，`p_1(1,B) − p_0(1,B)` 和 `p_0(0,B) − p_1(0,B)` 均非负：始终接受者或从不接受者的贡献相消，留下依从者中相应潜在结局落入 B 的人数占总体的比例。二元结局分别查 B={0} 和 B={1}。若独立性只在给定协变量后成立，须在有共同支持的条件分布中查。

总体出现负值可反驳这组假设，但不能单独判定哪一条失效。样本负值只是线索，正式推断要考虑分派设计、抽样误差和同时检查多项不等式。全部通过也不能证明工具有效。见 [Kitagawa, CWP34/14](https://ifs.org.uk/sites/default/files/output_url_files/cwp341414.pdf)，式 (1.1) 与命题 1.1。

抽签/政策offer的ITT与实际接受的LATE分账；实际接受和结局观测是两层不同选择。仅保留参保者、响应者或就业者可能破坏原分派可比性；无defiers与选择单调不是同一假设，IV不自动修复缺失结局或提供选择界限。需求结构斜率也不同于均衡点连线：外生供给移动若满足需求排除/分派与相关性，可提供需求方变异，不能要求所有供给因素一律固定。

来源：Cunningham[第一版第7章](https://mixtape-1ed.netlify.app/07-instrumental_variables) §§7.2–7.3、7.6–7.8，以及[第1章](https://mixtape-1ed.netlify.app/01-introduction) §1.4和[第4章](https://mixtape-1ed.netlify.app/04-potential_outcomes) §§4.1.4–4.1.5，2026-10-15快照。以上是教材有条件概念及明确线性代数/二元分解整理；不是一般多IV异质权重定理、原应用或研究代码复现。工具/权重的玩具反例只检验该逻辑，不升级为完整证明。分派基础见[潜在结果参考](potential-outcomes-assignment.md)。

## 把排除限制的偏离换成结果单位

单一工具下，以同一控制集和方向定义总体简约式斜率 ρ 与非零第一阶段 π。在同质线性结构中，若工具与剩余误差正交，但允许绕开处理的直接斜率 γ∈[a,b]，则 β 的相容值为 {(ρ−γ)/π : γ∈[a,b]}。按数值大小排序端点，π 为负时不要照抄顺序。范围宽度为 (b−a)/|π|；γ 的范围需要制度依据，不是从第一阶段显著性读出的。样本斜率代入得到的范围没有自动的置信覆盖；对每个 γ 构造适当的区间并取并集是另一层工作，弱识别时条件区间本身也须有效。

来源：[Huntington-Klein, *The Effect*，第19章](https://theeffectbook.net/ch-InstrumentalVariables.html) §19.3.4；另见 [Conley、Hansen、Rossi 作者稿](https://www.princeton.edu/~erp/erp%20seminar%20pdfs/papersspring09/Rossi%20paper%202.pdf) 的排除偏离模型及区间并集。教材案例作方法说明，未运行示例或复现应用。
