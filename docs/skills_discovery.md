# Skill Discovery Record

## Scope

This record documents the read-only search for skills that support the Sufra Express food-demand-analysis project. The search covered:

- Pandas
- Data cleaning
- Exploratory data analysis
- Statistical analysis
- Data visualization

No raw datasets were modified and no data analysis was started.

## Review Summary

| Skill | Marketplace link | Exact source repository | Canonical installation command | Security assessment | Installation status |
|---|---|---|---|---|---|
| `pandas-pro` | [Skills page](https://skills.sh/jeffallan/claude-skills/pandas-pro) | [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills) | `npx skills add jeffallan/claude-skills@pandas-pro -a github-copilot` | Gen Agent Trust Hub: fail; Socket: pass; Snyk: pass, LOW, no issues detected | Removed at project level for the failed Gen Agent Trust Hub assessment |
| `data-cleaning-pipeline` | [Skills page](https://skills.sh/aj-geddes/useful-ai-prompts/data-cleaning-pipeline) | [aj-geddes/useful-ai-prompts](https://github.com/aj-geddes/useful-ai-prompts) | `npx skills add aj-geddes/useful-ai-prompts@data-cleaning-pipeline -a github-copilot` | Gen Agent Trust Hub: pass; Socket: pass; Snyk: pass, LOW, no issues detected | Approved and installed at project level |
| `exploratory-data-analysis` | [Skills page](https://skills.sh/k-dense-ai/scientific-agent-skills/exploratory-data-analysis) | [k-dense-ai/scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) | `npx skills add k-dense-ai/scientific-agent-skills@exploratory-data-analysis -a github-copilot` | Gen Agent Trust Hub: pass; Socket: pass; Snyk: pass, LOW, no issues detected | Approved and installed at project level |
| `statistical-analysis` | [Skills page](https://skills.sh/anthropics/knowledge-work-plugins/statistical-analysis) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | `npx skills add anthropics/knowledge-work-plugins@statistical-analysis -a github-copilot` | Gen Agent Trust Hub: pass; Socket: pass; Snyk: pass, LOW, no issues detected | Approved and installed at project level |
| `data-visualization` | [Skills page](https://skills.sh/anthropics/knowledge-work-plugins/data-visualization) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | `npx skills add anthropics/knowledge-work-plugins@data-visualization -a github-copilot` | Gen Agent Trust Hub: pass; Socket: pass; Snyk: pass, LOW, no issues detected | Approved and installed at project level |

## Security Details

- `pandas-pro`: Snyk reports a pass, LOW risk, and no issues. The Skills page reports a Gen Agent Trust Hub fail, while Socket reports pass. The skill was removed from the project because it did not pass all listed security assessments. Removing the skill does not remove or affect the Python `pandas` library.
- `data-cleaning-pipeline`: Gen Agent Trust Hub, Socket, and Snyk all pass. Snyk reports LOW risk and no issues.
- `exploratory-data-analysis`: Gen Agent Trust Hub, Socket, and Snyk pass. Snyk reports LOW risk and no issues. The installed skill explicitly warns to treat local file content and metadata as untrusted data.
- `statistical-analysis`: Gen Agent Trust Hub, Socket, and Snyk pass. Snyk reports LOW risk and no issues.
- `data-visualization`: Gen Agent Trust Hub, Socket, and Snyk pass. Snyk reports LOW risk and no issues.

Security pages:

- [pandas-pro Snyk](https://skills.sh/jeffallan/claude-skills/pandas-pro/security/snyk)
- [data-cleaning-pipeline Snyk](https://skills.sh/aj-geddes/useful-ai-prompts/data-cleaning-pipeline/security/snyk)
- [exploratory-data-analysis Snyk](https://skills.sh/k-dense-ai/scientific-agent-skills/exploratory-data-analysis/security/snyk)
- [statistical-analysis Snyk](https://skills.sh/anthropics/knowledge-work-plugins/statistical-analysis/security/snyk)
- [data-visualization Snyk](https://skills.sh/anthropics/knowledge-work-plugins/data-visualization/security/snyk)

## Search Results

The Skills CLI returned multiple candidates for each category. The five recommended candidates were selected because they matched the requested domains and had strong marketplace visibility or reputable source repositories.

Additional observed Pandas candidates included `Pandas Data Analysis` and `pandas-best-practices`. Additional observed cleaning, EDA, statistics, and visualization candidates are available from the category search results but were not approved or installed.

## Installed Locations and Source Revisions

All skills are stored under `.agents/skills/` and available to GitHub Copilot at project level.

| Skill | Installed SKILL.md | Source revision used for installation |
|---|---|---|
| `pandas-pro` | Removed; previously `.agents/skills/pandas-pro/SKILL.md` | `111c923e6f2dd4ce293265af55662f1c36deb823` |
| `data-cleaning-pipeline` | `.agents/skills/data-cleaning-pipeline/SKILL.md` | `3f5182cfd739fc113f4af5244a1cf342ad7f7911` |
| `exploratory-data-analysis` | `.agents/skills/exploratory-data-analysis/SKILL.md` | `4c84072e38c381581b8217a314211d24cc20a4d3` |
| `statistical-analysis` | `.agents/skills/statistical-analysis/SKILL.md` | `7c79abd1e3d642ae1c56c128d65c9e818d121c33` |
| `data-visualization` | `.agents/skills/data-visualization/SKILL.md` | `7c79abd1e3d642ae1c56c128d65c9e818d121c33` |

Each installed `SKILL.md` was verified to exist and contain the expected skill name and instructions.

## Installation Method

The first direct Skills CLI network clone attempt for `pandas-pro` failed because of an fsmonitor configuration restriction. Each approved skill was then cloned with normal Git and installed from the reviewed local repository clone using the Skills CLI. This preserved the project-level, GitHub-Copilot-only scope.

## Removal Record

`pandas-pro` was removed from `.agents/skills/` and from the project-level GitHub Copilot skill registration because its Skills page security assessment reported a **Gen Agent Trust Hub fail**.

- Snyk: pass, LOW risk, no issues detected
- Socket: pass
- Gen Agent Trust Hub: fail

The Python `pandas` package remains in `requirements.txt` and is not affected by this skill removal.
