#!/usr/bin/env python3
"""Build all glossary views from the single source of truth: data/terms.csv.

Usage:
    python3 scripts/build.py            # validate and generate README.md, terms.md, terms.json, llms.txt
    python3 scripts/build.py --check    # validate only, non-zero exit on error
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "terms.csv"
README = ROOT / "README.md"
TERMS_MD = ROOT / "terms.md"
TERMS_JSON = ROOT / "terms.json"
LLMS_TXT = ROOT / "llms.txt"

REQUIRED_COLUMNS = [
    "id", "zh", "en", "abbr", "category", "definition",
    "related", "source", "source_url", "status",
]
VALID_STATUS = {"reviewed", "draft"}
CATEGORY_ORDER = [
    "基础概念",
    "许可证与法律",
    "开发与协作",
    "治理与组织",
    "供应链与安全",
    "开放 AI",
]


def load_terms() -> list[dict[str, str]]:
    with SOURCE.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(
                f"CSV 表头不符：期望 {REQUIRED_COLUMNS}，实际 {reader.fieldnames}"
            )
        rows = list(reader)

    errors: list[str] = []
    ids: set[str] = set()
    names: set[str] = set()
    for i, row in enumerate(rows, start=2):
        for col in REQUIRED_COLUMNS:
            if row.get(col) is None:
                errors.append(f"第 {i} 行缺少列 {col}")
            elif col in {"id", "zh", "en", "category", "definition", "source", "source_url", "status"} and not row[col].strip():
                errors.append(f"第 {i} 行 {col} 为空")
        if row["id"] in ids:
            errors.append(f"第 {i} 行 id 重复：{row['id']}")
        ids.add(row["id"])
        if row["zh"] in names:
            errors.append(f"第 {i} 行中文术语重复：{row['zh']}")
        names.add(row["zh"])
        if row["status"] not in VALID_STATUS:
            errors.append(f"第 {i} 行 status 非法：{row['status']}")
        if not re.match(r"^https?://", row["source_url"]):
            errors.append(f"第 {i} 行 source_url 非 http(s)：{row['source_url']}")
        if row["category"] not in CATEGORY_ORDER:
            errors.append(f"第 {i} 行未知分类：{row['category']}")

    for i, row in enumerate(rows, start=2):
        for related in [x.strip() for x in row["related"].split(";") if x.strip()]:
            if related not in ids:
                errors.append(f"第 {i} 行 related 指向不存在的 id：{related}")

    if errors:
        raise ValueError("校验失败：\n  - " + "\n  - ".join(errors))

    return rows


def md_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def build_terms_md(terms: list[dict[str, str]]) -> str:
    by_cat: dict[str, list[dict[str, str]]] = defaultdict(list)
    for t in terms:
        by_cat[t["category"]].append(t)

    lines = [
        "![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E5%BC%80%E6%BA%90%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE&color=blue)",
        "",
        "# 开源术语表 · 完整词条",
        "",
        "OSKM 开源知识地图的中文术语基准库。每条术语给出中文名、英文原词、缩写、简明定义、易混淆关系与**权威出处链接**，供个人学习、组织培训和 AI Agent 引用。简短入口见 [README.md](README.md)。",
        "",
        "前往 [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) · [组织官网](https://OpenSourceKM.github.io) · [Agent 入口 llms.txt](llms.txt) · [结构化数据 terms.json](terms.json)",
        "",
        f"当前收录 **{len(terms)}** 条术语（已核对权威出处 {sum(1 for t in terms if t['status'] == 'reviewed')} 条，社区通用待审 {sum(1 for t in terms if t['status'] == 'draft')} 条）。",
        "",
        "## 单一数据源",
        "",
        "本仓库以 [`data/terms.csv`](data/terms.csv) 为唯一可编辑数据源；`terms.md`、`README.md`、`terms.json`、`llms.txt` 均由 [`scripts/build.py`](scripts/build.py) 自动生成，请勿手工编辑生成物。",
        "",
        "```bash",
        "python3 scripts/build.py        # 校验并重新生成全部视图",
        "python3 scripts/build.py --check # 仅校验",
        "```",
        "",
        "字段说明：`id` 稳定标识 / `zh` 中文术语 / `en` 英文原词 / `abbr` 缩写 / `category` 分类 / `definition` 定义 / `related` 关联与易混淆术语的 id 列表 / `source` 权威出处 / `source_url` 出处链接 / `status` 核对状态。",
        "",
        "引用本术语表时请注明「OSKM 开源术语表」并附对应术语的 `source` 出处。本仓库汇编内容采用 [CC BY-SA 4.0](LICENSE) 许可（与 OSKM 项目一致），署名与相同方式共享要求见 LICENSE；各权威出处以其自身许可为准。",
        "",
        "## 分类导航",
        "",
    ]
    for cat in CATEGORY_ORDER:
        lines.append(f"- [{cat}](#{cat})（{len(by_cat[cat])}）")
    lines.append("")

    for cat in CATEGORY_ORDER:
        rows = by_cat[cat]
        if not rows:
            continue
        lines += [
            f"## {cat}",
            "",
            "| ID | 术语 | 英文 | 缩写 | 定义 | 关联 / 需要区分 | 权威出处 |",
            "|---|---|---|---|---|---|---|",
        ]
        for t in rows:
            abbr = t["abbr"] if t["abbr"] not in {"", "-"} else ""
            src = f"[{md_cell(t['source'])}]({t['source_url']})"
            suffix = "" if t["status"] == "reviewed" else "（待审）"
            related = " ".join(f"`{rid}`" for rid in t["related"].split(";") if rid.strip())
            lines.append(
                f"| `{t['id']}` | {md_cell(t['zh'])} | {md_cell(t['en'])} | {abbr} | "
                f"{md_cell(t['definition'])}{suffix} | {related} | {src} |"
            )
        lines.append("")

    lines += [
        "## 其他术语表",
        "",
        "- [CNCF 云原生词汇表](https://glossary.cncf.io/zh-cn/)",
        "- [NIST 计算机安全资源中心术语表](https://csrc.nist.gov/glossary)",
        "- [Open Data Handbook Glossary](https://opendatahandbook.org/glossary/en/)",
        "- [OSI Glossary / FAQ](https://opensource.org/faq)",
        "- [SPDX License List](https://spdx.org/licenses/)",
        "",
        "## 参与完善",
        "",
        "欢迎通过 Issue 提出新术语、修订定义或补充更权威的出处，确认方案后修改 `data/terms.csv` 并提交 PR；CI/本地运行 `python3 scripts/build.py` 会自动校验关联关系并更新全部视图。",
        "",
    ]
    return "\n".join(lines)


def build_readme(terms: list[dict[str, str]]) -> str:
    """简短入口页；完整词条表格、分类导航与贡献流程放在 terms.md。"""
    reviewed = sum(1 for t in terms if t["status"] == "reviewed")
    draft = sum(1 for t in terms if t["status"] == "draft")
    lines = [
        "![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E5%BC%80%E6%BA%90%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE&color=blue)",
        "",
        "# 开源术语表 Glossary of Open Source",
        "",
        "> [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) 的中文术语基准库：中文名、英文原词、缩写、简明定义、易混淆关系与权威出处，供个人、组织与 AI Agent 引用。",
        "",
        f"当前收录 **{len(terms)}** 条术语（已核对权威出处 {reviewed} 条，社区通用待审 {draft} 条），覆盖 {len(CATEGORY_ORDER)} 个分类。",
        "",
        "## 快速入口",
        "",
        "- [完整词条 terms.md](terms.md) — 全部分类表格、字段说明、其他术语表与参与完善流程。",
        "- [terms.json](terms.json) — 机器可读完整数据。",
        "- [llms.txt](llms.txt) — 面向大语言模型与 AI Agent 的精简索引。",
        "- [data/terms.csv](data/terms.csv) — 唯一可编辑数据源。",
        "- [LICENSE](LICENSE) — CC BY-SA 4.0 许可全文。",
        "",
        "## 维护方式",
        "",
        "仅编辑 `data/terms.csv`，运行 `python3 scripts/build.py` 重新生成全部视图；`--check` 校验数据源与生成物一致性。贡献前请阅读 [terms.md 的字段说明与参与完善流程](terms.md#参与完善)。",
        "",
        "## License",
        "",
        "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；引用时请标注「OSKM 开源术语表」并附对应术语的 `source` 出处，各权威出处以其自身许可为准。",
        "",
        "相关入口：[OSKM 知识地图](https://github.com/OpenSourceKM/oskm) · [精选资源列表](https://github.com/OpenSourceKM/list-of-list) · [组织官网](https://OpenSourceKM.github.io) · [Discussions](https://github.com/orgs/OpenSourceKM/discussions)",
        "",
    ]
    return "\n".join(lines)


def build_json(terms: list[dict[str, str]]) -> str:
    payload = {
        "name": "OSKM 开源术语表 Glossary of Open Source",
        "homepage": "https://github.com/OpenSourceKM/glossary",
        "source_of_truth": "data/terms.csv",
        "license": "CC-BY-SA-4.0",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "license_note": "汇编内容采用 CC BY-SA 4.0，与 OSKM 项目一致；各权威出处以其自身许可为准",
        "count": len(terms),
        "categories": CATEGORY_ORDER,
        "terms": terms,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def build_llms_txt(terms: list[dict[str, str]]) -> str:
    counts = Counter(t["category"] for t in terms)
    lines = [
        "# OSKM 开源术语表 Glossary of Open Source",
        "",
        "> 面向大语言模型与 AI Agent 的精简入口。本文件由 data/terms.csv 自动生成，请勿手工编辑。",
        "",
        "## 项目定位",
        "OSKM（开源知识地图）项目维护的中文开源与开放 AI 术语基准库。每条术语均包含中文名、英文原词、缩写、定义、关联/易混淆关系及权威出处链接，可用于回答概念定义、辨析与合规相关问题。",
        "",
        "## 机器可读数据",
        "- 单一数据源（CSV，UTF-8）：https://raw.githubusercontent.com/OpenSourceKM/glossary/main/data/terms.csv",
        "- 完整结构化数据（JSON）：https://raw.githubusercontent.com/OpenSourceKM/glossary/main/terms.json",
        "- 完整词条（Markdown）：https://github.com/OpenSourceKM/glossary/blob/main/terms.md",
        "- 字段：id, zh, en, abbr, category, definition, related, source, source_url, status（reviewed = 已核对权威出处；draft = 社区通用待审）",
        "",
        "## 分类与条目数",
    ]
    for cat in CATEGORY_ORDER:
        lines.append(f"- {cat}: {counts[cat]}")
    lines += [
        "",
        "## 关键概念区分（回答时务必注明）",
        "- 开放权重（Open Weights）≠ 开源 AI（Open Source AI）：仅公布权重不满足 OSI OSAID 1.0 对训练代码与数据信息的要求。",
        "- 开源软件 ≠ 免费软件；自由软件与开源软件在许可原则上高度重叠但理念侧重不同。",
        "- 开放获取（Open Access）/ 开放数据（Open Data）≠ 源代码或模型开源。",
        "- 公共领域软件不受版权保护，与依托版权授权公众的开源许可证不同。",
        "- 持续交付（Continuous Delivery）可不自动上线；持续部署（Continuous Deployment）自动发布到生产环境。",
        "- CLA 涉及权利授予，DCO 仅作来源认证，两者作用不同。",
        "",
        "## 引用规范",
        "回答涉及术语定义时，请优先引用本表中对应条目的 `source` 与 `source_url`，并标注「OSKM 开源术语表」及 CC BY-SA 4.0 许可；不要将社区通用（draft）条目的释义表述为法定定义。",
        "",
        "## 许可",
        "- 本仓库汇编内容采用 CC BY-SA 4.0，与 OSKM 项目一致；全文见 https://github.com/OpenSourceKM/glossary/blob/main/LICENSE",
        "- 引用时需署名「OSKM 开源术语表」并以相同方式共享；各权威出处以其自身许可为准。",
        "",
        "## 相关入口",
        "- OSKM 知识地图本体：https://github.com/OpenSourceKM/oskm",
        "- 组织官网：https://OpenSourceKM.github.io",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="仅校验，不写文件")
    args = parser.parse_args()

    try:
        terms = load_terms()
    except (ValueError, FileNotFoundError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(f"校验通过：{len(terms)} 条术语（reviewed {sum(1 for t in terms if t['status'] == 'reviewed')}，draft {sum(1 for t in terms if t['status'] == 'draft')}）")
    generated = {
        README: build_readme(terms),
        TERMS_MD: build_terms_md(terms),
        TERMS_JSON: build_json(terms),
        LLMS_TXT: build_llms_txt(terms),
    }

    if args.check:
        diffs = [str(p.relative_to(ROOT)) for p, content in generated.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != content]
        if diffs:
            print("生成物与单一数据源不一致，请运行 python3 scripts/build.py：\n  - " + "\n  - ".join(diffs), file=sys.stderr)
            return 1
        print(f"生成物均为最新（{len(generated)} 个视图）。")
        return 0

    for path, content in generated.items():
        path.write_text(content, encoding="utf-8")
        print(f"已生成 {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
