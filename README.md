# competition-path

> 帮中国学生选学科竞赛并排备考时间表 —— **先判能不能报，再谈打哪个**。
> Pick the right STEM competition and build a prep timetable — eligibility first,
> for students in mainland China. Packaged as an [Agent Skill](https://agentskills.io).

**在线介绍页 / Landing page**: https://tian2-ai.github.io/competition-path/

## 这是什么

中国学生选竞赛最贵的错误不是选错难度，是**准备了一年才发现根本报不了**。

而这一点在中文资料里普遍写不清楚 —— 不是因为难查，
是因为**主办方把限制藏在四个不同的地方**：

| 形态 | 实例 |
|---|---|
| **明文国籍/居留条款** | **F=ma**：须美国公民/绿卡/**或就读美国学校**，且**考试时人在美国境内**。USAPhO 更严，就读美国学校都不够 |
| **属地条款**（不提国籍，提"在哪读书"） | **CCC**："attending a Canadian high school"；**国内生物 CBO**：「外籍学生不具备参赛资格」 |
| **组织结构**（条款不写，结构堵死） | **USNCO**：只能在"学生高中所在**分会**"考，而中国没有 ACS 分会 |
| **缺失而非禁止**（最阴） | **NEC**：四年官方规则里**一条国籍条款都没有**，但报名门户下拉框只有「50 州 + DC」 |

最后一种最难防 —— **机构可以诚实引用规则，却依然误导你**。

所以这个 skill 给了一条终极自查：
**走到报名页最后一步，看有没有你能选的选项。规则读一百遍读不出来，点一次就知道。**

## 覆盖

物理 · 化学 · 生物 · 信息学 · 数学 · 经济商科 · 天文
—— 英美加赛事 **与国内五大学科竞赛**。

**国内线的门槛是「学籍」，不是课程体系。** 读 AP/A-Level/IB 不决定能不能打，
有没有大陆普通高中学籍才决定 —— 公立国际部通常有，民办国际化学校多半没有。

## 内容

| 路径 | 说明 |
|---|---|
| `skills/competition-path/SKILL.md` | 主逻辑：资格门 → 问现状 → 定路线 → 排时间表 |
| `references/physics.md` | 物理线与天文线（BPhO / F=ma / USAPhO / PhysicsBowl / BAAO） |
| `references/chemistry-biology.md` | 化学线与生物线（UKChO / USNCO / CChO / BBO / USABO / CBO / Brain Bee） |
| `references/informatics-economics.md` | 信息学线与经济商科线（IOI / USACO / NOI / IEO / NEC / 沃顿） |
| `references/domestic.md` | 国内五大学科竞赛：分级、资格原文、升学关联 |

## 安装插件

以开源插件发布（MIT 许可），可直接从 GitHub 安装。

**源码**：`github.com/tian2-ai/competition-path` · **最新版**：v0.1.0

**Codex**

```bash
codex plugin marketplace add tian2-ai/competition-path
codex plugin add competition-path@competition-path
```

**Claude Code**

```bash
claude plugin marketplace add tian2-ai/competition-path --scope user
claude plugin install competition-path@competition-path --scope user
```

安装后请新开一个线程（Codex）或重启 Claude Code。

装好之后直接问：「我孩子高一读 IB，想申请美国大学，该考什么竞赛？」

## 几条值得单独看的结论

**读 AP 就走美国物理线 —— 这是错的。** 资格由身份和所在地决定，不是课程体系。
在大陆读书的学生**连 F=ma 都报不了**。

**USACO 在 2025-26 改制了。** US Open 变成只邀请美国选手的线下监考赛，
大陆学生天花板卡在线上四档。而且 gold 升 platinum 必须拿 certified 成绩，
**只认美东周六 12:00 的窗口 —— 北京时间凌晨 0:00–1:15**。

**竞赛与国内升学的三条常见说法在 2026 年都已不成立**，且方向与机构宣传相反：
"国决二等奖能强基破格"已各校各表、"金秋营签约降分"通道不存在、
教育部文件**明文要求综合评价"淡化学科竞赛导向"**。

**跨学科比奖项含金量会失真**：化学国决一等奖约 35%，物理约 1/6。

## 诚实边界

- **日期、报名方式、资格条款每年都变。** skill 内所有表格带「已核对」日期，
  过期必须重查。资格条款尤其 —— 它一变整个方案作废
- **不推荐任何具体培训机构或课程**
- **不替用户报名、不填任何个人信息**
- 非 STEM 赛事（艺术、语言、辩论、模联）不在覆盖范围

## License

MIT
