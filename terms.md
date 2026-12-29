![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E5%BC%80%E6%BA%90%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE&color=blue)

# 开源术语表 · 完整词条

OSKM 开源知识地图的中文术语基准库。每条术语给出中文名、英文原词、缩写、简明定义、易混淆关系与**权威出处链接**，供个人学习、组织培训和 AI Agent 引用。简短入口见 [README.md](README.md)。

前往 [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) · [组织官网](https://OpenSourceKM.github.io) · [Agent 入口 llms.txt](llms.txt) · [结构化数据 terms.json](terms.json)

当前收录 **113** 条术语（已核对权威出处 93 条，社区通用待审 20 条）。

## 单一数据源

本仓库以 [`data/terms.csv`](data/terms.csv) 为唯一可编辑数据源；`terms.md`、`README.md`、`terms.json`、`llms.txt` 均由 [`scripts/build.py`](scripts/build.py) 自动生成，请勿手工编辑生成物。

```bash
python3 scripts/build.py        # 校验并重新生成全部视图
python3 scripts/build.py --check # 仅校验
```

字段说明：`id` 稳定标识 / `zh` 中文术语 / `en` 英文原词 / `abbr` 缩写 / `category` 分类 / `definition` 定义 / `related` 关联与易混淆术语的 id 列表 / `source` 权威出处 / `source_url` 出处链接 / `status` 核对状态。

引用本术语表时请注明「OSKM 开源术语表」并附对应术语的 `source` 出处。本仓库汇编内容采用 [CC BY-SA 4.0](LICENSE) 许可（与 OSKM 项目一致），署名与相同方式共享要求见 LICENSE；各权威出处以其自身许可为准。

## 分类导航

- [基础概念](#基础概念)（18）
- [许可证与法律](#许可证与法律)（13）
- [开发与协作](#开发与协作)（35）
- [治理与组织](#治理与组织)（22）
- [供应链与安全](#供应链与安全)（6）
- [开放 AI](#开放 AI)（19）

## 基础概念

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `open-source` | 开源 | Open Source | OS | 由开放源代码促进会（OSI）通过《开源定义》界定的软件分发模式：必须保障自由使用、研究、修改与再分发四项自由，且不得歧视任何个人或群体、不得限制派生作品。日常语境中也泛指开放协作的内容与知识生产范式。 | `open-source-software` `free-software` `open-weights` `open-source-ai` | [OSI Open Source Definition](https://opensource.org/osd) |
| `open-source-software` | 开源软件 | Open Source Software | OSS | 遵循 OSI《开源定义》、以开放源代码形式发布并允许自由使用、研究、修改与再分发的软件。与「自由软件」在许可原则上高度重叠，措辞侧重分发与协作方式。 | `open-source` `free-software` `open-source-license` `proprietary-software` | [OSI Open Source Definition](https://opensource.org/osd) |
| `free-software` | 自由软件 | Free Software |  | 自由软件基金会（FSF）提出的概念，强调用户运行、研究、修改和再分发程序的自由，其中「自由」指自由（freedom）而非免费（gratis）；四项自由对应 0～3 号自由。 | `open-source-software` `copyleft` `gnu` | [GNU Free Software Definition](https://www.gnu.org/philosophy/free-sw.html) |
| `source-code` | 源代码 | Source Code |  | 人类可读的计算机程序指令与源文件集合，是软件可被研究、修改和构建的首选形式。开源定义要求分发源代码或提供获取源代码的同等途径。 | `object-code` `osd` `open-source-ai` | [OSI Open Source Definition](https://opensource.org/osd) |
| `object-code` | 目标代码 | Object Code |  | 由编译器或汇编器将源代码转换后生成的机器可执行或可链接形式，通常不便于人类直接阅读与修改。 | `source-code` | [NIST CSRC Glossary](https://csrc.nist.gov/glossary) |
| `derivative-module` | 衍生模块 | Derivative Module |  | 基于既有模块修改、扩展或派生形成的新模块；在开源许可语境下，是否构成「衍生作品」往往决定-copyleft 传染范围。（待审） | `separate-module` `copyleft` `open-source-license` | [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html) |
| `separate-module` | 独立模块 | Separate Module |  | 与既有模块通过公开接口通信、但在法律与分发意义上相对独立的模块；常用于判断其是否触发 copyleft 义务。（待审） | `derivative-module` `api` `open-source-license` | [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html) |
| `floss` | 自由和开源软件 | Free/Libre and Open Source Software | FLOSS/FOSS | 同时涵盖自由软件与开源软件的中立合称，用于避免两者在理念与措辞上的争论；有时也强调 Libre 以突出自由而非免费。 | `free-software` `open-source-software` `freeware` | [OSI FAQ](https://opensource.org/faq) |
| `gnu` | GNU | GNU is not Unix | GNU | 1983 年由理查德·斯托曼发起的递归缩写自由软件项目，旨在构建完全自由的操作系统，并由此发展出 GPL 等许可证与自由软件理念。 | `free-software` `gpl` `fsf` | [GNU Project](https://www.gnu.org/gnu/thegnuproject.html) |
| `proprietary-software` | 专有软件 | Proprietary Software |  | 由单一权利方保留主要使用、研究、修改与再分发权限的软件，通常不向公众开放源代码，使用受许可协议约束。 | `open-source-software` `closed-source-software` `business-software` | [OSI FAQ](https://opensource.org/faq) |
| `shareware` | 共享软件 | Shareware |  | 先免费提供试用、后续要求付费或注册才能继续使用的分发模式；不等于开源，因为通常不开放源代码与修改权。 | `proprietary-software` `freeware` `open-source-software` | [OSI FAQ](https://opensource.org/faq) |
| `closed-source-software` | 闭源软件 | Closed Source Software | CSS | 不向公众提供源代码的软件，用户通常只能获得可执行程序或受限服务；与开源软件相对。 | `proprietary-software` `open-source-software` `open-core` | [OSI FAQ](https://opensource.org/faq) |
| `business-software` | 商业软件 | Business Software |  | 为商业目的开发、销售或提供服务的软件；「商业」与「开源」并不互斥，商业软件可以基于开源代码构建。 | `coss` `proprietary-software` | [OSI FAQ](https://opensource.org/faq) |
| `coss` | 商业开源软件 | Commercial Open Source Software | COSS | 以开源方式发布核心代码、同时通过支持、托管、企业版或增值服务实现商业收入的软件模式。（待审） | `open-core` `business-software` | [OSI FAQ](https://opensource.org/faq) |
| `open-core` | 开放核心 | Open Core |  | 将基础功能以开源许可发布、把高级或企业特性保留为专有版本的商业模式；需区分开源部分与专有部分的边界。（待审） | `coss` `open-source-license` | [OSI FAQ](https://opensource.org/faq) |
| `open-access` | 开放获取 | Open Access | OA | 让学术与研究成果在线免费向公众开放、并尽可能允许复用与再分发的出版与传播模式；开放获取不等同于源代码或模型开源。 | `open-data` `open-source` `public-domain-software` | [Budapest Open Access Initiative](https://www.budapestopenaccessinitiative.org/read/) |
| `open-data` | 开放数据 | Open Data |  | 可被任何人自由访问、使用、修改与分享的数据，通常要求开放格式与明确许可；与开源软件共享开放精神但对象不同。 | `open-access` `dataset` `public-domain-software` | [Open Data Handbook](https://opendatahandbook.org/guide/en/what-is-open-data/) |
| `freeware` | 免费软件 | Freeware |  | 可免费获取和使用的软件，但通常不开放源代码、不允许修改或再分发；「免费」不等于「自由」或「开源」。 | `free-software` `open-source-software` `shareware` `proprietary-software` | [OSI FAQ](https://opensource.org/faq) |

## 许可证与法律

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `gpl` | GNU 通用许可证 | GNU General Public License | GPL | GNU 发布的强著佐权（strong copyleft）开源许可证，要求派生作品在分发时以相同许可证开放源代码；另有 LGPL、AGPL 等变体。 | `copyleft` `open-source-license` `license-compatibility` | [GNU GPL](https://www.gnu.org/licenses/gpl-3.0.html) |
| `public-domain-software` | 公共领域软件 | Public Domain Software |  | 不受版权保护的软件，权利已放弃或保护期届满，可被任何人任意使用、修改和分发；与「开源」不同，它并不依赖许可授权。 | `copyright` `open-source-license` | [OSI FAQ](https://opensource.org/faq) |
| `recipient` | 接受者 | Recipient |  | 接收软件、源代码或贡献的一方，在许可证或贡献协议语境下承担相应的署名、再分发与合规义务。（待审） | `contribution` `cla` `open-source-compliance` | [SPDX Specification](https://spdx.dev/specifications/) |
| `open-source-license` | 开源许可证 | Open Source License |  | 赋予使用者运行、研究、修改和再分发软件权利的法律条款，须符合 OSI《开源定义》方可称为开源许可证；常见如 MIT、Apache-2.0、GPL-3.0。 | `license-compatibility` `spdx-license-list` | [OSI Licenses](https://opensource.org/licenses) |
| `cla` | 开发者贡献许可 | Contributor License Agreement | CLA | 贡献者签署的法律文件，授予项目方使用、再许可或分发其贡献的权利；与仅作来源证明的 DCO 作用不同。 | `dco` `contribution` `copyright` | [Apache CLA FAQ / Linux Foundation](https://www.apache.org/licenses/#clas) |
| `dco` | 开发者溯源认证 | Developer Certificate of Origin | DCO | 贡献者以 Signed-off-by 声明自己有权提交该贡献的轻量认证机制，不转移版权，常见于 Linux 内核及 Kubernetes 等项目。 | `cla` `contribution` `copyright` | [Developer Certificate of Origin](https://developercertificate.org/) |
| `copyright` | 版权 | Copyright |  | 法律赋予作品创作者对其复制、分发、改编与公开传播等权利的专有控制；开源许可证是在版权基础上向公众授予额外的四项自由。 | `copyleft` `public-domain-software` `open-source-license` | [OSI FAQ](https://opensource.org/faq) |
| `copyleft` | 著佐权 | Copyleft |  | 利用版权规则要求派生作品在分发时以同等自由条款开放的许可机制，代表为 GNU GPL；与 permissive 许可证相对。 | `copyright` `gpl` `license-compatibility` | [GNU Copyleft](https://www.gnu.org/licenses/copyleft.html) |
| `software-copyright` | 软件著作权 | Software Copyright |  | 对计算机程序及其文档等软件作品依法享有的著作权，涵盖复制、修改、发行、信息网络传播等权利；与专利权、商标权同属知识产权。（待审） | `copyright` `ip` `open-source-license` | [WIPO Copyright / OSI FAQ](https://opensource.org/faq) |
| `spdx-license-list` | SPDX 许可标识符列表 | SPDX License List |  | 由 Linux 基金会维护的标准化开源许可证标识与精确文本集合（如 MIT、Apache-2.0），用于消除同一许可证的多种写法，便于自动化合规。 | `open-source-license` `spdx` `license-compatibility` | [SPDX License List](https://spdx.org/licenses/) |
| `license-compatibility` | 许可兼容性 | License Compatibility |  | 不同开源许可证的条款能否在同一派生作品中同时被满足的问题；强著佐权与部分 permissive 许可证组合存在限制。 | `open-source-license` `copyleft` `gpl` `spdx-license-list` | [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html) |
| `osd` | 开源定义 | Open Source Definition | OSD | OSI 判定一份许可证是否可称为「开源」的十条准则，核心是自由再分发、源代码开放、允许修改与派生、不得歧视人或用途、不得限制其他软件等。 | `open-source` `open-source-license` `osaid` | [OSI Open Source Definition](https://opensource.org/osd) |
| `ip` | 知识产权 | Intellectual Property | IP | 对智力创造成果依法享有的专有权利集合，主要包括版权、专利权与商标权；开源许可证通过版权授权并常附带专利授权条款。 | `copyright` `software-copyright` `open-source-license` `cla` | [OSI FAQ](https://opensource.org/faq) |

## 开发与协作

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `project` | 项目 | Project |  | 围绕共同目标组织代码、文档、议题与协作流程的实体，通常对应一个或多个代码仓库及社区。 | `open-source-project` `repository` `module` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `module` | 模块 | Module |  | 可独立维护、通过明确接口对外提供功能的软件组成单元。 | `library` `project` `separate-module` | [CNCF Glossary](https://glossary.cncf.io/) |
| `api` | 应用程序接口 | Application Programming Interface | API | 供不同软件组件之间相互调用与交换数据的约定，定义可用的操作、参数、返回值与协议。 | `module` `library` `separate-module` | [CNCF Glossary](https://glossary.cncf.io/) |
| `open-source-project` | 开源项目 | Open Source Project |  | 以开源许可证发布源代码、面向公众开放协作与贡献的项目；可持续运行还依赖治理、维护者与社区规则。 | `open-source-software` `open-source-community` `community-governance` | [GitHub Open Source Guides](https://opensource.guide/) |
| `maintainer` | 维护者 | Maintainer |  | 对仓库或项目的日常评审、合并、发布与方向负责的人；AI 时代维护者可持续性已成为生态核心议题。 | `committer` `contributor` `code-review` | [GitHub Open Source Guides](https://opensource.guide/) |
| `committer` | 提交者 | Committer |  | 被项目授予向主仓库直接提交或合并代码权限的贡献者，通常承担评审与技术把关职责。 | `maintainer` `contributor` `code-review` | [CNCF Glossary](https://glossary.cncf.io/) |
| `contributor` | 贡献者 | Contributor |  | 以代码、文档、测试、翻译、设计、议题反馈或社区支持等形式参与项目的人；非代码贡献同样是开源协作的重要部分。 | `initial-contributor` `subsequent-contributor` `contribution` | [GitHub Open Source Guides](https://opensource.guide/) |
| `initial-contributor` | 创始贡献者 | Initial Contributor |  | 在项目创立初期参与创建并作出核心贡献的个人或组织。（待审） | `subsequent-contributor` `contributor` `bdfl` | [OSPO Alliance GGI Handbook](https://ospo-alliance.org/ggi) |
| `subsequent-contributor` | 参与贡献者 | Subsequent Contributor |  | 在项目创立之后加入并持续或阶段性贡献的个人或组织。（待审） | `initial-contributor` `contributor` `committer` | [OSPO Alliance GGI Handbook](https://ospo-alliance.org/ggi) |
| `contribution` | 贡献 | Contribution |  | 向项目提交的代码、文档、问题报告、评审意见、资源或其他可复用的工作成果。 | `contributor` `cla` `dco` | [Developer Certificate of Origin](https://developercertificate.org/) |
| `repository` | 代码仓库 | Repository |  | 存储与管理项目源文件、历史版本、元数据和协作记录（议题、评审等）的设施或目录。 | `commit` `branch` `fork` `merge` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `commit` | 提交 | Commit |  | 版本控制系统中对文件变更的一次原子记录，包含变更内容、作者、时间戳与说明，并指向父提交。 | `repository` `changelist` `branch` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `pull-request` | 提交请求 | Pull Request | PR | 请求将一个分支的变更合并入目标分支的机制，通常伴随讨论、自动化检查与代码评审。 | `code-review` `merge` `fork` `changelist` | [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) |
| `branch` | 分支 | Branch |  | 从版本历史某一节点分出的独立开发线，用于隔离变更而不影响主线。 | `commit` `merge` `fork` `pull-request` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `fork` | 分叉 | Fork |  | 从既有仓库复制出的独立仓库副本，保留共同历史，可用于自主演进或向上游提交变更。 | `branch` `upstream-first` `pull-request` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `merge` | 合并 | Merge |  | 将两个开发线的变更整合到同一历史或分支的操作。 | `branch` `pull-request` `commit` | [GitHub Glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| `code-review` | 代码评审 | Code Review | CR | 由他人系统检查代码变更的正确性、安全性、可维护性与许可合规性的协作实践，是开源质量控制的重要环节。 | `pull-request` `lgtm` `maintainer` | [GitHub Open Source Guides](https://opensource.guide/) |
| `lgtm` | 无意见同意/我没问题 | Looks Good To Me | LGTM | 代码评审中常用的简短认可语，表示评审者认为变更可以合并；并非正式的法律或安全认证。（待审） | `code-review` `pull-request` | [GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews) |
| `changelist` | 变更列表 | ChangeList | CL | 一次拟提交或已提交的成组代码变更，在某些版本控制与代码评审系统中对应 PR 的底层单位。（待审） | `commit` `pull-request` `code-review` | [Google Engineering Practices](https://google.github.io/eng-practices/review/) |
| `release` | 发布 | Release |  | 将特定版本的软件构件、文档与说明正式打包并对外提供的过程，常伴随版本号、变更日志与校验信息。 | `sbom` `cd-delivery` | [CNCF Glossary](https://glossary.cncf.io/) |
| `library` | 库 | Library |  | 可被其他程序调用的可复用代码集合，通常通过 API 暴露能力，与完整应用程序相对。 | `api` `module` | [CNCF Glossary](https://glossary.cncf.io/) |
| `readme` | 自述文件 | README |  | 仓库根目录的入口文档，通常说明项目目标、安装与使用、参与方式、许可证与引用方式；Agent 友好项目常在此提供 llms.txt 入口。 | `open-source-project` `llms-txt` `coc` | [GitHub Docs: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) |
| `ci` | 持续集成 | Continuous Integration | CI | 开发者频繁将变更合并到主干，并由自动化流程执行构建与测试以尽早发现问题的工程实践。 | `cd-delivery` `cd-deploy` `shift-left` | [CNCF Glossary](https://glossary.cncf.io/) |
| `cd-deploy` | 持续部署 | Continuous Deployment | CD | 通过自动化测试与验证的变更自动发布到生产环境的实践。 | `ci` `cd-delivery` `release` | [CNCF Glossary](https://glossary.cncf.io/) |
| `cd-delivery` | 持续交付 | Continuous Delivery | CD | 确保代码始终处于可安全发布状态、发布可按需手动触发的工程实践；与持续部署的自动上线不同。 | `ci` `cd-deploy` `release` | [CNCF Glossary](https://glossary.cncf.io/) |
| `devops` | 开发运维一体化 | DevOps |  | 融合开发、运维与质量保障的文化、流程与工具实践，强调自动化、协作与快速反馈。 | `ci` `cd-delivery` `shift-left` | [CNCF Glossary](https://glossary.cncf.io/) |
| `shift-left` | 左移 | Shift Left |  | 将安全、合规与测试等检查前移到设计与开发早期阶段，以降低修复成本与上线风险。 | `ci` `open-source-compliance` `software-supply-chain` | [CNCF Glossary](https://glossary.cncf.io/) |
| `mentor` | 导师 | Mentor |  | 在开源导师计划中为新人提供指导、评审与职业建议的有经验贡献者。（待审） | `mentee` `mentorship` `mentorship-program` | [Outreachy / LFX Mentorship](https://www.linuxfoundation.org/) |
| `mentee` | 学员 | Mentee |  | 在导师计划中接受指导、通过完成真实开源任务成长的参与者。（待审） | `mentor` `mentorship` `mentorship-program` | [Linux Foundation Mentorship](https://www.linuxfoundation.org/) |
| `mentorship` | 导师关系 | Mentorship |  | 以知识传递、结对协作和项目实践为核心的支持关系，是开源新人培养与多样性建设的重要机制。（待审） | `mentor` `mentee` `mentorship-program` | [InnerSource Commons / TODO Group](https://todogroup.org/) |
| `mentorship-program` | 导师计划 | Mentorship Program |  | 有组织地匹配导师与学员、设定周期与交付目标的培养项目，如 GSoC、LFX Mentorship、Outreachy。 | `mentor` `mentee` | [Google Summer of Code](https://summerofcode.withgoogle.com/) |
| `hackathon` | 黑客马拉松 | Hackathon |  | 在限定时间内围绕特定主题集中协作、快速产出原型或解决方案的活动形式，常用于开源推广与新人引导。（待审） | `mentorship-program` | [GitHub Open Source Guides](https://opensource.guide/) |
| `i18n` | 国际化 | Internationalization | i18n | 在设计与工程阶段使产品能够适配多种语言、地区与书写习惯，而不必改动核心代码的工作。 | `l10n` `open-source-project` | [W3C Internationalization](https://www.w3.org/International/) |
| `l10n` | 本地化 | Localization | l10n | 针对特定语言与地区，将已国际化的产品完成翻译、格式与文化适配的过程。 | `i18n` `open-source-project` | [W3C Internationalization](https://www.w3.org/International/) |
| `upstream-first` | 上游优先 | Upstream First |  | 将缺陷修复与通用改进优先贡献给上游项目，再由下游基于上游版本集成，以减少长期分叉与维护成本的协作原则。（待审） | `fork` `contributor` `pull-request` | [TODO Group / 开源协作实践](https://todogroup.org/) |

## 治理与组织

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `single-vendor` | 单一供应商 | Single-vendor |  | 项目或生态主要由一家供应商主导治理与发布，外部参与者多为贡献者或使用者；与多供应商治理相对。（待审） | `multi-vendor` `community-governance` `digital-sovereignty` | [OpenChain / Linux Foundation](https://www.openchainproject.org/) |
| `multi-vendor` | 多供应商 | Multi-vendor |  | 由多家独立组织共同参与治理、实现或维护的项目或生态，通常借助基金会或中立治理结构降低单一供应商依赖。（待审） | `single-vendor` `foundation` `digital-sovereignty` | [Linux Foundation](https://www.linuxfoundation.org/) |
| `open-source-community` | 开源共同体 | Open Source Community |  | 围绕一个或多个开源项目形成的贡献者、维护者、使用者与支持者群体，通过共同规范与协作实践维系。 | `community-governance` `coc` | [GitHub Open Source Guides](https://opensource.guide/) |
| `community-manager` | 社区经理 | Community Manager |  | 负责社区沟通、成员引导、活动组织、贡献者体验与规范执行的角色，常与维护者、OSPO 协作。（待审） | `open-source-community` `maintainer` `coc` | [TODO Group](https://todogroup.org/) |
| `foundation` | 开源基金会 | Open Source Foundation |  | 以中立治理、知识产权管理、法律与生态支持为主要职能的非营利组织，如 Apache 软件基金会、Linux 基金会、开放原子开源基金会。 | `multi-vendor` `toc` `digital-sovereignty` | [Linux Foundation](https://www.linuxfoundation.org/) |
| `community-governance` | 社区治理 | Community Governance |  | 决定项目决策权分配、角色晋升、冲突解决与规则修订的制度与流程。 | `toc` `work-group` `coc` | [GitHub Open Source Guides](https://opensource.guide/) |
| `work-group` | 工作组 | Work Group | WG | 围绕特定议题（如安全、文档、合规）设立的常设或临时协作小组，是基金会与项目常见的治理单元。 | `sig` `tag` `community-governance` | [Linux Foundation Governance](https://www.linuxfoundation.org/) |
| `sig` | 特别兴趣小组 | Special Interest Group | SIG | 围绕特定技术或领域开展交流、调研与产出协作的专题小组，常见于 CNCF、LF AI & Data 等基金会。 | `work-group` `tag` `community-governance` | [CNCF Governance](https://github.com/cncf/foundation/blob/main/charter.md) |
| `tag` | 技术咨询小组 | Technical Advisory Group | TAG | 为项目或基金会提供架构与技术方向建议的咨询性组织，通常不具备最终决策权。 | `toc` `work-group` `community-governance` | [CNCF Governance](https://github.com/cncf/foundation/blob/main/charter.md) |
| `toc` | 技术监督委员会 | Technical Oversight Committee | TOC | 负责项目技术方向、范围与重大技术决策的委员会，是许多开源项目的最高技术治理机构。 | `tag` `community-governance` `foundation` | [CNCF Governance](https://github.com/cncf/foundation/blob/main/charter.md) |
| `tab` | 技术顾问委员会 | Technical Advisory Board | TAB | 由外部或资深技术专家组成、为项目提供技术评审与战略建议的顾问机构。 | `tag` `toc` `community-governance` | [Linux Foundation Governance](https://www.linuxfoundation.org/) |
| `open-source-governance` | 开源治理 | Open Source Governance |  | 组织为使用、贡献与发布开源软件所建立的政策、流程、角色与度量体系，覆盖合规、安全、供应链与社区参与。 | `ospo` `open-source-compliance` `ospo-ggi` | [OSPO Alliance Good Governance Handbook](https://ospo-alliance.org/ggi) |
| `ospo` | 开源项目办公室 | Open Source Program Office | OSPO | 企业或机构中统筹开源战略、政策合规、贡献管理、社区关系与开源 AI 治理的职能单元；2026 年多数 OSPO 已介入 AI 治理。 | `open-source-governance` `open-source-compliance` `ospo-ggi` | [OSPO Alliance Good Governance Handbook](https://ospo-alliance.org/ggi) |
| `coc` | 行为准则 | Code of Conduct | CoC | 规定社区成员行为标准、不可接受行为及处理流程的公开文档，是营造包容、安全协作环境的基线。 | `community-governance` `community-manager` `open-source-community` | [Contributor Covenant](https://www.contributor-covenant.org/) |
| `bdfl` | 终生仁慈的独裁者 | Benevolent Dictator For Life | BDFL | 社区对某位长期担任最终技术仲裁者的创始维护者的戏称，如 Python 的 Guido van Rossum；并非正式制度。（待审） | `maintainer` `initial-contributor` `community-governance` | [Python / 社区通用用法](https://www.python.org/doc/essays/foreword/) |
| `ai-rmf` | AI 风险管理框架 | AI Risk Management Framework | AI RMF | NIST 发布的自愿性框架（NIST AI 100-1），以 GOVERN、MAP、MEASURE、MANAGE 四项职能帮助组织管理 AI 风险并提升可信度；另有生成式 AI 专篇 NIST AI 600-1。 | `ai-system` `generative-ai` `open-source-governance` | [NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) |
| `ospo-ggi` | 良善治理手册 | Good Governance Initiative Handbook | GGI | OSPO Alliance 维护的开源治理方法论与行动手册（v1.3，含简体中文版），以目标与活动清单指导组织建立和改进 OSPO 与开源政策。 | `ospo` `open-source-governance` `digital-sovereignty` | [OSPO Alliance GGI Handbook](https://ospo-alliance.org/ggi) |
| `innersource` | 内源 | InnerSource |  | 在组织内部采用开源社区的协作方式、工具与治理实践开展软件开发，使跨团队复用与贡献像外部开源一样透明。 | `open-source-governance` `ospo` `community-governance` | [InnerSource Commons](https://innersourcecommons.org/) |
| `open-source-compliance` | 开源合规 | Open Source Compliance |  | 识别并履行所使用或分发开源组件（含模型与数据集）的许可证、署名、源代码提供与专利等义务的流程；常由 OSPO 与法务协作执行。 | `open-source-license` `sbom` `ospo` `license-compatibility` | [OpenChain Specification](https://www.openchainproject.org/) |
| `open-source-policy` | 开源政策 | Open Source Policy |  | 组织对开源使用、贡献、发布、许可证审批与风险处置作出的成文规则，是 OSPO 运作的制度基础。 | `ospo` `open-source-compliance` `open-source-governance` | [OSPO Alliance GGI Handbook](https://ospo-alliance.org/ggi) |
| `digital-sovereignty` | 数字主权 | Digital Sovereignty |  | 组织或国家对关键数字技术、数据与基础设施保持可控、可审计与可持续协作能力的目标；OSPO Alliance 2026 年将其列为 OSPO 治理的重要扩展方向。 | `single-vendor` `multi-vendor` `software-supply-chain` `ospo-ggi` | [OSPO Alliance 2026 Roadmap](https://ospo-alliance.org/news/20261017_quarterly_q3_update_recap) |
| `fsf` | 自由软件基金会 | Free Software Foundation | FSF | 1985 年由理查德·斯托曼创立的非营利组织，维护 GNU 项目与 GPL/LGPL/AGPL 许可证，倡导用户自由而非仅仅价格免费。 | `gnu` `free-software` `gpl` `copyleft` | [Free Software Foundation](https://www.fsf.org/) |

## 供应链与安全

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `sbom` | 软件物料清单 | Software Bill of Materials | SBOM | 构成软件产品的全部组件及其层级关系、版本、供应商与许可信息的正式清单，是软件供应链风险管理的基础；CISA 2026 最小要素已覆盖 AI 软件与 SaaS。 | `vex` `spdx` `cyclonedx` `software-supply-chain` | [CISA SBOM](https://www.cisa.gov/topics/information-communications-technology-supply-chain-security/sbom) |
| `vex` | 漏洞可利用性交换 | Vulnerability Exploitability eXchange | VEX | 一种安全声明文档，说明给定产品是否受特定已知漏洞影响及受影响条件，用于与 SBOM 配合降低误报。 | `sbom` `software-supply-chain` | [CISA SBOM / VEX](https://www.cisa.gov/topics/information-communications-technology-supply-chain-security/sbom) |
| `purl` | 包标识符 | Package URL | PURL | 用于跨生态系统唯一标识软件包的标准化 URL 语法（pkg:type/namespace/name@version），被 SPDX 3.0 等规范引用，便于 OSPO 统一管理组件。 | `sbom` `spdx` `open-source-compliance` | [Package URL Specification](https://github.com/package-url/purl-spec) |
| `spdx` | 系统包数据交换标准 | System Package Data Exchange | SPDX | 由 Linux 基金会主持的开放标准，用于以机器可读方式表达软件组件、许可、版权与关系；3.0 版扩展至 AI 模型与数据集的物料清单信息。 | `sbom` `spdx-license-list` `purl` `dataset` | [SPDX Specifications](https://spdx.dev/specifications/) |
| `cyclonedx` | CycloneDX 标准 | CycloneDX |  | OWASP 主导的轻量级软件物料清单标准，支持软件、服务与 AI 组件的构成、依赖与漏洞信息表达。 | `sbom` `spdx` `software-supply-chain` | [OWASP CycloneDX Specification](https://github.com/CycloneDX/specification) |
| `software-supply-chain` | 软件供应链 | Software Supply Chain |  | 软件从上游依赖、构建、分发到部署所经过的全部组件、工具、参与者与交付环节；开源合规与 AI 模型溯源均属其治理范围。 | `sbom` `vex` `open-source-compliance` | [CISA SBOM / OpenSSF](https://openssf.org/) |

## 开放 AI

| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |
|---|---|---|---|---|---|---|
| `open-source-ai` | 开源 AI | Open Source AI | OSAI | 按 OSI《开源 AI 定义》1.0，须在四项自由（使用、研究、修改、分享）及获取修改所需首选形式方面满足要求的 AI 系统，包括模型权重、构建与训练代码及充分的数据信息。 | `osaid` `open-weights` `open-source-software` `openwashing` | [OSI Open Source AI Definition 1.0](https://opensourceorg.github.io/ai/) |
| `osaid` | 开源 AI 定义 | Open Source AI Definition | OSAID | OSI 于 2024 年 10 月批准的 1.0 版定义，将开源四项自由延伸到 AI 系统，要求开放模型权重与参数、构建/训练代码及完整训练数据或足以复现的「数据信息」。 | `open-source-ai` `data-information` `open-weights` `openwashing` | [OSI Open Source AI Definition 1.0](https://opensourceorg.github.io/ai/) |
| `open-weights` | 开放权重 | Open Weights |  | 公开提供训练后模型参数（权重）以供下载或运行的发布方式；仅开放权重不等于满足 OSAID 的「开源 AI」，因为可能缺少训练代码或数据信息，或附带用途限制。 | `model-weights` `open-source-ai` `openwashing` `osaid` | [OSI OSAID / Open Source Initiative](https://opensource.org/blog/report-from-oss-eu-2025-and-ai_dev-whats-next-for-osaid) |
| `model-weights` | 模型权重 | Model Weights |  | 机器学习模型在训练中习得的参数数值集合，决定模型推理行为，是 AI 系统中与源代码功能相近、可供研究与修改的关键制品。 | `open-weights` `osaid` `model` | [OSI Open Source AI Definition 1.0](https://opensourceorg.github.io/ai/) |
| `data-information` | 数据信息 | Data Information |  | OSAID 1.0 提出的概念：当完整训练数据因隐私、版权等原因无法分发时，提供足够详细的信息（来源、处理过程、许可、统计特征等），使他人能合理复现或理解数据构成。 | `osaid` `training-data` `datasheets` | [OSI Open Source AI Definition 1.0](https://opensourceorg.github.io/ai/) |
| `openwashing` | 开源洗白 | Openwashing |  | 以「开源」或「开放」作为营销标签，但实际许可含用途限制、缺少关键组件或数据信息，不满足开源定义的行为；OSI 将其视为 OSAID 重点应对的问题。 | `open-weights` `open-source-ai` `open-source-license` | [OSI Open Source AI Definition 1.0](https://opensourceorg.github.io/ai/) |
| `ai-system` | 人工智能系统 | AI System |  | 欧盟《人工智能法案》第 3(1) 条定义：以机器为基础的系统，能根据给定目标推断如何生成影响物理或数字环境的输出（预测、内容、推荐或决策等），具有不同程度的自主性。 | `gpai` `high-risk-ai` `generative-ai` | [EU AI Act Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |
| `gpai` | 通用人工智能模型 | General-Purpose AI Model | GPAI | 欧盟《人工智能法案》第 3(63) 条定义：经大规模数据训练、具备跨任务通用能力、可集成到下游 AI 系统的模型，无论以权重、参数还是其他形式提供。 | `ai-system` `open-source-ai` `high-risk-ai` | [EU AI Act Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |
| `high-risk-ai` | 高风险 AI 系统 | High-Risk AI System |  | 按欧盟《人工智能法案》第 6 条及附件归类、可能对健康、安全或基本权利造成重大风险的 AI 系统；自由和开源许可的豁免通常不适用于此类系统。 | `ai-system` `eu-ai-act` `open-source-compliance` | [EU AI Act Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |
| `training-data` | 训练数据 | Training Data |  | 用于训练或微调模型的数据集合，其来源、许可、隐私与版权合规直接决定模型能否被合法再分发与商用。 | `dataset` `data-information` `datasheets` `open-source-compliance` | [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) |
| `dataset` | 数据集 | Dataset |  | 结构化或半结构化的数据集合，可作为模型训练、评测或研究的对象；SPDX 3.0 与 Croissant 已提供面向数据集的标准化元数据表达。 | `training-data` `datasheets` `croissant` `data-information` | [SPDX Specification 3.0.1](https://spdx.dev/specifications/) |
| `model-card` | 模型卡 | Model Card |  | 随训练模型发布的简短结构化文档，说明预期用途、超出范围的用途、评测方法与分群体表现，以提升透明度并减少误用（Mitchell 等，FAT* 2019）。 | `datasheets` `open-source-ai` `croissant` | [Model Cards for Model Reporting (arXiv:1810.03993)](https://arxiv.org/abs/1810.03993) |
| `datasheets` | 数据集说明书 | Datasheets for Datasets |  | 随数据集提供的标准化文档，记录数据来源、构建过程、使用场景与限制，类比电子元器件规格表（Gebru 等，2018）。 | `model-card` `dataset` `data-information` `croissant` | [Datasheets for Datasets (arXiv:1803.09010)](https://arxiv.org/abs/1803.09010) |
| `croissant` | Croissant 元数据格式 | Croissant |  | MLCommons 推动的开放数据集元数据格式，基于 schema.org 与 JSON-LD，使数据集的许可、来源、结构可被机器自动读取与验证。 | `dataset` `datasheets` `spdx` | [MLCommons Croissant](https://github.com/mlcommons/croissant) |
| `fine-tuning` | 微调 | Fine-tuning |  | 在已训练模型基础上，用特定任务或领域数据继续训练以调整其行为；微调后的派生模型需遵守原模型的许可与数据条款。 | `model-weights` `training-data` `open-source-compliance` | [Hugging Face Documentation](https://huggingface.co/docs/transformers/training) |
| `generative-ai` | 生成式 AI | Generative AI | GenAI | 能够基于训练数据生成文本、图像、音频、视频、代码等新内容的 AI 系统；在开源语境下需特别关注生成结果的版权、归属与供应链合规。 | `ai-system` `open-source-compliance` `ai-rmf` | [NIST AI 600-1 Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) |
| `llms-txt` | llms.txt 入口 | llms.txt |  | 放置在站点或仓库根目录、以 Markdown 写成的小型索引文件，用简洁的结构化信息帮助大语言模型与 AI Agent 快速理解项目、定位权威资源与遵守引用规范；属于社区约定而非正式标准。（待审） | `readme` | [llmstxt.org 社区约定](https://llmstxt.org/) |
| `model` | 模型 | Model |  | 基于数据训练得到、能够对输入生成预测或输出的参数化计算制品；在开源讨论中需区分权重、训练代码与训练数据三类组件。 | `model-weights` `ai-system` `open-weights` `open-source-ai` | [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) |
| `eu-ai-act` | 欧盟人工智能法案 | EU Artificial Intelligence Act | EU AI Act | 欧盟条例 (EU) 2024/1689，按风险分级规范 AI 系统与通用 AI 模型；第 2(12) 条规定自由和开源许可的 AI 系统在非高风险、非禁止场景下不适用该条例，但「开源」界定仍依赖清晰标准。 | `ai-system` `high-risk-ai` `gpai` `osaid` | [EUR-Lex Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |

## 其他术语表

- [CNCF 云原生词汇表](https://glossary.cncf.io/zh-cn/)
- [NIST 计算机安全资源中心术语表](https://csrc.nist.gov/glossary)
- [Open Data Handbook Glossary](https://opendatahandbook.org/glossary/en/)
- [OSI Glossary / FAQ](https://opensource.org/faq)
- [SPDX License List](https://spdx.org/licenses/)

## 参与完善

欢迎通过 Issue 提出新术语、修订定义或补充更权威的出处，确认方案后修改 `data/terms.csv` 并提交 PR；CI/本地运行 `python3 scripts/build.py` 会自动校验关联关系并更新全部视图。
