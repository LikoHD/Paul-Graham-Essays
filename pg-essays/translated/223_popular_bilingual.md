---
title: "Being Popular"
title_zh: "深受欢迎"
slug: popular
date: "May 2001"
url: https://www.paulgraham.com/popular.html
---

# Being Popular
## 深受欢迎

(This article was written as a kind of business plan for a new language . So it is missing (because it takes for granted) the most important feature of a good programming language: very powerful abstractions.) A friend of mine once told an eminent operating systems expert that he wanted to design a really good programming language.  The expert told him that it would be a waste of time, that programming languages don't become popular or unpopular based on their merits, and so no matter how good his language was, no one would use it.  At least, that was what had happened to the language he had designed.

(这篇文章最初是作为某种新语言的商业计划书而写的。正因如此，它遗漏了一个——在作者看来是不言而喻的——好语言最核心的特质：极其强大的抽象能力（Abstractions）。) 我有个朋友曾向一位顶尖的操作系统专家透露，自己想设计一门真正出色的编程语言。专家却泼了冷水，说这纯属浪费时间。在他看来，编程语言能否走红全看运势，与其自身的优劣（Merits）无关；所以无论你设计得多么精妙，最终也难逃无人问津的下场。起码，这位专家对自己亲手操刀的那门语言，就是这么盖棺定论的。

---

What does make a language popular?  Do popular languages deserve their popularity?  Is it worth trying to define a good programming language?  How would you do it? I think the answers to these questions can be found by looking at hackers, and learning what they want.  Programming languages are for hackers, and a programming language is good as a programming language (rather than, say, an exercise in denotational semantics or compiler design) if and only if hackers like it.

一门编程语言的流行，其背后的推手究竟是什么？名声大噪的语言真的实至名归吗？我们是否值得去给“优秀的编程语言”下个定义？如果让你来做，你会从何入手？在我看来，答案就藏在那些黑客（hackers）身上，看看他们到底想要什么。编程语言是为黑客而生的。评价一门语言优劣的标准——我是指作为一种创作工具，而非指称语义学（denotational semantics）或编译器设计（compiler design）的学术练习——唯一的衡量尺度就是黑客们是否真心喜欢它。

---

1 The Mechanics of Popularity It's true, certainly, that most people don't choose programming languages simply based on their merits.  Most programmers are told what language to use by someone else.  And yet I think the effect of such external factors on the popularity of programming languages is not as great as it's sometimes thought to be. I think a bigger problem is that a hacker's idea of a good programming language is not the same as most language designers'.

流行背后的逻辑。诚然，大多数人选编程语言并非只看优劣，往往是身不由己，听命于人。但我总觉得，这种外部推力对流行度的影响其实被高估了。真正的症结在于：黑客（hacker）眼中所谓的“好语言”，与大多数语言设计师的预想根本就不是一回事。

---

Between the two, the hacker's opinion is the one that matters. Programming languages are not theorems. They're tools, designed for people, and they have to be designed to suit human strengths and weaknesses as much as shoes have to be designed for human feet.

相比之下，Hacker（黑客）的直觉才真正关键。编程语言并非冰冷的数学定理，而是为人打造的工具。正如造鞋必须贴合脚型，编程语言的设计也必须兼顾人类的天赋与局限。

---

If a shoe pinches when you put it on, it's a bad shoe, however elegant it may be as a piece of sculpture. It may be that the majority of programmers can't tell a good language from a bad one. But that's no different with any other tool. It doesn't mean that it's a waste of time to try designing a good language.

鞋子合不合脚，穿上才知道；哪怕它像艺术雕塑般精致优雅，只要挤脚，就是一双烂鞋。或许大多数程序员确实无法分辨编程语言的优劣，但这在任何工具领域都是常态。即便如此，我们为设计出一门好语言所付出的努力，也绝非徒劳。

---

Expert hackers can tell a good language when they see one, and they'll use it. Expert hackers are a tiny minority, admittedly, but that tiny minority write all the good software, and their influence is such that the rest of the programmers will tend to use whatever language they use. Often, indeed, it is not merely influence but command: often the expert hackers are the very people who, as their bosses or faculty advisors, tell the other programmers what language to use.

顶尖黑客（Expert hackers）的眼光很毒，好语言逃不过他们的眼睛，也会被他们收为己用。不可否认，这群人只是极少数，但正是这极少数人书写了所有优秀的软件。他们的影响力无孔不入，其他程序员总会不自觉地追随他们的选择。事实上，这种力量往往不只是潜移默化的影响，更是实实在在的掌控：这些顶尖黑客往往身处高位，或是上司，或是导师，直接决定了麾下程序员该用哪种语言。

---

The opinion of expert hackers is not the only force that determines the relative popularity of programming languages — legacy software (Cobol) and hype (Ada, Java) also play a role — but I think it is the most powerful force over the long term. Given an initial critical mass and enough time, a programming language probably becomes about as popular as it deserves to be. And popularity further separates good languages from bad ones, because feedback from real live users always leads to improvements. Look at how much any popular language has changed during its life. Perl and Fortran are extreme cases, but even Lisp has changed a lot. Lisp 1.5 didn't have macros, for example; these evolved later, after hackers at MIT had spent a couple years using Lisp to write real programs. [1] So whether or not a language has to be good to be popular, I think a language has to be popular to be good. And it has to stay popular to stay good. The state of the art in programming languages doesn't stand still. And yet the Lisps we have today are still pretty much what they had at MIT in the mid-1980s, because that's the last time Lisp had a sufficiently large and demanding user base.

虽然编程语言的流行不仅取决于顶尖黑客的评价——旧系统的惯性（如 Cobol）和资本的炒作（如 Ada、Java）同样在发力——但我相信，长远来看黑客的口碑才是决定性的力量。只要熬过起步阶段并给予充足的时间，一门语言最终总能获得与其品质相称的地位。而流行本身就是良币驱逐劣币的过程，因为来自真实世界的反馈是进化的燃料。纵观那些主流语言的更迭，Perl 和 Fortran 自不必说，强如 Lisp 也经历了剧变。比如 Lisp 1.5 最初并无宏（macros）的概念，那是 MIT 的黑客们在实战中摸爬滚打数年后才打磨出的利刃。所以，先不论“好语言是否更容易火”，我坚信“火了的语言才可能变好”。不仅如此，它还得持续火下去才能维持优秀。编程语言的技艺永无止境，可反观当下的 Lisp，竟还停留在 80 年代中期 MIT 的水平，那是因为从那时起，它就再也没能拥有过一群规模足够大、眼光足够挑剔的用户了。

---

Of course, hackers have to know about a language before they can use it. How are they to hear? From other hackers. But there has to be some initial group of hackers using the language for others even to hear about it. I wonder how large this group has to be; how many users make a critical mass? Off the top of my head, I'd say twenty.

当然，黑客得先听说过一门语言才谈得上使用。那他们从哪儿得到消息？自然是来自圈内同行。不过，在一种语言传到大众耳中之前，总得先有一小撮种子用户在用它。我一直在想，这个初始群体得达到多大规模，才能产生所谓的“临界质量（Critical Mass）”？凭直觉判断，我觉得有二十个人就够了。


---

If a language had twenty separate users, meaning twenty users who decided on their own to use it, I'd consider it to be real. Getting there can't be easy. I would not be surprised if it is harder to get from zero to twenty than from twenty to a thousand.

如果一门语言能拥有二十位独立用户——我是指那二十个人是自发决定去使用它的——我就会觉得这门语言真正‘活’过来了。迈出这一步绝非易事。若论起难度，从 0 到 20 或许比从 20 到 1000 还要艰辛，对此我深信不疑。

---

The best way to get those initial twenty users is probably to use a trojan horse: to give people an application they want, which happens to be written in the new language. 2 External Factors Let's start by acknowledging one external factor that does affect the popularity of a programming language. To become popular, a programming language has to be the scripting language of a popular system. Fortran and Cobol were the scripting languages of early IBM mainframes. C was the scripting language of Unix, and so, later, was Perl. Tcl is the scripting language of Tk. Java and Javascript are intended to be the scripting languages of web browsers.

想要赢回最初那二十来个用户，最奏效的法子莫过于使一招“特洛伊木马”：给人们提供一个他们正需要的应用，而这应用恰好是用这门新语言写的。
2 外部因素
咱们先聊聊一个确实左右着编程语言命运的外部因素。一门语言若想声名鹊起，通常得寄生在一个流行的系统里当脚本语言。想当年，Fortran 和 Cobol 是 IBM 大型机（mainframes）的专属脚本；C 语言借了 Unix 的东风，后来的 Perl 亦是如此；Tcl 依附于 Tk；Java 和 Javascript 则是奔着 Web 浏览器这块领地去的。

---

Lisp is not a massively popular language because it is not the scripting language of a massively popular system. What popularity it retains dates back to the 1960s and 1970s, when it was the scripting language of MIT. A lot of the great programmers of the day were associated with MIT at some point. And in the early 1970s, before C, MIT's dialect of Lisp, called MacLisp, was one of the only programming languages a serious hacker would want to use.

Lisp 没能大红大紫，归根结底是因为它没能傍上某个风靡世界的系统。它如今尚存的那点名望，大抵要归功于上世纪六七十年代它作为 MIT 官方语言的那段岁月。那时，几乎所有顶尖程序员都曾在 MIT 留下过足迹。而在 70 年代初期 C 语言尚未问世时，MIT 研发的 MacLisp 几乎是当时那些硬核黑客（hacker）眼中，唯一够格被称作编程语言的选择。

---

Today Lisp is the scripting language of two moderately popular systems, Emacs and Autocad, and for that reason I suspect that most of the Lisp programming done today is done in Emacs Lisp or AutoLisp. Programming languages don't exist in isolation. To hack is a transitive verb — hackers are usually hacking something — and in practice languages are judged relative to whatever they're used to hack. So if you want to design a popular language, you either have to supply more than a language, or you have to design your language to replace the scripting language of some existing system.

时至今日，Lisp 依然作为 Emacs 和 Autocad 这两款主流系统的脚本语言活跃着。正因如此，我推测现存的大部分 Lisp 开发其实都发生在这两个平台上。
编程语言从不是孤立存在的。正如‘Hack’是一个及物动词——黑客总得有个捣鼓的对象——在现实中，人们评价一门语言，往往看它能用来‘折腾’出什么成果。
所以，如果你想打造一门流行的语言，要么你得提供一整套超越语言本身的生态，要么就得让它能取而代之，成为某个现有系统的核心脚本工具。

---

Common Lisp is unpopular partly because it's an orphan. It did originally come with a system to hack: the Lisp Machine. But Lisp Machines (along with parallel computers) were steamrollered by the increasing power of general purpose processors in the 1980s. Common Lisp might have remained popular if it had been a good scripting language for Unix. It is, alas, an atrociously bad one.

Common Lisp 之所以落得冷门，部分原因在于它像个失去了母体的孤儿。它原本拥有一套可以尽情施展的硬件载体：Lisp Machine。然而，随着通用处理器在 80 年代异军突起，Lisp Machine 连同那些并行计算机一起，都被时代的高性能浪潮碾成了粉末。如果 Common Lisp 当初能进化成一种出色的 Unix 脚本语言，或许还能维持生机。只可惜，它在这方面的表现简直是一场灾难。

---

One way to describe this situation is to say that a language isn't judged on its own merits. Another view is that a programming language really isn't a programming language unless it's also the scripting language of something. This only seems unfair if it comes as a surprise. I think it's no more unfair than expecting a programming language to have, say, an implementation. It's just part of what a programming language is.

你可以说，评判一门语言的标准往往不在其本身。换个角度看，如果一门编程语言没能成为某个平台的脚本语言（scripting language），那它其实还称不上是真正的编程语言。这种规则听起来或许有些残酷，但只要你早有心理准备，就不会觉得不公。在我看来，这就像要求编程语言必须具备实现（implementation）一样理所应当——这本就是编程语言之所以为语言的题中之义。

---

A programming language does need a good implementation, of course, and this must be free. Companies will pay for software, but individual hackers won't, and it's the hackers you need to attract. A language also needs to have a book about it. The book should be thin, well-written, and full of good examples. K&R is the ideal here. At the moment I'd almost say that a language has to have a book published by O'Reilly. That's becoming the test of mattering to hackers.

一门编程语言固然需要出色的实现，而且必须能免费获取。公司或许愿意为软件买单，但黑客（hackers）绝不会，而他们恰恰是你最需要争取的人群。此外，配套的书籍也必不可少：它得足够轻薄、文笔洗练，且处处是精妙的范例——《C程序设计语言》（K&R）便是其中的标杆。眼下我甚至想说，一门语言若没被 O'Reilly 出版社看中出书，简直称不上“成气候”，因为这已成了衡量它在黑客圈分量的试金石。

---

There should be online documentation as well. In fact, the book can start as online documentation. But I don't think that physical books are outmoded yet. Their format is convenient, and the de facto censorship imposed by publishers is a useful if imperfect filter. Bookstores are one of the most important places for learning about new languages.

当然，在线文档也是必不可少的。实际上，这本书最初大可以作为在线手册发布。但我并不认为纸质书已经落伍，其装帧形式依旧便于翻阅，且出版商在无形中设立的门槛虽然并非尽善尽美，却也是一层有效的质量过滤。更何况，书店至今仍是人们结识新编程语言最重要的窗口之一。

---

3 Brevity Given that you can supply the three things any language needs — a free implementation, a book, and something to hack — how do you make a language that hackers will like? One thing hackers like is brevity. Hackers are lazy, in the same way that mathematicians and modernist architects are lazy: they hate anything extraneous. It would not be far from the truth to say that a hacker about to write a program decides what language to use, at least subconsciously, based on the total number of characters he'll have to type. If this isn't precisely how hackers think, a language designer would do well to act as if it were.

3 追求精练
当你备齐了编程语言立足的“三板斧”——免费的编译器（Implementation）、配套教程以及练手项目后，下一步该如何赢得黑客（Hackers）的青睐？答案之一便是“精练”。黑客的“懒”与数学家或现代主义建筑师异曲同工：他们对任何冗余都深恶痛绝。可以毫不夸张地说，一名黑客在动笔写代码前，哪怕只是出于潜意识，往往也会根据敲击键盘的工作量来筛选语言。即便这不完全是黑客的真实想法，语言设计师也最好将其奉为圭臬。

---

It is a mistake to try to baby the user with long-winded expressions that are meant to resemble English. Cobol is notorious for this flaw. A hacker would consider being asked to write add x to y giving z instead of z = x+y as something between an insult to his intelligence and a sin against God.

指望用那种刻意模仿英语的啰嗦辞令来“照顾”用户，完全是误入歧途，Cobol 便是这一弊端的典型反面教材。在黑客（Hacker）看来，如果放着简洁的 z = x+y 不写，非要被逼着写成 add x to y giving z，这不仅是对其智力的侮辱，简直是一种不可饶恕的亵渎。

---

It has sometimes been said that Lisp should use first and rest instead of car and cdr, because it would make programs easier to read. Maybe for the first couple hours. But a hacker can learn quickly enough that car means the first element of a list and cdr means the rest. Using first and rest means 50% more typing. And they are also different lengths, meaning that the arguments won't line up when they're called, as car and cdr often are, in successive lines. I've found that it matters a lot how code lines up on the page. I can barely read Lisp code when it is set in a variable-width font, and friends say this is true for other languages too.

常有人建议 Lisp 应该用 first 和 rest 取代 car 和 cdr，觉得这样更易读。或许对刚上手的头几个小时确实如此，但真正的黑客（hacker）很快就能记住 car 指向列表首元素，而 cdr 指向余下部分。改用 first 和 rest 不仅增加了五成的输入量，更糟的是两者长度不等，导致在连续调用时参数无法齐整对齐。我发现代码的排版对齐至关重要。如果用比例字体（variable-width font）显示，我几乎看不懂 Lisp，朋友们反馈其他语言也有类似的情况。

---

Brevity is one place where strongly typed languages lose. All other things being equal, no one wants to begin a program with a bunch of declarations. Anything that can be implicit, should be. The individual tokens should be short as well. Perl and Common Lisp occupy opposite poles on this question. Perl programs can be almost cryptically dense, while the names of built-in Common Lisp operators are comically long. The designers of Common Lisp probably expected users to have text editors that would type these long names for them. But the cost of a long name is not just the cost of typing it. There is also the cost of reading it, and the cost of the space it takes up on your screen.

论起简洁，强类型语言总是棋输一着。毕竟若无必要，谁也不想在程序一开头就面对排山倒海的变量声明。凡是能省掉的显式交代，都该隐入幕后；代码中的每一个符号也当以短小为美。在这一点上，Perl 和 Common Lisp 恰好是两个极端：Perl 代码紧凑得如同加密电文，而 Common Lisp 的内置算子名却长得让人发笑。或许当年 Common Lisp 的设计者觉得，反正程序员都有能自动补全的编辑器，名字长点也无妨。但长名字的代价可不止于敲击键盘的工夫，更在于阅读时的心智负担，以及对屏幕空间的无端侵占。

---

4 Hackability There is one thing more important than brevity to a hacker: being able to do what you want. In the history of programming languages a surprising amount of effort has gone into preventing programmers from doing things considered to be improper. This is a dangerously presumptuous plan. How can the language designer know what the programmer is going to need to do? I think language designers would do better to consider their target user to be a genius who will need to do things they never anticipated, rather than a bumbler who needs to be protected from himself. The bumbler will shoot himself in the foot anyway. You may save him from referring to variables in another package, but you can't save him from writing a badly designed program to solve the wrong problem, and taking forever to do it.

4 可玩性与自由度（Hackability）
对黑客而言，有一件事比简洁更要命：那就是随心所欲。回顾编程语言的发展史，你会发现开发者们竟耗费了惊人的精力，试图阻止程序员去做那些所谓“不合规”的事。这种先入为主的想法其实很危险。语言设计者凭什么预知程序员的实际需求？与其把用户当成需要被严加看管的笨蛋，不如假设他们是天才，总有一天会去探索你未曾设想的领域。毕竟，笨蛋总有办法搞砸一切。你可以限制他跨包（package）访问变量，却拦不住他用一辈子的时间，写一个架构烂透了的程序去解决一个根本不存在的问题。

---

Good programmers often want to do dangerous and unsavory things. By unsavory I mean things that go behind whatever semantic facade the language is trying to present: getting hold of the internal representation of some high-level abstraction, for example. Hackers like to hack, and hacking means getting inside things and second guessing the original designer.

卓尔不群的程序员往往不甘安分，总想尝试些“出格”的勾当。所谓出格，就是捅破编程语言刻意营造的语义假象（Semantic facade）：比如设法窥探高级抽象背后的底层实现。黑客天生就爱折腾，而这种折腾的本质，就是为了钻进事物内部，去揣摩乃至挑战设计者的初衷。

---

Let yourself be second guessed. When you make any tool, people use it in ways you didn't intend, and this is especially true of a highly articulated tool like a programming language. Many a hacker will want to tweak your semantic model in a way that you never imagined. I say, let them; give the programmer access to as much internal stuff as you can without endangering runtime systems like the garbage collector.

放手让别人去推敲你的设计。每当你打造一个工具，用户总能玩出你意想不到的新花样，像编程语言这种高度精密的工具更是如此。总会有极客想要打破常规，去折腾你从未设想过的语义模型（semantic model）。我的建议是：随他们去吧。只要不破坏垃圾回收（GC）等底层运行系统的稳定性，就把内部机制尽可能多地开放给程序员。

---

In Common Lisp I have often wanted to iterate through the fields of a struct — to comb out references to a deleted object, for example, or find fields that are uninitialized. I know the structs are just vectors underneath. And yet I can't write a general purpose function that I can call on any struct. I can only access the fields by name, because that's what a struct is supposed to mean.

在编写 Common Lisp 时，我常想遍历 struct 的各个字段——比如去剔除那些指向已删对象的失效引用，或是揪出未初始化的字段。我深知 struct 的底层不过是 vector，可我偏偏写不出一个通用的处理函数。由于 struct 的本质定义，我被困在只能通过特定名称去访问字段的局限里。

---

A hacker may only want to subvert the intended model of things once or twice in a big program. But what a difference it makes to be able to. And it may be more than a question of just solving a problem. There is a kind of pleasure here too. Hackers share the surgeon's secret pleasure in poking about in gross innards, the teenager's secret pleasure in popping zits. [2] For boys, at least, certain kinds of horrors are fascinating. Maxim magazine publishes an annual volume of photographs, containing a mix of pin-ups and grisly accidents. They know their audience.

在一个宏大的程序里，黑客或许只想颠覆一两次既定的规则。但这种“能够颠覆”的能力本身，就足以产生翻天覆地的影响。这往往不只是为了解决某个难题，其中更蕴含着一种独特的趣味。黑客们就像外科医生沉迷于解剖脏器，又如青少年热衷于挤掉粉刺，共享着某种隐秘的快感。至少对男性而言，某些带有恐怖色彩的事物总有着莫名的吸引力。正如《Maxim》杂志每年推出的画册，总会将香艳的美女图与惨烈的车祸现场交织在一起——他们太懂自己的读者了。

---

Historically, Lisp has been good at letting hackers have their way. The political correctness of Common Lisp is an aberration. Early Lisps let you get your hands on everything. A good deal of that spirit is, fortunately, preserved in macros. What a wonderful thing, to be able to make arbitrary transformations on the source code.

回溯历史，Lisp 总是能让黑客们如鱼得水、尽情施展。相比之下，Common Lisp 那种循规蹈矩的“政治正确”反倒显得有些格格不入。早期的 Lisp 赋予了开发者触碰一切的自由，所幸这种灵魂在宏（macros）中得以延续。能对源代码进行随心所欲的改造，这感觉真是太棒了。

---

Classic macros are a real hacker's tool — simple, powerful, and dangerous. It's so easy to understand what they do: you call a function on the macro's arguments, and whatever it returns gets inserted in place of the macro call. Hygienic macros embody the opposite principle. They try to protect you from understanding what they're doing. I have never heard hygienic macros explained in one sentence. And they are a classic example of the dangers of deciding what programmers are allowed to want. Hygienic macros are intended to protect me from variable capture, among other things, but variable capture is exactly what I want in some macros.

传统的宏（Classic macros）是那种纯粹的黑客利器：简单、粗犷且充满力量。它们运作的逻辑直观得可爱——你对参数执行一段函数，返回的结果就直接填回调用的位置。相比之下，卫生宏（Hygienic macros）的哲学则南辕北辙，它像是刻意在遮蔽你的视线，唯恐你看清背后的运行机制。我还没见过谁能用一句话就把卫生宏讲透。这种设计是典型的“替程序员做主”，傲慢地规定了哪些功能才该被需要。它们口口声声说要帮我规避变量捕捉（variable capture），可有些时候，我偏偏就需要这种捕捉。

---

A really good language should be both clean and dirty: cleanly designed, with a small core of well understood and highly orthogonal operators, but dirty in the sense that it lets hackers have their way with it. C is like this. So were the early Lisps. A real hacker's language will always have a slightly raffish character.

一种真正顶尖的语言应当兼具“纯粹”与“世俗”：它的底层设计必须纯粹，由一组逻辑严密、互不干扰的核心算子构成；而它的应用边界又必须足够世俗，能让黑客（hackers）按自己的性子随心所欲地折腾。C 语言便是如此，早期的 Lisp 亦然。这种真正属于黑客的语言，骨子里总透着那么一股放荡不羁的野性。


---

A good programming language should have features that make the kind of people who use the phrase "software engineering" shake their heads disapprovingly. At the other end of the continuum are languages like Ada and Pascal, models of propriety that are good for teaching and not much else.

一门优秀的编程语言，总得带点让那些言必称“软件工程”（Software Engineering）的卫道士们直摇头的特性。至于光谱的另一端，则是像 Ada 和 Pascal 这种循规蹈矩的典范——它们是极佳的教学模本，但也仅此而已了。

---

5 Throwaway Programs To be attractive to hackers, a language must be good for writing the kinds of programs they want to write. And that means, perhaps surprisingly, that it has to be good for writing throwaway programs.

5 随手即弃的程序
想要赢得黑客的青睐，一门语言必须能顺手地写出他们真正感兴趣的程序。而这意味着——尽管听起来有些不可思议——它必须非常适合编写那些“随手即弃”的小程序。

---

A throwaway program is a program you write quickly for some limited task: a program to automate some system administration task, or generate test data for a simulation, or convert data from one format to another. The surprising thing about throwaway programs is that, like the "temporary" buildings built at so many American universities during World War II, they often don't get thrown away. Many evolve into real programs, with real features and real users.

所谓“随手写就”（throwaway）的程序，通常是为了处理某些特定任务而快速拼凑出来的：比如搞定某个系统管理任务、为模拟实验生成测试数据，或是进行数据格式转换。然而，这类程序最让人意外的地方在于——就像二战期间美国高校里遍地开花的“临时”建筑一样——它们往往并不会被真的扔掉。相反，许多程序会不断演进，最终长出完整的功能并拥有真实的受众，蜕变为真正的软件。

---

I have a hunch that the best big programs begin life this way, rather than being designed big from the start, like the Hoover Dam. It's terrifying to build something big from scratch. When people take on a project that's too big, they become overwhelmed. The project either gets bogged down, or the result is sterile and wooden: a shopping mall rather than a real downtown, Brasilia rather than Rome, Ada rather than C.

我总觉得，真正伟大的程序往往是自发地生长出来的，而非像胡佛水坝（Hoover Dam）那样起步于宏大的蓝图。平地起高楼的压力常让人望而生畏，一旦摊子铺得太大，开发者便容易陷入迷茫。其结果要么是进度停滞不前，要么是产出一种生硬且缺乏灵魂的工业品：它更像是一座标准化的购物中心，而非充满生活气息的闹市；它是刻板的巴西利亚（Brasilia），而非底蕴深厚的罗马（Rome）；它是繁杂的 Ada 语言，而非灵动的 C 语言。

---

Another way to get a big program is to start with a throwaway program and keep improving it. This approach is less daunting, and the design of the program benefits from evolution. I think, if one looked, that this would turn out to be the way most big programs were developed. And those that did evolve this way are probably still written in whatever language they were first written in, because it's rare for a program to be ported, except for political reasons. And so, paradoxically, if you want to make a language that is used for big systems, you have to make it good for writing throwaway programs, because that's where big systems come from.

想要做出庞大的程序，另一种路径是先写个“抛弃型”的小样，然后不断打磨迭代。这种方式不仅心理压力小，程序架构也能在自然演化中去芜存菁。我相信，若去深究那些巨型软件的出身，大多莫不如此。而这类靠演进成长的代码，往往会一直沿用最初的编程语言，毕竟除非出于公司层面的博弈，很少有人愿意大费周章去重构移植。说来也怪，这便催生了一个悖论：若你想设计一种能承载大系统的语言，就必须先让它在写随手即丢的小程序时足够好用，因为参天大树往往都长在这些不起眼的种子之上。

---

Perl is a striking example of this idea. It was not only designed for writing throwaway programs, but was pretty much a throwaway program itself. Perl began life as a collection of utilities for generating reports, and only evolved into a programming language as the throwaway programs people wrote in it grew larger. It was not until Perl 5 (if then) that the language was suitable for writing serious programs, and yet it was already massively popular.

Perl 是诠释这一理念的绝佳案例。它不仅起初是为了写那些“随手写随手扔”的小程序而生，甚至连它自身也曾像是个临时凑合的产物。最开始，Perl 只是为了生成报表而拼凑的一组工具集，直到人们用它写的脚本越写越长，它才慢慢演变成了一门真正的编程语言。坦白说，直到 Perl 5 问世（甚至更晚），它才算得上能用来开发严肃的项目，可在那之前，它早已红遍半边天了。

---

What makes a language good for throwaway programs? To start with, it must be readily available. A throwaway program is something that you expect to write in an hour. So the language probably must already be installed on the computer you're using. It can't be something you have to install before you use it. It has to be there.

究竟什么样的语言才称得上是编写“一次性程序” (throwaway programs) 的利器？首要条件便是触手可及。既然这类程序往往只需一小时就能写就，那么相应的语言环境理应预装在你的电脑里，而非让你在动手前还要经历一番繁琐的安装。它必须就在手边，随调随用。

---

C was there because it came with the operating system. Perl was there because it was originally a tool for system administrators, and yours had already installed it. Being available means more than being installed, though. An interactive language, with a command-line interface, is more available than one that you have to compile and run separately. A popular programming language should be interactive, and start up fast.

C 语言的胜出是因为它与操作系统如影随形；Perl 的普及则归功于它起初是系统管理员的利器，而你的电脑里早就预装好了。不过，真正的“可用性”并不只是安装完事。比起那些必须经历编译再运行的繁琐语言，一个拥有命令行界面的交互式语言显然更触手可及。一门优秀的流行语言，理应能即时交互，且启动如飞。

---

Another thing you want in a throwaway program is brevity. Brevity is always attractive to hackers, and never more so than in a program they expect to turn out in an hour. 6 Libraries Of course the ultimate in brevity is to have the program already written for you, and merely to call it. And this brings us to what I think will be an increasingly important feature of programming languages: library functions. Perl wins because it has large libraries for manipulating strings. This class of library functions are especially important for throwaway programs, which are often originally written for converting or extracting data.  Many Perl programs probably begin as just a couple library calls stuck together.

写这种“一次性程序”时，简洁是另一个核心诉求。对于黑客来说，简洁永远有着不可抗拒的魅力，尤其是当他们打算在一个小时内收工时。
6 库 当然，最极致的简洁莫过于程序已经替你写好了，你只需直接调用。这就引出了我认为编程语言中一个愈发关键的特性：库函数（library functions）。Perl 之所以能脱颖而出，正是因为它拥有极其丰富的字符串处理库。这类函数库对临时程序至关重要，因为这类程序起初往往只是为了转换或提取数据。许多 Perl 程序在萌芽阶段，可能仅仅是把几个库调用随手拼凑在一起罢了。

---

I think a lot of the advances that happen in programming languages in the next fifty years will have to do with library functions. I think future programming languages will have libraries that are as carefully designed as the core language. Programming language design will not be about whether to make your language strongly or weakly typed, or object oriented, or functional, or whatever, but about how to design great libraries. The kind of language designers who like to think about how to design type systems may shudder at this.

回看未来五十年的技术走向，我相信编程语言的突破将主要发生在类库（Library）函数上。未来的语言，其类库的打磨程度将不亚于核心语法。届时，衡量语言设计的标准不再是纠结于强弱类型、面向对象（Object Oriented）或是函数式（Functional）之争，而在于如何构建卓越的类库。这番话，或许会让那些痴迷于类型系统（Type Systems）架构的专家们感到脊背发凉。

---

It's almost like writing applications! Too bad. Languages are for programmers, and libraries are what programmers need. It's hard to design good libraries. It's not simply a matter of writing a lot of code. Once the libraries get too big, it can sometimes take longer to find the function you need than to write the code yourself. Libraries need to be designed using a small set of orthogonal operators, just like the core language. It ought to be possible for the programmer to guess what library call will do what he needs.

搞得简直像在写业务应用一样，真可惜。语言只是工具，库（libraries）才是程序员的刚需。但设计出优秀的库绝非易事，绝不是堆砌代码那么简单。当库的体量变得过于臃肿，光是翻找某个功能的时间，恐怕都够你自己手写一遍了。库的设计应当遵循核心语言的逻辑，由一组精简且正交（orthogonal）的算子构成。唯有如此，程序员才能凭直觉猜出哪个调用正是他所需要的。

---

Libraries are one place Common Lisp falls short. There are only rudimentary libraries for manipulating strings, and almost none for talking to the operating system. For historical reasons, Common Lisp tries to pretend that the OS doesn't exist. And because you can't talk to the OS, you're unlikely to be able to write a serious program using only the built-in operators in Common Lisp. You have to use some implementation-specific hacks as well, and in practice these tend not to give you everything you want. Hackers would think a lot more highly of Lisp if Common Lisp had powerful string libraries and good OS support.

生态库的匮乏是 Common Lisp 的一块短板。它处理字符串的工具相当简陋，而与操作系统（OS）交互的接口更是几乎交了白卷。出于历史积淀的包袱，Common Lisp 总是试图假装底层系统并不存在。可一旦无法与系统直接对话，你就很难只靠内置算子写出像样的程序，往往得依赖某些特定实现下的 Hack 手段，而这些偏方在实际应用中通常无法尽善尽美。如果 Common Lisp 能拥有强大的字符串库和完善的系统支持，它在黑客心目中的地位肯定会远超现状。

---

7 Syntax Could a language with Lisp's syntax, or more precisely, lack of syntax, ever become popular? I don't know the answer to this question. I do think that syntax is not the main reason Lisp isn't currently popular. Common Lisp has worse problems than unfamiliar syntax. I know several programmers who are comfortable with prefix syntax and yet use Perl by default, because it has powerful string libraries and can talk to the os.

7 语法之争
一种像 Lisp 这样语法极简——或者更确切地说，几乎没有语法——的语言，真的有大红大紫的一天吗？我心中也没个准信。但我坚信，语法绝非挡住 Lisp 流行之路的头号路障。比起那些让人眼生的语法，Common Lisp 身上还有更棘手的软肋。我认识不少程序员，他们对前缀语法（prefix syntax）早已运用自如，但在写代码时还是会习惯性地拿起 Perl。原因很简单：Perl 拥有强大的字符串处理库，而且能和操作系统（OS）打成一片。

---

There are two possible problems with prefix notation: that it is unfamiliar to programmers, and that it is not dense enough. The conventional wisdom in the Lisp world is that the first problem is the real one. I'm not so sure. Yes, prefix notation makes ordinary programmers panic. But I don't think ordinary programmers' opinions matter. Languages become popular or unpopular based on what expert hackers think of them, and I think expert hackers might be able to deal with prefix notation. Perl syntax can be pretty incomprehensible, but that has not stood in the way of Perl's popularity. If anything it may have helped foster a Perl cult.

前缀表示法（prefix notation）有两个潜在的软肋：程序员看着眼生，以及信息密度不够。Lisp 圈子里公认第一个问题才是硬伤，但我对此深表怀疑。诚然，前缀写法会让普通程序员抓狂，可我觉得他们的意见其实无关痛痒。一门语言能否风靡，终究取决于顶尖黑客（expert hackers）的态度，而这群人驾驭前缀表示法根本不在话下。你看 Perl 的语法有时简直像天书，却丝毫没耽误它大红大紫；甚至可以说，这种晦涩反而催生出了一种独特的 Perl 崇拜文化。

---

A more serious problem is the diffuseness of prefix notation. For expert hackers, that really is a problem. No one wants to write (aref a x y) when they could write a[x,y]. In this particular case there is a way to finesse our way out of the problem. If we treat data structures as if they were functions on indexes, we could write (a x y) instead, which is even shorter than the Perl form. Similar tricks may shorten other types of expressions.

更棘手的问题在于前缀表示法（prefix notation）过于啰嗦，这对顶尖黑客（hackers）而言确实是个负担。毕竟，如果能写成简洁的 a[x,y]，谁又愿意忍受 (aref a x y) 这种写法呢？不过，针对这种情况，我们其实可以耍个“花招”：如果将数据结构视为关于索引的函数，代码就能精简为 (a x y)，甚至比 Perl 还要洗练。通过类似的技巧，我们或许也能让其他类型的表达式变得更短小精悍。

---

We can get rid of (or make optional) a lot of parentheses by making indentation significant. That's how programmers read code anyway: when indentation says one thing and delimiters say another, we go by the indentation. Treating indentation as significant would eliminate this common source of bugs as well as making programs shorter.

通过引入“缩进相关”的语法规则，我们可以剔除那些繁琐的括号，或者至少让它们不再是必选项。毕竟，程序员直觉上就是靠缩进来读代码的：当缩进层级与界定符（delimiters）发生冲突时，我们往往会下意识地相信前者。让缩进真正具备语法效力，既能掐灭这种因视觉错觉导致的常见 Bug，也能让代码更显干练。

---

Sometimes infix syntax is easier to read. This is especially true for math expressions. I've used Lisp my whole programming life and I still don't find prefix math expressions natural. And yet it is convenient, especially when you're generating code, to have operators that take any number of arguments. So if we do have infix syntax, it should probably be implemented as some kind of read-macro.

有时候，中缀语法（infix syntax）读起来会更顺手，在处理数学表达式时尤其明显。即便我写了一辈子 Lisp，至今也还是觉得前缀表达式看着别扭。不过，能让操作符支持任意数量的参数确实很方便，特别是在自动生成代码的时候。所以，如果非要引入中缀语法，最好的实现方式或许是将其写成某种读取宏（read-macro）。

---

I don't think we should be religiously opposed to introducing syntax into Lisp, as long as it translates in a well-understood way into underlying s-expressions. There is already a good deal of syntax in Lisp. It's not necessarily bad to introduce more, as long as no one is forced to use it. In Common Lisp, some delimiters are reserved for the language, suggesting that at least some of the designers intended to have more syntax in the future.

我觉得没必要把“反对在 Lisp 中引入语法”当成一种教条，前提是这些语法能清晰地映射回底层的 S-expressions。其实 Lisp 本身就自带了不少语法，再多加点也无妨，只要不强迫大家非用不可就行。你看 Common Lisp 还专门保留了一些定界符，这说明当年的设计者们其实早有打算，想在未来给它添点新花样。

---

One of the most egregiously unlispy pieces of syntax in Common Lisp occurs in format strings; format is a language in its own right, and that language is not Lisp. If there were a plan for introducing more syntax into Lisp, format specifiers might be able to be included in it. It would be a good thing if macros could generate format specifiers the way they generate any other kind of code.

在 Common Lisp 的世界里，最违背 Lisp 哲学（unlispy）的语法莫过于 format 格式化字符串了。format 本质上是寄生在 Lisp 内部的另一门语言，且其逻辑与 Lisp 迥异。倘若我们打算为 Lisp 引入更多语法规则，理应将这些格式化说明符（format specifiers）也纳入其中。如果宏（macros）能像处理普通代码那样去生成这些说明符，那才真是善莫大焉。

---

An eminent Lisp hacker told me that his copy of CLTL falls open to the section format. Mine too. This probably indicates room for improvement. It may also mean that programs do a lot of I/O. 8 Efficiency A good language, as everyone knows, should generate fast code. But in practice I don't think fast code comes primarily from things you do in the design of the language. As Knuth pointed out long ago, speed only matters in certain critical bottlenecks.  And as many programmers have observed since, one is very often mistaken about where these bottlenecks are.

一位顶尖的 Lisp 大牛曾对我提起，他那本《Common Lisp the Language》（CLTL）早已被翻得烂熟，随手一翻准是 format 格式化那一页。我这本也是如此。这或许暗示了该功能仍有优化余地，但也可能说明程序确实承担了繁重的 I/O 任务。
8 效率
众所周知，优秀的语言应当能生成高效的代码。但在实践中，我不认为代码的执行效率主要取决于语言设计。正如 Knuth 早在多年前所言，速度仅在少数关键瓶颈处才显得至关重要。而且此后无数程序员的经验也证明，我们对瓶颈位置的直觉往往并不可靠。

---

So, in practice, the way to get fast code is to have a very good profiler, rather than by, say, making the language strongly typed. You don't need to know the type of every argument in every call in the program. You do need to be able to declare the types of arguments in the bottlenecks. And even more, you need to be able to find out where the bottlenecks are.

说到底，想要写出运行飞快的代码，与其指望强类型（Strongly Typed）这类语言特性，不如配一个趁手的性能分析工具（Profiler）。你没必要给程序里每一处调用的每一个参数都标上类型，真正要紧的是在性能瓶颈处补全类型定义。当然，这一切的前提是，你得先有本事把这些瓶颈给揪出来。

---

One complaint people have had with Lisp is that it's hard to tell what's expensive. This might be true. It might also be inevitable, if you want to have a very abstract language. And in any case I think good profiling would go a long way toward fixing the problem: you'd soon learn what was expensive.

长期以来，人们对 Lisp 的诟病之一就是难以直观地判断代码的性能开销。这确实不假，但如果你追求极高程度的语言抽象，这或许是必须付出的代价。况且，我觉得只要有好的性能分析（Profiling）工具，问题就能迎刃而解：你很快就能摸清哪些操作才是真正的“性能杀手”。

---

Part of the problem here is social. Language designers like to write fast compilers. That's how they measure their skill. They think of the profiler as an add-on, at best. But in practice a good profiler may do more to improve the speed of actual programs written in the language than a compiler that generates fast code. Here, again, language designers are somewhat out of touch with their users. They do a really good job of solving slightly the wrong problem.

这种局限性部分源于社交圈子的审美。编程语言的设计者们总以此为傲：谁能写出运行更快的编译器，谁的技术就更硬。在他们眼里，profiler（性能分析器）充其量只是个附属挂件。但在现实世界中，一个出色的 profiler 对程序运行效率的贡献，往往远超那些只会生成高效代码的编译器。说到底，设计者们还是有些脱离群众了——他们确实解决了不少难题，可惜在准头上差了那么一点。

---

It might be a good idea to have an active profiler — to push performance data to the programmer instead of waiting for him to come asking for it. For example, the editor could display bottlenecks in red when the programmer edits the source code. Another approach would be to somehow represent what's happening in running programs.

或许我们该引入一种“主动式”的性能分析工具（active profiler），让性能数据主动找上门，而非等程序员想起时才去翻阅。想象一下，当你正敲着代码，编辑器能实时用醒目的红色标出性能瓶颈；或者换种思路，设法将程序运行时的动态直观地呈现出来。

---

This would be an especially big win in server-based applications, where you have lots of running programs to look at. An active profiler could show graphically what's happening in memory as a program's running, or even make sounds that tell what's happening.

这一进步对于服务器端应用而言意义非凡，毕竟那里有海量的运行程序值得复盘。有了活跃的 Profiler（分析器），我们不仅能通过可视化图形直观监测程序运行时的内存动态，甚至还能通过音效来“听”出程序的实时动向。

---

Sound is a good cue to problems. In one place I worked, we had a big board of dials showing what was happening to our web servers. The hands were moved by little servomotors that made a slight noise when they turned. I couldn't see the board from my desk, but I found that I could tell immediately, by the sound, when there was a problem with a server.

声音往往是察觉故障的绝佳信号。我以前工作的地方有一块巨大的仪表盘，上面布满了显示 Web 服务器实时状态的刻度盘。表针转动时，驱动它们的伺服电机（Servomotors）会发出细微的声响。虽然在座位上看不见仪表盘，但我发现自己只要听声音，就能瞬间察觉到服务器的异样。

---

It might even be possible to write a profiler that would automatically detect inefficient algorithms. I would not be surprised if certain patterns of memory access turned out to be sure signs of bad algorithms. If there were a little guy running around inside the computer executing our programs, he would probably have as long and plaintive a tale to tell about his job as a federal government employee. I often have a feeling that I'm sending the processor on a lot of wild goose chases, but I've never had a good way to look at what it's doing.

我们甚至有望写出一种能自动识别低效算法的分析器（profiler）。我敢打赌，某些特定的内存访问模式，本身就是算法拙劣的铁证。如果电脑里真住着一个帮我们跑程序的小人，他对自己这份差事的满腹牢骚，恐怕比政府办事员的抱怨还要冗长凄惨。我总觉得自己在派处理器去干各种徒劳的体力活，却始终没能找到一个好法子，去真切地瞧一瞧它忙碌的身影。


---

A number of Lisps now compile into byte code, which is then executed by an interpreter. This is usually done to make the implementation easier to port, but it could be a useful language feature. It might be a good idea to make the byte code an official part of the language, and to allow programmers to use inline byte code in bottlenecks. Then such optimizations would be portable too.

如今不少 Lisp 方言都会先编译成 byte code（字节码），再交给解释器去执行。这种做法起初大多是为了方便跨平台移植，但其实它完全可以演变为一项强大的语言特性。如果我们把字节码纳入官方标准，并允许开发者在性能瓶颈处直接嵌入内联字节码，那么即便是这类底层优化，也能在不同系统间通行无阻了。

---

The nature of speed, as perceived by the end-user, may be changing. With the rise of server-based applications, more and more programs may turn out to be i/o-bound. It will be worth making i/o fast. The language can help with straightforward measures like simple, fast, formatted output functions, and also with deep structural changes like caching and persistent objects.

用户对“速度”的直观感受或许正经历一场本质的变革。随着服务端应用的崛起，程序的性能瓶颈正愈发向 I/O 环节偏移。因此，提升 I/O 效率变得至关重要。编程语言既可以从细微处着手，提供简洁高效的格式化输出函数；也能从底层架构发力，引入缓存（Caching）与持久化对象（Persistent Objects）等深层机制。

---

Users are interested in response time. But another kind of efficiency will be increasingly important: the number of simultaneous users you can support per processor. Many of the interesting applications written in the near future will be server-based, and the number of users per server is the critical question for anyone hosting such applications. In the capital cost of a business offering a server-based application, this is the divisor.

用户固然在意响应速度，但另一种效率正变得愈发关键：单台处理器能同时承载多少用户。不久后，大多数亮眼的程序都将跑在服务器上，而对开发者而言，服务器的负载上限就是命门。在衡量这类业务的硬件投入时，这个数字直接决定了平摊到每个用户头上的成本。

---

For years, efficiency hasn't mattered much in most end-user applications. Developers have been able to assume that each user would have an increasingly powerful processor sitting on their desk. And by Parkinson's Law, software has expanded to use the resources available. That will change with server-based applications.

过去很长一段时间，大多数终端应用并不怎么在意效率。开发者总觉得用户桌上的电脑性能会一代比一代强。就像帕金森定律（Parkinson's Law）描述的那样，软件规模随资源增长而不断膨胀，直到填满所有空间。但随着服务端应用的兴起，这种“理所当然”的现状即将终结。

---

In that world, the hardware and software will be supplied together. For companies that offer server-based applications, it will make a very big difference to the bottom line how many users they can support per server.

在未来的那个世界，软硬件将不再分家。对于那些提供云端应用（Server-based applications）的公司而言，单台服务器所能承载的用户规模，将直接决定其最终利润（Bottom line）的厚薄。

---

In some applications, the processor will be the limiting factor, and execution speed will be the most important thing to optimize. But often memory will be the limit; the number of simultaneous users will be determined by the amount of memory you need for each user's data. The language can help here too. Good support for threads will enable all the users to share a single heap. It may also help to have persistent objects and/or language level support for lazy loading.

在某些应用场景下，性能瓶颈出在处理器上，此时优化执行速度便是头等大事。但更多时候，内存才是真正的制约因素：能承载多少并发用户，往往取决于每个用户数据所占用的内存空间。好在编程语言能为此出份力。对线程（threads）的优秀支持能让所有用户共享同一个堆（heap）；此外，引入持久化对象（persistent objects）或利用语言层面的延迟加载（lazy loading）机制，也能有效缓解内存压力。

---

9 Time The last ingredient a popular language needs is time. No one wants to write programs in a language that might go away, as so many programming languages do. So most hackers will tend to wait until a language has been around for a couple years before even considering using it.

9 时间。成就一门流行语言的最后一道配料，是时间的沉淀。没人愿意把心血倾注在一门随时可能夭折的语言上，而这种昙花一现的情况在编程界层出不穷。因此，大多数黑客（Hackers）往往会先观望个两三年，直到确认这门语言站稳了脚跟，才会真正考虑上手。

---

Inventors of wonderful new things are often surprised to discover this, but you need time to get any message through to people. A friend of mine rarely does anything the first time someone asks him. He knows that people sometimes ask for things that they turn out not to want. To avoid wasting his time, he waits till the third or fourth time he's asked to do something; by then, whoever's asking him may be fairly annoyed, but at least they probably really do want whatever they're asking for.

那些奇思妙想的发明家们总会惊讶地发现，想让人们真正接收并理解一条信息，其实是需要时间的。我有个朋友，别人第一次找他办事时他几乎从不应允。他深知人们有时只是一时兴起，提出的要求未必是真心想要。为了不白费功夫，他总要等到对方求他三四回才肯出手。虽然那时候对方可能已经火冒三丈了，但起码能确定，他们这回是真的铁了心想要那件东西。

---

Most people have learned to do a similar sort of filtering on new things they hear about. They don't even start paying attention until they've heard about something ten times. They're perfectly justified: the majority of hot new whatevers do turn out to be a waste of time, and eventually go away. By delaying learning VRML, I avoided having to learn it at all.

大多数人早已练就了一套筛选新事物的本领：除非一件事在耳边出现过十次，否则绝不轻易分神。这种做法不无道理，毕竟多数所谓的“当红炸子鸡”到头来不过是虚度光阴，终会烟消云散。就像当年我迟迟没去钻研 VRML，结果反倒省了这份差事，压根儿没必要学了。

---

So anyone who invents something new has to expect to keep repeating their message for years before people will start to get it. We wrote what was, as far as I know, the first web-server based application, and it took us years to get it through to people that it didn't have to be downloaded. It wasn't that they were stupid.

任何新事物的发明者都得做好心理准备：在大家真正开窍之前，你可能需要花上好几年时间不断重复你的主张。当年我们开发了据我所知的第一个 Web-server based application（基于 Web 服务器的应用），结果费了数年口舌才让人们搞明白，这玩意儿根本不需要下载。倒不是因为大家反应迟钝，事实就是如此。

---

They just had us tuned out. The good news is, simple repetition solves the problem. All you have to do is keep telling your story, and eventually people will start to hear. It's not when people notice you're there that they pay attention; it's when they notice you're still there.

他们只是自动屏蔽了我们的声音。好在简单的‘重复’就能化解困局。你只需持之以恒地讲述你的故事，大家终会侧耳倾听。真正能打动人心的，并非你初露锋芒的时刻，而是人们发现你始终坚守在那里的瞬间。


---

It's just as well that it usually takes a while to gain momentum. Most technologies evolve a good deal even after they're first launched — programming languages especially. Nothing could be better, for a new techology, than a few years of being used only by a small number of early adopters. Early adopters are sophisticated and demanding, and quickly flush out whatever flaws remain in your technology. When you only have a few users you can be in close contact with all of them. And early adopters are forgiving when you improve your system, even if this causes some breakage.

新技术起步慢一点，其实未尝不可。任何技术在问世后都要经历漫长的打磨，编程语言 (Programming Languages) 更是如此。对一项新技术而言，最好的开局莫过于在头几年里只服务一小群“早期采用者” (Early adopters)。这群人眼光毒辣、要求极高，能帮你迅速揪出潜藏的缺陷。由于用户寥寥，你可以和每个人保持密切沟通；而且他们对系统的更迭非常宽容，即便你的改进偶尔会搞坏旧的功能，他们也能报以理解。

---

There are two ways new technology gets introduced: the organic growth method, and the big bang method. The organic growth method is exemplified by the classic seat-of-the-pants underfunded garage startup. A couple guys, working in obscurity, develop some new technology. They launch it with no marketing and initially have only a few (fanatically devoted) users. They continue to improve the technology, and meanwhile their user base grows by word of mouth. Before they know it, they're big.

新技术的问世通常遵循两种路径：一种是“有机增长”（organic growth），另一种则是“大爆炸”（big bang）。有机增长的典型代表是那些在车库里白手起家的创业公司——没什么资金，全凭一股直觉和闯劲。几个伙伴在无人知晓的角落里捣鼓出新技术，没做任何市场推广就推向了世界，起初只有寥寥数位拥趸。随着技术不断迭代，用户也靠着口碑口口相传。不知不觉间，他们已然成为了巨头。


---

The other approach, the big bang method, is exemplified by the VC-backed, heavily marketed startup. They rush to develop a product, launch it with great publicity, and immediately (they hope) have a large user base.

另一种则是‘大爆炸’模式，那些背靠风险投资（VC）、宣发势头强劲的初创公司便是典型。他们争分夺秒地赶制产品，在万众瞩目中高调亮相，满心期待着上线即巅峰，瞬间收割海量用户。

---

Generally, the garage guys envy the big bang guys. The big bang guys are smooth and confident and respected by the VCs. They can afford the best of everything, and the PR campaign surrounding the launch has the side effect of making them celebrities. The organic growth guys, sitting in their garage, feel poor and unloved. And yet I think they are often mistaken to feel sorry for themselves.

通常情况下，‘车库派’总是羡慕那些‘大阵仗’玩家。后者处事圆滑、自信满满，是 VC（风险投资人）眼中的红人。他们出入皆顶配，产品发布时的公关攻势顺便还把他们包装成了明星。相比之下，守着车库、靠有机增长（Organic growth）慢慢爬坡的创业者，总觉得自己落魄且无人问津。但我认为，这种自怜其实大可不必。

---

Organic growth seems to yield better technology and richer founders than the big bang method. If you look at the dominant technologies today, you'll find that most of them grew organically. This pattern doesn't only apply to companies. You see it in sponsored research too. Multics and Common Lisp were big-bang projects, and Unix and MacLisp were organic growth projects.

比起毕其功于一役的“大爆炸”模式，细水长流的有机增长（Organic growth）似乎更能孕育出顶尖的技术和身家丰厚的创始人。纵观时下那些引领潮流的技术，大多走的是这条路。这种规律不仅局限于商业公司，在科研项目中同样适用：Multics 和 Common Lisp 曾是野心勃勃的宏大工程，而 Unix 和 MacLisp 则是顺应需求自然生长出来的杰作。

---

10 Redesign "The best writing is rewriting," wrote E. B. White.  Every good writer knows this, and it's true for software too. The most important part of design is redesign. Programming languages, especially, don't get redesigned enough.

10 重塑之道
正如 E. B. White 所言：“好文章都是改出来的。”凡是优秀的创作者都深谙此理，软件开发亦是同理。设计的精髓不在于初稿，而在于不断的重塑（Redesign）。遗憾的是，编程语言往往缺乏这种推倒重来的勇气与磨砺。

---

To write good software you must simultaneously keep two opposing ideas in your head. You need the young hacker's naive faith in his abilities, and at the same time the veteran's skepticism. You have to be able to think how hard can it be?

写出好软件的秘诀，在于脑中能同时容纳两种截然相反的观念：既要像初出茅庐的黑客（Hacker）那样，对自己的能力怀有一种近乎天真的自信；又要像身经百战的老兵，时刻保持审慎与怀疑。你得有那股子劲头，敢轻描淡写地问出一句：“这能有多难？”

---

with one half of your brain while thinking it will never work with the other. The trick is to realize that there's no real contradiction here. You want to be optimistic and skeptical about two different things.

你的半边大脑投身其中，另半边大脑却在唱反调，觉得这事儿没戏。关键在于你要明白，这其间并无冲突。你只是在针对不同的两件事，分别保持着乐观与审慎。

---

You have to be optimistic about the possibility of solving the problem, but skeptical about the value of whatever solution you've got so far. People who do good work often think that whatever they're working on is no good. Others see what they've done and are full of wonder, but the creator is full of worry. This pattern is no coincidence: it is the worry that made the work good.

面对难题，你既要怀揣破局的乐观，又要对当下的解法保持警惕。那些成就不凡的人，往往总觉得手头的活儿还差点意思。旁人看罢满眼惊艳，创作者内心却如履薄冰。这种反差并非巧合：恰恰是这份对完美的焦虑，淬炼出了作品的深度。

---

If you can keep hope and worry balanced, they will drive a project forward the same way your two legs drive a bicycle forward. In the first phase of the two-cycle innovation engine, you work furiously on some problem, inspired by your confidence that you'll be able to solve it. In the second phase, you look at what you've done in the cold light of morning, and see all its flaws very clearly. But as long as your critical spirit doesn't outweigh your hope, you'll be able to look at your admittedly incomplete system, and think, how hard can it be to get the rest of the way?, thereby continuing the cycle.

若能让憧憬与忧虑并行不悖，它们便会如双足蹬车一般，合力驱动项目前行。在‘双周期创新引擎’（two-cycle innovation engine）的第一阶段，你满怀必胜的信心，没日没夜地钻研难题；到了第二阶段，当你在翌日清晨的冷光下复盘，作品的瑕疵便会一览无余。然而，只要这种批判精神不曾压倒心中的希望，你就能坦然面对眼前这个尚不完美的系统，心想：‘剩下的路，又能有多难呢？’于是，创新的轮转便得以周而复始。

---

It's tricky to keep the two forces balanced. In young hackers, optimism predominates. They produce something, are convinced it's great, and never improve it. In old hackers, skepticism predominates, and they won't even dare to take on ambitious projects.

想要平衡这两种力量绝非易事。年轻的黑客（hackers）往往盲目乐观，东西刚做出来就孤芳自赏，觉得大功告成，从此不再精进；而老练的黑客又容易陷入怀疑主义，面对那些宏大的项目，甚至连出手的勇气都消磨殆尽了。

---

Anything you can do to keep the redesign cycle going is good. Prose can be rewritten over and over until you're happy with it. But software, as a rule, doesn't get redesigned enough. Prose has readers, but software has users.

尽一切努力让“迭代重塑”的循环转动起来，这总归是好的。文字可以反复推敲润色，直至心意相通；但软件（Software）往往缺乏足够的推倒重来。毕竟，文字面对的是读者，而软件面对的是用户。

---

If a writer rewrites an essay, people who read the old version are unlikely to complain that their thoughts have been broken by some newly introduced incompatibility. Users are a double-edged sword. They can help you improve your language, but they can also deter you from improving it. So choose your users carefully, and be slow to grow their number. Having users is like optimization: the wise course is to delay it. Also, as a general rule, you can at any given time get away with changing more than you think. Introducing change is like pulling off a bandage: the pain is a memory almost as soon as you feel it.

作家重写文章时，读者鲜会抱怨新旧版本的出入打断了思绪。用户亦是双刃剑：他们能助你打磨语言，也会成为你进化的掣肘。因此，请务必审慎挑选用户，且不必急于扩张规模。积累用户正如进行性能优化（optimization）：上策是尽可能推迟。此外，一条普适的法则是：在任何阶段，你所能承受的变革力度往往比预想中更大。引入变革好比撕掉创口贴：痛感方才袭来，便已随风而去。

---

Everyone knows that it's not a good idea to have a language designed by a committee. Committees yield bad design. But I think the worst danger of committees is that they interfere with redesign. It is so much work to introduce changes that no one wants to bother.

众所周知，靠委员会（Committee）来设计语言绝非良策。这种模式往往催生平庸。但在我看来，委员会最致命的缺陷在于它扼杀了推倒重来的可能。由于推动任何改动都极其费时费力，到最后，根本没人想去趟这道浑水。

---

Whatever a committee decides tends to stay that way, even if most of the members don't like it. Even a committee of two gets in the way of redesign. This happens particularly in the interfaces between pieces of software written by two different people. To change the interface both have to agree to change it at once. And so interfaces tend not to change at all, which is a problem because they tend to be one of the most ad hoc parts of any system.

一旦委员会拍了板，事情往往就此定型，哪怕大多数成员并不满意。哪怕只有两个人的小组，也会成为重构的绊脚石。这种现象在两个开发者交界的接口（Interface）处尤为突出。想要修改接口，必须双方同时点头，这导致接口往往纹丝不动。可问题在于，接口通常是系统中最随性、最缺乏规划的部分，最需要推倒重来。

---

One solution here might be to design systems so that interfaces are horizontal instead of vertical — so that modules are always vertically stacked strata of abstraction. Then the interface will tend to be owned by one of them. The lower of two levels will either be a language in which the upper is written, in which case the lower level will own the interface, or it will be a slave, in which case the interface can be dictated by the upper level.

针对这个问题，一种对策是重新设计系统架构，将‘接口’（interface）从纵向耦合转为横向切分——让模块像地层一样，在垂直维度上逐层抽象堆叠。如此一来，接口的控制权便能明确归属于某一侧。若底层是承载上层的编程语言，则由底层主导接口；若底层仅作为执行指令的从属单元，接口的定义权则交由上层掌控。

---

11 Lisp What all this implies is that there is hope for a new Lisp.  There is hope for any language that gives hackers what they want, including Lisp. I think we may have made a mistake in thinking that hackers are turned off by Lisp's strangeness. This comforting illusion may have prevented us from seeing the real problem with Lisp, or at least Common Lisp, which is that it sucks for doing what hackers want to do. A hacker's language needs powerful libraries and something to hack. Common Lisp has neither. A hacker's language is terse and hackable. Common Lisp is not.

11 Lisp 这一切都预示着，新一代 Lisp 仍有希望。事实上，任何能够投黑客（hackers）所好的语言都大有可为，Lisp 也不例外。我觉得我们一直有个误区，以为黑客是被 Lisp 的特立独行给劝退了。这种自我安慰的假象让我们忽略了 Lisp（至少是 Common Lisp）真正的软肋：它在实现黑客的奇思妙想时实在太难用了。黑客需要的语言，得有强大的库支撑，还得有值得折腾（hack）的内容，而 Common Lisp 两样都不沾边。黑客的语言应当是简练且易于改写的，Common Lisp 显然还没做到这一点。

---

The good news is, it's not Lisp that sucks, but Common Lisp. If we can develop a new Lisp that is a real hacker's language, I think hackers will use it. They will use whatever language does the job. All we have to do is make sure this new Lisp does some important job better than other languages.

好消息是，并不是 Lisp 本身没落了，问题出在 Common Lisp 身上。如果我们能打造出一种真正契合黑客（hacker）精神的新 Lisp，我相信大家会重拾它。黑客从不排斥任何好用的工具，我们要做的，就是确保这种新 Lisp 能在某些关键领域展现出无可比拟的优势。

---

History offers some encouragement. Over time, successive new programming languages have taken more and more features from Lisp. There is no longer much left to copy before the language you've made is Lisp. The latest hot language, Python, is a watered-down Lisp with infix syntax and no macros. A new Lisp would be a natural step in this progression.

历史总能给人以慰藉。纵观技术更迭，一代代新编程语言正不断从 Lisp 中汲取养分。时至今日，如果你想发明一门新语言，恐怕还没等抄完它的特性，你就已经写出了另一个 Lisp。就拿时下流行的 Python 来说，它本质上就是一个去掉了宏（macros）、改用中缀语法的“稀释版”Lisp。顺着这条演进脉络走下去，一种新 Lisp 的诞生不过是水到渠成的事。

---

I sometimes think that it would be a good marketing trick to call it an improved version of Python. That sounds hipper than Lisp. To many people, Lisp is a slow AI language with a lot of parentheses. Fritz Kunze's official biography carefully avoids mentioning the L-word.  But my guess is that we shouldn't be afraid to call the new Lisp Lisp. Lisp still has a lot of latent respect among the very best hackers — the ones who took 6.001 and understood it, for example. And those are the users you need to win.

有时我倒觉得，把这玩意儿包装成“Python 升级版”会是个聪明的营销噱头，毕竟这名头听起来可比 Lisp 潮多了。在不少人眼里，Lisp 既慢又是堆满了括号的陈旧 AI 语言，连 Fritz Kunze 的官方传记都得避重就轻，绝口不提那个“L 开头的词”。但我直觉认为，咱们没必要羞于为新一代 Lisp 正名。在那些顶尖黑客——比如上过 6.001 课程且心领神会的大牛们心中，Lisp 依然享有极高的隐形地位。而这群人，才是你真正需要去攻占的核心阵地。

---

In "How to Become a Hacker," Eric Raymond describes Lisp as something like Latin or Greek — a language you should learn as an intellectual exercise, even though you won't actually use it: Lisp is worth learning for the profound enlightenment experience you will have when you finally get it; that experience will make you a better programmer for the rest of your days, even if you never actually use Lisp itself a lot.

在《如何成为一名黑客》中，Eric Raymond 把 Lisp 比作编程界的拉丁语或希腊语。他认为，即便你这辈子都不怎么用它，也该把它当作一种思维训练去接触。Lisp 的价值在于，当你最终参透它的那一刻，那种醍醐灌顶的启迪会让你受用终身。即便你此后再也不碰 Lisp，这种积淀也会让你在未来的职业生涯中成为一名更出色的开发者。

---

If I didn't know Lisp, reading this would set me asking questions. A language that would make me a better programmer, if it means anything at all, means a language that would be better for programming.

若非深谙 Lisp，读到此处难免心生困惑。所谓一门能让你脱胎换骨的语言，其核心真谛无非在于：它本身就是一种更纯粹、更卓越的编程利器。

---

And that is in fact the implication of what Eric is saying. As long as that idea is still floating around, I think hackers will be receptive enough to a new Lisp, even if it is called Lisp. But this Lisp must be a hacker's language, like the classic Lisps of the 1970s. It must be terse, simple, and hackable. And it must have powerful libraries for doing what hackers want to do now.

这正是 Eric 话里的深意。只要那个念头还在人们脑海中闪现，我相信黑客们就依然会对一种新的 Lisp 敞开怀抱，哪怕它沿用了旧名。但这种 Lisp 必须是纯正的黑客语言，重现 70 年代经典 Lisp 的神韵：精干、纯粹、随心所欲。此外，它还得配有强大的库，能利落地搞定当下黑客们关心的那些事儿。

---

In the matter of libraries I think there is room to beat languages like Perl and Python at their own game. A lot of the new applications that will need to be written in the coming years will be server-based applications . There's no reason a new Lisp shouldn't have string libraries as good as Perl, and if this new Lisp also had powerful libraries for server-based applications, it could be very popular.

谈到函数库，我认为我们完全有机会在 Perl 和 Python 的拿手好戏上一较高下。未来几年，大量新涌现的需求都将集中在服务端应用。没理由让一种现代的 Lisp 在字符串处理上逊色于 Perl，如果它还能为服务端应用提供强有力的库支持，那么它大有可为，甚至能风靡一时。

---

Real hackers won't turn up their noses at a new tool that will let them solve hard problems with a few library calls. Remember, hackers are lazy. It could be an even bigger win to have core language support for server-based applications. For example, explicit support for programs with multiple users, or data ownership at the level of type tags.

真正的黑客（hacker）绝不会排斥能帮他们省事的新工具——只要调几个库函数就能搞定棘手难题，何乐而不为？别忘了，黑客生性“懒惰”。如果编程语言能从核心层面支持服务端应用，那才叫真正的突破。比如，原生支持多用户并发，或者在类型标签（type tags）的维度直接定义数据归属权。

---

Server-based applications also give us the answer to the question of what this new Lisp will be used to hack. It would not hurt to make Lisp better as a scripting language for Unix. (It would be hard to make it worse.) But I think there are areas where existing languages would be easier to beat. I think it might be better to follow the model of Tcl, and supply the Lisp together with a complete system for supporting server-based applications. Lisp is a natural fit for server-based applications. Lexical closures provide a way to get the effect of subroutines when the ui is just a series of web pages. S-expressions map nicely onto html, and macros are good at generating it. There need to be better tools for writing server-based applications, and there needs to be a new Lisp, and the two would work very well together.

这种新一代 Lisp 究竟该拿来折腾点什么？基于服务器的应用（Server-based applications）给了我们答案。把 Lisp 改进成更易用的 Unix 脚本语言固然不错（反正也很难变得比现在更糟了），但我认为，在另一些领域击败现有语言会更轻松。与其死磕脚本，不如效仿 Tcl 的模式，直接提供一套深度集成服务器端应用支持的 Lisp 系统。毕竟，Lisp 与服务器端开发简直是天作之合：当 UI 简化为一系列网页时，词法闭包（Lexical closures）正好能模拟出子程序的效果；S-表达式（S-expressions）与 HTML 的结构天然契合，宏（Macros）更是生成代码的利器。既然我们需要更称手的服务器开发工具，也需要一种进化的 Lisp，那何不让两者双剑合璧？

---

12 The Dream Language By way of summary, let's try describing the hacker's dream language. The dream language is beautiful , clean, and terse. It has an interactive toplevel that starts up fast. You can write programs to solve common problems with very little code.  Nearly all the code in any program you write is code that's specific to your application. Everything else has been done for you.

12 理想的语言
总而言之，让我们试着勾勒一下黑客心目中理想的编程语言。它应该是优美、纯净且干练的。它配备了响应极快的交互式解释器（interactive toplevel），让你随手就能写出解决问题的精简代码。在你开发的任何程序里，几乎每一行代码都直指应用的核心逻辑，至于琐碎的底层细节，语言本身早已为你打理妥当。

---

The syntax of the language is brief to a fault. You never have to type an unnecessary character, or even to use the shift key much. Using big abstractions you can write the first version of a program very quickly. Later, when you want to optimize, there's a really good profiler that tells you where to focus your attention. You can make inner loops blindingly fast, even writing inline byte code if you need to.

这门语言的语法简练得近乎执拗。你不仅无需敲入任何冗余字符，甚至连 Shift 键都很少用到。得益于极高的抽象能力，初版程序的开发可谓一气呵成。到了性能调优阶段，强大的 Profiler 会精准指出瓶颈所在。你可以将内层循环压榨出极致性能，哪怕是手写内联字节码（Inline Byte Code）也不在话下。

---

There are lots of good examples to learn from, and the language is intuitive enough that you can learn how to use it from examples in a couple minutes. You don't need to look in the manual much. The manual is thin, and has few warnings and qualifications.

这里有大量极具参考价值的范例，且语言本身足够直观，不出几分钟你就能照猫画虎上手实操。你几乎不必翻阅手册，因为它不仅薄得可以，而且也没什么条条框框的警告或繁琐的限制说明。

---

The language has a small core, and powerful, highly orthogonal libraries that are as carefully designed as the core language. The libraries all work well together; everything in the language fits together like the parts in a fine camera. Nothing is deprecated, or retained for compatibility. The source code of all the libraries is readily available. It's easy to talk to the operating system and to applications written in other languages.

这门语言的内核极简，却配有一套功能强悍且互不干扰（orthogonal）的库，其设计造诣与核心语言如出一辙。这些库之间配合默契，整门语言的构件就像精密相机里的零件一般，咬合得严丝合缝。这里没有过时的糟粕，也没有为了照顾旧版而留下的累赘。所有库的源码都清晰可见，让你能轻而易举地与操作系统或其它语言编写的程序沟通无间。

---

The language is built in layers. The higher-level abstractions are built in a very transparent way out of lower-level abstractions, which you can get hold of if you want. Nothing is hidden from you that doesn't absolutely have to be. The language offers abstractions only as a way of saving you work, rather than as a way of telling you what to do. In fact, the language encourages you to be an equal participant in its design. You can change everything about it, including even its syntax, and anything you write has, as much as possible, the same status as what comes predefined.

这门语言的构建层次分明。高层抽象完全透明地生长于底层之上，只要你愿意，随时可以深入底层一探究竟。除非万不得已，否则这里没有任何秘密。它提供抽象（Abstractions）并非为了发号施令，而仅仅是为了帮你省去琐碎的工作。事实上，它甚至鼓励你以平等的身分参与到语言的设计中来。你可以重塑它的一切，哪怕是语法（Syntax）；而你亲手写下的每一行代码，在地位上都与那些预定义的系统规范平起平坐。

---

Notes [1]  Macros very close to the modern idea were proposed by Timothy Hart in 1964, two years after Lisp 1.5 was released. What was missing, initially, were ways to avoid variable capture and multiple evaluation; Hart's examples are subject to both.

注 [1] 现代意义上的宏（Macros）概念，最早可追溯到 Timothy Hart 在 1964 年的提议，那是 Lisp 1.5 问世后的第二年。不过，最初的设计还不完善，尚未考虑到如何规避变量捕捉（variable capture）和重复求值（multiple evaluation）的陷阱；Hart 当时给出的示例代码，在这两点上都留下了隐患。

---

[2]  In When the Air Hits Your Brain, neurosurgeon Frank Vertosick recounts a conversation in which his chief resident, Gary, talks about the difference between surgeons and internists ("fleas"): Gary and I ordered a large pizza and found an open booth. The chief lit a cigarette. "Look at those goddamn fleas, jabbering about some disease they'll see once in their lifetimes. That's the trouble with fleas, they only like the bizarre stuff. They hate their bread and butter cases. That's the difference between us and the fucking fleas. See, we love big juicy lumbar disc herniations, but they hate hypertension...." It's hard to think of a lumbar disc herniation as juicy (except literally). And yet I think I know what they mean. I've often had a juicy bug to track down. Someone who's not a programmer would find it hard to imagine that there could be pleasure in a bug.

[2] 在《神经外科的黑色喜剧》（When the Air Hits Your Brain）一书中，神经外科医生 Frank Vertosick 记录了他与住院总医师 Gary 的一段对话，聊的是外科医生与内科医生（被戏称为“跳蚤”）的区别：我和 Gary 点了份大披萨，找了个空位。他点起烟说：“瞧瞧那帮该死的跳蚤，整天在那儿瞎白活一些一辈子都碰不上几回的疑难杂症。这就是他们的毛病——只对怪病感兴趣，却对那些最基本的‘家常活儿’（bread and butter cases）嗤之以鼻。这就是咱们和那帮混蛋跳蚤的区别：咱们就爱看那种大块、流油的腰椎间盘突出，他们却连高血压都嫌烦……” 虽然除了字面意思外，很难把腰椎间盘突出和“流油、肥美”这种词联系在一起，但我完全能理解那种感觉。我也经常遇到那种让人见猎心喜、想要一探究竟的“极品”Bug。对外行来说，很难想象解决一个 Bug 居然也能带来快感。

---

Surely it's better if everything just works. In one way, it is. And yet there is undeniably a grim satisfaction in hunting down certain sorts of bugs. Postscript Version Arc Five Questions about Language Design How to Become a Hacker Japanese Translation

如果万物都能运转如常，那自然再好不过。某种程度上确实如此，但在追捕某些特定 Bug 的过程中，那种难以言喻的、冷酷的成就感也同样令人着迷。
Postscript (后记)
Version Arc (Arc 版本)
关于语言设计的五个问题
如何成为一名 Hacker (黑客)
日文翻译

---
