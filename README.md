# CS Citation

面向 STEM 论文写作的独立 Agent Skill，重点支持计算机科学、人工智能和医学 AI。它逐条查找能支撑论断的文献，说明证据和引用位置，并可生成 BibTeX、RIS、ENW 或 Zotero RDF。

- **计算机与 AI**默认优先近五个发表年份，关注 [CCF 推荐目录](https://www.ccf.org.cn/Academic_Evaluation/By_category/) 的 A 类期刊和会议正式长文。直接证据和方法首发文献按论断需要选用。
- **医学 AI**支持 AI 辅助疾病诊断和用药推荐研究。用 `--domain medical-ai` 检索 PubMed、Crossref 和 DBLP，按模型评测、临床验证和用药证据核验论断。见[医学 AI 引用指南](references/medical-ai.md)。
- **其他 STEM 学科**按问题选择 Crossref、出版社档案、学会文库、PubMed 或 arXiv 等来源。
- 将检索候选核验到论文摘要或正文，给出论断、支撑程度和引用位置。脚本可为多个论断批量检索，并按 DOI、PMID 或 arXiv ID 导出已选条目。

## 使用

将仓库的完整目录作为 `cs-citation` 放进客户端的 skills 目录。技能入口、检索规则和脚本都随仓库提供。使用内置脚本需要 Python 3.10+ 和联网访问学术数据源。

> 用 `$cs-citation` 给这段 AI 论文引言补引用，优先近期直接支持论断的 CCF A 论文，并导出 BibTeX。

更多参数见 [CLI 用法](references/cli.md)。

## 来源与许可证

基于 [Yuan1z0825/nature-skills 的 nature-citation](https://github.com/Yuan1z0825/nature-skills/tree/99c942dcdc5df35b9ab68d335e5b8214483d0748/skills/nature-citation) 改造。STEM 检索流程、CS/AI 的场所与时效优先级以及 BibTeX 工作流由 SterenZhu 维护。本项目遵循 [Apache License 2.0](LICENSE)。
