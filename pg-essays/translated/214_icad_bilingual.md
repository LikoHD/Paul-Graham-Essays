---
title: "Revenge of the Nerds"
title_zh: "书呆子的复仇"
slug: icad
date: ""
url: https://www.paulgraham.com/icad.html
---

# Revenge of the Nerds
## 书呆子的复仇

Want to start a startup? Get funded by Y Combinator .

怀揣创业梦想？让 Y Combinator 为你的起步注入资金。

---

"We were after the C++ programmers. We managed to drag a lot of them about halfway to Lisp." - Guy Steele, co-author of the Java spec In the software business there is an ongoing struggle between the pointy-headed academics, and another equally formidable force, the pointy-haired bosses.  Everyone knows who the pointy-haired boss is, right?  I think most people in the technology world not only recognize this cartoon character, but know the actual person in their company that he is modelled upon.

“我们当年的目标是那群 C++ 程序员。最终，我们成功地把其中很大一部分人往 Lisp 的方向拽了一半。”Java 规范的共同作者 Guy Steele 曾这样说道。
在软件江湖里，一方是满脑子理论的“尖头”学者，另一方则是同样难对付的“尖发”老板（pointy-haired bosses），两者间的博弈从未停歇。提起那位经典的“尖发老板”，大家应该都不陌生吧？我觉得科技圈的朋友们不仅熟悉这个漫画角色，甚至能一眼看穿自己公司里谁才是他的现实原型。

---

The pointy-haired boss miraculously combines two qualities that are common by themselves, but rarely seen together: (a) he knows nothing whatsoever about technology, and (b) he has very strong opinions about it.

这位顶着尖头发的老板身上透着一种奇妙的矛盾，他完美融合了两种单看并不罕见、却极少集于一身的特质：一是由于对技术全然外行，二是对技术的发展方向极其固执。

---

Suppose, for example, you need to write a piece of software. The pointy-haired boss has no idea how this software has to work, and can't tell one programming language from another, and yet he knows what language you should write it in.

打个比方，假设你要开发一款软件。你那位外行的“尖头发老板”对手头的业务逻辑一窍不通，甚至连编程语言（Programming Language）都认不全，却偏偏对你该用哪种语言写程序指手画脚。

---

Exactly.  He thinks you should write it in Java. Why does he think this?  Let's take a look inside the brain of the pointy-haired boss.  What he's thinking is something like this.  Java is a standard. I know it must be, because I read about it in the press all the time.

一点没错。在他看来，Java 才是你的不二之选。至于他为什么会产生这种念头？咱们不妨钻进那位“尖头发老板”（Pointy-haired boss）的脑袋里瞧瞧。他的逻辑大致如此：Java 可是行业标准，这绝不会错，毕竟报刊媒体上天天都在吹捧它。

---

Since it is a standard, I won't get in trouble for using it. And that also means there will always be lots of Java programmers, so if the programmers working for me now quit, as programmers working for me mysteriously always do, I can easily replace them.

既然 Java 是一项行业标准，选它准没错。这也意味着人才库里永远不缺开发者，即便现在的员工离职了——天知道为什么我手下的人总会莫名其妙地走掉——我也能随手招到新人补上。

---

Well, this doesn't sound that unreasonable.  But it's all based on one unspoken assumption, and that assumption turns out to be false.  The pointy-haired boss believes that all programming languages are pretty much equivalent.

乍听之下，这似乎不无道理。但这种观点其实植根于一个心照不宣的假设，而事实证明，那个假设根本站不住脚。在那种典型的外行老板（pointy-haired boss）眼中，所有的编程语言（programming languages）其实都大同小异。

---

If that were true, he would be right on target.  If languages are all equivalent, sure, use whatever language everyone else is using. But all languages are not equivalent, and I think I can prove this to you without even getting into the differences between them.

如果事实果真如此，那他的观点确实一针见血。倘若各种语言之间并无优劣之分，那随大流准没错。可问题在于，语言并非生而平等。而且我想，即便不深挖各语言间的具体差异，我也能向你证明这一点。

---

If you asked the pointy-haired boss in 1992 what language software should be written in, he would have answered with as little hesitation as he does today.  Software should be written in C++.  But if languages are all equivalent, why should the pointy-haired boss's opinion ever change?  In fact, why should the developers of Java have even bothered to create a new language?

回溯到1992年，如果你去请教那位“尖头发老板”软件开发的语言选择，他大概会像现在一样脱口而出：当然是 C++。可既然所有编程语言在本质上都是等价的，这位古板上司的念头又怎会动摇？更进一步说，如果语言之间没有高下之分，Java 的创始人们当初何必大费周章地另起炉灶呢？

---

Presumably, if you create a new language, it's because you think it's better in some way than what people already had.  And in fact, Gosling makes it clear in the first Java white paper that Java was designed to fix some problems with C++.

想来，一个人之所以要创造新语言，定是觉得它在某些地方优于现有的选择。事实上，Gosling 在首份 Java 白皮书中就开门见山地指出：Java 诞生的初衷，正是为了修补 C++ 留下的那些缺憾。

---

So there you have it: languages are not all equivalent. If you follow the trail through the pointy-haired boss's brain to Java and then back through Java's history to its origins, you end up holding an idea that contradicts the assumption you started with.

事实摆在眼前：编程语言并非生而平等。如果你顺着那位“尖头发”平庸上司（pointy-haired boss）的思维逻辑推导至 Java，再循着 Java 的演进史一路溯源，最终你会发现，得出的结论与你最初的预设完全背道而驰。

---

So, who's right?  James Gosling, or the pointy-haired boss? Not surprisingly, Gosling is right.  Some languages are better, for certain problems, than others.  And you know, that raises some interesting questions.  Java was designed to be better, for certain problems, than C++.  What problems?  When is Java better and when is C++?  Are there situations where other languages are better than either of them?

那么问题来了，到底谁是对的？是 James Gosling，还是那位唯利是图的“尖头老板”？答案显而易见，Gosling 赢了。在面对特定难题时，编程语言确实有优劣之分。这不禁引发了一些有趣的思考：Java 诞生的初衷是为了在某些领域超越 C++，那具体是指哪些领域？Java 和 C++ 各自的胜场在哪？又是否存在某些场景，让这两者在其他语言面前都显得相形见绌？

---

Once you start considering this question, you have opened a real can of worms.  If the pointy-haired boss had to think about the problem in its full complexity, it would make his brain explode.  As long as he considers all languages equivalent, all he has to do is choose the one that seems to have the most momentum, and since that is more a question of fashion than technology, even he can probably get the right answer.

一旦你深入探究这个问题，就等于捅了马蜂窝。如果让那位“尖发上司”（pointy-haired boss）去权衡其中错综复杂的利弊，他的大脑非得当场宕机不可。只要他固执地认为所有编程语言都大差不差，那他只需挑个风头最劲的就行了——既然这本质上是追逐潮流而非技术博弈，哪怕平庸如他，大概也能歪打正着选出那个“正确”答案。

---

But if languages vary, he suddenly has to solve two simultaneous equations, trying to find an optimal balance between two things he knows nothing about: the relative suitability of the twenty or so leading languages for the problem he needs to solve, and the odds of finding programmers, libraries, etc. for each.

可一旦涉及多种语言的选择，他就像是被推到了一个二元方程面前，必须在两摸黑的情况下权衡利弊：一边是那二十来种主流语言是否真的契合手头的项目，另一边则是招聘程序员、调用库（libraries）等配套资源到位的胜算。

---

If that's what's on the other side of the door, it is no surprise that the pointy-haired boss doesn't want to open it. The disadvantage of believing that all programming languages are equivalent is that it's not true.  But the advantage is that it makes your life a lot simpler.

若门后的真相果真如此，也难怪那些平庸的高管（pointy-haired boss）唯恐避之不及。坚信所有编程语言都大同小异，坏处在于这并非事实，但好处在于，它能让你的日子好过不少。

---

And I think that's the main reason the idea is so widespread. It is a comfortable idea. We know that Java must be pretty good, because it is the cool, new programming language.  Or is it?  If you look at the world of programming languages from a distance, it looks like Java is the latest thing.  (From far enough away, all you can see is the large, flashing billboard paid for by Sun.) But if you look at this world up close, you find that there are degrees of coolness.  Within the hacker subculture, there is another language called Perl that is considered a lot cooler than Java.  Slashdot, for example, is generated by Perl.  I don't think you would find those guys using Java Server Pages.  But there is another, newer language, called Python, whose users tend to look down on Perl, and more waiting in the wings.

我觉得这正是该观点深入人心的主因：因为它听起来很顺耳。大家默认 Java 肯定出类拔萃，毕竟它是那种自带光环的新兴语言。但事实果真如此吗？如果你对编程领域只是走马观花，Java 确实像是个弄潮儿（毕竟隔远了看，你眼里全是 Sun 公司砸钱立起的那些闪烁的巨型广告牌）。可一旦你深入圈内，就会发现“酷”也是分三六九等的。在黑客亚文化圈里，Perl 被公认为比 Java 酷得多——比如 Slashdot 网站就是用 Perl 搭建的，你很难想象那帮极客会去用 Java Server Pages。然而，后浪 Python 已经出现，其拥趸甚至开始瞧不上 Perl 了，更不必说后头还有一众语言正蓄势待发。

---

If you look at these languages in order, Java, Perl, Python, you notice an interesting pattern.  At least, you notice this pattern if you are a Lisp hacker.  Each one is progressively more like Lisp.  Python copies even features that many Lisp hackers consider to be mistakes.

若你依次审视 Java、Perl 和 Python，会发现一个有趣的演进规律。至少在 Lisp 黑客眼中，这种趋势清晰可见：这些语言正变得越来越像 Lisp。Python 甚至照搬了一些在许多 Lisp 拥护者看来本该是瑕疵的特性。

---

You could translate simple Lisp programs into Python line for line. It's 2002, and programming languages have almost caught up with 1958. Catching Up with Math What I mean is that Lisp was first discovered by John McCarthy in 1958, and popular programming languages are only now catching up with the ideas he developed then.

哪怕是逐行将 Lisp 代码翻译成 Python 也不在话下。时至 2002 年，现代编程语言总算快要追上 1958 年的脚步了。所谓“追赶数学”，是指 John McCarthy 早在 1958 年就发现了 Lisp，而那些主流编程语言直到今天，才后知后觉地领悟到他当年的远见卓识。


---

Now, how could that be true?  Isn't computer technology something that changes very rapidly?  I mean, in 1958, computers were refrigerator-sized behemoths with the processing power of a wristwatch.  How could any technology that old even be relevant, let alone superior to the latest developments?

这听起来似乎不可思议。毕竟，计算机技术不是日新月异吗？回想1958年，那些计算机还是像冰箱一样的庞然大物，运算能力甚至不如现在的一块手表。那种“老古董”技术怎么可能还没过时，甚至能比肩、乃至超越当今的最前沿成果呢？

---

I'll tell you how.  It's because Lisp was not really designed to be a programming language, at least not in the sense we mean today.  What we mean by a programming language is something we use to tell a computer what to do.   McCarthy did eventually intend to develop a programming language in this sense, but the Lisp that we actually ended up with was based on something separate that he did as a theoretical exercise -- an effort to define a more convenient alternative to the Turing Machine.

让我来告诉你真相。Lisp 最初并非为了充当编程语言而生，至少与我们当下的认知大相径庭。如今我们谈论编程语言，指代的是与计算机沟通、下达指令的工具。虽然 McCarthy 后来确实计划开发这样一种语言，但我们最终沿用至今的 Lisp，其实源于他的一项纯理论研究——他当时只是想折腾出一种比图灵机（Turing Machine）更简洁好用的理论模型。

---

As McCarthy said later, Another way to show that Lisp was neater than Turing machines was to write a universal Lisp function and show that it is briefer and more comprehensible than the description of a universal Turing machine.

麦卡锡后来回忆道，若想证明 Lisp 比图灵机更干练，还有个法子：写一个通用的 Lisp 函数，然后你会发现，它比起通用图灵机（Universal Turing Machine）的定义不仅更显精炼，读起来也更易懂。

---

This was the Lisp function eval ..., which computes the value of a Lisp expression.... Writing eval required inventing a notation representing Lisp functions as Lisp data, and such a notation was devised for the purposes of the paper with no thought that it would be used to express Lisp programs in practice.

这就是 eval 函数，它负责计算 Lisp 表达式的值。在编写 eval 的过程中，必须构思一套能将 Lisp 函数转化为 Lisp 数据的表示法；而这套符号最初纯粹是为论文论述而设计的，当时谁也没想到，它后来竟会成为编写 Lisp 程序的实际标准。

---

What happened next was that, some time in late 1958, Steve Russell, one of McCarthy's grad students, looked at this definition of eval and realized that if he translated it into machine language, the result would be a Lisp interpreter.

随后发生了一段轶事：1958 年底，McCarthy 的学生 Steve Russell 在盯着 eval 的定义研究时，突然灵光一现——他意识到，只要把这段定义翻译成机器语言，就能折腾出世界上第一个 Lisp 解释器。

---

This was a big surprise at the time. Here is what McCarthy said about it later in an interview: Steve Russell said, look, why don't I program this eval ..., and I said to him, ho, ho, you're confusing theory with practice, this eval is intended for reading, not for computing. But he went ahead and did it. That is, he compiled the eval in my paper into [IBM] 704 machine code, fixing bugs, and then advertised this as a Lisp interpreter, which it certainly was. So at that point Lisp had essentially the form that it has today....

这在当时引起了不小的轰动。后来麦卡锡在采访中回忆道：史蒂夫·罗素提议说，嘿，不如我把这个 eval 写成程序吧？我当时还笑他：‘哈，你把理论和实践搞混了，这个 eval 只是为了方便理解写的，可不是为了跑计算。’但他没听，硬是把它做了出来。他把我论文里的 eval 编译成了 IBM 704 机器码，改掉了一些 bug，然后到处宣传这就是 Lisp 解释器——事实也的确如此。也就是从那一刻起，Lisp 基本定型成了我们今天所看到的模样。

---

Suddenly, in a matter of weeks I think, McCarthy found his theoretical exercise transformed into an actual programming language-- and a more powerful one than he had intended. So the short explanation of why this 1950s language is not obsolete is that it was not technology but math, and math doesn't get stale.   The right thing to compare Lisp to is not 1950s hardware, but, say, the Quicksort algorithm, which was discovered in 1960 and is still the fastest general-purpose sort.

仿佛就在转瞬的几周内，McCarthy 惊讶地发现他的理论演练竟蜕变成了一门真正的编程语言，其威力甚至远超他的初衷。要解释这门诞生于 50 年代的语言为何至今仍未落伍，最简单的理由便是：它并非某种易逝的工程技术，而是数学，而数学永不过时。与其拿 50 年代的陈旧硬件来类比 Lisp，不如把它比作 1960 年问世的 Quicksort（快速排序）算法——时至今日，它依然是最高效的通用排序方案。

---

There is one other language still surviving from the 1950s, Fortran, and it represents the opposite approach to language design.  Lisp was a piece of theory that unexpectedly got turned into a programming language.  Fortran was developed intentionally as a programming language, but what we would now consider a very low-level one.

在 20 世纪 50 年代诞生的语言中，Fortran 是另一位幸存者，它走的是一条截然不同的设计路线。如果说 Lisp 是无心插柳、由理论演变而成的编程语言，那么 Fortran 从一开始就是为编程而生的——尽管以现在的眼光来看，它还处于非常底层的阶段。

---

Fortran I , the language that was developed in 1956, was a very different animal from present-day Fortran.   Fortran I was pretty much assembly language with math.  In some ways it was less powerful than more recent assembly languages; there were no subroutines, for example, only branches.

诞生于 1956 年的 Fortran I，与我们今日所见的 Fortran 简直判若云泥。那时的它更像是套了一层数学外壳的汇编语言（Assembly Language）。在某些层面，它甚至比后来的汇编语言还要简陋——比如它连子程序（Subroutine）都没有，只能靠分支跳转来控制流程。

---

Present-day Fortran is now arguably closer to Lisp than to Fortran I. Lisp and Fortran were the trunks of two separate evolutionary trees, one rooted in math and one rooted in machine architecture. These two trees have been converging ever since.

时至今日，现代 Fortran 倒更像是 Lisp 的近亲，而非 Fortran I 的后代。回望最初，Lisp 与 Fortran 曾是两条截然不同的进化主干：一个扎根于数学抽象，一个植根于机器架构。而漫长岁月里，这两条路径始终在向彼此靠拢，殊途同归。

---

Lisp started out powerful, and over the next twenty years got fast.  So-called mainstream languages started out fast, and over the next forty years gradually got more powerful, until now the most advanced of them are fairly close to Lisp.

Lisp 天生强大，并在随后的二十年间补齐了速度的短板。而那些所谓的主流语言，起初空有速度，在耗费了四十年的光景追赶后才逐渐变得强悍，时至今日，其中的佼佼者才总算摸到了 Lisp 的门槛。

---

Close, but they are still missing a few things.... What Made Lisp Different When it was first developed, Lisp embodied nine new ideas.  Some of these we now take for granted, others are only seen in more advanced languages, and two are still unique to Lisp.  The nine ideas are, in order of their adoption by the mainstream, Conditionals.  A conditional is an if-then-else construct.  We take these for granted now, but Fortran I didn't have them. It had only a conditional goto closely based on the underlying machine instruction.

离终点尚有一步之遥，它们总归还缺点火候……
追根溯源，Lisp 的独特之处究竟在哪？诞生之初，Lisp 便蕴含了九种超前的思想。时至今日，其中一些已成业界常识，另一些则仍是高级语言的专属，甚至还有两项依然由 Lisp 独占。按主流技术接纳的时间线排列，排在首位的是：
条件表达式（Conditionals）。也就是我们熟悉的 if-then-else 结构。虽然现在看来这没什么大不了，但在 Fortran I 称霸的年代，这种结构并不存在——当时的程序员只能忍受那种直接对应底层机器指令的跳转语句（conditional goto）。

---

A function type. In Lisp, functions are a data type just like integers or strings. They have a literal representation, can be stored in variables, can be passed as arguments, and so on. Recursion.  Lisp was the first programming language to support it.

函数也是一种类型。在 Lisp 的世界里，函数与整数、字符串并无二致，皆为基本数据类型。它们拥有字面量（Literal）表达形式，既能存入变量，亦可作为参数传递。此外还有递归（Recursion）—— Lisp 正是史上首门支持递归的编程语言。

---

Dynamic typing.  In Lisp, all variables are effectively pointers. Values are what have types, not variables, and assigning or binding variables means copying pointers, not what they point to. Garbage-collection.

动态类型（Dynamic typing）。在 Lisp 的世界里，变量本质上都是指针。类型信息依附于“值”本身而非变量；因此，无论是赋值还是绑定变量，操作的只是指针的复制，而非底层数据的拷贝。此外，它还拥有垃圾回收（Garbage-collection）机制。

---

Programs composed of expressions.  Lisp programs are trees of expressions, each of which returns a value. This is in contrast to Fortran and most succeeding languages, which distinguish between expressions and statements.

在 Lisp 的世界里，程序是由表达式交织而成的树状结构，每一条表达式都会奏响回音，返回一个值。这与 Fortran 及后续的大多数语言截然不同——在那些语言中，表达式（Expressions）与语句（Statements）之间始终存在着一道泾渭分明的界限。

---

It was natural to have this distinction in Fortran I because you could not nest statements.  And so while you needed expressions for math to work, there was no point in making anything else return a value, because there could not be anything waiting for it.

这种设计在 Fortran I 时代顺理成章，毕竟当时还不支持语句嵌套。既然数学运算离不开表达式，那么除此之外的其他部分也就没必要返回值了——即便返回了，也没有后续环节能接得住。

---

This limitation went away with the arrival of block-structured languages, but by then it was too late. The distinction between expressions and statements was entrenched.  It spread from Fortran into Algol and then to both their descendants.

虽然块状结构语言（block-structured languages）的问世打破了这一局限，但遗憾的是，大势已去。表达式（expressions）与语句（statements）之间的那道鸿沟早已根深蒂固，不仅从 Fortran 延续到了 Algol，更深深烙印在后续衍生的各类编程语言之中。

---

A symbol type.  Symbols are effectively pointers to strings stored in a hash table.  So you can test equality by comparing a pointer, instead of comparing each character. A notation for code using trees of symbols and constants.

这是一种 Symbol（符号）类型。本质上，Symbol 是指向哈希表中字符串的指针，这让你在校验相等性时，只需比对指针地址，而无需逐个字符地费力比较。此外，它也代表了一种由 Symbol 与常量组成的树状结构，常用于代码的符号化表示。

---

The whole language there all the time.  There is no real distinction between read-time, compile-time, and runtime. You can compile or run code while reading, read or run code while compiling, and read or compile code at runtime.

这里的语言是一个浑然一体的整体。所谓的阅读时、编译时与运行时，其边界早已模糊。你大可以在阅读代码的当下随手编译运行，在编译的过程中回过头来阅读或执行，甚至在程序奔跑的运行时，依然能自如地读取并编译新的逻辑。

---

Running code at read-time lets users reprogram Lisp's syntax; running code at compile-time is the basis of macros; compiling at runtime is the basis of Lisp's use as an extension language in programs like Emacs; and reading at runtime enables programs to communicate using s-expressions, an idea recently reinvented as XML.

读取时的代码执行让用户得以重塑 Lisp 的语法；编译时的代码执行构筑了宏（macros）的基石；运行时的即时编译，让 Lisp 成为了 Emacs 等程序中不可或缺的扩展语言；而运行时的读取能力，则让程序间能通过 S-表达式（s-expressions）自由对话——这一天才构思，在多年后被冠以 XML 之名重新包装并推向世人。

---

When Lisp first appeared, these ideas were far removed from ordinary programming practice, which was dictated largely by the hardware available in the late 1950s. Over time, the default language, embodied in a succession of popular languages, has gradually evolved toward Lisp.  Ideas 1-5 are now widespread.

Lisp 诞生之初，它所蕴含的前瞻理念与主流编程实践格格不入，因为那时的编程方式很大程度上受限于 50 年代末的硬件水平。
然而随时间推移，主流编程语言在历经数代更迭后，竟殊途同归地向 Lisp 靠拢。
如今，那最初的五项核心思想已然成为了业界的普遍共识。

---

Number 6 is starting to appear in the mainstream. Python has a form of 7, though there doesn't seem to be any syntax for it. As for number 8, this may be the most interesting of the lot.  Ideas 8 and 9 only became part of Lisp by accident, because Steve Russell implemented something McCarthy had never intended to be implemented.

第六项特性正逐渐步入主流。Python 虽然也具备第七项特性的某种形式，却始终缺乏明确的语法支持。至于第八项，它或许是整篇中最引人入胜的。事实上，第八和第九个构思能融入 Lisp 纯属偶然——全因 Steve Russell 动手实现了一些 John McCarthy 压根没打算写进代码里的东西。

---

And yet these ideas turn out to be responsible for both Lisp's strange appearance and its most distinctive features.  Lisp looks strange not so much because it has a strange syntax as because it has no syntax; you express programs directly in the parse trees that get built behind the scenes when other languages are parsed, and these trees are made of lists, which are Lisp data structures.

然而事实证明，正是这些构思造就了 Lisp 独特的外观与灵魂。Lisp 之所以显得“异类”，倒不是因为语法诡异，而是因为它根本没有语法。编写 Lisp 程序时，你是在直接操作解析树（parse trees）——也就是其他语言在编译幕后生成的那些结构。这些树全由列表（lists）构成，而列表本身就是 Lisp 的核心数据结构。

---

Expressing the language in its own data structures turns out to be a very powerful feature. Ideas 8 and 9 together mean that you can write programs that write programs.  That may sound like a bizarre idea, but it's an everyday thing in Lisp.

事实证明，用语言自身的数据结构来表述该语言，是一项威力惊人的特性。当想法 8 与想法 9 产生交汇，便意味着你拥有了“编写程序来生成程序”的能力。这听起来或许有些不可思议，但在 Lisp 的世界里，这不过是家常便饭。

---

The most common way to do it is with something called a macro. The term "macro" does not mean in Lisp what it means in other languages. A Lisp macro can be anything from an abbreviation to a compiler for a new language.

实现这一目标最常用的手段是“宏”（macro）。不过，Lisp 里的宏与其他语言中的同名概念完全是两码事：它既可以只是一个小巧的缩写，也可以变身为一门新语言的编译器。

---

If you want to really understand Lisp, or just expand your programming horizons, I would learn more about macros. Macros (in the Lisp sense) are still, as far as I know, unique to Lisp. This is partly because in order to have macros you probably have to make your language look as strange as Lisp.  It may also be because if you do add that final increment of power, you can no longer claim to have invented a new language, but only a new dialect of Lisp.

若你想透彻领悟 Lisp，亦或单纯想拓宽编程眼界，我建议深入钻研一下宏（Macros）。就我所知，Lisp 意义上的宏至今仍是其独门绝技。究其原因，一方面是若要引入宏，你势必得把语言设计得像 Lisp 那般“怪异”；另一方面，一旦你赋予了语言这最后一阶威力，你就再难宣称自己发明了一门新语言——你所做的，不过是为 Lisp 增添了一种新方言罢。

---

I mention this mostly as a joke, but it is quite true. If you define a language that has car, cdr, cons, quote, cond, atom, eq, and a notation for functions expressed as lists, then you can build all the rest of Lisp out of it.  That is in fact the defining quality of Lisp: it was in order to make this so that McCarthy gave Lisp the shape it has.

说这话虽带点玩笑意味，但事实的确如此。只要你定义出 car、cdr、cons、quote、cond、atom 和 eq 这几个核心操作，再配上一套将函数表示为列表（list）的记法，剩下的整个 Lisp 世界便都能由此筑起。这正是 Lisp 最本质的特征：当年麦卡锡（McCarthy）之所以赋予 Lisp 这种形态，正是为了达成这一精妙的设计。

---

Where Languages Matter So suppose Lisp does represent a kind of limit that mainstream languages are approaching asymptotically-- does that mean you should actually use it to write software? How much do you lose by using a less powerful language?

语言的力量究竟何在？假设 Lisp 确实是主流语言都在趋之若鹜、无限逼近的那个终极形态——这是否意味着你应该转而投向它的怀抱来开发软件呢？如果退而求其次，选择一种威力稍逊的语言，你又会付出多大的代价？

---

Isn't it wiser, sometimes, not to be at the very edge of innovation? And isn't popularity to some extent its own justification?  Isn't the pointy-haired boss right, for example, to want to use a language for which he can easily hire programmers?

有时候，避开创新的风口浪尖反而是种智慧，不是吗？毕竟“流行”本身就是一种硬道理。就像漫画里那位“尖头发老板”（Pointy-haired boss），他坚持选择那种容易招到开发者的编程语言，谁又能说他错呢？

---

There are, of course, projects where the choice of programming language doesn't matter much.  As a rule, the more demanding the application, the more leverage you get from using a powerful language.  But plenty of projects are not demanding at all.

当然，在某些项目里，选哪种编程语言其实无伤大雅。通常来说，应用场景越是硬核，强大语言所能带来的优势（Leverage）就越显著。但说实话，大把的项目根本还没到需要拼语言性能的地步。

---

Most programming probably consists of writing little glue programs, and for little glue programs you can use any language that you're already familiar with and that has good libraries for whatever you need to do.  If you just need to feed data from one Windows app to another, sure, use Visual Basic.

其实大多数编程活计不过是写些简单的“胶水代码”。处理这类小活儿时，哪种语言顺手、哪种语言有现成的库（Library）支撑，用哪种就行。假如你只是想把数据从一个 Windows 应用捣腾到另一个里去，那尽管用 Visual Basic 好了。

---

You can write little glue programs in Lisp too (I use it as a desktop calculator), but the biggest win for languages like Lisp is at the other end of the spectrum, where you need to write sophisticated programs to solve hard problems in the face of fierce competition.

诚然，你可以用 Lisp 随手写些小程序（我就常把它当桌面计算器使），但这类语言真正的杀手锏其实是在天平的另一端：当你身处激烈的竞争，必须通过构建精密复杂的程序来攻克硬核难题时，Lisp 才会显现出它的统治力。

---

A good example is the airline fare search program that ITA Software licenses to Orbitz.  These guys entered a market already dominated by two big, entrenched competitors, Travelocity and Expedia, and seem to have just humiliated them technologically.

ITA Software 授权给 Orbitz 的航旅搜索程序就是个绝佳的案例。这群家伙闯入了一个由 Travelocity 和 Expedia 这两家老牌巨头割据的市场，并用技术实力把对手按在地上摩擦，让他们颜面扫地。

---

The core of ITA's application is a 200,000 line Common Lisp program that searches many orders of magnitude more possibilities than their competitors, who apparently are still using mainframe-era programming techniques.

ITA 的核心应用由一段 20 万行的 Common Lisp 程序驱动。相比那些仍守着“大型机时代”技术不放的竞争对手，它的搜索效率实现了跨数量级的飞跃，能从浩如烟海的可能性中挖掘最优解。

---

(Though ITA is also in a sense using a mainframe-era programming language.) I have never seen any of ITA's code, but according to one of their top hackers they use a lot of macros, and I am not surprised to hear it.

(虽说 ITA 在某种程度上用的也是大型机时代的语言。) 我本人没机会见识他们的代码，但听他们的一位技术大牛说，内部大量使用了宏，这倒也在我意料之中。

---

Centripetal Forces I'm not saying there is no cost to using uncommon technologies.  The pointy-haired boss is not completely mistaken to worry about this.  But because he doesn't understand the risks, he tends to magnify them.

向心力。我并非在鼓吹冷门技术毫无成本，那些“平头老板”们的顾虑也并非全无道理。然而，正因为他们对技术风险缺乏本质的理解，往往会陷入盲目的担忧，进而将问题过度放大。

---

I can think of three problems that could arise from using less common languages.  Your programs might not work well with programs written in other languages.  You might have fewer libraries at your disposal.  And you might have trouble hiring programmers.

在我看来，选择小众语言可能会带来三重挑战。首先是生态兼容性，你的程序可能难以与其他语言编写的系统无缝衔接；其次是资源匮乏，可供调用的库（Libraries）寥寥无几；最后是人才困境，想要招到合适的开发者并非易事。

---

How much of a problem is each of these?  The importance of the first varies depending on whether you have control over the whole system.  If you're writing software that has to run on a remote user's machine on top of a buggy, closed operating system (I mention no names), there may be advantages to writing your application in the same language as the OS.

这些问题的棘手程度究竟如何？第一个问题的分量，很大程度上取决于你对系统掌握了多少话语权。假如你开发的软件必须运行在用户那台装有闭源、且 Bug 频出的操作系统（具体是谁我就不点名了）的远程电脑上，那么顺着系统的性子，用它的原生语言来写程序，反倒成了一种优势。

---

But if you control the whole system and have the source code of all the parts, as ITA presumably does, you can use whatever languages you want.  If any incompatibility arises, you can fix it yourself. In server-based applications you can get away with using the most advanced technologies, and I think this is the main cause of what Jonathan Erickson calls the " programming language renaissance ."  This is why we even hear about new languages like Perl and Python.  We're not hearing about these languages because people are using them to write Windows apps, but because people are using them on servers.  And as software shifts off the desktop and onto servers (a future even Microsoft seems resigned to), there will be less and less pressure to use middle-of-the-road technologies.

但如果你像 ITA 那样掌控着整个系统的底层架构并握有全部源码，你便能随心所欲地选择编程语言。即便遇到兼容性故障，你大可亲手修复。在服务端应用领域，开发者得以摆脱束缚，大胆采用最前沿的技术，这正是 Jonathan Erickson 所说的“编程语言复兴”的核心诱因。Perl 和 Python 之所以能声名鹊起，并非因为它们被用来开发 Windows 桌面软件，而是因为它们在服务端大放异彩。随着软件重心从桌面端向服务端迁移（这一趋势连 Microsoft 似乎也已默认），开发者被迫选用那些平庸、保守技术的压力正日渐消减。

---

As for libraries, their importance also depends on the application.  For less demanding problems, the availability of libraries can outweigh the intrinsic power of the language.  Where is the breakeven point?  Hard to say exactly, but wherever it is, it is short of anything you'd be likely to call an application.  If a company considers itself to be in the software business, and they're writing an application that will be one of their products, then it will probably involve several hackers and take at least six months to write.  In a project of that size, powerful languages probably start to outweigh the convenience of pre-existing libraries.

谈到类库，其重要性往往视应用场景而定。面对简单的需求，类库的丰富程度或许比编程语言本身的性能更关键。那么，两者的平衡点究竟在哪？虽难以精确量化，但可以肯定的是，只要能被称作“应用程序”的项目，其复杂度都会越过这个平衡点。如果一家公司深耕软件行业，正开发一款核心产品，往往需要数名顶尖开发者（hackers）历时半年以上。在如此规模的项目中，强大语言所带来的开发优势，便会逐渐压倒现成类库提供的便利。

---

The third worry of the pointy-haired boss, the difficulty of hiring programmers, I think is a red herring.   How many hackers do you need to hire, after all?  Surely by now we all know that software is best developed by teams of less than ten people.   And you shouldn't have trouble hiring hackers on that scale for any language anyone has ever heard of.  If you can't find ten Lisp hackers, then your company is probably based in the wrong city for developing software.

至于那些平头老板们的第三个心病——招不到程序员——我觉得纯属伪命题。说到底，你真的需要招那么多人吗？事到如今大家都该明白，软件开发的最佳规模就是十人以内的精干团队。只要是叫得出名号的编程语言，想招齐这个规模的人手绝非难事。如果你连十个 Lisp 黑客（hackers）都凑不齐，那恐怕不是人才的问题，而是你的公司根本选错了地方。

---

In fact, choosing a more powerful language probably decreases the size of the team you need, because (a) if you use a more powerful language you probably won't need as many hackers, and (b) hackers who work in more advanced languages are likely to be smarter.

其实，选用更强大的编程语言往往能精简团队规模。一方面，生产力更高的工具意味着你不再需要堆砌人力；另一方面，那些钟情于尖端语言的黑客（hackers）通常也更出类拔萃。

---

I'm not saying that you won't get a lot of pressure to use what are perceived as "standard" technologies.  At Viaweb (now Yahoo Store), we raised some eyebrows among VCs and potential acquirers by using Lisp.  But we also raised eyebrows by using generic Intel boxes as servers instead of "industrial strength" servers like Suns, for using a then-obscure open-source Unix variant called FreeBSD instead of a real commercial OS like Windows NT, for ignoring a supposed e-commerce standard called SET that no one now even remembers, and so on.

我并不是说你不会面临随大流、使用所谓“标准”技术的压力。当年在 Viaweb（即现在的 Yahoo Store），我们坚持使用 Lisp 语言，这确实让不少 VC 和潜在买家感到侧目。但让他们大跌眼镜的事情还多着呢：比如我们用普通的 Intel 机器当服务器，而不是 Sun 那种“工业级”硬件；我们选了当时还名不见经传的开源系统 FreeBSD，而不是像 Windows NT 这种正儿八经的商业 OS；我们甚至直接无视了当时被捧上天、如今却无人问津的 SET 电商标准。总之，我们总是显得那么不合群。

---

You can't let the suits make technical decisions for you. Did it alarm some potential acquirers that we used Lisp?  Some, slightly, but if we hadn't used Lisp, we wouldn't have been able to write the software that made them want to buy us.

技术决策绝不能任由那些外行的“西装大佬”指手画脚。当年我们用 Lisp 开发是否吓跑过潜在买家？确实有那么一点，但换个角度想：如果不靠 Lisp，我们根本写不出能让他们动了收购念头的惊艳产品。

---

What seemed like an anomaly to them was in fact cause and effect. If you start a startup, don't design your product to please VCs or potential acquirers. Design your product to please the users. If you win the users, everything else will follow.  And if you don't, no one will care how comfortingly orthodox your technology choices were.

那些在旁人眼里的“异类”表现，其实不过是水到渠成的因果。当你决定创办一家 startup（初创公司）时，千万别为了迎合 VCs（风险投资人）或潜在买家的口味去打磨产品。你的产品应该只为取悦用户而生。只要赢得了用户，剩下的一切都会顺理成章；可一旦失去了用户，即便你的技术选型再怎么稳健正统，也没人会在意。

---

The Cost of Being Average How much do you lose by using a less powerful language? There is actually some data out there about that. The most convenient measure of power is probably code size . The point of high-level languages is to give you bigger abstractions-- bigger bricks, as it were, so you don't need as many to build a wall of a given size.

甘于平庸的代价：选用生产力低下的编程语言，究竟会让你亏多少？针对这个问题，其实早有数据可考。衡量一种语言“威力”最直观的指标，或许就是代码规模（Code Size）。高级语言的本质是提供更强大的抽象能力——好比给了你尺寸更大的砖块，这样在砌成同等规模的墙面时，你就不必费力搬运那么多零碎的小砖头了。

---

So the more powerful the language, the shorter the program (not simply in characters, of course, but in distinct elements). How does a more powerful language enable you to write shorter programs?  One technique you can use, if the language will let you, is something called bottom-up programming .  Instead of simply writing your application in the base language, you build on top of the base language a language for writing programs like yours, then write your program in it. The combined code can be much shorter than if you had written your whole program in the base language-- indeed, this is how most compression algorithms work.

编程语言越是强大，写出来的程序就越精练（这种短不仅体现在字符数上，更在于代码逻辑的紧凑）。那么，强大的语言究竟是如何帮我们“缩减”代码的？秘诀在于一种被称为“自底向上编程”（bottom-up programming）的技艺。与其直接用基础语言硬啃业务逻辑，不如先在它之上搭建出一套契合特定需求的“小语言”，再用这套语言来写程序。这种层层递进的方式，能让最终的代码量远少于全程使用基础语言——说起来，这其实和大多数压缩算法的原理如出一辙。

---

A bottom-up program should be easier to modify as well, because in many cases the language layer won't have to change at all. Code size is important, because the time it takes to write a program depends mostly on its length.

自底向上（Bottom-up）的编程方式往往更易于维护，因为在多数场景下，底层的语言层无需任何变动。此外，代码规模至关重要，毕竟编写程序所需的时间成本，很大程度上取决于其篇幅的长短。

---

If your program would be three times as long in another language, it will take three times as long to write-- and you can't get around this by hiring more people, because beyond a certain size new hires are actually a net lose.

如果你的程序换成另一种语言写篇幅会拉长三倍，那么开发周期也必然随之翻倍。这种效率鸿沟是无法靠堆人手来填补的，因为一旦团队超过特定规模，新进的人员非但不能产出，反而会拖累整体进度。

---

Fred Brooks described this phenomenon in his famous book The Mythical Man-Month, and everything I've seen has tended to confirm what he said. So how much shorter are your programs if you write them in Lisp?  Most of the numbers I've heard for Lisp versus C, for example, have been around 7-10x.

Fred Brooks 在其经典名著《人月神话》(The Mythical Man-Month) 中曾透彻地剖析过这一现象，而我后来的所有见闻也都在印证他的观点。那么，改用 Lisp 编写程序到底能精简多少代码量？以 Lisp 对标 C 语言为例，我听到最普遍的说法是，代码量通常能缩减到原来的七分之一甚至十分之一。

---

But a recent article about ITA in New Architect magazine said that "one line of Lisp can replace 20 lines of C," and since this article was full of quotes from ITA's president, I assume they got this number from ITA.  If so then we can put some faith in it; ITA's software includes a lot of C and  C++ as well as Lisp, so they are speaking from experience.

最近《New Architect》杂志在报道 ITA 公司时提到，“一行 Lisp 代码能顶 20 行 C 代码”。考虑到文中大量引用了 ITA 总裁的原话，我想这个数字多半出自他们自家之口。果真如此的话，那这个结论就相当可信了——毕竟 ITA 的软件系统里同时跑着大量的 C、C++ 和 Lisp，他们这话是实打实的经验之谈。

---

My guess is that these multiples aren't even constant. I think they increase when you face harder problems and also when you have smarter programmers.  A really good hacker can squeeze more out of better tools.

我推测，这些效能倍率并非一成不变。当你挑战更棘手的难题，或是团队中坐拥更顶尖的开发者时，这种差距会进一步拉大。真正的顶尖高手（Hacker），总能让精良的工具爆发更强的威力。

---

As one data point on the curve, at any rate, if you were to compete with ITA and chose to write your software in C, they would be able to develop software twenty times faster than you. If you spent a year on a new feature, they'd be able to duplicate it in less than three weeks.  Whereas if they spent just three months developing something new, it would be five years before you had it too.

这至少能反映出某种趋势：如果你选择用 C 语言去挑战 ITA，他们的开发效率会比你高出二十倍。当你呕心沥血一年才磨出一个新功能，他们不到三周就能复刻上线；而一旦他们花三个月做出了什么创新，你恐怕得追赶五年才能望其项背。

---

And you know what?  That's the best-case scenario. When you talk about code-size ratios, you're implicitly assuming that you can actually write the program in the weaker language. But in fact there are limits on what programmers can do.

可你知道吗？这还只是最理想的情况。当我们讨论代码规模比例（code-size ratios）时，往往默认了一个前提：即你确实能用那些表达力较弱的语言写出程序。但现实是，人的精力与能力终究是有极限的。

---

If you're trying to solve a hard problem with a language that's too low-level, you reach a point where there is just too much to keep in your head at once. So when I say it would take ITA's imaginary competitor five years to duplicate something ITA could write in Lisp in three months, I mean five years if nothing goes wrong.  In fact, the way things work in most companies, any development project that would take five years is likely never to get finished at all.

当你试图用过于底层的语言去攻克难题时，早晚会力不从心，因为大脑根本装不下那么多琐碎的细节。所以，当我断言那些假想敌得花上五年，才能赶上 ITA 用 Lisp 语言三个月撸出来的成果时，我指的还是万事顺遂的情况。可现实是，在大多数公司的体制下，一个耗时五年的开发项目极大概率会半路夭折，根本见不到天日。

---

I admit this is an extreme case.  ITA's hackers seem to be unusually smart, and C is a pretty low-level language. But in a competitive market, even a differential of two or three to one would be enough to guarantee that you'd always be behind.

我承认这只是个极端特例。毕竟 ITA 的那帮黑客（hackers）确实聪明得罕见，而 C 语言又实在太底层了。但在刺刀见红的市场竞争中，哪怕只是两三倍的效能差距，也足以让你永无翻身之日。

---

A Recipe This is the kind of possibility that the pointy-haired boss doesn't even want to think about.  And so most of them don't. Because, you know, when it comes down to it, the pointy-haired boss doesn't mind if his company gets their ass kicked, so long as no one can prove it's his fault.

成功的秘诀。这种可能性是那些只会瞎指挥的“尖头发老板”压根儿不敢面对的。所以他们大多选择视而不见。毕竟说到底，只要没人能把责任推到他头上，就算公司输个精光，这种老板也并不在乎。


---

The safest plan for him personally is to stick close to the center of the herd. Within large organizations, the phrase used to describe this approach is "industry best practice." Its purpose is to shield the pointy-haired boss from responsibility: if he chooses something that is "industry best practice," and the company loses, he can't be blamed.  He didn't choose, the industry did.

从个人前途出发，最保险的策略莫过于随大流，躲在羊群深处。在那些大厂里，这种处世哲学被冠以“行业最佳实践”的美名。其精妙之处在于能为平庸的高管们提供完美的挡箭牌：只要选的是所谓的主流方案，哪怕最后搞砸了，也没人能怪罪到他头上。毕竟，这哪是个人的选择？这分明是行业的共识。

---

I believe this term was originally used to describe accounting methods and so on.  What it means, roughly, is don't do anything weird. And in accounting that's probably a good idea.  The terms "cutting-edge" and "accounting" do not sound good together.  But when you import this criterion into decisions about technology, you start to get the wrong answers.

我记得这个词起初是会计领域的行话，大意是“循规蹈矩，别搞花样”。在财务审计里，这当然是金科玉律，毕竟谁也不希望“会计学”和“尖端技术”扯上关系。可一旦你把这套逻辑生搬硬套到技术决策上，往往就会南辕北辙了。

---

Technology often should be cutting-edge.  In programming languages, as Erann Gat has pointed out, what "industry best practice"  actually gets you is not the best, but merely the average.  When a decision causes you to develop software at a fraction of the rate of more aggressive competitors, "best practice" is a misnomer.

技术理应追求前沿。但在编程语言领域，正如 Erann Gat 所言，所谓的“行业最佳实践 (industry best practice)”换来的往往并非卓越，而仅仅是平庸。如果一项决策让你的开发效率远逊于那些敢为人先的竞争对手，那么将其冠以“最佳实践”之名，实则名不副实。

---

So here we have two pieces of information that I think are very valuable.  In fact, I know it from my own experience. Number 1, languages vary in power.  Number 2, most managers deliberately ignore this.  Between them, these two facts are literally a recipe for making money.  ITA is an example of this recipe in action.

通过这些观察，我总结出了两条极具价值的信息，这也是我从亲身经历中悟出的真理：其一，不同编程语言的效能天差地别；其二，大多数管理者对此视而不见。而这两点之间存在的认知差，恰恰就是教科书级的财富密码。ITA 公司的成功，便是这一逻辑的绝佳证明。

---

If you want to win in a software business, just take on the hardest problem you can find, use the most powerful language you can get, and wait for your competitors' pointy-haired bosses to revert to the mean.

想在软件圈子里脱颖而出？法门其实很简单：去死磕你能找到的最硬核的技术挑战，用上你能搞定的最犀利的编程语言，然后气定神闲地等着竞争对手那些外行的“尖头老板”们带队滑向平庸。

---

Appendix: Power As an illustration of what I mean about the relative power of programming languages, consider the following problem. We want to write a function that generates accumulators-- a function that takes a number n, and returns a function that takes another number i and returns n incremented by i.

附录：语言的权能
为了直观展示我所说的编程语言“力量”对比，不妨看看这个例子。我们来写一个累加器生成器：这个函数（Function）接受一个初始值 n，并返回另一个函数；而返回的这个函数则接受增量 i，执行加法后返回 n 的最新值。

---

(That's incremented by , not plus.  An accumulator has to accumulate.) In Common Lisp this would be (defun foo (n) (lambda (i) (incf n i))) and in Perl 5, sub foo { my ($n) = @_; sub {$n += shift} } which has more elements than the Lisp version because you have to extract parameters manually in Perl.

（这里用的是递增操作，而非简单的加法。毕竟，累加器总得名副其实地去“累加”。）用 Common Lisp 表达起来是 (defun foo (n) (lambda (i) (incf n i)))；换作 Perl 5，则写成 sub foo { my ($n) = @_; sub {$n += shift} }。Perl 的版本显得稍微繁琐些，因为它需要你手动去提取参数。

---

In Smalltalk the code is slightly longer than in Lisp foo: n |s| s := n. ^[:i| s := s+i. ] because although in general lexical variables work, you can't do an assignment to a parameter, so you have to create a new variable s.

在 Smalltalk 里写这段代码要比 Lisp 略长一点：foo: n |s| s := n. ^[:i| s := s+i. ]。这是因为尽管 Smalltalk 支持词法作用域（Lexical Variables），但它不允许直接修改参数的值，所以你不得不额外定义一个变量 s 来中转。

---

In Javascript the example is, again, slightly longer, because Javascript retains the distinction between statements and expressions, so you need explicit return statements to return values: function foo(n) { return function (i) { return n += i } } (To be fair, Perl also retains this distinction, but deals with it in typical Perl fashion by letting you omit return s.) If you try to translate the Lisp/Perl/Smalltalk/Javascript code into Python you run into some limitations.  Because Python doesn't fully support lexical variables, you have to create a data structure to hold the value of n.

换成 Javascript，代码又长了那么一点。这是因为 Javascript 依然区分语句（statements）与表达式（expressions），你得老老实实写上 return 才能返回值：function foo(n) { return function (i) { return n += i } }。（平心而论，Perl 也存在这种区分，但它用一种很“Perl”的方式解决了——允许你直接省略 return。）如果你试着把这段逻辑从 Lisp、Perl 或 Smalltalk 搬到 Python 上，就会碰钉子。由于 Python 对词法变量（lexical variables）的支持不够彻底，你不得不专门弄个数据结构来存放 n 的值。

---

And although Python does have a function data type, there is no literal representation for one (unless the body is only a single expression) so you need to create a named function to return.  This is what you end up with: def foo(n): s = [n] def bar(i): s[0] += i return s[0] return bar Python users might legitimately ask why they can't just write def foo(n): return lambda i: return n += i or even def foo(n): lambda i: n += i and my guess is that they probably will, one day.

尽管 Python 确实支持函数类型，但除了仅含单条表达式的简单情况外，它并不提供函数的字面量写法（Literal Representation），这迫使你必须先定义一个具名函数再将其返回。于是你只能写成这样：def foo(n): s = [n] def bar(i): s[0] += i return s[0] return bar。开发者们难免会嘀咕，为什么不能直接用 lambda 闭包写成 return n += i 这种形式？我猜想，或许在未来的某一天，这种愿望终会成真。

---

(But if they don't want to wait for Python to evolve the rest of the way into Lisp, they could always just...) In OO languages, you can, to a limited extent, simulate a closure (a function that refers to variables defined in enclosing scopes) by defining a class with one method and a field to replace each variable from an enclosing scope.  This makes the programmer do the kind of code analysis that would be done by the compiler in a language with full support for lexical scope, and it won't work if more than one function refers to the same variable, but it is enough in simple cases like this.

(要是等不及 Python 彻底进化成 Lisp，开发者们其实还有个老办法……) 在面向对象语言里，我们能在有限范围内模拟出闭包（Closure，指那些能访问外层作用域变量的函数）：只需定义一个类，给它配上一个方法，再把那些外层变量统统转换成类的字段。这种做法本质上是让程序员代替编译器，去手动完成词法作用域（Lexical Scope）的代码分析。虽然一旦涉及多个函数共享同一变量时就会露馅，但在处理这类简单场景时倒也够用了。

---

Python experts seem to agree that this is the preferred way to solve the problem in Python, writing either def foo(n): class acc: def __init__(self, s): self.s = s def inc(self, i): self.s += i return self.s return acc(n).inc or class foo: def __init__(self, n): self.n = n def __call__(self, i): self.n += i return self.n I include these because I wouldn't want Python advocates to say I was misrepresenting the language, but both seem to me more complex than the first version.  You're doing the same thing, setting up a separate place to hold the accumulator; it's just a field in an object instead of the head of a list.

不少 Python 大牛都觉得，这才是 Python 处理该问题的“标准姿势”：要么定义一个内部类来管理状态，要么干脆把类直接当作函数（__call__）来使。我把这些写法贴出来，省得那些 Python 忠实粉丝说我成心黑这门语言。不过在我眼里，这两种法子都比最初的版本绕弯子。说到底，你干的事情没变，都是专门找个地方把累加器变量存起来，只不过是从列表（list）的头部挪到了某个对象的字段里罢了。

---

And the use of these special, reserved field names, especially __call__ , seems a bit of a hack. In the rivalry between Perl and Python, the claim of the Python hackers seems to be that that Python is a more elegant alternative to Perl, but what this case shows is that power is the ultimate elegance: the Perl program is simpler (has fewer elements), even if the syntax is a bit uglier.

动用像 __call__ 这种特殊的保留字段名，总让人觉得是在走捷径。在 Perl 与 Python 的博弈中，Python 拥趸常标榜其优雅，以此作为 Perl 的替代方案；但这个例子却道出了真相：力量才是硬道理，才是终极的优雅。即便 Perl 的语法略显粗糙，但它结构更精简、元素更少，反而胜出一筹。

---

How about other languages? In the other languages mentioned in this talk-- Fortran, C, C++, Java, and Visual Basic-- it is not clear whether you can actually solve this problem. Ken Anderson says that the following code is about as close as you can get in Java: public interface Inttoint { public int call(int i); } public static Inttoint foo(final int n) { return new Inttoint() { int s = n; public int call(int i) { s = s + i; return s; }}; } This falls short of the spec because it only works for integers.  After many email exchanges with Java hackers, I would say that writing a properly polymorphic version that behaves like the preceding examples is somewhere between damned awkward and impossible.  If anyone wants to write one I'd be very curious to see it, but I personally have timed out.

那么，换成其他语言又会怎样？在本次讲座提到的 Fortran、C、C++、Java 和 Visual Basic 里，能不能搞定这个问题还真不好说。Ken Anderson 曾提到，Java 能做到的极限大概也就如下面这段代码所示：public interface Inttoint { public int call(int i); } public static Inttoint foo(final int n) { return new Inttoint() { int s = n; public int call(int i) { s = s + i; return s; }}; } 但这显然没达标，因为它只能处理整数。在和一帮 Java 大牛（Hackers）反复邮件切磋后，我的结论是：想写出一个像前面那些例子一样支持多态（Polymorphic）的版本，即便不是完全不可能，也得费劲到让人抓狂。如果哪位高手能写得出来，我倒真想开开眼界，反正我个人是耗不起这功夫，先撤了。

---

It's not literally true that you can't solve this problem in other languages, of course.  The fact that all these languages are Turing-equivalent means that, strictly speaking, you can write any program in any of them.  So how would you do it?  In the limit case, by writing a Lisp interpreter in the less powerful language.

当然，说其他语言搞不定这个问题，倒也不是真的绝对。毕竟这些语言在“图灵等价”层面是互通的，严谨点说，任何程序都能用其中任何一种语言写出来。可真要这么做，该如何下手？在最极端的情况下，你恐怕得在那个功能简陋的语言里，先手搓一个 Lisp 解释器出来。

---

That sounds like a joke, but it happens so often to varying degrees in large programming projects that there is a name for the phenomenon, Greenspun's Tenth Rule: Any sufficiently complicated C or Fortran program contains an ad hoc informally-specified bug-ridden slow implementation of half of Common Lisp.

这听起来像是在开玩笑，但在大型编程项目中，这种现象却屡见不鲜，甚至还有一个专门的称呼——格林斯潘第十定律（Greenspun's Tenth Rule）：任何足够复杂的 C 或 Fortran 程序，最终都会包含一套既粗糙又低效的半成品实现，而其本质不过是某个非正式、且漏洞百出的 Common Lisp 副本。

---

If you try to solve a hard problem, the question is not whether you will use a powerful enough language, but whether you will (a) use a powerful language, (b) write a de facto interpreter for one, or (c) yourself become a human compiler for one.

当你面对棘手的难题时，真正的抉择不在于工具是否趁手，而在于你打算如何应对：是直接驾驭一种强大的语言，还是被迫去为它手写一个等效的解释器（interpreter），抑或是让自己沦为这种语言的人肉编译器（compiler）。

---

We see this already begining to happen in the Python example, where we are in effect simulating the code that a compiler would generate to implement a lexical variable. This practice is not only common, but institutionalized.  For example, in the OO world you hear a good deal about "patterns".

这种迹象在 Python 的例子中已初见端倪：我们本质上是在手动模拟编译器实现词法变量（lexical variable）时的底层逻辑。这种做法不仅司空见惯，甚至演变成了一套成体系的准则。比如在面向对象（OO）领域，大家耳熟能详的“设计模式”（patterns）大抵便是如此。

---

I wonder if these patterns are not sometimes evidence of case (c), the human compiler, at work.  When I see patterns in my programs, I consider it a sign of trouble.  The shape of a program should reflect only the problem it needs to solve.

我有时在想，这些模式是否恰恰证明了“人力编译器 (human compiler)”正在介入。每当我在程序中发现某种套路或模式，我总觉得那是出问题的征兆。毕竟，代码的形态理应只取决于它所要解决的问题。

---

Any other regularity in the code is a sign, to me at least, that I'm using abstractions that aren't powerful enough-- often that I'm generating by hand the expansions of some macro that I need to write.

在我看来，代码中出现的任何规律性重复都是一种信号，提醒我当前的抽象手段还不够有力——这通常意味着我正在笨拙地手动推演，而这些本该是由我写个宏（macro）就能自动完成的代码展开。

---

Notes The IBM 704 CPU was about the size of a refrigerator, but a lot heavier.  The CPU weighed 3150 pounds, and the 4K of RAM was in a separate box weighing another 4000 pounds.  The Sub-Zero 690, one of the largest household refrigerators, weighs 656 pounds.

补充一点背景：IBM 704 的 CPU 块头和冰箱差不多，分量却沉得多。单是 CPU 就有 3150 磅重，而那区区 4K 的内存（RAM）还得装在另一个 4000 磅重的巨型机箱里。要知道，即便像 Sub-Zero 690 这种顶级的大尺寸家用冰箱，重量也不过 656 磅。

---

Steve Russell also wrote the first (digital) computer game, Spacewar, in 1962. If you want to trick a pointy-haired boss into letting you write software in Lisp, you could try telling him it's XML. Here is the accumulator generator in other Lisp dialects: Scheme: (define (foo n) (lambda (i) (set! n (+ n i)) n)) Goo:    (df foo (n) (op incf n _))) Arc:    (def foo (n) [++ n _]) Erann Gat's sad tale about "industry best practice" at JPL inspired me to address this generally misapplied phrase.

1962 年，Steve Russell 还亲手写出了世界上第一款数字计算机游戏——《Spacewar》。如果你正发愁怎么哄骗那个外行的“尖头发”老板让你用 Lisp 写代码，不妨撒个小谎，告诉他那是 XML。以下是累加器生成器在其他 Lisp 方言里的写法：Scheme 版是 (define (foo n) (lambda (i) (set! n (+ n i)) n))；Goo 版是 (df foo (n) (op incf n _)))；Arc 版则是 (def foo (n) [++ n _])。读过 Erann Gat 在 JPL（喷气推进实验室）关于所谓“行业最佳实践”的伤感往事后，我决定聊聊这个常被滥用的词。

---

Peter Norvig found that 16 of the 23 patterns in Design Patterns were " invisible or simpler " in Lisp. Thanks to the many people who answered my questions about various languages and/or read drafts of this, including Ken Anderson, Trevor Blackwell, Erann Gat, Dan Giffin, Sarah Harlin, Jeremy Hylton, Robert Morris, Peter Norvig, Guy Steele, and Anton van Straaten.

Peter Norvig 曾指出，在《设计模式》(Design Patterns) 提及的 23 种模式中，有 16 种在 Lisp 语言里要么消失了，要么变得极其简单。在此，我要由衷感谢为我解答各类语言疑问或审阅草稿的朋友们，他们是：Ken Anderson、Trevor Blackwell、Erann Gat、Dan Giffin、Sarah Harlin、Jeremy Hylton、Robert Morris、Peter Norvig、Guy Steele 以及 Anton van Straaten。

---

They bear no blame for any opinions expressed. Related: Many people have responded to this talk, so I have set up an additional page to deal with the issues they have raised: Re: Revenge of the Nerds .

文中所述观点均由我个人负责，与他们无关。另外，由于这场演讲引发了广泛讨论，我专门开辟了一个页面来回应大家的反馈，详见：Re: Revenge of the Nerds（《黑客与画家》/《书呆子的复仇》）。

---

It also set off an extensive and often useful discussion on the LL1 mailing list.  See particularly the mail by Anton van Straaten on semantic compression. Some of the mail on LL1 led me to try to go deeper into the subject of language power in Succinctness is Power .

这场风波还在 LL1 邮件列表里激起了一场旷日持久且颇具启发性的讨论。Anton van Straaten 关于“语义压缩”的那封邮件尤其值得一读。正是 LL1 上的这些交流，促使我在《简洁即力量》一文中，试着对语言的表达能力进行更深层次的剖析。

---

A larger set of canonical implementations of the accumulator generator benchmark are collected together on their own page. Japanese Translation , Spanish Translation , Chinese Translation You'll find this essay and 14 others in Hackers & Painters .

我将更多关于累加器生成器（accumulator generator）基准测试的标准实现汇总到了一个专门的页面。此处另有日语、西班牙语和中文译本供参考。此外，本文连同另外 14 篇文章均已收录在我的《黑客与画家》（Hackers & Painters）一书里。

---
