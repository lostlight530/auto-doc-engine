# 2026 年 11 月｜全球科研文档如何构建、转换与交付 / Global research document engineering

## Time and method / 时间与方法

- Repository / 仓库: `lostlight530/auto-doc-engine`
- Event window / 事件窗口: `[2026-11-01T00:00:00+08:00, 2026-12-01T00:00:00+08:00)`, Asia/Shanghai
- Reconstruction date / 回顾日期: `2026-12-07`; month-end first-parent anchor / 月末主线锚点: [`998d2701a522073ad9c7a51a122e945860261cc9`](https://github.com/lostlight530/auto-doc-engine/commit/998d2701a522073ad9c7a51a122e945860261cc9)
- Design / 类型: `RETROSPECTIVE / SOURCE_BOUNDED`; selected upstream publisher records, retained repository source and original PR diffs; not an exhaustive ecosystem search / 选取上游原始发布记录，并对照仓库保留的源码与原始 PR 差分，不是全领域穷举
- Stage L remains `IN_PROGRESS / QUARTER_OPEN`; the [October reconstruction](MONTH_2026_10_RECONSTRUCTION.md) and [original selected-source register](SOURCE_OBJECT_REGISTER.md) retain their October 19 cutoff / L 阶段仍在进行，十月重建和原始选源表的截止点保留为 10 月 19 日
- Editorial revision / 本次修订: `2026-12-10` (Asia/Shanghai); selected international original sources lead the narrative; repository history is comparison only / 国际公开一手来源为主，本仓历史仅作对照；不改变 11 月事件窗、10 月阶段登记或历史执行状态

## 全球文档工程 / Global document engineering

### 11 月 2 日｜Quarto：缓存结果和文档语义都依赖构建配置

[Posit 的 Quarto 1.11 发布说明](https://opensource.posit.co/blog/2026-11-02_quarto-1-11/)同时记录两类变化：内置 Julia 引擎会因文档或项目元数据变化而使计算单元缓存失效；HTML、Revealjs、Word 和 Typst 能保留 Mermaid、Graphviz 图的替代文本，Word 图还会分别保留可见图注和 `fig-alt`。这两个变化在同一个发布里，却回答不同的问题：旧计算结果能不能继续用，以及交付给读者的成品有没有保留原意。构建耗时或 PDF 页数不能替代任一检查

The [Quarto 1.11 publisher announcement](https://opensource.posit.co/blog/2026-11-02_quarto-1-11/) documents two distinct changes: its Julia engine invalidates cell-output caches when document or project metadata changes, and supported exports preserve diagram alternative text, with Word treating visible captions and `fig-alt` separately. A build can finish successfully while serving stale computation or dropping meaning in one export format. Check those outcomes separately

October asked how upstream changes could alter either a citation-bearing document or the environment that made it. November made the question operational: **what evidence survives between asking for a document, producing bytes, writing metadata, and handing the package to the next tool?** The month did not supply a single end-to-end answer. It exposed separate boundaries where a narrower claim could be justified.

十月留下两个问题：转换器是否会改变成品里的引文，环境工具是否会改变实际运行的解释器；十一月把问题推进到工程现场：**从请求生成、得到输出，到写入元数据、交给下一工具，每一步究竟留下了什么可以核对的证据？** 这一月没有给出一个贯通全链路的成功结论，但把几个可以独立验证的边界划清了

### Nov 12 — The same converter version can see different resources / 同版转换器也可能读到不同资源

[Pandoc 3.14](https://github.com/jgm/pandoc/releases/tag/3.14) was published on `2026-11-12T04:32:26Z`. The publisher describes searching the user data directory first, then the ordered absolute directories in `PANDOC_DATA_DIRS`, before defaults. Templates, defaults, filters, metadata and citation styles can therefore differ even when the converter binary version and Markdown input are held constant. The scope is the release-described lookup rule, not a verified behavior change in this repository. A useful future control is to keep input, binary and writer flags fixed while comparing the resolved resource bytes under a clean environment and an explicitly configured one.

[Pandoc 3.14](https://github.com/jgm/pandoc/releases/tag/3.14) 发布于 `2026-11-12T04:32:26Z`；上游说明资源查找先看用户数据目录，再按顺序搜索 `PANDOC_DATA_DIRS` 中的绝对目录，最后才使用默认资源；因此即使输入 Markdown 与转换器版本一致，模板、默认配置、过滤器、元数据或引用样式也可能不同；这里记的是上游公布的规则，不是本仓已验证的行为；复验时可固定输入、二进制与 writer 参数，仅改变明确配置的资源路径，比较实际解析到的资源字节

### Nov 25 — Make lock rejection visible / 让锁文件拒绝原因可见

[uv 0.13.10](https://github.com/astral-sh/uv/releases/tag/0.13.10) was published on `2026-11-24T21:15:44Z` (Nov 25, 05:15:44 in Shanghai). Its notes describe explaining why `--locked` rejects a stale lock and reporting missing package entries. Those diagnostics help tell a rejected input from a started run, but do not establish an interpreter, a finished install, or identical outputs.

[uv 0.13.10](https://github.com/astral-sh/uv/releases/tag/0.13.10) 发布于 `2026-11-24T21:15:44Z`（上海时间 11 月 25 日 05:15:44）；该版本会解释 `--locked` 拒绝陈旧锁文件的原因，也会报告缺失的包条目；这类诊断可区分输入遭拒和运行已启动，却无法证明解释器身份、安装完成或输出一致

### 从十月到十一月｜同一份源文件究竟由什么生成

十月的 Pandoc 3.12.1 是转换与引文解析的对照，uv 0.13.0 是解释器选择与锁文件的对照。十一月的 Pandoc 3.14 把**解析到的资源集合**摆上台面，uv 0.13.10 让**未进入已锁定运行**更好辨认，Quarto 1.11 又加入**缓存是否适用与语义是否保留**。这不是三个项目共同采用某个标准，而是三种不同的失败：资源找错了、运行没开始、构建沿用了不适用的状态

October's Pandoc 3.12.1 and uv 0.13.0 cases concerned citation parsing and interpreter selection. November adds resource resolution, observable lock rejection, cache invalidation, and output-format semantics. The useful comparison is not how many fixes shipped but where a successful-looking document can diverge from its inputs. Record the actual resource path and bytes, the environment that really ran, and the output-format features a recipient can inspect

## Longitudinal continuity

**2024 年至 2026 年 11 月 / 2024 to November 2026** · Added / 增补 `2026-12-10` Asia/Shanghai. This is a forward comparison against the [October 19 cross-year baseline](../longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md), not a change to its cutoff or a Stage L close / 接续十月十九日跨年截面，不改变原档截止点，不结算 L 阶段

**研究问题 / Question:** 换了源材料、工具配置或输出格式后，接收方凭什么确认文档仍承载同一份科研内容？ / What lets a recipient distinguish a new representation from a substantively changed research artifact?

**2024 · 先标识科研对象 / Identify the research object.** [DataCite 4.5](https://schema.datacite.org/meta/kernel-4.5/)把资源类型、版本与关系带进可交换的元数据。本线在[2024 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2024.md)里把来源、表示与转换分开：元数据可以指明新 PDF 与旧版本的关系，却不能证明旧引文在新 PDF 中仍指向同一对象

[DataCite 4.5](https://schema.datacite.org/meta/kernel-4.5/) supplies separate metadata for resource identity, version and related objects. A version relationship makes the document discoverable; it does not verify that a citation survived conversion with its destination intact

**2025 · 再定位证据出现在哪一步 / Place evidence at the right boundary.** [SLSA 1.2 Source Track](https://slsa.dev/spec/v1.2/source-requirements)将源码修订形成过程作为独立核验对象；[2025 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2025.md)因此分开讨论源码管理、构建与分发。即使两个包都能追到同一修订版本，也可以用不同的解释器、依赖或模板构建

[SLSA 1.2's Source Track](https://slsa.dev/spec/v1.2/source-requirements) evaluates how a particular revision was produced. It does not collapse source verification into build verification. Two outputs from the same revision can still differ if the resolved interpreter, dependencies or resources differ

**2026 年 10→11 月 · 核验实际使用的环境与语义 / Verify the inputs that actually reached the output.** 十月的引文解析与解释器选择，到了十一月能拆成三个可检查的问题：Pandoc 实际读了哪份模板或引用样式、uv 是否在进入安装前拒绝了陈旧锁、Quarto 是否在条件变化后重算，以及各输出格式有无保留替代文本。包能解开只能说明交付了一组字节，不能替代上述核验

October's citation and interpreter cases become concrete November comparisons: check the resolved Pandoc resource, whether uv actually entered installation, and whether Quarto recomputed affected cells and preserved alternative text in the chosen export. A falsifiable comparison changes one boundary at a time and inspects both execution records and output semantics. The publisher records support this design, not a claim of cross-format equivalence or a local reproduction

跨期叙事追踪的是证据问题，不暗示这些外部项目彼此导致变化，也不代表全域普及 / This follows an evidence question across periods, not a causal chain between projects or a claim of field-wide adoption

## 本仓对照 / Repository comparison

### Nov 5 — Document the handoff, not just the producer / 先明确交接，而非只记录生产者

[#209](https://github.com/lostlight530/auto-doc-engine/pull/209) added an explicit Python 3.13 dependency snapshot and a contract-test fixture for artifact-record and lineage handoffs. The file pins versions, but declares that it supplies neither wheel hashes nor a platform lock. A fixture can check identity/reference preservation and still say nothing about whether a receiver reproduced the paper or accepted its conclusions. This is the useful starting point: dependency declaration, observed environment, and scientific acceptance are three different records.

[#209](https://github.com/lostlight530/auto-doc-engine/pull/209) 补进 Python 3.13 依赖快照和 artifact-record、lineage 的交接测试样例；快照给出版本，不提供 wheel 哈希或平台锁定；样例能验证身份和引用是否保留，不能证明接收方复跑了论文，更不能证明其接受论文结论；从这里开始，依赖声明、运行环境和科研验收应分别取证

### Nov 15–18 — Separate identity, relation, and the actual write / 先分开身份、关系与实际写入

The [Nov 15 A2 #247](https://github.com/lostlight530/auto-doc-engine/pull/247) kept the earlier Pandoc and uv observations tied to their October source identities. That afternoon, [#248](https://github.com/lostlight530/auto-doc-engine/pull/248) made the internal counterpart concrete: the [source-derived counterexamples](https://github.com/lostlight530/auto-doc-engine/blob/86cb6425d93b652676e4b78947a7f972abe48749/docs/02-examples-and-contracts/ARTIFACT_IDENTITY_NEGATIVE_CASES.md) distinguish a byte digest from declared reproducibility, and a typed lineage edge from independently established derivation. A resolvable local file can supply bytes and a digest; an opaque URI is retained but not dereferenced. The casebook is source analysis, not a replay receipt

Three days later [#254](https://github.com/lostlight530/auto-doc-engine/pull/254) turned one boundary into a concrete writer change. The retained [writer diff](https://github.com/lostlight530/auto-doc-engine/commit/5280f3c6046b341c8279b20d04bf9b5c8019ed67) stages the metadata in the destination directory before replacing the requested path. The associated API and CLI regression sources expect the payload and an unrelated file to remain unchanged when the output path already points elsewhere. That is a local write boundary, not proof of package completeness, receiver acceptance or old crate contents. Repeated references to the same publisher record likewise do not supply independent attestations

[11 月 15 日 A2 #247](https://github.com/lostlight530/auto-doc-engine/pull/247) 保留 Pandoc 与 uv 观测的十月来源身份；当日稍晚的 [#248](https://github.com/lostlight530/auto-doc-engine/pull/248) 在[源码负例](https://github.com/lostlight530/auto-doc-engine/blob/86cb6425d93b652676e4b78947a7f972abe48749/docs/02-examples-and-contracts/ARTIFACT_IDENTITY_NEGATIVE_CASES.md)里，把字节摘要与声明式复现等级、类型化谱系边与独立核实的派生关系分开；可读取的本地文件可提供字节与摘要，不透明 URI 则保留引用而不主动访问；这份负例是源码研读，不是复跑回执

三天后的 [#254](https://github.com/lostlight530/auto-doc-engine/pull/254) 把其中一条边界落实到[写入器](https://github.com/lostlight530/auto-doc-engine/commit/5280f3c6046b341c8279b20d04bf9b5c8019ed67)：元数据先在目标目录暂存，再替换指定路径；对应的 API 与 CLI 回归源码检查已有输出链接指向别处时，输入载荷和无关文件是否都保持原样；这能说明要保护的本地写入边界，不能证明包内材料齐全、接收方已验收或旧包已改变；重复引用同一发布者也不增加独立来源

### Nov 30 — Record unavailable dependencies / 记录不可用依赖

Locally, [#292](https://github.com/lostlight530/auto-doc-engine/pull/292) made missing dependencies explicit in tool adapter results. For either path, preserve the request, the reason it could not proceed, and the set of actually produced artifacts rather than inferring success from the appearance of a package or a follow-up record.

本仓 [#292](https://github.com/lostlight530/auto-doc-engine/pull/292) 则把工具适配器的依赖不可用写成显式结果；两条路径都适合分别保存请求、未能继续的原因、实际成品集合，不能用包或后续记录的存在反推运行成功

### Nov 30 — Reconcile the ledger without closing the science / 对齐账本，不代替科研结算

The [calendar reconciliation #286](https://github.com/lostlight530/auto-doc-engine/pull/286) observed 30 configured Weekly paths and screened 10 dated maintenance records at the author's morning cutoff; it did not establish runner completeness. The final original [A1 #287](https://github.com/lostlight530/auto-doc-engine/pull/287) (+117) precedes [A2 #288](https://github.com/lostlight530/auto-doc-engine/pull/288) (+113), whose retained [relation ledger](../annotations/2026-11-30_A2_MONTH_RELATION.md) has blob `775b5d2d2a689bf76b5f20605a40ff64f1b0044b`. Neither totals nor retention establish native research execution. The [periodic reconciliation #291](https://github.com/lostlight530/auto-doc-engine/pull/291) checked D7/D10/D14 file custody; D10 and D14 remain as-of, not day-final. November D30 and natural-month final are not established by these sources. The month-end history anchor records what main retained; it does not move any of those cutoffs.

[日历对账 #286](https://github.com/lostlight530/auto-doc-engine/pull/286) 在原作者的晨间截止点核对 30 条配置中的周度路径并筛读 10 份带日期的维护记录，没有建立运行器的完整回执；原始 [A1 #287](https://github.com/lostlight530/auto-doc-engine/pull/287) 最终新增 117 行，之后的 [A2 #288](https://github.com/lostlight530/auto-doc-engine/pull/288) 新增 113 行，[保留的关系账本](../annotations/2026-11-30_A2_MONTH_RELATION.md) blob 为 `775b5d2d2a689bf76b5f20605a40ff64f1b0044b`；行数和文件保留都不能证明原生科研运行；[周期对账 #291](https://github.com/lostlight530/auto-doc-engine/pull/291) 核对了 D7、D10、D14 的归档，D10 与 D14 仍是截止时点记录而非全天最终版；这组来源不能建立十一月 D30 或自然月最终执行；月末主线锚点只说明当时保留了什么，不移动任何旧截止时间

## What carries forward / 能带入下一月的结论

The durable distinction is **request → realized environment → actual output → packaging → receiver verification**. Each arrow needs its own evidence. Requests can be partially fulfilled; a file hash identifies bytes, not their semantic fidelity; a metadata handoff is not independent reproduction. December engineering verification of mixed sync outcomes is forward work and is not credited to November. These upstream publisher records are November retrospective evidence, not additions to the original selected L1/L2 register. Native upstream replay, historical end-to-end partner acceptance, and independent scientific review remain `NOT_EXECUTED` in this reconstruction; unknown historical outcomes are not recoded as failure.

可以带入下一月的是这条证据链：**请求 → 实际环境 → 真实产物 → 打包 → 接收方验证**，每一步都要单独取证；请求可能只完成一部分，哈希能标识字节而不能证明语义保真，元数据交接也不等于独立复现；十二月对同步混合结果所做的工程回归，不计入十一月；这些上游发布是十一月的回顾性证据，不追加为原始 L1/L2 选源；本次未做上游原生回放、历史全链路接收验收或独立科研审查，也不把历史未知结果改判为失败
