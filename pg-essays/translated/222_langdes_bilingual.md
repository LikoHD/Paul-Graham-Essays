---
title: "Five Questions about Language Design"
title_zh: "关于语言设计的五个问题"
slug: langdes
date: "May 2001"
url: https://www.paulgraham.com/langdes.html
---

# Five Questions about Language Design
## 关于语言设计的五个问题

(These are some notes I made for a panel discussion on programming language design at MIT on May 10, 2001.) 1. Programming Languages Are for People. Programming languages are how people talk to computers.  The computer would be just as happy speaking any language that was unambiguous.  The reason we have high level languages is because people can't deal with machine language.  The point of programming languages is to prevent our poor frail human brains from being overwhelmed by a mass of detail.

(这些笔记整理自我 2001 年 5 月 10 日在麻省理工学院 (MIT) 编程语言设计研讨会上的发言内容。) 
 1. 编程语言，归根结底是为人而生的。它是连接人与机器的沟通媒介。对于计算机而言，只要指令清晰无误，它并不在乎语言的形式。之所以诞生高级语言 (High-level languages)，是因为人类的认知无法直接驾驭冰冷的机器码 (Machine language)。编程语言的核心价值，就是为了保护我们这颗脆弱且精力有限的大脑，使其不至于在浩如烟海的细节中彻底迷失。

---

Architects know that some kinds of design problems are more personal than others.  One of the cleanest, most abstract design problems is designing bridges.  There your job is largely a matter of spanning a given distance with the least material.  The other end of the spectrum is designing chairs.  Chair designers have to spend their time thinking about human butts.

在建筑师眼中，设计问题的“私密性”各不相同。最纯粹也最抽象的课题莫过于造桥，你的核心任务非常明确：用最省的料，跨最远的距离。而天平的另一端则是设计椅子——这活儿可就接地气多了，设计师得成天琢磨人的屁股。

---

Software varies in the same way. Designing algorithms for routing data through a network is a nice, abstract problem, like designing bridges.  Whereas designing programming languages is like designing chairs: it's all about dealing with human weaknesses.

软件世界亦是同理。设计网络数据路由算法是一项纯粹而优雅的抽象挑战，正如架设桥梁一般；而设计编程语言（Programming Language）则更像是在打造一把椅子：其核心本质，其实是在与人类自身的种种弱点周旋。

---

Most of us hate to acknowledge this.  Designing systems of great mathematical elegance sounds a lot more appealing to most of us than pandering to human weaknesses.  And there is a role for mathematical elegance: some kinds of elegance make programs easier to understand.

尽管很难开口，但我们不得不承认：相比于俯身去迁就人性中的种种弱点，追求数学逻辑上的极致优雅，往往更令开发者们心向往之。当然，这种对优雅的偏执并非毫无意义，它确实能让程序变得更加清晰易懂。

---

But elegance is not an end in itself. And when I say languages have to be designed to suit human weaknesses, I don't mean that languages have to be designed for bad programmers. In fact I think you ought to design for the best programmers , but even the best programmers have limitations.  I don't think anyone would like programming in a language where all the variables were the letter x with integer subscripts.

不过，追求优雅并非终极目标。当我主张编程语言应顺应人性弱点时，并非指要向平庸的开发者妥协。相反，我认为应当为顶尖高手而设计——可即便天才也并非无所不能。试想一下，如果一门语言的所有变量都只能用字母 x 配合数字下标来命名，恐怕没人会觉得这种编程过程是一种享受。

---

2. Design for Yourself and Your Friends. If you look at the history of programming languages, a lot of the best ones were languages designed for their own authors to use, and a lot of the worst ones were designed for other people to use.

2. 为自己和朋友而设计。纵观编程语言（Programming Languages）的发展史，你会发现那些惊艳之作大多源于作者的自给自足；反之，许多平庸甚至糟糕的语言，往往是带着“为他人设计”的目的诞生的。

---

When languages are designed for other people, it's always a specific group of other people: people not as smart as the language designer. So you get a language that talks down to you.  Cobol is the most extreme case, but a lot of languages are pervaded by this spirit.

如果一门编程语言是为他人设计的，其目标受众往往被预设为：那群不如设计者本人聪明的人。于是，这种语言在交流时总带着一种居高临下的傲慢。Cobol 便是其中的典型，而这种自以为是的倾向，实际上潜移默化地渗透在许多语言之中。

---

It has nothing to do with how abstract the language is.  C is pretty low-level, but it was designed for its authors to use, and that's why hackers like it. The argument for designing languages for bad programmers is that there are more bad programmers than good programmers.  That may be so.  But those few good programmers write a disproportionately large percentage of the software.

编程语言是否好用，其实不在于它有多抽象。C 语言虽然底层，但它的初衷是让设计者自己用得顺手，这也是黑客们钟情于它的原因。有一种论调认为，语言应该为平庸的程序员而设计，因为他们人数众多。这或许没错，但别忘了，正是那少数顶尖的程序员，撑起了软件世界的大半江山。

---

I'm interested in the question, how do you design a language that the very best hackers will like?  I happen to think this is identical to the question, how do you design a good programming language?, but even if it isn't, it is at least an interesting question.

我一直在思考：该如何设计一门能让顶尖黑客（hackers）钟情的语言？在我看来，这其实和“如何设计一门优秀的编程语言”是同一个命题。即便两者不能完全划等号，这至少也是个值得玩味的研究方向。

---

3. Give the Programmer as Much Control as Possible. Many languages (especially the ones designed for other people) have the attitude of a governess: they try to prevent you from doing things that they think aren't good for you.  I like the opposite approach: give the programmer as much control as you can.

3. 尽可能赋予程序员最大的控制权。许多编程语言（尤其是那些为他人设计的语言）总带着一种“保姆式”的傲慢：它们总是试图束缚你的手脚，阻止你去做那些它们认为“不妥”的事。我更倾向于截然相反的做法：尽可能把主动权交还给程序员。

---

When I first learned Lisp, what I liked most about it was that it considered me an equal partner.  In the other languages I had learned up till then, there was the language and there was my program, written in the language, and the two were very separate.

初识 Lisp 时，最令我着迷的是它赋予了我一种平等感。在过往接触的编程语言里，语言工具与我写的程序之间总有一道清晰的鸿沟，两者泾渭分明，互不相干。

---

But in Lisp the functions and macros I wrote were just like those that made up the language itself.  I could rewrite the language if I wanted.  It had the same appeal as open-source software. 4. Aim for Brevity.

但在 Lisp 里，我亲手写的函数和宏，与构建语言底层的组件并无二致。只要我愿意，我甚至能重塑整门语言。这种特质散发着与开源软件（Open-source software）同样的魅力。
4. 追求简洁。

---

Brevity is underestimated and even scorned. But if you look into the hearts of hackers, you'll see that they really love it.  How many times have you heard hackers speak fondly of how in, say, APL, they could do amazing things with just a couple lines of code?  I think anything that really smart people really love is worth paying attention to.

简洁往往被人们低估，甚至遭受冷遇。但如果你能洞察黑客们的内心，就会发现他们对此情有独钟。你一定多次听过黑客们津津乐道，感慨在 APL 这样的语言里，区区几行代码竟能成就如此惊人的功能。我始终觉得，能让聪明人发自内心痴迷的东西，都值得我们去深究。

---

I think almost anything you can do to make programs shorter is good.  There should be lots of library functions; anything that can be implicit should be; the syntax should be terse to a fault; even the names of things should be short.

在我看来，只要能精简代码，怎么折腾都不为过。工具库（library functions）要够厚实，能省掉的声明就该隐式化（implicit），语法要简练到近乎刻薄，甚至连变量命名都得短点，再短点。

---

And it's not only programs that should be short.  The manual should be thin as well.  A good part of manuals is taken up with clarifications and reservations and warnings and special cases.  If you force yourself to shorten the manual, in the best case you do it by fixing the things in the language that required so much explanation.

不仅程序要精简，手册也该越薄越好。厚厚的手册往往充斥着各种补充说明、免责声明、警告提示和极端特例。如果你逼着自己去精简手册，最理想的结果是，你会转而通过优化编程语言本身，去根治那些由于设计缺陷而不得不反复解释的痛点。

---

5. Admit What Hacking Is. A lot of people wish that hacking was mathematics, or at least something like a natural science.  I think hacking is more like architecture.  Architecture is related to physics, in the sense that architects have to design buildings that don't fall down, but the actual goal of architects is to make great buildings, not to make discoveries about statics.

5. 正视黑客行为的本质。许多人希望 Hacking 是一门数学，或至少像自然科学那样严谨。但在我看来，它更像建筑学。诚然，建筑学离不开物理学——建筑师必须确保房屋稳固不倒——但他们的终极目标是创造伟大的作品，而非在静力学（statics）领域钻研出什么科学发现。

---

What hackers like to do is make great programs. And I think, at least in our own minds, we have to remember that it's an admirable thing to write great programs, even when this work doesn't translate easily into the conventional intellectual currency of research papers.  Intellectually, it is just as worthwhile to design a language programmers will love as it is to design a horrible one that embodies some idea you can publish a paper about.

对于黑客（Hackers）而言，平生快事莫过于编写出色的程序。我想，我们至少要在内心深处铭记：写出卓越的代码本身就是一件值得敬佩的事，哪怕它无法轻易转化成学术论文这种“传统智力硬通货”。从思想深度上讲，设计一门让程序员心生热爱的语言，其价值丝毫不亚于为了发表论文而捣鼓出一门理念高深却难用至极的语言。


---

1. How to Organize Big Libraries? Libraries are becoming an increasingly important component of programming languages.  They're also getting bigger, and this can be dangerous.  If it takes longer to find the library function that will do what you want than it would take to write it yourself, then all that code is doing nothing but make your manual thick.  (The Symbolics manuals were a case in point.)  So I think we will have to work on ways to organize libraries.  The ideal would be to design them so that the programmer could guess what library call would do the right thing.

该如何组织庞大的代码库（Libraries）？如今，库在编程语言中的地位愈发重要，规模也随之急剧膨胀，但这并非全然好事。如果找一个现成函数的时间比自己手写一个还要久，那这些代码就成了累赘，除了让参考手册变厚之外毫无价值——当初 Symbolics 的手册就是前车之鉴。因此，我认为必须在库的组织方式上下功夫。最理想的设计应当是：程序员即便不翻手册，也能凭直觉猜出该调用哪个函数来搞定问题。

---

2. Are People Really Scared of Prefix Syntax? This is an open problem in the sense that I have wondered about it for years and still don't know the answer.  Prefix syntax seems perfectly natural to me, except possibly for math.  But it could be that a lot of Lisp's unpopularity is simply due to having an unfamiliar syntax.

2. 大众真的对前缀语法（Prefix Syntax）心存畏惧吗？这算是个悬而未决的难题——我思考多年，至今仍不得其解。在我眼中，前缀语法除了在处理数学运算时稍显别扭，其他时候都再自然不过。但不可否认，Lisp 长期处于小众地位，或许很大程度上只是因为它那不按常理出牌的语法让人望而生畏。

---

Whether to do anything about it, if it is true, is another question. 3. What Do You Need for Server-Based Software? I think a lot of the most exciting new applications that get written in the next twenty years will be Web-based applications, meaning programs that sit on the server and talk to you through a Web browser.  And to write these kinds of programs we may need some new things.

即便情况属实，是否值得大动干戈也是另一回事。
3. 编写服务器端软件需要哪些利器？
在我看来，未来二十年最让人心潮澎湃的新应用，大多会生长在 Web 之上。这些程序驻留在服务器端，通过浏览器与用户对话。而要打造这类应用，我们或许需要一套全新的工具箱。

---

One thing we'll need is support for the new way that server-based apps get released.  Instead of having one or two big releases a year, like desktop software, server-based apps get released as a series of small changes.  You may have as many as five or ten releases a day.  And as a rule everyone will always use the latest version.

我们面临的一个新课题，是如何适配服务端应用（server-based apps）的迭代逻辑。这类应用不再像传统的桌面软件那样，每年憋出一两个大版本，而是化整为零，通过高频的小步快跑来发布。哪怕一天之内更新五到十次也不足为奇，而用户端则会默认同步到最新版本。

---

You know how you can design programs to be debuggable? Well, server-based software likewise has to be designed to be changeable.  You have to be able to change it easily, or at least to know what is a small change and what is a momentous one.

就像我们会为了方便调试而设计程序一样，服务端软件（Server-based software）在设计之初也得考虑它的可维护性。你必须能随心所欲地对其进行修改，或者退一步说，你起码得清楚哪些改动只是举手之劳，而哪些调整会伤筋动骨。

---

Another thing that might turn out to be useful for server based software, surprisingly, is continuations.  In Web-based software you can use something like continuation-passing style to get the effect of subroutines in the inherently stateless world of a Web session.  Maybe it would be worthwhile having actual continuations, if it was not too expensive.

说来也许令人意外，Continuations（延续）可能会成为服务端软件的另一件利器。在 Web 开发这个本质上无状态的世界里，你大可以利用类似 Continuation-passing style（延续传递风格）的手法，巧妙地模拟出子程序的效果。只要性能开销在可接受范围内，引入真正的 Continuations 机制无疑是大有裨益的。

---

4. What New Abstractions Are Left to Discover? I'm not sure how reasonable a hope this is, but one thing I would really love to do, personally, is discover a new abstraction-- something that would make as much of a difference as having first class functions or recursion or even keyword parameters.  This may be an impossible dream.  These things don't get discovered that often.  But I am always looking.

4. 还有哪些尚未被发掘的新抽象？我不确定这个愿望是否现实，但从私心来说，我梦寐以求的一件事就是能亲手发现一种全新的抽象——它所能带来的变革，应足以媲美一等函数（first class functions）、递归（recursion）或是关键字参数（keyword parameters）。这或许只是个难以企及的幻梦，毕竟这类发现往往可遇而不可求，但我从未停止过寻觅。

---

1. You Can Use Whatever Language You Want. Writing application programs used to mean writing desktop software.  And in desktop software there is a big bias toward writing the application in the same language as the operating system.  And so ten years ago, writing software pretty much meant writing software in C.

编程语言的选择从此不再受限。过去，开发应用软件等同于开发桌面程序，而桌面端有着深厚的传统：开发者往往倾向于使用与操作系统相同的语言。因此，回溯到十年前，编程在很大程度上就等同于写 C 语言。

---

Eventually a tradition evolved: application programs must not be written in unusual languages. And this tradition had so long to develop that nontechnical people like managers and venture capitalists also learned it.

久而久之，业内形成了一条不成文的铁律：开发应用程序绝不能使用那些冷门的奇葩语言。这条规矩根深蒂固，以至于像经理和风投（VC）这类门外汉，也对此深信不疑。

---

Server-based software blows away this whole model.  With server-based software you can use any language you want.  Almost nobody understands this yet (especially not managers and venture capitalists). A few hackers understand it, and that's why we even hear about new, indy languages like Perl and Python.  We're not hearing about Perl and Python because people are using them to write Windows apps.

服务端软件的兴起，让旧有的开发模式彻底作废。在这种模式下，你可以随心所欲地选择编程语言。可惜，目前还没几个人能看透这一点，尤其是那些管理者和风投大咖。只有少数黑客洞察了其中的奥秘，这正是 Perl 和 Python 等独立小众语言能进入大众视野的原因——大家关注它们，可不是因为有人在用它们开发 Windows 桌面应用。


---

What this means for us, as people interested in designing programming languages, is that there is now potentially an actual audience for our work. 2. Speed Comes from Profilers. Language designers, or at least language implementors, like to write compilers that generate fast code.  But I don't think this is what makes languages fast for users.

对于我们这群痴迷于编程语言设计（Programming Language Design）的人而言，这背后潜藏着一个惊喜：我们的心血终于有望迎来真正的听众。
2. 性能是“跑”出来的，而非“写”出来的。语言设计者——或者说那些底层实现者——总执着于让编译器（Compiler）生成执行飞快的代码。但在我看来，这并非用户感知到“语言好用且高效”的真正原因。

---

Knuth pointed out long ago that speed only matters in a few critical bottlenecks.  And anyone who's tried it knows that you can't guess where these bottlenecks are.  Profilers are the answer. Language designers are solving the wrong problem.  Users don't need benchmarks to run fast.  What they need is a language that can show them what parts of their own programs need to be rewritten.  That's where speed comes from in practice.  So maybe it would be a net win if language implementors took half the time they would have spent doing compiler optimizations and spent it writing a good profiler instead.

早在多年前，Knuth 就曾提醒过我们：程序的运行速度其实只取决于那几个关键瓶颈。而任何有经验的开发者都清楚，单凭直觉是找不准这些瓶颈的，必须依靠性能分析工具（Profilers）。现在的语言设计者们显然跑偏了——用户关心的并不是基准测试（benchmarks）的分数有多高，而是希望语言能告诉他们，代码的哪些部分才真正需要重写。在实战中，高性能往往是这样“磨”出来的。所以，如果语言开发者能从死磕编译器优化中抽出一半精力，去打磨一个好用的 Profiler，结果可能会事半功倍。

---

3. You Need an Application to Drive the Design of a Language. This may not be an absolute rule, but it seems like the best languages all evolved together with some application they were being used to write.  C was written by people who needed it for systems programming.

3. 伟大的语言往往诞生于实战需求。虽非铁律，但那些最出色的编程语言，几乎都是在打磨某个特定应用的过程中同步演进出来的。正如 C 语言的问世，本身就是源于开发者对系统编程（systems programming）的迫切渴望。

---

Lisp was developed partly to do symbolic differentiation, and McCarthy was so eager to get started that he was writing differentiation programs even in the first paper on Lisp, in 1960. It's especially good if your application solves some new problem.

Lisp 的诞生在某种程度上源于对符号微分的需求。麦卡锡（McCarthy）当时对此满腔热忱，甚至在 1960 年发表的 Lisp 开山之作中，就已经迫不及待地展示了微分程序的编写。如果你的应用也能像这样去攻克某些前所未见的难题，那自然是再好不过了。

---

That will tend to drive your language to have new features that programmers need.  I personally am interested in writing a language that will be good for writing server-based applications. [During the panel, Guy Steele also made this point, with the additional suggestion that the application should not consist of writing the compiler for your language, unless your language happens to be intended for writing compilers.] 4. A Language Has to Be Good for Writing Throwaway Programs.

这种驱动力会让你的语言不断进化，生长出开发者真正渴望的新特性。就我个人而言，我一直想打造一门能完美胜任服务端应用开发的语言。[在圆桌讨论时，Guy Steele 也深有同感，他补充道：你开发的应用不该只是为了给这门语言写个编译器——除非你这门语言本就是为写编译器而生的。] 4. 一门好语言必须能让人顺手写出那些“即写即丢”的小脚本 (Throwaway Programs)。

---

You know what a throwaway program is: something you write quickly for some limited task.  I think if you looked around you'd find that a lot of big, serious programs started as throwaway programs.  I would not be surprised if most programs started as throwaway programs.  And so if you want to make a language that's good for writing software in general, it has to be good for writing throwaway programs, because that is the larval stage of most software.

你肯定写过那种“一次性程序”（throwaway program）：为了处理某些临时任务随手写就的代码。但如果你留意观察，就会发现许多规模宏大、架构严谨的软件，最初也不过是些随手而作的小东西。甚至可以说，绝大多数程序在萌芽阶段都是“一次性的”。所以，若想设计一门通用的编程语言，就必须让它能顺手地写出这些小工具——毕竟，那是软件在进化成型前的“幼虫期”。

---

5. Syntax Is Connected to Semantics. It's traditional to think of syntax and semantics as being completely separate.  This will sound shocking, but it may be that they aren't. I think that what you want in your language may be related to how you express it.

5. 语法与语义并非孤岛。长期以来，我们习惯于将 Syntax（语法）和 Semantics（语义）看作截然不同的两个领域。这听起来或许有些离经叛道，但两者之间可能存在着千丝万缕的联系。在我看来，你希望通过语言实现的功能，往往深度决定了你表达它的方式。

---

I was talking recently to Robert Morris, and he pointed out that operator overloading is a bigger win in languages with infix syntax.  In a language with prefix syntax, any function you define is effectively an operator.  If you want to define a plus for a new type of number you've made up, you can just define a new function to add them.  If you do that in a language with infix syntax, there's a big difference in appearance between the use of an overloaded operator and a function call.

前阵子和 Robert Morris 叙旧，他提到一个很有意思的观点：运算符重载（operator overloading）在采用中缀语法（infix syntax）的语言里更能发挥威力。在那些前缀语法（prefix syntax）的语言中，你写的任何函数本质上都是运算符。如果你造了一种新的数字类型并想实现加法，直接写个函数就行；但在中缀语法的语言里，调用重载后的运算符和调用普通函数，在观感上可是天差地别。

---

1. New Programming Languages. Back in the 1970s it was fashionable to design new programming languages.  Recently it hasn't been.  But I think server-based software will make new languages fashionable again.  With server-based software, you can use any language you want, so if someone does design a language that actually seems better than others that are available, there will be people who take a risk and use it.

聊聊新编程语言。追溯到 20 世纪 70 年代，设计一套新语言曾是件时髦事，不过近些年这股风潮沉寂了。但我直觉，基于服务器的软件（Server-based software）会重新引领这股时尚。在这种模式下，开发者能随心所欲地挑选语言，不再受限。所以，只要有人能捣鼓出一种比现有的都好使的新语言，总会有人愿意当第一个吃螃蟹的人。

---

2. Time-Sharing. Richard Kelsey gave this as an idea whose time has come again in the last panel, and I completely agree with him. My guess (and Microsoft's guess, it seems) is that much computing will move from the desktop onto remote servers.  In other words, time-sharing is back.  And I think there will need to be support for it at the language level.  For example, I know that Richard and Jonathan Rees have done a lot of work implementing process scheduling within Scheme 48.

2. 分时系统（Time-Sharing）。Richard Kelsey 在上一场研讨中提到，分时系统的时代已经回归，我深以为然。我推测（微软似乎也这么想），大量的计算任务将从桌面端重回远程服务器。换句话说，分时制又流行回来了。我认为编程语言层面必须为此提供支持。比如据我所知，Richard 和 Jonathan Rees 为了在 Scheme 48 中实现进程调度，就投入了大量心血。

---

3. Efficiency. Recently it was starting to seem that computers were finally fast enough.  More and more we were starting to hear about byte code, which implies to me at least that we feel we have cycles to spare.  But I don't think we will, with server-based software.   Someone is going to have to pay for the servers that the software runs on, and the number of users they can support per machine will be the divisor of their capital cost.

3. 效率。近来，计算机的性能似乎终于快到让人觉得绰绰有余了。字节码（byte code）的概念日益风行，在我看来，这说明大家觉得算力（cycles）已经多到可以随意挥霍。但在软件即服务的时代，情况并非如此。毕竟服务器的开销总要有人买单，而单台机器所能承载的用户规模，直接决定了分摊下来的硬件成本。

---

So I think efficiency will matter, at least in computational bottlenecks.  It will be especially important to do i/o fast, because server-based applications do a lot of i/o. It may turn out that byte code is not a win, in the end.  Sun and Microsoft seem to be facing off in a kind of a battle of the byte codes at the moment.  But they're doing it because byte code is a convenient place to insert themselves into the process, not because byte code is in itself a good idea.  It may turn out that this whole battleground gets bypassed.  That would be kind of amusing.

在我看来，效率终究是核心，起码在处理计算瓶颈时是如此。考虑到服务端应用对 I/O（输入/输出）极其依赖，提升数据吞吐速度就成了重中之重。到头来，字节码（Byte code）可能并非致胜关键。虽然 Sun 和 Microsoft（微软）眼下正深陷一场“字节码王座之争”，但他们之所以在此发力，纯粹是因为字节码是掌控开发流程最便利的切入点，而非这种技术本身有多高明。没准儿最后大家会发现，这片打得不可开交的战场直接被时代绕过去了。若真如此，倒也算件趣事。

---

1. Clients. This is just a guess, but my guess is that the winning model for most applications will be purely server-based. Designing software that works on the assumption that everyone will have your client is like designing a society on the assumption that everyone will just be honest.  It would certainly be convenient, but you have to assume it will never happen.

聊聊客户端（Clients）。虽然只是推测，但我认为大多数应用的终极形态将是纯粹的云端化。如果设计软件时预设人人都愿意安装你的客户端，就像构建社会时预设人人都绝对诚实一样。这种想法固然省事，但你得明白，它永远不会成为现实。

---

I think there will be a proliferation of devices that have some kind of Web access, and all you'll be able to assume about them is that they can support simple html and forms.  Will you have a browser on your cell phone?  Will there be a phone in your palm pilot?  Will your blackberry get a bigger screen? Will you be able to browse the Web on your gameboy?  Your watch?  I don't know.

我觉得未来具备上网能力的设备会如雨后春笋般涌现，而它们唯一的共同点，可能仅仅是能兼容最基础的 HTML 页面和表单。手机里会集成浏览器吗？Palm Pilot 这种掌上电脑能打电话吗？Blackberry（黑莓）的屏幕会越做越大吗？甚至连 Gameboy 游戏机或者手表都能用来冲浪吗？这些我眼下也说不准。

---

And I don't have to know if I bet on everything just being on the server.  It's just so much more robust to have all the brains on the server . 2. Object-Oriented Programming. I realize this is a controversial one, but I don't think object-oriented programming is such a big deal.  I think it is a fine model for certain kinds of applications that need that specific kind of data structure, like window systems, simulations, and cad programs.  But I don't see why it ought to be the model for all programming.

其实只要全盘押注服务端，我就能省去不少顾虑。把核心逻辑（Brains）都收拢在服务端，系统会稳健得多。
2. 关于面向对象编程（OOP）。我知道这话题容易掐架，但我真不觉得它是什么灵丹妙药。在处理窗口系统、模拟程序或 CAD 软件这类需要特定数据结构的场景时，它确实是个不错的模型。但我实在想不通，为什么它非得成为所有编程范式的通解不可。

---

I think part of the reason people in big companies like object-oriented programming is because it yields a lot of what looks like work. Something that might naturally be represented as, say, a list of integers, can now be represented as a class with all kinds of scaffolding and hustle and bustle.

我觉得大厂的人之所以钟情于面向对象编程（OOP），是因为它能整出一种「正在努力工作」的阵仗。原本用一个简单的整数列表（list of integers）就能搞定的逻辑，非要封装成一个套满脚手架、看起来煞有介事的类（class）。

---

Another attraction of object-oriented programming is that methods give you some of the effect of first class functions.  But this is old news to Lisp programmers.  When you have actual first class functions, you can just use them in whatever way is appropriate to the task at hand, instead of forcing everything into a mold of classes and methods.

面向对象编程之所以迷人，部分原因在于“方法”能在一定程度上模拟“一等函数”的特性。不过，这对 Lisp 程序员来说早就是陈年往事了。一旦你手里握有真正的一等函数，就能随心所欲地应对各种任务，而不必削足适履，非要把所有逻辑都塞进类和方法的条条框框里。

---

What this means for language design, I think, is that you shouldn't build object-oriented programming in too deeply.  Maybe the answer is to offer more general, underlying stuff, and let people design whatever object systems they want as libraries.

在我看来，这对编程语言设计的启示是：不应过度硬编码面向对象（Object-Oriented Programming）的特性。或许更好的做法是提供更通用、更底层的机制，让开发者能以库（Library）的形式，随心所欲地构建自己想要的对象系统。

---

3. Design by Committee. Having your language designed by a committee is a big pitfall, and not just for the reasons everyone knows about.  Everyone knows that committees tend to yield lumpy, inconsistent designs.

3. 委员会式设计（Design by Committee）。让委员会来主导语言设计是个深坑，个中缘由远不止大家熟知的那些。众所周知，集体决策往往会导致设计变得臃肿琐碎，且缺乏连贯性。

---

But I think a greater danger is that they won't take risks. When one person is in charge he can take risks that a committee would never agree on. Is it necessary to take risks to design a good language though?

不过在我看来，更大的隐患其实在于他们变得畏手畏脚。当权柄掌握在个人手中时，他能果断承担那些委员会永远无法达成共识的风险。可问题在于，想要设计出一门出色的语言（Language），冒险真的是必经之路吗？

---

Many people might suspect that language design is something where you should stick fairly close to the conventional wisdom.  I bet this isn't true. In everything else people do, reward is proportionate to risk.

很多人或许觉得，在进行语言设计（Language design）时应当墨守成规，遵循那些公认的准则。但我敢打赌事实绝非如此。毕竟在任何领域，收益往往都与风险并存，风险越高，回报才越丰厚。

---

Why should language design be any different? Japanese Translation

编程语言的设计难道就该另当别论吗？——致日语翻译者

---
