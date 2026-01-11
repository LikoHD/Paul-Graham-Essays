---
title: "Programming Bottom-Up"
title_zh: "自下而上编程"
slug: progbot
date: ""
url: https://www.paulgraham.com/progbot.html
---

# Programming Bottom-Up
## 自下而上编程

1993 (This essay is from the introduction to On Lisp .) It's a long-standing principle of programming style that the functional elements of a program should not be too large.  If some component of a program grows beyond the stage where it's readily comprehensible, it becomes a mass of complexity which conceals errors as easily as a big city conceals fugitives.  Such software will be hard to read, hard to test, and hard to debug.

1993年（本文原载于《On Lisp》序言）。编程领域有一条经久不衰的准则：程序的函数式单元（functional elements）不宜体量过大。一旦某个组件膨胀到让人难以一眼看透，它就会沦为一团乱麻，像大城市藏匿逃犯那样令错误遁于无形。这类软件读起来费解，测试起来麻烦，调试起来更是噩梦。

---

In accordance with this principle, a large program must be divided into pieces, and the larger the program, the more it must be divided. How do you divide a program?  The traditional approach is called top-down design: you say "the purpose of the program is to do these seven things, so I divide it into seven major subroutines.  The first subroutine has to do these four things, so it in turn will have four of its own subroutines," and so on.

遵循这一原则，大型程序必须化整为零，而且规模越大，拆解就得越细致。至于如何拆解，传统做法是所谓的“自顶向下设计”（top-down design）：你会设定“这个程序的使命是搞定这七件事，于是将其拆成七个主要的子程序（subroutines）；而第一个子程序又要处理四项任务，便顺理成章地再分出四个下级子程序”，如此层层递进。

---

This process continues until the whole program has the right level of granularity-- each part large enough to do something substantial, but small enough to be understood as a single unit. Experienced Lisp programmers divide up their programs differently.

这种迭代会持续到整个程序的粒度恰到好处：每个模块既要有足够的体量去处理实质性任务，又要足够精简，让人一眼就能透彻理解。在划分程序结构时，资深的 Lisp 程序员往往有着别具一格的视角。

---

As well as top-down design, they follow a principle which could be called bottom-up design -- changing the language to suit the problem. In Lisp, you don't just write your program down toward the language, you also build the language up toward your program.  As you're writing a program you may think "I wish Lisp had such-and-such an operator." So you go and write it. Afterward you realize that using the new operator would simplify the design of another part of the program, and so on.

除了常规的“自顶向下”设计，他们还推崇一种“自底向上”的理念——也就是让语言去适应问题。在 Lisp 的世界里，编程并非单向地受限于语言规则，而是一个双向奔赴的过程：你在向下编写代码的同时，也在向上重塑语言。写代码时，如果你觉得“要是 Lisp 有这个功能就好了”，那就亲手把它造出来。很快你会发现，这些新加入的算子（Operator）又能反过来简化其他模块的设计，如此循环往复，整程序便自然生长出来。

---

Language and program evolve together. Like the border between two warring states, the boundary between language and program is drawn and redrawn, until eventually it comes to rest along the mountains and rivers, the natural frontiers of your problem.

语言与程序本就是共生的演进。正如交战两国间的边境线，语言与程序的分野在反复推敲与重塑中，最终会顺应山川走势定格——那便是问题的自然边界。

---

In the end your program will look as if the language had been designed for it. And when language and program fit one another well, you end up with code which is clear, small, and efficient. It's worth emphasizing that bottom-up design doesn't mean just writing the same program in a different order.  When you work bottom-up, you usually end up with a different program.

最终，你的程序与语言将浑然一体，仿佛这门语言是专为它量身定制的一般。当两者如此契合时，代码自然会变得通透、洗练且高效。这里必须强调一点：自底向上（bottom-up）的设计绝非只是换个顺序写代码。当你选择由下而上地构建时，最终长出来的往往是截然不同的程序。

---

Instead of a single, monolithic program, you will get a larger language with more abstract operators, and a smaller program written in it.  Instead of a lintel, you'll get an arch. In typical code, once you abstract out the parts which are merely bookkeeping, what's left is much shorter; the higher you build up the language, the less distance you will have to travel from the top down to it.

与其死板地堆砌一个庞大臃肿的程序，不如去构建一种更具表达力、拥有更多抽象算子的语言，再用它写出精简的代码。这就像是将笨重的过梁换成了精巧的拱门。在典型的代码里，当你剥离掉那些琐碎的事务性逻辑，剩下的核心部分其实寥寥无几。你把语言的地基筑得越高，从顶层构思到最终实现之间的鸿沟就越小。

---

This brings several advantages: By making the language do more of the work, bottom-up design yields programs which are smaller and more agile.  A shorter program doesn't have to be divided into so many components, and fewer components means programs which are easier to read or modify.  Fewer components also means fewer connections between components, and thus less chance for errors there.  As industrial designers strive to reduce the number of moving parts in a machine, experienced Lisp programmers use bottom-up design to reduce the size and complexity of their programs.

这种方法优势尽显：由于将更多职责交由语言本身承担，自下而上（bottom-up）的设计让程序变得愈发精炼且灵动。
代码量少了，便无需拆分出冗余的模块；而组件越精简，阅读与维护起来就越是得心应手。
不仅如此，组件的减少也意味着彼此间的耦合点随之降低，从而规避了潜在的连接错误。
正如工业设计师执着于精简机器的活动零件，资深的 Lisp 程序员也深谙此道，他们通过自下而上的设计，不断提炼程序的规模，化繁为简。

---

Bottom-up design promotes code re-use. When you write two or more programs, many of the utilities you wrote for the first program will also be useful in the succeeding ones.  Once you've acquired a large substrate of utilities, writing a new program can take only a fraction of the effort it would require if you had to start with raw Lisp.

自底向上（Bottom-up）的设计天生就是为了复用而生的。当你着手开发一系列程序时，为首个项目打造的那些工具函数，往往能在后续开发中派上大用场。随着这些底层工具（Utilities）不断积淀，编写新程序将变得轻而易举——相比于从零开始折腾原生的 Lisp，你只需投入极少的精力便能大功告成。

---

Bottom-up design makes programs easier to read. An instance of this type of abstraction asks the reader to understand a general-purpose operator; an instance of functional abstraction asks the reader to understand a special-purpose subroutine. [1] Because it causes you always to be on the lookout for patterns in your code, working bottom-up helps to clarify your ideas about the design of your program.  If two distant components of a program are similar in form, you'll be led to notice the similarity and perhaps to redesign the program in a simpler way.

自底向上（Bottom-up）的设计赋予了程序更好的可读性。在这种抽象模式下，读者只需掌握一个通用的算子（operator）；相比之下，函数式抽象（functional abstraction）则需要读者去理解特定用途的子程序。[1] 这种方式会促使你敏锐地捕捉代码中的规律，从而在潜移默化中梳理清设计思路。当程序中两个看似无关的组件呈现出相似特征时，这种视角能引导你洞察共性，进而用更简洁的手法重构整个系统。

---

Bottom-up design is possible to a certain degree in languages other than Lisp.  Whenever you see library functions, bottom-up design is happening.  However, Lisp gives you much broader powers in this department, and augmenting the language plays a proportionately larger role in Lisp style-- so much so that Lisp is not just a different language, but a whole different way of programming.

虽然在其他编程语言中也存在某种程度的自底向上（Bottom-up）设计，比如调用库函数本质上就是这种思想的体现。但 Lisp 在这一领域赋予了开发者更强大的掌控力，通过不断扩展语言本身来解决问题，已成为 Lisp 编程风格的核心——这种特质如此鲜明，以至于 Lisp 不再仅仅是一门语言，更代表了一种截然不同的编程思维。

---

It's true that this style of development is better suited to programs which can be written by small groups.  However, at the same time, it extends the limits of what can be done by a small group.  In The Mythical Man-Month , Frederick Brooks proposed that the productivity of a group of programmers does not grow linearly with its size.  As the size of the group increases, the productivity of individual programmers goes down.  The experience of Lisp programming suggests a more cheerful way to phrase this law: as the size of the group decreases, the productivity of individual programmers goes up.

诚然，这种开发风格更契合小团队作战。但不可忽视的是，它同时也拓宽了小团队的能力边界。Frederick Brooks 在其名著《人月神话》（The Mythical Man-Month）中曾指出，开发团队的产出效率并非随人数线性增长；规模越大，个体的效率反而会被稀释。而 Lisp 编程的实践则为这条定律换了个更令人振奋的说法：团队越精简，每个人的战斗力就越强。

---

A small group wins, relatively speaking, simply because it's smaller.  When a small group also takes advantage of the techniques that Lisp makes possible, it can win outright . New: Download On Lisp for Free .

说到底，小团队的胜算往往就赢在“小”字上。而如果这支小团队还能纯熟运用 Lisp 赋予的技术利器，那简直能立于不败之地。
新动态：现可免费下载《On Lisp》全书。

---

[1] "But no one can read the program without understanding all your new utilities." To see why such statements are usually mistaken, see Section 4.8.

“可是，如果不先搞懂你写的那些新工具函数，谁能看懂你的代码呢？”这种质疑其实站不住脚，关于其中的误区，你可以翻阅 4.8 节一探究竟。

---
