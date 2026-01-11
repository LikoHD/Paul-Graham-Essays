---
title: "The Roots of Lisp"
title_zh: "Lisp 之源"
slug: rootsoflisp
date: "May 2001"
url: https://www.paulgraham.com/rootsoflisp.html
---

# The Roots of Lisp
## Lisp 之源

(I wrote this article to help myself understand exactly what McCarthy discovered.  You don't need to know this stuff to program in Lisp, but it should be helpful to anyone who wants to understand the essence of Lisp  both in the sense of its origins and its semantic core.  The fact that it has such a core is one of Lisp's distinguishing features, and the reason why, unlike other languages, Lisp has dialects.) In 1960, John McCarthy published a remarkable paper in which he did for programming something like what Euclid did for geometry. He showed how, given a handful of simple operators and a notation for functions, you can build a whole programming language.

（我写下此文，旨在理清约翰·麦卡锡（John McCarthy）当年的发现。即便你对这些底层原理一无所知，也并不妨碍你使用 Lisp 编程；但若想洞察 Lisp 的本质——无论是追溯其起源，还是剖析其语义核心——这些内容都将大有裨益。拥有如此精悍的核心正是 Lisp 的独特之处，也解释了为何它能像生物演化一样衍生出众多方言，这在其他编程语言中并不多见。）
1960 年，麦卡锡发表了一篇具有里程碑意义的论文。正如欧几里得（Euclid）为几何学奠基一样，他为编程界开创了先河：仅凭寥寥几个简单的算子和一套函数表示法，他便勾勒出了整个编程语言的宏伟蓝图。

---

He called this language Lisp, for "List Processing," because one of his key ideas was to use a simple data structure called a list for both code and data. It's worth understanding what McCarthy discovered, not just as a landmark in the history of computers, but as a model for what programming is tending to become in our own time.  It seems to me that there have been two really clean, consistent models of programming so far: the C model and the Lisp model.

他把这种语言命名为 Lisp，即“列表处理”（List Processing），其核心奥义在于只用一种简单的“列表”结构，就统一了代码与数据的表达。
去读懂麦卡锡当年的发现是极具意义的——这不仅是在致敬一座计算机史上的里程碑，更是在审视一个预演了当代编程趋势的进化模型。
在我眼中，编程世界至今只出现过两个真正纯粹且自成体系的模型：一个是 C，另一个便是 Lisp。

---

These two seem points of high ground, with swampy lowlands between them.  As computers have grown more powerful, the new languages being developed have been moving steadily toward the Lisp model.  A popular recipe for new programming languages in the past 20 years has been to take the C model of computing and add to it, piecemeal, parts taken from the Lisp model, like runtime typing and garbage collection.

这两者宛如两座遥相呼应的高地，中间横亘着一片泥泞的低谷。随着计算机性能的日益强大，新一代编程语言都在稳步向 Lisp 模式演进。过去二十年间，一种主流的语言设计套路是：先搭起 C 语言的计算框架，再零敲碎打地从 Lisp 那里借来些零件——比如运行时类型检查（runtime typing）和垃圾回收（garbage collection），一点点拼凑上去。

---

In this article I'm going to try to explain in the simplest possible terms what McCarthy discovered. The point is not just to learn about an interesting theoretical result someone figured out forty years ago, but to show where languages are heading.

在本文中，我打算用最通俗易懂的话，聊聊 McCarthy 当年的发现。这不仅是为了重温四十年前那项有趣的理论成果，更是为了看清编程语言（Languages）未来的演进方向。

---

The unusual thing about Lisp  in fact, the defining quality of Lisp  is that it can be written in itself.  To understand what McCarthy meant by this, we're going to retrace his steps, with his mathematical notation translated into running Common Lisp code.

Lisp 的不凡之处，或者说它的本质特征，在于这门语言竟能由其自身写就。为了领会麦卡锡（McCarthy）这一构思的精髓，我们将重走他的探索之路，把那些抽象的数学符号转化为鲜活的 Common Lisp 运行代码。

---

Complete Article (Postscript) What Made Lisp Different The Code Chinese Translation Japanese Translation Portuguese Translation Korean Translation

全文完（后记）：溯源 Lisp 的独特魅力 
 那些代码的奥秘 
 中文版 | 日文版 | 葡萄牙语版 | 韩语版

---
