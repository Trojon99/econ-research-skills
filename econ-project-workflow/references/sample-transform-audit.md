# 样本、变换、合并与同语义性能审计

基于六篇连享会文字全文及官方/开发者文档的定向核验记录。示例静态审阅，不是Stata执行或计时复现；允许探索处理规则，但原数据不动，保留字段/规则/退出原因与结果版本。

## 1. 样本链与缺失语义

分阶段报行数、实体数、各变量非缺失N、可加权N、权重和、退出原因和模型e(sample)。数值缺失大于有限数，`if x`和`x>0`可含缺失；`x!=.`不排除扩展缺失。组合逻辑右侧常数不继承左侧比较；采用明确括号、完整比较或inlist，对0、边界、负值、系统/扩展缺失做小测试。e(sample)是当前命令的样本，应立即保存，不是万能删缺失标志。

来源：[1375](https://www.lianxh.cn/details/1375.html)、[1749](https://www.lianxh.cn/details/1749.html)；[Stata逻辑FAQ](https://www.stata.com/support/faqs/data-management/true-and-false/)、[operators](https://www.stata.com/help.cgi?operators)、[missing](https://www.stata.com/help.cgi?missing)、[programming functions](https://www.stata.com/manuals/fnprogrammingfunctions.pdf) e(sample)。全部为文档语义，目标模型实际删样本需执行核验。

完整案例是对**该规格所需变量**的布尔判断，不是“本行填了多少项”。例如三个数值字段中，`egen n_present = rownonmiss(a b c)` 返回 0 至 3；`if n_present` 会保留只填了一项或两项的行。把计数保留下来看部分缺失，再单独生成 `n_present == 3` 的标志；逐行对照该标志与估计样本，不一致时另查权重、滞后项、固定效应等退出原因。结构性不适用与应该观测却缺失分开编码，不因为例子有三个字段就要求每个研究对象三项齐全。参见 [Barrios 清洗示例的计数命名](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/econometrics/stata-data-cleaning/SKILL.md#L144-L152) 与 [Stata egen 手册](https://www.stata.com/manuals/degen.pdf)。

## 2. 缩尾先证明同一任务再比较速度

保护原变量与阈值非缺失：上尾替换不能只写x>qhi；min/max忽略缺失参数，数学clip式不自动保留Stata缺失。记录分位点的样本/组键/算法/权重、阈值、改写量、原缺失与组缺失。全样本与分组缩尾不是同一计时任务；N/均值/SD一致不证明逐行相同。用含极小组、并列边界和扩展缺失的测试，按容差逐行比较后才计时。

来源：1749；[数学函数手册](https://www.stata.com/manuals/fnmathematicalfunctions.pdf) min/max、[gtools作者文档](https://gtools.readthedocs.io/en/latest/usage/gstats_winsor/)选项。模拟year/year_index及冲击条件静态发现不认证计时表；winsor2/gstats源码等价和速度未实测。数值winsor、trim与event-time binning是不同操作，不互称缩尾。

### 随机试验：阈值从哪些观测估计？

先核单位、录入记录和工具允许的范围；同一单位在多个相关结果上重复出现高值，可能是真实响应。若目标是原尺度平均效应，保留未处理版本作参照；缩尾改结果值，截尾还改变进入比较的人。决定用分位数时，预先指定处理哪一尾、比例和调查轮次。每轮单独算；随机化前若需处理，在轮内合并未来各臂；随机化后，同一轮并列比较各臂共用阈值与各臂自己的阈值。基线协变量是否处理另作决定，不为主 ATE 任意细分小组。

随估计与区间附各臂×轮次的原始有效 N、两端阈值、各端实际改写/排除数及比例；遇并列值不要用名义比例代替实际数。只有位置平移等条件下，分臂缩尾保留均值差的结论才有保证；形状变化无普遍排序。分臂样本分位数各自有估计误差，不应当成已知常数解释常规检验。仅分臂规格显著不是选它做主结果的理由。以上针对 RCT 结果变量，不是观察性 DID 按组×期处理结果的依据。[Wicker，作者稿 §§3–6，表1–3](https://twicker97.github.io/JM_documents/Winsorizing.pdf)；[期刊 DOI](https://doi.org/10.1016/j.jdeveco.2026.103815)。来源核查，非软件或模拟复现。

## 3. 格式标准化不是实体链接

`format`只改显示；tostring可按格式生成字符串但需先验整数性、码本、长度、精度与缺失。固定长度截取可能制造碰撞，长ID丢精度不能补零恢复。保留源键和标准键，检查一对多映射及单位/时间有效期；数值缺失转成文本点号不是合法ID。merge前核验唯一键与基数，解释全部_merge状态；不为绕过报错改m:m或立即只留匹配掩盖选择。

来源：[1748](https://www.lianxh.cn/details/1748.html)；[tostring](https://www.stata.com/help.cgi?tostring)、[merge](https://www.stata.com/help.cgi?merge)、[types](https://www.stata.com/help.cgi?data_types)。未核验任何真实跨库链接关系。

## 4. 加权摘要同时留原始分母

collapse默认变量各自可用样本，cw才共同完整案例。count/sum含义依权重类型，带权count不能一律叫行数；rawsum忽略权重大小但零权重仍排除，因此带权rawsum非缺失flag不等于全样本原始N。需要两个口径时分别建立未加权样本账与加权摘要，再按组键合并；明确无效/缺失权重和调查设计，不为兼容快命令把pweight任意改aweight。

来源：[1537](https://www.lianxh.cn/details/1537.html)；[collapse官方手册](https://www.stata.com/manuals/dcollapse.pdf) weights/rawsum/cw、[weights](https://www.stata.com/help.cgi?weight)。本轮额外回查官方manual；未测试gcollapse/fcollapse等价。

## 5. 变换与工程复现边界

ln需正值，ln1p只是数值精度改进并不扩大1+x的定义域。先区分真实零、缺失误码、测量下限与合法负净额；删除零改变条件总体，IHS系数受单位尺度影响，PPML不是任意负结果处理法。跨模型比较先对齐原尺度对象和共同样本。

来源：[1234](https://www.lianxh.cn/details/1234.html)；[数学函数](https://www.stata.com/manuals/fnmathematicalfunctions.pdf)、[Poisson官方](https://www.stata.com/manuals/rpoisson.pdf)。iOLS理论/SE及优越性原源未核，不提升为规则。

`version`不锁第三方文件，adopath改变解析顺序；保存包来源、文件hash、依赖/插件/平台并用which核验。cwd不自动是master所在目录，capture不证明目录可写。compress保持精度与手动recast不同；collapse fast改变Break恢复保障，不证明更准。

来源：[1739](https://www.lianxh.cn/details/1739.html)、1537；官方[version](https://www.stata.com/help.cgi?version)、[adopath](https://www.stata.com/help.cgi?adopath)、[compress](https://www.stata.com/help.cgi?compress)、[preserve](https://www.stata.com/help.cgi?preserve)。要求真实raw→结果链执行和语义断言，不把教学auto模板当项目复现成功。

## 同一份原始数据的清洗分歧

比较两套合理清洗规则时，除最终系数外，记录首次发生分歧的行键、字段及去留原因。例如日期自动转换造成的是标识符误读，不是缺失机制；应回到导入层比对原始字符串。清洗者间估计的离散度不等于固定规则下的抽样标准误。用缩尾或对数处理罕见大值以前，先说明政策问题是否关心原尺度总体均值：有限样本里能算出均值和方差，不能证明目标总体有相应矩；换成分位数或截尾结局就是改了目标。

来源：[Huntington-Klein, *The Effect*，第23章](https://theeffectbook.net/ch-UndertheRug.html) §§23.3.3、23.6，图23.1。教材案例作方法说明，未运行示例或复现应用。
