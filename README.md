# Workflow Skill Incubator

把一句模糊的 Agent 工作流想法，孵化成一个有证据、有边界、可验证的 Skill Brief。

这个 skill 适合在你还只有一个苗头、一句话、一个“好像可以自动化”的想法时使用。它不会急着帮你写 `SKILL.md`，而是先做头脑风暴、本地查重、联网市场扫描、可行性判断、安全边界设计，最后给出是否应该创建新 skill 的建议和可交给 `skill-creator` 的 brief。

## 适用场景

- 你有一个粗糙的 Agent 工作流想法，不确定是否值得做成 skill。
- 你想知道本地或市面上是否已有类似 skill、工具、模板或自动化方案。
- 你想把一个模糊需求拆成可落地的 skill 规格。
- 你需要在创建 skill 前先明确安全边界、非目标、验收标准和压力测试场景。
- 你想避免重复造 skill，优先判断是 `Create`、`Combine`、`Update`、`Checklist` 还是 `Prompt`。

示例：

```text
使用 workflow-skill-incubator 来评估这个想法：
我想做一个 skill，当我只有一句话描述某个 agent 工作流时，它能帮我头脑风暴方向、联网检索已有方案、判断可行性，最后生成 skill brief。
```

## 它解决什么问题

很多 skill 失败不是因为写得不够长，而是因为一开始就没有回答清楚几个问题：

- 这个 workflow 是否真的高频、可复用？
- 本地或公开社区是否已经有类似能力？
- 它应该是新 skill，还是现有 skill 的组合或更新？
- 它有没有明确的输入、输出、边界和验收标准？
- 它会不会引入登录态、发布、生产写入、凭证、爬虫等风险？
- 它能不能用压力测试验证？

`workflow-skill-incubator` 的目标就是把这些问题变成固定门槛。

## 工作流

1. **Intake**：把一句话想法改写成具体用户场景。
2. **Interactive choice**：如果宿主环境支持结构化选择 UI，优先给用户选项；不支持时降级为一个清晰问题或默认路径。
3. **Local overlap scan**：扫描本地已有 skill，判断复用、组合、更新还是新建。
4. **Public market scan**：使用宿主 Agent 已有的零配置联网检索能力，查公开 skill、GitHub、registry、marketplace、官方示例和相邻工具。
5. **Routing**：判断想法属于内容、编程、自动化、研究、包装、系统化还是混合路线。
6. **Feasibility rubric**：用评分规则判断是否值得新建 skill。
7. **Safety boundary**：写清楚非目标、审批门槛和禁止行为。
8. **Handoff brief**：输出可交给 `skill-creator` 或 `writing-skills` 的完整 brief。

## 关键原则

### 不急着创建 skill

新建 skill 只是一个可能结论。这个 skill 会优先考虑：

- `Combine`：组合已有 skill。
- `Update`：更新已有 skill 或 router。
- `Checklist`：沉淀成清单即可。
- `Prompt`：一次性 prompt 就够了。
- `Create`：确实值得创建新 skill。

### 必须做联网市场扫描

不能只查本地 skill。默认要做 public market/registry scan：

- 公开 Agent Skills / `SKILL.md`
- GitHub 仓库
- 官方示例和文档
- 相邻工具，例如 n8n、Browser Use、CLI 工具、SaaS workflow
- 相关安全或供应链风险资料

但这个检索必须是 **zero-setup**：只能使用当前 Agent 环境已有的搜索/浏览工具，不能要求用户配置 SerpAPI、API key、crawler、MCP server、数据库或账号。

如果当前环境没有联网检索能力，输出必须标注：

```text
external market scan: unavailable in this environment
```

并列出之后有检索能力时应该运行的查询。

### 明确安全边界

默认禁止：

- 登录态浏览自动化
- 自动发布、点赞、评论、关注、私信
- 生产环境写入
- 凭证处理
- 绕过验证码、反爬、付费墙
- 安装或信任第三方 skill
- 把假设包装成检索事实

高风险想法应该被重构为手动交接、dry run、审批门槛或只读研究流程。

## 目录结构

```text
workflow-skill-incubator/
├── SKILL.md
├── README.md
├── LICENSE.txt
├── agents/
│   └── openai.yaml
├── evals/
│   └── evals.json
├── references/
│   ├── feasibility-rubric.md
│   ├── handoff-template.md
│   ├── interaction-protocol.md
│   ├── research-protocol.md
│   └── routing-map.md
└── scripts/
    └── scan_local_skills.py
```

## 安装

把仓库克隆或复制到你的 skill 目录即可。不同环境的 skill 目录可能不同，常见位置包括：

```bash
~/.codex/skills/workflow-skill-incubator
~/.agents/skills/workflow-skill-incubator
~/.claude/skills/workflow-skill-incubator
```

如果你已经把仓库 clone 到本地，可以用类似命令安装：

```bash
mkdir -p ~/.codex/skills
cp -R workflow-skill-incubator ~/.codex/skills/
```

## 本地查重脚本

仓库内置一个只读扫描脚本，用于查找本地已有 skill overlap：

```bash
python3 scripts/scan_local_skills.py "rough workflow idea" --roots ~/AISkills ~/.codex/skills ~/.agents/skills
```

脚本只使用 Python 标准库，不需要联网，不写入文件。

## 验证

基础检查：

```bash
python3 -m json.tool evals/evals.json
python3 -m py_compile scripts/scan_local_skills.py
python3 scripts/scan_local_skills.py "agent workflow skill idea" --roots .
```

`evals/evals.json` 提供了四类起始测试：

- 一句话 skill idea
- 只查本地的陷阱
- 不安全自动化边界
- zero-setup 搜索边界

## 适合与哪些 skill 配合

- `brainstorming`：复杂需求设计和交互式头脑风暴。
- `skill-creator` / `writing-skills`：真正创建、修改、验证 skill。
- `content-skill-routing`：内容、创作者系统、发布交接类 workflow。
- `coding-skill-routing`：工程、自动化、浏览器、API、仓库类 workflow。

本 skill 位于它们之前：先判断想法是否值得成为 skill，再把成熟 brief 交给下游执行。

## License

MIT
