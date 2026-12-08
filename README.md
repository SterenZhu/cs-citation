<h1 align="center">CS Citation</h1>

<p align="center"><strong>为 STEM 论文的每条论断找文献、核对证据、生成引用</strong></p>

<p align="center">
  独立 Agent Skill · 重点覆盖计算机科学、人工智能与医学 AI
</p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#研究场景">研究场景</a> ·
  <a href="#输出与核验">输出与核验</a> ·
  <a href="#文档与测试">文档与测试</a>
</p>

---

把论文段落交给 `cs-citation`，即可按论断获得**推荐文献、支撑程度和引用位置**。默认导出 BibTeX，也支持 RIS、ENW 和 Zotero RDF。

## 快速开始

### 在 Agent 中使用

将仓库目录以 `cs-citation` 为名放入客户端的技能目录，在对话中调用 `$cs-citation`。内置检索脚本需要 **Python 3.10+** 和网络连接。

> 用 `$cs-citation` 给下面这段 AI 论文引言补引用。优先近期 CCF A 论文，逐条说明文献支持哪句话，并导出核验后的 BibTeX。

### 用命令行导出一条已知引用

在仓库根目录运行以下命令，用 DOI 检索对应的参考文献记录。

```powershell
python scripts/cs_citation.py --doi 10.1038/nature14539 --outdir ./citation-candidates/quick-start
```

成功后会生成 `citation-candidates/quick-start/references.bib`，其中包含《Deep learning》的题名、作者、卷期页码和 DOI。

```text
Export format: bibtex (BibTeX)
Unique references exported: 1
```

## 研究场景

| 场景 | 检索入口 | 核验重点 |
| --- | --- | --- |
| **计算机科学与 AI** | `--domain cs` 或 `--domain ai`，使用 Crossref、DBLP 和官方论文档案 | 优先近五个发表年份与 [CCF A 类期刊、会议正式长文](https://www.ccf.org.cn/Academic_Evaluation/By_category/)，核对论文与原论断的数据集、基线和指标。 |
| **医学 AI** | `--domain medical-ai`，增加 PubMed 检索 | 适合 AI 辅助诊断和用药推荐研究。分别核对离线评测、临床验证与实际结局。 |
| **其他 STEM 学科** | 根据主题选择领域配置，并参考学会、出版社或研究档案 | 对照实验条件、数据来源、测量指标或定理假设。 |

### 示例：查找 AI 辅助诊断的候选文献

以下命令检索糖尿病视网膜病变的 AI 筛查研究，优先保留主题和研究设计匹配的候选。

```powershell
python scripts/cs_citation.py `
  --claim "diabetic retinopathy autonomous artificial intelligence multicenter diagnostic accuracy" `
  --domain medical-ai --scope journal --no-dblp `
  --rows 8 --per-segment 3 --with-artifacts --outdir ./citation-candidates/medical-ai
```

## 输出与核验

| 文件 | 用途 |
| --- | --- |
| `references.html` | 按年份或关键词筛选候选，勾选条目并下载所需格式。 |
| `references.md` | 阅读论断与候选文献的对应关系。 |
| `references.tsv` / `references.json` | 在表格里审查，或用脚本继续处理。 |
| `references.bib` | BibTeX 格式的检索结果，可在核验后用于 LaTeX 或参考文献管理器。 |

使用 `--claim` 检索时，脚本先生成候选集合。核对摘要、正文或正式发表记录后，再用已确认的 DOI、PMID 或 arXiv ID 导出最终引文。检索无结果时会保留已有参考文献文件。

## 文档与测试

- [技能入口](SKILL.md) · [命令行参数](references/cli.md) · [检索与证据规则](references/search-and-evidence.md)
- [医学 AI 引用指南](references/medical-ai.md) · [导出格式](references/export-formats.md) · [技能评测用例](evals/evals.json)

在仓库根目录运行脚本测试。

```powershell
python -B -m unittest discover -s tests
```

## 来源与许可证

基于 [Yuan1z0825/nature-skills 的 nature-citation](https://github.com/Yuan1z0825/nature-skills/tree/99c942dcdc5df35b9ab68d335e5b8214483d0748/skills/nature-citation) 改造，由 SterenZhu 维护。本项目采用 [Apache License 2.0](LICENSE)。
