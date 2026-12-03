# 编写规范：面试手撕代码 20 题

## 读者是谁（最重要）

读者是计算机专业毕业，但**大约一年没写代码**了，语法和数据结构都生疏了，准备面试手撕代码。
要求：**讲解详细、讲清楚思路**，用**偏初学者的方式**解释，帮他真正理解，而不是只给答案。
目标语言 **Python 和 Java**，两种都要有，且两种代码都要讲。全部正文用**简体中文**。

具体意味着：

- 每页都要能单独读懂：本页第一次用到的数据结构/语法（哈希表、栈、链表节点、`deque`、`ArrayDeque`、`//` 整除……）都要用一两句话解释，并可以链接到 `basics.html` 的对应小节做延伸。
- 讲思路要讲「**为什么想到这样做**」，而不只是「怎么做」：先给最笨的办法 → 指出它慢/不行在哪 → 引出关键观察 → 得到解法。
- 用**具体数字**手动走一遍（表格或可视化），让读者能跟着纸笔推。
- 边界条件、`<` 还是 `<=`、`+1` 还是不 `+1`、为什么要哑节点……这些「容易写错的地方」必须解释原因，不能一笔带过。
- 适当用生活中的比喻（`callout analogy`），但比喻之后要落回到代码。
- 语气平实、像一个耐心的学长在讲，不炫技、不堆术语；术语第一次出现时解释。
- 题目描述用**自己的话**复述（不要照抄 LeetCode 原文），配 1～2 个示例。

## 文件放在哪

每道题一个目录：`_src/problems/<slug>/`（slug 见 `_src/problems.json`）。目录里：

| 文件 | 作用 |
|---|---|
| `content.html` | 讲解正文片段（不含页头页尾，页头的标题/难度/标签/LeetCode 链接由构建脚本根据 problems.json 自动生成） |
| `solution.py` / `solution.java` | 主解法，网页上展示的完整可运行程序 |
| `xxx.py` / `xxx.java`（可选） | 其他写法，如 `brute`（暴力）、`recursive`（递归）、`iterative`（迭代）。**Python 和 Java 必须成对** |
| `check.py` | 隐藏测试：`python3 check.py <某个解法.py>`，对该文件里的解法跑大量测试，失败抛异常，成功打印 `OK` |
| `Check.java` | 隐藏测试：和某个解法（被改名为 `Main.java`）一起编译，`java Check`，失败抛异常，成功打印 `OK` |

在 `content.html` 里写 `<!--CODE:solution|标题-->`，构建时会替换成「Python / Java」可切换的代码块（读取 `solution.py` 和 `solution.java`）。标题可省略：`<!--CODE:solution-->`。

**范例：`_src/problems/01-two-sum/` 是标杆，动手前先把它所有文件读一遍**，结构、语气、详细程度向它看齐（可以更详细，不要更简略）。

## content.html 的固定结构

按顺序包含下面这些部分（`h2` 的 `id` 必须一致，页面顶部的小节导航靠它生成）：

1. `callout key`「一句话记住」：一两句话的核心套路。
2. `<h2 id="problem">题目在说什么</h2>`：自己的话复述 + 约束要点 + `.example` 示例。
3. `<h2 id="brute">先想最笨的办法</h2>`：暴力/直觉做法，以及它为什么不够好。能写出来的就给 `<!--CODE:brute|暴力解法：…-->` 代码。（个别题不适合暴力，比如排序、用栈实现队列，可以改成「先弄清楚 XX 是什么」之类的铺垫，id 仍用 `brute`。）
4. `<h2 id="idea">核心思路：…</h2>`：关键观察、比喻、`ol.steps` 分步骤；必要时用 `callout warn` 解释关键细节「为什么」。
5. `<h2 id="walk">手动走一遍</h2>`：具体例子 + 可视化（`.arr`/`.ll`/`pre.diagram`）+ `table.trace` 逐步表格。
6. `<h2 id="code">代码</h2>`：一两句说明 + `<!--CODE:solution|…-->`（有多种写法就多放几个代码块，每个前面说明它和上一个的区别、面试推荐写哪个）。
7. `<h2 id="explain">代码逐行讲解</h2>`：分 `<h3>Python 版</h3>` 和 `<h3>Java 版</h3>`，解释关键行和用到的语法（尤其是两种语言写法不同的地方）。
8. `<h2 id="complexity">复杂度分析</h2>`：`.cx` 两张卡片（时间、空间），每张一句大白话解释「为什么是这个复杂度」。递归要说明递归栈占空间。
9. `<h2 id="pitfalls">易错点</h2>`：列表，每条说清楚「错成什么样 → 后果 → 正确做法」。
10. `<h2 id="interview">面试时可以这样说</h2>`：`.say` 里 3～5 句口述稿：暴力 → 优化 → 复杂度 → 关键细节。
11. `<h2 id="more">举一反三</h2>`：这个套路还能解决什么题（写名字和 LeetCode 编号即可），提炼「看到什么特征 → 想到这个方法」。

每个 `h2` 外面包一层 `<section>`。

## 可用的样式组件（都在 assets/style.css，不要改那个文件）

- 提示框：`<div class="callout 类型"><div class="callout-title">标题</div><p>…</p></div>`，类型：`key`（一句话记住）、`tip`（蓝，知识点）、`warn`（黄，注意/为什么）、`analogy`（紫，打个比方）、`ok`（绿）、`bad`（红，错误示范）。
- 示例：`<div class="example"><b>输入：</b>…\n<b>输出：</b>…\n<b>解释：</b>…</div>`（里面保留换行）。
- 数组可视化：
  ```html
  <div class="viz"><div class="arr">
    <div class="cell hl"><span class="v">2</span><span class="i">0</span><span class="p">left</span></div>
    ...
  </div><div class="viz-cap">说明文字</div></div>
  ```
  `.v` 值、`.i` 下标（小字）、`.p` 指针名（橙色，可空）。格子状态：`hl`（高亮）、`ok`（绿）、`bad`（红）、`dim`（变淡）、`win`（蓝，滑动窗口内）。
- 链表可视化：`<div class="viz"><div class="ll"><span class="lbl">head</span><span class="node">1</span><span class="arrow">→</span><span class="node hl">2</span><span class="arrow">→</span><span class="null">null</span></div></div>`。节点状态：`hl`、`ok`、`bad`。
- 树或复杂图：`<pre class="diagram">` 里画 ASCII 图。
- 逐步表格：`<div class="table-wrap"><table class="trace">…</table></div>`，表格里默认等宽字体；纯文字说明的单元格加 `class="note"`；命中/结束的那一行 `tr class="hit"`；单个格子高亮 `td class="hl"`。
- 步骤：`<ol class="steps"><li>…</li></ol>`（带圆形序号）。
- 复杂度卡片：`<div class="cx"><div><div class="k">时间复杂度</div><div class="v">O(n)</div><p>解释</p></div><div>…空间…</div></div>`。
- 面试口述：`<div class="say"><p>…</p><p>…</p></div>`。
- 行内：`<code>`、`<strong>`、`<mark>`（黄色高亮）、`<kbd>`。
- 正文里出现 `<`、`>`、`&` 一定要转义：`List&lt;Integer&gt;`、`a &lt;= b`、`&amp;&amp;`。
- 链接到其他题：`<a href="09-merge-two-lists.html">第 9 题 合并两个有序链表</a>`。链接到速查页：`basics.html#run`（怎么运行）、`basics.html#complexity`（复杂度）、`basics.html#syntax`（语法对照）、`basics.html#nodes`（链表和树节点）、`basics.html#recursion`（递归）、`basics.html#stack-queue`（栈和队列）。

## 代码规范

- 网页展示的每个代码文件都是**完整、可直接运行的程序**，结构照抄范例：
  - Python：`from typing import List, Optional`（按需）→ 需要的节点类（如 `ListNode`，加注释「LeetCode 已经帮你定义好，面试时可能要自己写」）→ `class Solution` → 分隔注释 `# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====` → `if __name__ == "__main__":` 里的演示。
  - Java：`import java.util.*;` → 需要的节点类（非 public）→ `class Solution`（非 public）→ 分隔注释两行（同范例）→ `public class Main { public static void main(...) }` 演示。要兼容 Java 17。
  - 方法名和签名**照 LeetCode**（Python 也用 LeetCode 的驼峰名，如 `moveZeroes`、`reverseList`），这样读者能直接拿 `Solution` 部分去 LeetCode 提交。
  - 测试辅助函数（建链表、打印链表、建树）放在分隔注释**下面**，简短，并注释说明「只是为了测试，面试不用写」。
- **演示输出必须核对**：每一行打印都要有一条 `# 输出: <完全一致的输出>`（Python）或 `// 输出: <完全一致的输出>`（Java）注释，可以写在打印语句同一行末尾，也可以单独写在打印语句的上一行。测试脚本会按顺序逐行比对。
- 链表/树的打印格式统一转成列表样子：Python `print(to_list(head))` → `[1, 2, 3]`；Java 转成 `List<Integer>` 再打印 → `[1, 2, 3]`，两种语言输出一致。布尔值 Python 是 `True`、Java 是 `true`，各自如实写。
- 注释用中文，**关键行都要有注释**，说清「这一步在干什么 / 为什么」。不要每行都注释废话。
- **每行不超过 80 个显示宽度（一个汉字算 2）**，太长的注释放到代码的上一行。测试脚本会检查。
- 用 4 个空格缩进。变量名要有意义（`slow`/`fast`、`left`/`right`、`prev`/`cur`），不要 `a1`、`tmp2` 这种。
- 代码要写成「面试时推荐写的标准写法」，不要炫技的一行流。

## 测试与构建

```bash
cd <站点目录>/coding-interview
python3 _src/run_tests.py 02 03      # 只测名字里含 02、03 的题目目录
python3 _src/build.py                 # 生成网页（其他题目还没写的警告可忽略）
```

- `check.py` 用法参考范例：用 `importlib` 加载 `sys.argv[1]` 指定的文件，拿到 `Solution`（或该题的类名），跑**边界情况 + 随机测试**（随机测试和一个简单可靠的参考实现对拍），全部通过后打印 `OK`。
- `Check.java` 同理：直接使用 `Solution`、`ListNode` 等类（它们来自一起编译的 Main.java），失败 `throw new AssertionError(...)`，成功打印 `OK`。
- 必须跑到 `全部通过 ✓` 才算完成。

## 不要做的事

- 只改你负责的题目目录。不要改 `build.py`、`run_tests.py`、`problems.json`、`assets/`、`pages/`、别的题目目录。需要改共享文件时，在最后的汇报里说明。
- 不要用 git 提交或推送。
