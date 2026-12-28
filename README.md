# 2027 Q1 B2B AI & SaaS `robots.txt` AI SearchBot Blocking Dataset (`n = 300`)

**Canonical Research Report**: [UseAITools.me Study #13](https://useaitools.me/blog/ai-searchbot-robots-txt-blocking-audit-300-saas-2027/)
**Free Diagnostic Tools**: [`llms.txt` Generator](https://useaitools.me/tools/llms-txt-generator/) | [B2B GEO AI Search ROI Calculator](https://useaitools.me/tools/b2b-geo-ai-search-roi-calculator/) | [AI Startup GEO Leaderboard](https://useaitools.me/leaderboard/)
**Companion Gist**: [Public Raw Data Gist](https://gist.github.com/xiaomo945/ac76b5ff7cc47f0c222480e2ec0cecdd)
**License**: MIT | **Audit Window**: `2026-12-26T09:58:29Z` to `2026-12-26T09:58:54Z`

![2027 Q1 Audit of 300 Live B2B AI & SaaS robots.txt Files](charts/study13-300-robots-ai-searchbot-blocks-2027.svg)

## Key Empirical Findings (`n = 300` Live HTTP-200 `robots.txt` Files)

We fetched and parsed **300 live HTTP-200 B2B AI and SaaS `robots.txt` files** under RFC 9309 `User-agent` precedence rules across six major AI crawlers (148 B2B SaaS, 87 YC AI Startups, 65 Enterprise SaaS):

| Metric | Count | Share (`n = 300`) |
|---|---:|---:|
| Zero explicit `robots.txt` rule for `Claude-SearchBot` | 257 / 300 | **85.7%** |
| Zero explicit `robots.txt` rule for `OAI-SearchBot` | 234 / 300 | **78.0%** |
| Zero explicit `robots.txt` rule for `PerplexityBot` | 224 / 300 | **74.7%** |
| No explicit mention of the three tracked search bots | 220 / 300 | **73.3%** |
| Blocks >= 1 AI training bot (`GPTBot`, `ClaudeBot`, `Google-Extended`) | 10 / 300 | **3.3%** |
| Has the recorded smartSplitTrainingVsSearch flag | 7 / 300 | **2.3%** |
| Hard-blocks >= 1 live AI search citation bot | 2 / 300 | **0.7%** |

## Cohort Breakdown

| Cohort | Audited `robots.txt` | Blocks >=1 AI SearchBot | Blocks >=1 AI Training Bot | Explicitly Names SearchBot |
|---|---:|---:|---:|---:|
| **B2B SaaS** | 148 | 0.7% (1) | 2.7% (4) | 20.9% (31) |
| **YC AI Startup** | 87 | 1.1% (1) | 6.9% (6) | 37.9% (33) |
| **Enterprise SaaS** | 65 | 0.0% (0) | 0.0% (0) | 24.6% (16) |

## Reproduce the counts

Run <code>python -B verify_snapshot.py</code> from the repository with Python 3.9 or later. This checks the 26 December 2026 CSV, not current site settings. The 2027 Q1 title identifies the edition. No live requests are made.

The CSV has 220 domains without an explicit mention of any of the three search agents. That alone cannot establish what wildcard rules exist, whether requests succeed or whether an AI answer cites a page. Eight rows flag a training block without a search block. Seven carry the separate recorded smart-split flag. The remaining row only flags Google-Extended among the three training fields. The verifier reports both counts without inferring the publisher's intent. It checks recorded columns, not the original parser or raw files.

## Repository Structure

- `data/study13_300_robots_ai_searchbots_sanitized.csv`: Full 300-row sanitized dataset (zero PII, zero email addresses).
- `charts/study13-300-robots-ai-searchbot-blocks-2027.svg`: Standalone 960x520 SVG chart for journalism and editorial embedding.
- `schema/dataset-jsonld.json`: Schema.org `Dataset` + `DataDownload` JSON-LD metadata.
- `datapackage.json` & `CITATION.cff`: Frictionless Data and academic citation manifests.

## How to Cite

Please link to the canonical report at [https://useaitools.me/blog/ai-searchbot-robots-txt-blocking-audit-300-saas-2027/](https://useaitools.me/blog/ai-searchbot-robots-txt-blocking-audit-300-saas-2027/) or cite `CITATION.cff`.
