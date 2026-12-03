<div class="hero">
<h1>AI Agent 学习笔记</h1>
<p class="lead">做一个租房场景的 Agent 项目（数据为合成示例）时整理的笔记：原理、设计取舍、实验方法和数据。写给自己复习用，语言尽量平实。</p>
<div class="hero-cta"><a class="btn primary" href="memory.html">从记忆系统开始</a><a class="btn ghost" href="#interview">按面经题查 →</a></div>
</div>

## 笔记列表 {#pages}

<!--PAGE_LIST-->

几篇之间的关系：[记忆系统](memory.html)讲"记住用户"，[上下文工程](context.html)讲"给模型看什么、怎么放"，[RAG 与检索](rag.html)用实验回答"资料要不要检索、怎么检索"，[上线合规](compliance.html)讲做完以后正式开放给公众前要办的手续。可以按顺序读，也可以从下面的面经题跳进去。

## 面经题索引 {#interview}

整理自网上分享的面经，题目原样列出。每道题后面标出答案在哪一页的哪一节；笔记里还没覆盖的写 ==待补==。

### 第一份 {#interview-1}

| # | 题目 | 答案在哪 |
|:---:|---|---|
| 1 | 如何从零到一设计一套 Agent Memory 系统？ | [记忆系统 · 从零设计一套 Memory 系统](memory.html#q-design) |
| 2 | Agent 的外部记忆仓库应该采用什么样的组织形式？ | [上下文工程 · 记忆和知识怎么组织](context.html#organize) |
| 3 | Memory 应该如何存储、检索和整理？ | [记忆系统 · 存储、检索和整理](memory.html#q-store) |
| 4 | 记忆的组织形式会如何影响检索算法？是采用 Markdown 文件直接注入模型，还是设计专门的检索机制？ | [上下文工程 · 组织形式决定检索方式](context.html#retrieval-by-form)、[什么时候直接注入](context.html#inject-or-retrieve)；实验见 [RAG 与检索 · 三种方案对比](rag.html#e2e) |
| 5 | 结构化 Markdown、知识图谱、基于 Query 的 RAG 检索等知识组织方式，分别适用于什么业务场景？ | [上下文工程 · 各适合什么场景](context.html#md-graph-rag) |
| 6 | 如果 Agent 需要服务企业的多个部门，不同部门存在不同的 Coding 场景，应该如何构建经验库？ | [记忆系统 · 多部门的经验库](memory.html#q-experience) |
| 7 | 面向 C 端的 Agent 产品，如何解决多用户 Memory 的数据共存、整理和隔离问题？ | [记忆系统 · 多用户的共存、整理和隔离](memory.html#q-multi-user)、[隔离和权限](memory.html#isolation) |
| 8 | 如何在 Agent Runtime 内部设计 Evaluation Loop？ | ==待补== |
| 9 | 如果 Agent 采用多路并行执行，产生多个不同的解决方案，每条执行路径内部的 Evaluation Loop 应该如何设计？ | ==待补== |
| 10 | 专门用于 Benchmark 打榜的 Agent，其 Evaluation Loop 有哪些特殊设计？ | ==待补== |
| 11 | 如何让 Agent 的评测结果成为能够指导系统优化的有效信号，而不仅仅是一个分数？ | [RAG 与检索 · 从评测到改动](rag.html#method) |
| 12 | 如何从零到一设计一个面向 C 端用户的通用 Agent？ | ==待补== |
| 13 | 生产级 Agent 应该包含哪些核心模块？各模块应该如何设计？ | ==待补== |
| 14 | 如何将个人使用的 Agent Harness 扩展为面向大量用户的生产级 Agent 系统？ | ==待补== |
| 15 | 假设一个拥有数百万用户的 Agent 产品出现线上性能问题，如何进行排查、定位和解决？ | ==待补== |
| 16 | 平时如何使用 Docker？Docker 在 Coding Agent 的运行环境和自动化评测中有哪些应用？ | ==待补== |

### 第二份 {#interview-2}

| # | 题目 | 答案在哪 |
|:---:|---|---|
| 1 | 做一个自我介绍 | 不适用（个人介绍，不放在公开笔记里） |
| 2 | Agent 运行在云端（服务器）上，如何处理高并发的问题？ | [记忆系统 · 高并发怎么处理](memory.html#q-concurrency) |
| 3 | 介绍一下 Harness 框架主要包括些什么？ | ==待补== |
| 4 | 了解过父子 chunk 吗？ | ==待补==（相关：[RAG 与检索 · 检索单位是小节、需要时读整页](rag.html#why-retrieval)） |
| 5 | 解释一下大模型中的 temperature 和 top-k | ==待补== |
| 6 | 工具调用节点会返回给用户信息吗？ | ==待补== |
| 7 | 整个流程是流式输出还是最后整体输出的？ | ==待补== |
| 8 | 如果是最后汇总输出，不会很慢吗？如何解决？ | ==待补== |
| 9 | 了解 RAG 吗，做的是向量召回还是什么？ | [RAG 与检索 · 向量召回还是什么](rag.html#q-rag) |
| 10 | 知道用户态和内核态吗？ | ==待补== |
| 11 | 介绍一下各个进程之间的转换 | ==待补== |
| 12 | 工具调用是怎么设计的？ | ==待补==（相关：[RAG 与检索 · 两个检索工具怎么设计](rag.html#e2e-setup)） |
| 13 | 上下文管理分层是怎么做的？知道长上下文吗？ | [上下文工程 · 上下文分层](context.html#layers)、[长上下文](context.html#long-context) |
| 14 | 跨会话的上下文是怎么提取的？提取的内容包括哪些？ | [记忆系统 · 跨会话的上下文怎么提取](memory.html#q-extract) |
| 15 | 这个长时记忆会伴随整个用户会话吗？ | [记忆系统 · 会不会伴随整个会话](memory.html#q-whole-session) |
| 16 | 如果用户的需求和对用户的上下文记忆冲突了，是如何解决的？ | [记忆系统 · 冲突怎么处理](memory.html#q-conflict) |
| 17 | 做过 Agent 功能的评测吗？如何评测的？ | [RAG 与检索 · 怎么评测](rag.html#q-eval)、[记忆系统 · 怎么评测](memory.html#eval) |
| 18 | 知道索引吗？它的原理是什么？ | ==待补== |
| 19 | PostgreSQL 是否用了索引？底层是什么原理或数据结构？ | ==待补== |
| 20 | 设计过 Skills 吗，它和 system prompt 有什么区别？ | [上下文工程 · Skills 和系统提示词的区别](context.html#skills) |
| 21 | 处理过异步工具调用吗？如果一个工具的运行需要很久，该如何让模型处理？ | ==待补== |
| 22 | 你的校验功能是实时的吗？ | ==待补==（相关：[RAG 与检索 · 数字核对](rag.html#metrics)、[记忆系统 · 写入前的代码校验](memory.html#write)） |
| 手撕 | 无重复字符的最长子串 | [手撕代码 · 07 无重复字符的最长子串](../coding-interview/07-longest-substring.html) |
