# 范围

用途是给同一层、同一分解下的价格位置标明它与转折、回试及中枢的关系，检验两个类别能否同处一点。判断对象是固定快照中指定的位置、方向、类别和它所依据的那一个结构。回答是、否，或能举出两种相反有限续路时的待定。要指出点位和读到哪里才知道。没有所需的上游定义或资料，另列缺项，不用待定掩盖。

逐句审查第一、二、三类结构买卖点的来源、层级、必要条件和重合。各类要分开判断，买卖都要覆盖。最低层用已确认线段作次级别部件。对尚缺的上游条件只做有明示前提的推论，不能由价格样本臆造，更不能以获利、后来涨跌、其他类别标签反推。分清其他同名用法、命题、交易动作。

# 上游约定（ground）

用途仅限同一快照、同一层次、指定左端的结构判断。下列是上游合同，无一项以买卖点或其未来表现为定义条件。协调者列出本轮可用细则，未作裁决。

1. 原始时间顺序与同单位有限价格为基本项。相等按精确比较处理。原始 K 线归并时，前一单元或新一根包含对方就沿已知方向取两个高、两个低各自的较大值或较小值，样本初值 UP。三相邻合并单元的高低同升后同降为顶，反之为底，中心单元同价取最早原始锚。分型须有右邻。固定快照有效，不承诺永久确认。
2. 笔在异性分型间连成连续交替路线。顶高和顶低严格高于底高和底低，端点给出笔内极值，合并单元中心距强档至少四，弱档至少三。先最早可用起点，后最晚可达末端，最后同端点笔数最多。线段奇数笔且不少于三，前三笔有共同价。强档另要求末价沿方向越过首笔末价。实际相邻反向段破坏确认，必要时含下一段的证据。优先已确认段数，其次末端最晚。采用项目现行固定快照，不保证复杂破坏条件穷尽原文。
3. 给入已选线段 X，从 0 编号。X[i] 原始两端 a,b 不等，方向随 b−a，b 等于下一段的 a，方向相反。各段不跨断档，实区间 I=[L,H] 取所有源笔端点的极值，可以超出两端。未确认尾部不输入。X[i] 的原始几何末端、源笔达到极值的时刻、其证据所及的时刻是不同信息。对合成输入，仅要求此接口，不推断存在生成它的原始行情。续接实验容许任意有限小数且保持已有段和来源不变。实图另查原始 K 线引起的改写。
4. 项目现行中枢。由指定左端取最早连续三条已确认线段有共同价的起段 s，三低最大为 D，三高最小为 G，D≤G。固定核心 [D,G] 也记作 [ZD,ZG]。从 s+2 起，取第一个触核、沿自身方向出界且下一条已确认段整个留在同侧核外的 e。向上查 b>G 且下段 L>G，向下查 b<D 且下段 H<D。e 是终段，q=e+1 为确认段，下一枢从 q 开始找。未满足就开放。几何交点缺失不删除结构。这里提供上游结构和身份，不给出买卖点。不得自行重排中枢。若候选与中枢结束的等价性有争议，应单独检验。确认所及的时间取已用段证据的最大值，不能倒推实时第一次出现。
5. 本级走势版本零。盘整一枢，涨跌至少两枢且相邻外围严格分离、依次上移或下移。实验默认外围取 X[s:e] 的完整实区间并取极值，开放取至快照末端，临时。按相邻关系从左向右取最长同向组，转折枢归前组，孤枢当盘整，后一组首枢关闭才算前组已完成。这一外围、分组和完成口径仍待定。
6. 趋势背驰尚在提议。向上时要求同级上涨、末枢沿趋势方向关闭，从前枢右边至末枢左边取进入段，从末枢右边至新高取离开段。按提案，高点要在确认回抽结束后、下一枢形成前，新高且后段同向力度小于进入段。向下对称。力度暂取同向 MACD 柱面积。盘整背驰另以单枢和首次出界比较。缺边、阶段与撤销未决，低级别转折怎样引起本级转折未定。不得把这些写成可由线段端点自动读出的事实。可以在题目明确给出某一背驰、走势或转折证据时检验条件推论，保留其依据和适用范围，未给的前提不补造。跨级别及更高层的递归底座未就绪。

# 同一题面

所有程序只接收 上游约定 的同一条已确认线段链。单段写成四元组 (a,b,L,H)，顺序为两端、最低、最高。自拟折线只列端点时，用相邻两价组成实区间。各段从 0 计。第 i 段从第 i 个点走到第 i+1 个点。B 表买，S 表卖。下标与方向都是题目的一部分。

## 三类

程序接口为 third(x)。x 为四元组列表，每次从传入的左端开始取 上游第 4 条的那一列中枢。问题是「以第 s 段起的那个中枢，指定离开段 e 和紧接的一段，是否构成这个方向的三类点」。要求逐一覆盖 0 ≤ s ≤ e−2、e < len(x) 及两个方向。s 未被选为这个起段、已经被早于 e 的确认结束或方向不合也要有答案。e 已在表内，q=e+1 可以恰在表外。绝不以一段跳过紧邻的一段。

返回稀疏字典 {(s,e,side): (code,price)}。Y 是、N 否、P 待定。Y 附点价，其余价格为空。N 省略，字典以外的合法题一律视作 N。P 只许在同一已有段链下给出能判成 Y 和 N 的两种有限续路时使用。列明点价取法、相同价格怎样定位、每个答案最少读到哪里。数据评审另用上游原始锚点核位置。若同一材料重设左端，另给一个 x，结果与原来的表分开核，不准把另起的一枢塞回原来那一列，也不能悄悄重新定义 ground 规定的结束。

## 一、二类条件题

程序接口为 conditional(kind,side,p,x,f)。这里的 p 是题面特指的转折候选价，绝非已给的一类标签。x 只含从 p 出发的已确认次级部件。第一类问 p，kind=1 且 x 为空。第二类问指定 p 后、到所给 x 的**末段**为止的那次回试是否在此构成二类，kind=2 且 x 至少有两段。也给出四段等较晚回试题。不问任意未来有没有二类。回试未完先不发题。返回一个 (code,price)，Y 或 N 用法同上。本题把上游证据作为独立给定的事实，只检验条件关系。规则所需的事实缺失而无从判别用 M，表示缺项，不能与 N 或 P 混用。

| f 的字段 | 可给的事实 |
|---|---|
| trend | down、up、range 分别给出 p 前已有的本级下跌、上涨或盘整 |
| core | 题面特指的最近一个同级中枢的 [D,G] |
| ended | true 或 false，所述走势是否在 p 结束 |
| div | B 或 S，本级趋势在 p 的底或顶背驰。none 表明确没有本级趋势背驰 |
| change | B 或 S，已另证小级别在 p 引起本级向上或向下转折。none 表明确无此例外 |
| phase | true 或 false，题面所问的点是否处于相应回升或回落的中阴阶段 |
| osc | true 或 false，题面所问的回试是否有相应盘整背驰 |

每个字段也可为 null，表示没有资料，不能当 false。符号 B、S 在事实中只记方向。例题内的价格、阶段和背驰由出题者给定，不承诺能从行情生成这组事实。请指明何时根本缺少上游算法。把必要前提、作者允许的叫法、普通观察分开。两类同位分别问，不能用一个类别的返回标签证明另一个。

# 判词与顺序

| Verdict | It applies if the sentence | What follows |
|---|---|---|
| swallowed | is on the list of claims, and the rule makes it true on every path, or false on every path | repair |
| outside | is not on that list, and says nothing about what is or is not one, or where one begins or ends | nothing |
| conflicts | is made false by the rule | repair, or the referee decides |
| silent | needs an answer that the rule does not give, even with the prices in hand | repair, or the referee narrows the frame |
| follows | is made true by the rule | nothing, it speaks for the rule |
| fits | is left open by the rule, such as a claim on the list or a remark on a chart whose prices are missing | nothing |

Most sentences that matter are general. A general sentence is made false by one path on which it fails, and is made true only if it holds on every path. A sentence that something may happen is made true by one path on which it does. A sentence about one chart that says what would follow is judged on every path that continues the chart. Only the claims on the list are spared this, since they are to be tested and not decided.

Five rules settle the doubtful sentences:

- Outside is measured by the frame and not by the rule, or else a narrow rule would escape every hard sentence.
- A sentence that says where a later term stands is not outside if that is where ours begins or ends.
- If the parts of a sentence differ, conflicts goes before silent, and both go before the rest. A sentence about two levels is judged by the part about ours, and is outside if it does not say when ours begins, ends or stops being one. A daily chart is read at the level of the rule, since a level is not a period of time.
- A sentence that names other pieces than ours is judged with our pieces in their place. If it says that our pieces are the wrong ones, it conflicts.
- A second reading that the author only allows is not made false by a rule that picks another. A sentence that holds only under another method of dividing the chart conflicts, and the referee decides which method is ours.

Where ground alone decides a verdict, flag it as inherited. Report such conflicts separately.
