---
title: "The Hundred-Year Language"
title_zh: "百年语言"
slug: hundred
date: "April 2003"
url: https://www.paulgraham.com/hundred.html
---

# The Hundred-Year Language
## 百年语言

(This essay is derived from a keynote talk at PyCon 2003.) It's hard to predict what life will be like in a hundred years.  There are only a few things we can say with certainty.  We know that everyone will drive flying cars, that zoning laws will be relaxed to allow buildings hundreds of stories tall, that it will be dark most of the time, and that women will all be trained in the martial arts.

（本文由 2003 年 PyCon 的一场主题演讲整理而成。）想要预知百年后的生活并非易事，唯有寥寥数事我们可以笃定。到那时，飞行汽车将无处不在，城市规划法规也会松绑，任由摩天大楼直插云霄；世界大半时间笼罩在暗色之中，而女性则个个身手不凡，精通格斗之术。

---

Here I want to zoom in on one detail of this picture.  What kind of programming language will they use to write the software controlling those flying cars? This is worth thinking about not so much because we'll actually get to use these languages as because, if we're lucky, we'll use languages on the path from this point to that.

我想把镜头拉近，聚焦在这幅图景的一个细节上：未来的工程师会用哪种编程语言，去编写驱动那些飞行汽车的软件？思考这个问题很有意义，倒不是说我们真能活到亲手使用那些语言的那天，而是因为如果我们足够幸运，现在所使用的语言，正处于通往那个未来的演进之路上。

---

I think that, like species, languages will form evolutionary trees, with dead-ends branching off all over.  We can see this happening already. Cobol, for all its sometime popularity, does not seem to have any intellectual descendants.  It is an evolutionary dead-end-- a Neanderthal language.

在我看来，编程语言正如生物物种，在演化之树上不断抽枝发芽，其间也布满了无路可走的死胡同。这种现象在当下已初见端倪。Cobol 虽也曾红极一时，却未能留下任何思想层面的血脉。它在进化途中步入了绝境，正如语言界中的尼安德特人（Neanderthal）。

---

I predict a similar fate for Java.  People sometimes send me mail saying, "How can you say that Java won't turn out to be a successful language?  It's already a successful language."  And I admit that it is, if you measure success by shelf space taken up by books on it (particularly individual books on it), or by the number of undergrads who believe they have to learn it to get a job.  When I say Java won't turn out to be a successful language, I mean something more specific:  that Java will turn out to be an evolutionary dead-end, like Cobol.

我预见 Java 也会重蹈覆辙。常有人写信质问：“你怎么能说 Java 不算一门成功的语言？它明明已经功成名就了。”我承认，如果成功的标准是书架上相关技术书籍的厚度，或是多少本科生为了饭碗而不得不卷入其中，那它确实成功了。但我所说的“不成功”有着更深层的含义：Java 终将成为编程史上的一个进化死胡同，重演 Cobol 的宿命。

---

This is just a guess.  I may be wrong.  My point here is not to dis Java, but to raise the issue of evolutionary trees and get people asking, where on the tree is language X? The reason to ask this question isn't just so that our ghosts can say, in a hundred years, I told you so.  It's because staying close to the main branches is a useful heuristic for finding languages that will be good to program in now.

这仅仅是我的一家之言，未必准确。我此番并非针对 Java，而是想借此引出演化树（evolutionary trees）的概念，让大家去思考：某种特定的语言究竟处于这棵树的什么位置？我们探究这个问题，并非为了百年后能以先知自居，而是因为“紧跟主干”本就是一套实用的方法论，能帮我们筛选出眼下真正好用的编程语言。

---

At any given time, you're probably happiest on the main branches of an evolutionary tree. Even when there were still plenty of Neanderthals, it must have sucked to be one.  The Cro-Magnons would have been constantly coming over and beating you up and stealing your food.

放眼整部进化史，站在演化树的主干枝头上总归是最走运的。即便在 Neanderthals（尼安德特人）族群还算兴旺的年代，当个尼人想必也挺窝心的——毕竟 Cro-Magnons（克罗马侬人）隔三差五就会找上门来，把你胖揍一顿再抢走你的口粮。

---

The reason I want to know what languages will be like in a hundred years is so that I know what branch of the tree to bet on now. The evolution of languages differs from the evolution of species because branches can converge.  The Fortran branch, for example, seems to be merging with the descendants of Algol.  In theory this is possible for species too, but it's not likely to have happened to any bigger than a cell.

我之所以痴迷于预见百年后编程语言的模样，是为了看清当下该在技术树的哪一枝投下赌注。语言的演进不同于生物进化，因为它的分枝可以殊途同归。比如 Fortran 这一脉，似乎正逐渐融入 Algol 的后代之中。理论上，物种进化也存在这种可能，但除了单细胞生物，现实中几乎难寻踪迹。

---

Convergence is more likely for languages partly because the space of possibilities is smaller, and partly because mutations are not random.  Language designers deliberately incorporate ideas from other languages.

编程语言之所以更容易走向趋同（Convergence），一方面是因为其演进的空间相对有限，另一方面则是因为这种演变并非随机碰撞。开发者们在设计语言时，总会自觉地从其他语言中汲取灵感。

---

It's especially useful for language designers to think about where the evolution of programming languages is likely to lead, because they can steer accordingly. In that case, "stay on a main branch" becomes more than a way to choose a good language.

洞察编程语言的演进趋势，对语言设计者（language designers）而言至关重要，这能让他们在掌舵时有的放矢。此时，“坚守主干路线”已不再仅仅是挑选一门优秀语言的准则，更成了一种前瞻性的设计哲学。

---

It becomes a heuristic for making the right decisions about language design. Any programming language can be divided into two parts:  some set of fundamental operators that play the role of axioms, and the rest of the language, which could in principle be written in terms of these fundamental operators.

这便成了权衡语言设计优劣的一把标尺。任何编程语言（Programming language）都能拆解为两部分：一是扮演公理（Axioms）角色的底层算子（Operators），二是语言的其它部分——从原理上讲，后者完全可以由这些底层算子构建而成。

---

I think the fundamental operators are the most important factor in a language's long term survival.  The rest you can change.  It's like the rule that in buying a house you should consider location first of all.  Everything else you can fix later, but you can't fix the location.

在我看来，基础算子（fundamental operators）才是一门语言能否经受住时间考验的核心。只要根基稳固，其余部分皆可更迭。这正如买房的金科玉律：地段永远是首要考量。屋内的装潢陈设后期大可翻新，唯独地段是无法改变的既成事实。

---

I think it's important not just that the axioms be well chosen, but that there be few of them.  Mathematicians have always felt this way about axioms-- the fewer, the better-- and I think they're onto something.

在我看来，公理（axioms）不仅要选得精当，更要尽可能精简。数学家们向来推崇“少即是多”的原则，我深以为然，这背后一定蕴含着某种深刻的智慧。

---

At the very least, it has to be a useful exercise to look closely at the core of a language to see if there are any axioms that could be weeded out.  I've found in my long career as a slob that cruft breeds cruft, and I've seen this happen in software as well as under beds and in the corners of rooms.

退一步讲，深入审视一门语言的核心，看看能否精简掉某些冗余的公理（Axioms），这起码是一次有意义的尝试。
在我漫长的“邋遢鬼”生涯中，我悟出一个道理：陈垢往往会滋生新垢。这种积重难返的现象，不仅出现在床底或房间的犄角旮旯，在软件开发中也同样屡见不鲜。

---

I have a hunch that the main branches of the evolutionary tree pass through the languages that have the smallest, cleanest cores. The more of a language you can write in itself, the better. Of course, I'm making a big assumption in even asking what programming languages will be like in a hundred years.

我直觉上感到，编程语言进化的主干，往往会落在那些核心设计最为精简、纯粹的语言上。如果一门语言能用自身实现的比例越高，它的生命力就越强。当然，探讨百年后的编程语言（Programming Languages）会是什么样子，这本身就是一个极具挑战的大胆预设。

---

Will we even be writing programs in a hundred years?  Won't we just tell computers what we want them to do? There hasn't been a lot of progress in that department so far. My guess is that a hundred years from now people will still tell computers what to do using programs we would recognize as such.  There may be tasks that we solve now by writing programs and which in a hundred years you won't have to write programs to solve, but I think there will still be a good deal of programming of the type that we do today.

百年之后，我们是否还会亲手编写程序？难道不是只需动动嘴，计算机就能心领神会？坦白说，这方面的进展至今仍乏善可陈。我斗胆预言，即便是在一个世纪后，人们依然会通过那些我们一眼就能认出的“程序”来向计算机下达指令。诚然，今天某些必须靠写代码搞定的任务，未来或许能自动完成，但我相信，我们如今这种纯粹的编程（Programming）实践，届时依然会大量存在。

---

It may seem presumptuous to think anyone can predict what any technology will look like in a hundred years.  But remember that we already have almost fifty years of history behind us. Looking forward a hundred years is a graspable idea when we consider how slowly languages have evolved in the past fifty.

想要预见某项技术在百年后的模样，听起来或许有些狂妄。但别忘了，我们已坐拥近五十年的历史积淀。只要看看过去半个世纪语言演进之迟缓，你就会发现，展望未来百年并非一个遥不可及的构想。

---

Languages evolve slowly because they're not really technologies. Languages are notation.  A program is a formal description of the problem you want a computer to solve for you.  So the rate of evolution in programming languages is more like the rate of evolution in mathematical notation than, say, transportation or communications.

语言的演变之所以迟缓，是因为它们本质上并非某种技术，而是一套记号系统（Notation）。所谓程序，其实是你对计算机所需解决问题的一种正式描述。因此，编程语言进化的节奏更趋近于数学符号的演进，而非像交通运输或通信技术那样日新月异。

---

Mathematical notation does evolve, but not with the giant leaps you see in technology. Whatever computers are made of in a hundred years, it seems safe to predict they will be much faster than they are now.  If Moore's Law continues to put out, they will be 74 quintillion (73,786,976,294,838,206,464) times faster.  That's kind of hard to imagine.  And indeed, the most likely prediction in the speed department may be that Moore's Law will stop working.

数学符号的演进从未像技术变革那样一日千里。无论百年后的计算机架构如何更迭，有一点几乎可以笃定：它们的速度将远超现状。若摩尔定律（Moore's Law）能持续发力，届时算力将飙升 7400 亿亿倍——这简直是一个超乎想象的天文数字。不过，关于速度最务实的预判或许是：摩尔定律终有触达极限的那一天。

---

Anything that is supposed to double every eighteen months seems likely to run up against some kind of fundamental limit eventually. But I have no trouble believing that computers will be very much faster. Even if they only end up being a paltry million times faster, that should change the ground rules for programming languages substantially.  Among other things, there will be more room for what would now be considered slow languages, meaning languages that don't yield very efficient code.

任何遵循“每十八个月翻番”定律的事物，终究都会触及物理极限。但我坚信，未来的计算机定会比现在快得多。哪怕最终只是快了区区一百万倍，也足以彻底重写编程语言的游戏规则。届时，那些如今被视作“慢语言”——即生成代码效率不高的语言，将获得大展身手的空间。

---

And yet some applications will still demand speed. Some of the problems we want to solve with computers are created by computers; for example, the rate at which you have to process video images depends on the rate at which another computer can generate them.  And there is another class of problems which inherently have an unlimited capacity to soak up cycles: image rendering, cryptography, simulations.

尽管如此，高性能依然是许多应用的刚需。有些我们试图攻克的计算难题，本质上是“计算机造出来的难题”：比如，为了跟上另一台机器生成视频影像的速度，你必须具备同等量级的处理能力。此外，还有一类任务天生就是“算力黑洞”，无论有多少资源都能瞬间吞噬，比如图像渲染（Image rendering）、密码学和各类模拟仿真。

---

If some applications can be increasingly inefficient while others continue to demand all the speed the hardware can deliver, faster computers will mean that languages have to cover an ever wider range of efficiencies.  We've seen this happening already.  Current implementations of some popular new languages are shockingly wasteful by the standards of previous decades.

当一部分应用在效率上愈发“不思进取”，而另一部分应用仍在榨取硬件的每一分性能时，计算机速度的提升反而迫使编程语言必须跨越前所未有的效率鸿沟。这种趋势已然显现：若按几十年前的标准衡量，当下一些流行新语言的底层实现，其资源浪费程度简直令人咋舌。

---

This isn't just something that happens with programming languages.  It's a general historical trend.  As technologies improve, each generation can do things that the previous generation would have considered wasteful.  People thirty years ago would be astonished at how casually we make long distance phone calls.

这种现象并非编程语言所独有，而是一种普遍的历史必然。随着技术更迭，每一代人习以为常的便利，在上一代人眼中往往都是奢侈的挥霍。正如三十年前的人们，无论如何也想象不到如今拨打长途电话会如此稀松平常。

---

People a hundred years ago would be even more astonished that a package would one day travel from Boston to New York via Memphis. I can already tell you what's going to happen to all those extra cycles that faster hardware is going to give us in the next hundred years.  They're nearly all going to be wasted.

若搁在一百年前，人们定会觉得不可思议：从波士顿寄往纽约的包裹，竟然要先绕道孟菲斯转运。而我也可以预言，未来百年里更强悍的硬件所赋予我们的额外算力，最终命运如何——它们几乎都会被挥霍殆尽。

---

I learned to program when computer power was scarce. I can remember taking all the spaces out of my Basic programs so they would fit into the memory of a 4K TRS-80.  The thought of all this stupendously inefficient software burning up cycles doing the same thing over and over seems kind of gross to me.  But I think my intuitions here are wrong.  I'm like someone who grew up poor, and can't bear to spend money even for something important, like going to the doctor.

我学编程那会儿，算力还是个稀罕物。我至今还记得为了把程序塞进只有 4K 内存的 TRS-80，得抠搜地删掉 Basic 代码里所有的空格。如今看到那些极度低效的软件在后台反复空耗资源，我本能地感到不适。但我深知这种直觉或许已经过时了。我就像个穷惯了的人，哪怕是遇到看病这种该花钱的大事，骨子里还是那份改不掉的吝啬。

---

Some kinds of waste really are disgusting.  SUVs, for example, would arguably be gross even if they ran on a fuel which would never run out and generated no pollution.  SUVs are gross because they're the solution to a gross problem. (How to make minivans look more masculine.) But not all waste is bad.  Now that we have the infrastructure to support it, counting the minutes of your long-distance calls starts to seem niggling.   If you have the resources, it's more elegant to think of all phone calls as one kind of thing, no matter where the other person is.

有些形式的浪费确实让人反感。拿 SUV（运动型多用途汽车）来说，就算它们烧的是取之不尽、零污染的燃料，恐怕也难逃“油腻”的评价。SUV 之所以招人烦，是因为它们解决的是一个很无聊的问题：如何让面包车（Minivan）看起来更爷们儿。不过，浪费并不总是坏事。既然现在的通信设施已经足够发达，再盯着长途电话的通话分钟数斤斤计较，就显得太局促了。如果你手头的资源充裕，那么抹平地域差异、把所有通话都一视同仁，反而是一种更体面、更优雅的活法。

---

There's good waste, and bad waste.  I'm interested in good waste-- the kind where, by spending more, we can get simpler designs.  How will we take advantage of the opportunities to waste cycles that we'll get from new, faster hardware?

浪费并非全是坏事，也有‘好的浪费’。我中意的是这种：通过多花点资源，去换取更干练、简单的设计。当新一代硬件让性能不再是瓶颈，我们该如何挥霍掉这些多出来的运算周期（cycles），去创造新的可能？

---

The desire for speed is so deeply engrained in us, with our puny computers, that it will take a conscious effort to overcome it.  In language design, we should be consciously seeking out situations where we can trade efficiency for even the smallest increase in convenience.

由于长期受困于性能羸弱的计算机，我们对速度的痴迷已近乎本能，唯有刻意为之方能摆脱这种束缚。在设计编程语言时，我们应当主动去发掘那些能够牺牲效率来换取便利的机会，哪怕这种便利的提升微乎其微，也值得一试。

---

Most data structures exist because of speed.  For example, many languages today have both strings and lists.  Semantically, strings are more or less a subset of lists in which the elements are characters.  So why do you need a separate data type?

数据结构之所以林立，归根结底是为了追求速度。拿现在的编程语言来说，字符串（strings）和列表（lists）往往并存。从逻辑上讲，字符串无非是元素限定为字符的列表子集，那为什么还要大费周章地为它单独定义一种数据类型呢？

---

You don't, really.  Strings only exist for efficiency.  But it's lame to clutter up the semantics of the language with hacks to make programs run faster. Having strings in a language seems to be a case of premature optimization.

其实大可不必。Strings（字符串）的存在纯粹是为了性能。但如果为了换取运行速度，就不惜用这种粗糙的手段去破坏编程语言的语义逻辑，未免有些得不偿失。在语言层面引入字符串，读起来更像是一场“过早优化”的误会。

---

If we think of the core of a language as a set of axioms, surely it's gross to have additional axioms that add no expressive power, simply for the sake of efficiency.  Efficiency is important, but I don't think that's the right way to get it.

若将编程语言的核心视作一套公理系统，那么仅仅为了提升效率，就引入那些并不能增强表达能力的冗余公理，做法未免太不优雅了。效率确实关键，但我并不认为这是追求效率的正确路径。

---

The right way to solve that problem, I think, is to separate the meaning of a program from the implementation details. Instead of having both lists and strings, have just lists, with some way to give the compiler optimization advice that will allow it to lay out strings as contiguous bytes if necessary.

在我看来，解决这个问题的正道在于将程序的逻辑语义与底层实现解耦。我们不必分别定义列表（lists）和字符串（strings），而应统一使用列表，并辅以某种机制向编译器传递优化建议（optimization advice），以便在必要时让它以连续字节的形式来排布字符串。

---

Since speed doesn't matter in most of a program, you won't ordinarily need to bother with this sort of micromanagement. This will be more and more true as computers get faster. Saying less about implementation should also make programs more flexible.

既然程序的大多数环节对运行速度并无苛求，你大可不必在这些琐碎的微调上耗费精力。随着硬件性能的不断迭代，这种“微观管理”的必要性只会进一步降低。少在实现（Implementation）细节上指手画脚，反而能让你的程序展现出更好的灵活性。

---

Specifications change while a program is being written, and this is not only inevitable, but desirable. The word "essay" comes from the French verb "essayer", which means "to try". An essay, in the original sense, is something you write to try to figure something out.  This happens in software too.  I think some of the best programs were essays, in the sense that the authors didn't know when they started exactly what they were trying to write.

代码编写过程中的需求变动不仅无法回避，甚至可以说是一种利好。'Essay'（随笔）一词源自法语动词 'essayer'，本意即为 '尝试'。从语源学上讲，写文章本就是为了理清思绪。软件开发亦如是。在我看来，许多伟大的程序都带有随笔色彩——作者在敲下第一行代码时，也未必清楚终点何在。


---

Lisp hackers already know about the value of being flexible with data structures.  We tend to write the first version of a program so that it does everything with lists.  These initial versions can be so shockingly inefficient that it takes a conscious effort not to think about what they're doing, just as, for me at least, eating a steak requires a conscious effort not to think where it came from.

深谙此道的 Lisp 黑客们明白，数据结构的灵活性胜过一切。在写程序初版时，我们习惯万物皆用 list。这些原型版本的执行效率往往低得离谱，你得强迫自己不去想底层发生了什么——这就像我吃牛排时，必须得刻意不去想它的出处一样，否则实在难以下咽。

---

What programmers in a hundred years will be looking for, most of all, is a language where you can throw together an unbelievably inefficient version 1 of a program with the least possible effort.  At least, that's how we'd describe it in present-day terms.  What they'll say is that they want a language that's easy to program in.

百年后的程序员最渴望的，莫过于这样一种语言：它能让你不费吹灰之力，就能快速堆砌出一个性能极低、仅供跑通的初版（Version 1）程序。站在当下的视角，我们会这样评价它；但在未来人的口中，这不过是追求一种“写起来足够轻松”的语言罢了。

---

Inefficient software isn't gross.  What's gross is a language that makes programmers do needless work.  Wasting programmer time is the true inefficiency, not wasting machine time.  This will become ever more clear as computers get faster.

软件运行低效其实并不可怕，真正让人反感的是那些让程序员把精力耗在琐事上的编程语言。真正的低效从来不是浪费机器性能，而是空耗程序员的生命。随着计算机算力的飞速提升，这一真理将变得愈发不言而喻。

---

I think getting rid of strings is already something we could bear to think about.  We did it in Arc , and it seems to be a win;  some operations that would be awkward to describe as regular expressions can be described easily as recursive functions.

我觉得是时候考虑彻底抛弃字符串了。我们在 Arc 语言中尝试过这么做，效果出奇地好；很多用正则表达式（Regular Expressions）处理起来极其别扭的操作，换成递归函数（Recursive Functions）后反而能信手拈来。

---

How far will this flattening of data structures go?  I can think of possibilities that shock even me, with my conscientiously broadened mind.  Will we get rid of arrays, for example?  After all, they're just a subset of hash tables where the keys are vectors of integers.   Will we replace hash tables themselves with lists?

数据结构的这种“扁平化”趋势究竟会走多远？说实话，有些念头连我这种自诩思想开放的人都觉得惊世骇俗。比如，我们有一天会彻底告别数组（Arrays）吗？毕竟从本质上讲，数组无非是键值为整数向量的哈希表（Hash tables）子集。更有甚者，我们是否连哈希表都会舍弃，转而用列表（Lists）取而代之？

---

There are more shocking prospects even than that.  The Lisp that McCarthy described in 1960, for example, didn't have numbers.  Logically, you don't need to have a separate notion of numbers, because you can represent them as lists:  the integer n could be represented as a list of n elements.  You can do math this way.  It's just unbearably inefficient.

甚至还有比这更不可思议的可能性。比如，McCarthy 在 1960 年最初勾勒 Lisp 时，里头竟然连“数字”的概念都没有。从逻辑层面看，你确实不需要专门定义数字，因为列表（list）本身就能胜任：整数 n 完全可以用一个包含 n 个元素的列表来表示。这种方式照样能算数，只是运行效率低得让人受不了。

---

No one actually proposed implementing numbers as lists in practice.  In fact, McCarthy's 1960 paper was not, at the time, intended to be implemented at all.  It was a theoretical exercise , an attempt to create a more elegant alternative to the Turing Machine.  When someone did, unexpectedly, take this paper and translate it into a working Lisp interpreter, numbers certainly weren't represented as lists; they were represented in binary, as in every other language.

其实，从没人想过真要在实践中用列表来构造数字。McCarthy 在 1960 年发表那篇论文时，压根就没打算把它付诸实现。那不过是一场理论上的思维体操，旨在为 Turing Machine 寻找一种更优雅的替代方案。后来，有人出人意料地根据这篇论文搞出了一个能跑的 Lisp 解释器，即便在那时，数字也不是用列表表示的；它们和当时所有编程语言一样，老老实实地采用了二进制。

---

Could a programming language go so far as to get rid of numbers as a fundamental data type?  I ask this not so much as a serious question as as a way to play chicken with the future.  It's like the hypothetical case of an irresistible force meeting an immovable object-- here, an unimaginably inefficient implementation meeting unimaginably great resources.

有没有可能，某种编程语言会激进到彻底摒弃“数字”这一基础数据类型？我抛出这个念头，倒不是为了寻求什么正经答案，更像是想跟未来玩一场博弈。这就像是那个经典的悖论：当“无坚不摧”遇上“坚不可摧”——在这里，则是极度低效的实现方式（Implementation）撞上了近乎无限的计算资源。

---

I don't see why not.  The future is pretty long.  If there's something we can do to decrease the number of axioms in the core language, that would seem to be the side to bet on as t approaches infinity.  If the idea still seems unbearable in a hundred years, maybe it won't in a thousand.

我觉得未尝不可，毕竟未来还长得很。如果能设法精简核心语言中的公理（axioms）数量，那么从无限长的时间维度来看，这显然是更值得投资的方向。即便某个想法在百年后依然令人难以接受，或许等上一千年，情况就会有所不同。

---

Just to be clear about this, I'm not proposing that all numerical calculations would actually be carried out using lists.  I'm proposing that the core language, prior to any additional notations about implementation, be defined this way.  In practice any program that wanted to do any amount of math would probably represent numbers in binary, but this would be an optimization, not part of the core language semantics.

先澄清一点，我并不是说所有的数值计算都得真拿列表去跑。我的想法是：在考虑任何具体的实现细节之前，核心语言（core language）应当基于这种逻辑来定义。实际操作中，任何涉及大量运算的程序多半会采用二进制来表示数字，但这属于性能优化的范畴，而不应被混淆为语言核心语义（semantics）的一部分。

---

Another way to burn up cycles is to have many layers of software between the application and the hardware.  This too is a trend we see happening already: many recent languages are compiled into byte code.  Bill Woods once told me that, as a rule of thumb, each layer of interpretation costs a factor of 10 in speed.  This extra cost buys you flexibility.

想要耗尽算力，另一种法子就是在应用软件与硬件之间堆砌大量的中间层。这种趋势如今已随处可见：许多现代语言都会先编译成字节码（byte code）。Bill Woods 曾对我提过一个经验法则：每多一层解释，速度就会慢上十倍。当然，这种性能上的牺牲换来的是系统灵活性。

---

The very first version of Arc was an extreme case of this sort of multi-level slowness, with corresponding benefits.  It was a classic "metacircular" interpreter written on top of Common Lisp, with a definite family resemblance to the eval function defined in McCarthy's original Lisp paper.

Arc 的首个版本将这种“多层级迟滞”推向了极端，却也因此获益。它是一个构建在 Common Lisp 之上的经典“元循环”解释器，其设计脉络清晰地承袭自麦卡锡（McCarthy）那篇 Lisp 开山论文中所定义的 eval 函数。

---

The whole thing was only a couple hundred lines of code, so it was very easy to understand and change.  The Common Lisp we used, CLisp, itself runs on top of a byte code interpreter.  So here we had two levels of interpretation, one of them (the top one) shockingly inefficient, and the language was usable.  Barely usable, I admit, but usable.

整个项目不过区区几百行代码，理解和改动起来都易如反掌。当时我们用的 Common Lisp 实现是 CLisp，它本身就跑在字节码解释器上。这样一来，我们等于套了两层解释器，最上层的那层效率更是低得离谱，可即便如此，这门语言居然还跑得通。我得承认，虽然只是勉强能用，但好歹是转起来了。

---

Writing software as multiple layers is a powerful technique even within applications.  Bottom-up programming means writing a program as a series of layers, each of which serves as a language for the one above.  This approach tends to yield smaller, more flexible programs.  It's also the best route to that holy grail, reusability.  A language is by definition reusable.  The more of your application you can push down into a language for writing that type of application, the more of your software will be reusable.

即便在单一应用内部，分层架构也是一种极具威力的开发技艺。所谓的自底向上编程（Bottom-up programming），本质上是将程序构建成一系列阶梯式的层级，每一层都为其上层提供一套量身定制的语言。这种方式往往能让程序变得更精简、更灵活，同时也是通往软件重用性（reusability）这一终极理想的最佳路径。毕竟，语言天生就是为了复用而生的。当你能将应用中越多的逻辑沉淀到那一层专门描述此类应用的“语言”中，你的软件资产也就越具生命力。

---

Somehow the idea of reusability got attached to object-oriented programming in the 1980s, and no amount of evidence to the contrary seems to be able to shake it free.  But although some object-oriented software is reusable, what makes it reusable is its bottom-upness, not its object-orientedness.

说来也怪，可复用性这个念头在 80 年代不知怎的就粘上了面向对象编程（OOP），此后任凭多少反面证据摆在眼前，这层关系似乎都撕扯不开。可事实是，即便某些面向对象软件确实好用，那也是归功于其自底向上（Bottom-upness）的构建方式，而非所谓的面向对象特性。

---

Consider libraries: they're reusable because they're language, whether they're written in an object-oriented style or not. I don't predict the demise of object-oriented programming, by the way.  Though I don't think it has much to offer good programmers, except in certain specialized domains, it is irresistible to large organizations.  Object-oriented programming offers a sustainable way to write spaghetti code.  It lets you accrete programs as a series of patches.

看看那些类库（libraries）：它们之所以能被复用，是因为它们本质上就是语言，无论是否披着面向对象（Object-oriented）的外衣。顺带一提，我并不认为面向对象编程会走向终结。尽管在我看来，除了少数特定领域，它对顶尖程序员并无太多裨益，但它对大型组织却有着无法抗拒的魔力。面向对象编程其实是提供了一种让“面条式代码”可持续发展的方案，让你能像打补丁一样，一层层地把程序堆砌起来。

---

Large organizations always tend to develop software this way, and I expect this to be as true in a hundred years as it is today. As long as we're talking about the future, we had better talk about parallel computation, because that's where this idea seems to live.  That is, no matter when you're talking, parallel computation seems to be something that is going to happen in the future.

大型机构开发软件的方式向来如此，我想即便再过一百年，这种惯性依然如故。既然聊到了未来，我们避不开并行计算（parallel computation），因为它似乎天然地寄居在“未来”这个概念里。或者说，无论你身处哪个时代，并行计算永远像是下一阶段才会发生的事。

---

Will the future ever catch up with it?  People have been talking about parallel computation as something imminent for at least 20 years, and it hasn't affected programming practice much so far. Or hasn't it?  Already chip designers have to think about it, and so must people trying to write systems software on multi-cpu computers.

未来是否终将与它接轨？关于并行计算（parallel computation）即将来袭的论调已流传了至少二十年，但时至今日，它似乎并未给编程实践带来多少实质性的改变。果真如此吗？事实上，芯片设计师早已无法回避这一课题，而那些在多核（multi-cpu）计算机上构建系统软件的开发者们，也早已深陷其中。

---

The real question is, how far up the ladder of abstraction will parallelism go? In a hundred years will it affect even application programmers?  Or will it be something that compiler writers think about, but which is usually invisible in the source code of applications?

核心问题在于：并行技术（parallelism）究竟会走向多高层级的抽象？百年之后，它是否仍需应用层软件工程师费心？抑或它将退居幕后，成为编译器开发者才需钻研的课题，而在日常的代码世界里隐于无形？

---

One thing that does seem likely is that most opportunities for parallelism will be wasted.  This is a special case of my more general prediction that most of the extra computer power we're given will go to waste.  I expect that, as with the stupendous speed of the underlying hardware, parallelism will be something that is available if you ask for it explicitly, but ordinarily not used.  This implies that the kind of parallelism we have in a hundred years will not, except in special applications, be massive parallelism.  I expect for ordinary programmers it will be more like being able to fork off processes that all end up running in parallel.

目前看来，大部分并行化的潜力恐怕都会被白白浪费。这其实印证了我一直以来的观点：技术赐予我们的额外算力，大多最终都难逃闲置的命运。我推测，并行化就像底层硬件那快得惊人的主频一样，只要你明确开口（Explicitly ask），它就在那里，但平时基本处于“吃灰”状态。这意味着百年之后的并行计算，除了极少数特殊场景外，并不会走向大规模并行（Massive parallelism）。对于普通开发者而言，它更像是一种随手派生（Fork）出几个进程，然后让它们各自并发运行的简单模式。

---

And this will, like asking for specific implementations of data structures, be something that you do fairly late in the life of a program, when you try to optimize it.  Version 1s will ordinarily ignore any advantages to be got from parallel computation, just as they will ignore advantages to be got from specific representations of data.

这就好比去死磕数据结构的底层实现，通常只有在程序开发的后期，当你着手性能优化时，才会去考虑这些。
在最初的 1.0 版本里，开发者往往会先放一放并行计算（parallel computation）带来的红利，正如他们起初并不会在特定的数据表达方式上斤斤计较一样。

---

Except in special kinds of applications, parallelism won't pervade the programs that are written in a hundred years.  It would be premature optimization if it did. How many programming languages will there be in a hundred years?  There seem to be a huge number of new programming languages lately.  Part of the reason is that faster hardware has allowed programmers to make different tradeoffs between speed and convenience, depending on the application.  If this is a real trend, the hardware we'll have in a hundred years should only increase it.

除非是针对某些特定领域的应用，否则即便在百年之后，并行开发（parallelism）也不会成为编程的主旋律。若真到了那个地步，恐怕就陷入了“过早优化”的泥潭。百年后会有多少种编程语言？放眼当下，新语言正如雨后春笋般涌现。这在很大程度上归功于硬件性能的飞跃，让程序员能根据应用场景，在运行速度与开发效率之间灵活取舍。若这一趋势持续下去，百年后的硬件水准只会让这种多元化的选择愈发极致。


---

And yet there may be only a few widely-used languages in a hundred years.  Part of the reason I say this is optimism: it seems that, if you did a really good job, you could make a language that was ideal for writing a slow version 1, and yet with the right optimization advice to the compiler, would also yield very fast code when necessary.

不过，百年之后，或许世间只会剩下寥寥几种主流语言。我之所以持此论调，很大程度上源于一种乐观的预判：只要功夫深，我们完全可以打造出这样一种完美的语言——它既能让你气定神闲地写出最初的 1.0 版本，又能在需要追求极致性能时，通过给编译器（compiler）提供恰当的优化指令，跑出惊人的高速。

---

So, since I'm optimistic, I'm going to predict that despite the huge gap they'll have between acceptable and maximal efficiency, programmers in a hundred years will have languages that can span most of it.

抱持着乐观的态度，我大胆预言：即便“够用就好”与“极致性能”之间仍横亘着巨大的鸿沟，百年后的程序员所使用的语言，也足以跨越这道天堑。

---

As this gap widens, profilers will become increasingly important. Little attention is paid to profiling now.  Many people still seem to believe that the way to get fast applications is to write compilers that generate fast code.  As the gap between acceptable and maximal performance widens, it will become increasingly clear that the way to get fast applications is to have a good guide from one to the other.

随着这两者间的鸿沟不断加深，性能分析器（profilers）的角色将愈发关键。如今，性能分析还没能引起足够的重视，许多人依然固执地认为，想要软件跑得快，靠的是编译器生成高效代码。但当“差强人意”与“极致性能”之间的差距越拉越大时，大家终会明白：与其寄希望于编译器，不如找一位好向导，指引我们从平庸跨越到卓越。


---

When I say there may only be a few languages, I'm not including domain-specific "little languages".  I think such embedded languages are a great idea, and I expect them to proliferate.  But I expect them to be written as thin enough skins that users can see the general-purpose language underneath.

我所说的未来可能只剩几种语言，并不包括那些针对特定领域的“微语言”（Domain-specific languages）。在我看来，这类嵌入式语言不仅是个绝妙的创意，而且大有流行之势。不过我更倾向于将它们构建得足够轻薄透明，好让用户在穿透这层“外壳”时，依然能清晰地触及底层那门通用语言（General-purpose language）的本质。

---

Who will design the languages of the future?  One of the most exciting trends in the last ten years has been the rise of open-source languages like Perl, Python, and Ruby. Language design is being taken over by hackers.  The results so far are messy, but encouraging.  There are some stunningly novel ideas in Perl, for example. Many are stunningly bad, but that's always true of ambitious efforts.  At its current rate of mutation, God knows what Perl might evolve into in a hundred years.

未来的编程语言将出自谁手？过去十年间，最让人心潮澎湃的趋势莫过于 Perl、Python 和 Ruby 等开源语言的崛起。语言设计的接力棒正落入黑客（Hackers）手中。虽然目前的成果略显杂乱，但却充满希望。以 Perl 为例，其中不乏一些令人拍案叫绝的奇思妙想。尽管有些尝试糟得离谱，但志向远大的探索往往伴随着这种极端。按照目前的进化速度，天晓得一百年后的 Perl 会蜕变成什么模样。

---

It's not true that those who can't do, teach (some of the best hackers I know are professors), but it is true that there are a lot of things that those who teach can't do. Research imposes constraining caste restrictions.  In any academic field there are topics that are ok to work on and others that aren't.  Unfortunately the distinction between acceptable and forbidden topics is usually based on how intellectual the work sounds when described in research papers, rather than how important it is for getting good results.  The extreme case is probably literature; people studying literature rarely say anything that would be of the slightest use to those producing it.

俗话说“行干不优则教”，这并不属实（我认识的一些顶级黑客/Hacker本身就是教授），但学术圈确实给从业者套上了不少枷锁。科研体制自带一种近乎“种姓制度”的束缚：在任何学术领域，课题都被划分为“体面”与“不入流”两类。遗憾的是，这种界限通常并不取决于研究对实际产出的贡献，而在于它写进论文时听起来是否够高级、够学究。文学界可能是个极端的案例——那些搞文学研究的人，几乎写不出任何对文学创作者有实际参考价值的东西。

---

Though the situation is better in the sciences, the overlap between the kind of work you're allowed to do and the kind of work that yields good languages is distressingly small. (Olin Shivers has grumbled eloquently about this.)  For example, types seem to be an inexhaustible source of research papers, despite the fact that static typing seems to preclude true macros-- without which, in my opinion, no language is worth using.

虽然学术界的情况略好，但那些获准开展的课题与真正能孕育出优秀语言的工作，两者间的交集少得令人心寒。（Olin Shivers 曾对此有过一番精彩的吐槽。）以类型系统为例，它简直是论文产出的永动机，可静态类型（static typing）似乎天生就与真正的宏（macros）绝缘——而在我看来，一门语言若没有宏，根本不值得一试。

---

The trend is not merely toward languages being developed as open-source projects rather than "research", but toward languages being designed by the application programmers who need to use them, rather than by compiler writers.  This seems a good trend and I expect it to continue.

现在的趋势不只是编程语言正从“学术研究”转向“开源项目”，更深层的变革在于，语言的设计权正从编译器专家手中，交到那些真正需要使用它们的应用程序员（Application programmers）手里。这无疑是个令人欣喜的变化，而且我相信这种势头还会延续下去。

---

Unlike physics in a hundred years, which is almost necessarily impossible to predict, I think it may be possible in principle to design a language now that would appeal to users in a hundred years. One way to design a language is to just write down the program you'd like to be able to write, regardless of whether there is a compiler that can translate it or hardware that can run it.

预测百年后的物理学发展几乎是不可能完成的任务，但设计一门能让百年后的人们依然钟爱的语言，在理论上并非天方夜谭。设计语言时，你不妨先试着写出心目中最理想的代码形态，至于是否有现成的编译器（compiler）或硬件能够驱动它，大可不必在此时挂怀。

---

When you do this you can assume unlimited resources.  It seems like we ought to be able to imagine unlimited resources as well today as in a hundred years. What program would one like to write?  Whatever is least work.

在这种设定下，你可以假设资源是无穷无尽的。按理说，无论身处当下还是百年之后，我们都应具备这种想象无限资源的能力。那么，人们究竟想写什么样的程序？答案是：最省力气的那个。

---

Except not quite: whatever would be least work if your ideas about programming weren't already influenced by the languages you're currently used to.  Such influence can be so pervasive that it takes a great effort to overcome it.  You'd think it would be obvious to creatures as lazy as us how to express a program with the least effort.  In fact, our ideas about what's possible tend to be so limited by whatever language we think in  that easier formulations of programs seem very surprising.  They're something you have to discover, not something you naturally sink into.

但事实并非完全如此。真正的“最省力”，是指在你的编程思维尚未被现有语言习惯先入为主时的那种状态。这种思维定势往往根深蒂固，想要摆脱它绝非易事。按理说，像人类这样天生趋利避害、追求偷懒的生物，应该一眼就能看出如何用最轻巧的方式写代码。可现实是，我们的想象力被母语般的编程语言牢牢禁锢，以至于当更简洁的设计出现时，我们反而会感到错愕。这种极致的简洁并非顺流而下的本能，而是需要刻意寻找才能发现的宝藏。

---

One helpful trick here is to use the length of the program as an approximation for how much work it is to write.  Not the length in characters, of course, but the length in distinct syntactic elements-- basically, the size of the parse tree.  It may not be quite true that the shortest program is the least work to write, but it's close enough that you're better off aiming for the solid target of brevity than the fuzzy, nearby one of least work.

分享一个实用的窍门：你可以用程序的长短来大致衡量编写它的难易程度。当然，我指的不是字符数，而是语法元素的丰富度——本质上就是解析树（parse tree）的规模。虽说代码最短并不绝对等同于写起来最省力，但二者已极度接近。与其盯着“省事”这个模糊的目标由于，倒不如直奔“简洁”这个清晰的靶心，效果反而更好。


---

Then the algorithm for language design becomes: look at a program and ask, is there any way to write this that's shorter? In practice, writing programs in an imaginary hundred-year language will work to varying degrees depending on how close you are to the core.  Sort routines you can write now.  But it would be hard to predict now what kinds of libraries might be needed in a hundred years.  Presumably many libraries will be for domains that don't even exist yet.  If SETI@home works, for example, we'll need libraries for communicating with aliens.  Unless of course they are sufficiently advanced that they already communicate in XML.

于是，设计语言的逻辑就简化为：审视一段代码，寻找更精简的表达方式。实际上，尝试用某种预想中“百年后”的语言去编程，成效取决于你触及核心逻辑的深度。像排序算法这类底层逻辑，现在就能成形；但要预判百年后需要什么样的函数库（Library）就难了。毕竟，未来的许多库必然服务于尚不存在的新领域。打个比方，假如 SETI@home（搜寻地外文明计划）真的搜寻到了目标，我们就得开发一套与外星人沟通的库——除非他们已经进化到直接用 XML 这种“老古董”来交流了。

---

At the other extreme, I think you might be able to design the core language today.  In fact, some might argue that it was already mostly designed in 1958. If the hundred year language were available today, would we want to program in it?  One way to answer this question is to look back.  If present-day programming languages had been available in 1960, would anyone have wanted to use them?

而在另一个极端，我觉得核心语言的设计或许当下就能完成。甚至有人会说，它的大部分精髓早在1958年（Lisp诞生之时）就已尘埃落定。如果这门“百年语言”现在就摆在面前，我们真的愿意用它写代码吗？想知道答案，不妨回望过去：如果1960年的程序员能用上今天的语言，他们会动心吗？

---

In some ways, the answer is no.  Languages today assume infrastructure that didn't exist in 1960.  For example, a language in which indentation is significant, like Python, would not work very well on printer terminals.  But putting such problems aside-- assuming, for example, that programs were all just written on paper-- would programmers of the 1960s have liked writing programs in the languages we use now?

从某种程度上说，答案是否定的。现代编程语言仰赖的基础设施，在 1960 年代还难觅踪影。打个比方，像 Python 这种强制缩进的语言，在当年的打印终端（Printer terminals）上根本玩不转。不过，如果咱们姑且撇开这些硬件障碍——比方说，假设程序都是在纸上构思出来的——那当时的程序员们，会中意我们现在的这些语言吗？

---

I think so. Some of the less imaginative ones, who had artifacts of early languages built into their ideas of what a program was, might have had trouble.  (How can you manipulate data without doing pointer arithmetic?  How can you implement flow charts without gotos?)  But I think the smartest programmers would have had no trouble making the most of present-day languages, if they'd had them.

我想也是。那些想象力稍显匮乏的人，由于编程思维还停留在早期语言的条条框框里，可能会觉得无所适从。（比如会纠结：不用指针运算（pointer arithmetic）怎么操作数据？没有 goto 语句又该怎么实现流程图？）但我觉得，若是当时就有如今这些编程语言，那批最顶尖的程序员肯定能信手拈来，发挥出它们的最大价值。

---

If we had the hundred-year language now, it would at least make a great pseudocode.  What about using it to write software? Since the hundred-year language will need to generate fast code for some applications, presumably it could generate code efficient enough to run acceptably well on our hardware.  We might have to give more optimization advice than users in a hundred years, but it still might be a net win.

假设这种“百年语言”现在就在手边，它起码能充当一种绝佳的伪代码。那直接用它写程序呢？既然它注定要为某些应用场景生成高速代码，那么在当下的硬件环境下，其运行效率想必也过得去。尽管我们要比百年后的后辈们多费些心思去做底层优化，但通盘考虑下来，这依然是一笔划算的买卖。

---

Now we have two ideas that, if you combine them, suggest interesting possibilities: (1) the hundred-year language could, in principle, be designed today, and (2) such a language, if it existed, might be good to program in today.  When you see these ideas laid out like that, it's hard not to think, why not try writing the hundred-year language now?

目前我们手握两个观点，一旦将其合二为一，便能窥见迷人的前景：首先，从理论上讲，我们今天就有能力设计出那门“百年语言”（hundred-year language）；其次，若这门语言真的问世，它在当下也一定是极佳的编程利器。当这些念头交织在一起，你很难不产生这样一个冲动：既然如此，为何不现在就动手，去谱写那门跨越百年的语言呢？

---

When you're working on language design, I think it is good to have such a target and to keep it consciously in mind.  When you learn to drive, one of the principles they teach you is to align the car not by lining up the hood with the stripes painted on the road, but by aiming at some point in the distance.  Even if all you care about is what happens in the next ten feet, this is the right answer.  I think we can and should do the same thing with programming languages.

在投身语言设计时，我认为设定一个长远目标并时刻铭记于心大有裨益。就像学开车时，教练会告诉你一个准则：校准车位不是盯着引擎盖和路面标线的重合度，而是要看向远方。即便你此刻只在乎未来几步路的安稳，抬头远眺也是唯一的正解。对待编程语言（Programming Languages）的设计，我认为我们也应当如此，且必须如此。

---

Notes I believe Lisp Machine Lisp was the first language to embody the principle that declarations (except those of dynamic variables) were merely optimization advice, and would not change the meaning of a correct program.  Common Lisp seems to have been the first to state this explicitly.

在我看来，Lisp Machine Lisp 是首个践行这一原则的语言：即声明（动态变量声明除外）纯粹是给编译器的优化建议，绝不会动摇程序本身的正确逻辑。而 Common Lisp 似乎更进一步，率先在规范中明确确立了这一准则。

---

Thanks to Trevor Blackwell, Robert Morris, and Dan Giffin for reading drafts of this, and to Guido van Rossum, Jeremy Hylton, and the rest of the Python crew for inviting me to speak at PyCon. You'll find this essay and 14 others in Hackers & Painters .

诚挚感谢 Trevor Blackwell、Robert Morris 和 Dan Giffin 为本文草稿提出的审阅建议；同时感谢 Guido van Rossum、Jeremy Hylton 及 Python 开发团队（Python crew）的热情邀约，让我有机会在 PyCon 发表演讲。本文连同另外 14 篇文章已结集收录于《Hackers & Painters》（黑客与画家）一书中。

---
