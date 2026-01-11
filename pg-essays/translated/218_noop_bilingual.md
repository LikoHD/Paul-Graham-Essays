---
title: "Why Arc Isn't Especially Object-Oriented"
title_zh: "为什么 Arc 并非特别面向对象"
slug: noop
date: ""
url: https://www.paulgraham.com/noop.html
---

# Why Arc Isn't Especially Object-Oriented
## 为什么 Arc 并非特别面向对象

There is a kind of mania for object-oriented programming at the moment, but some of the smartest programmers I know are some of the least excited about it. My own feeling is that object-oriented programming is a useful technique in some cases, but it isn't something that has to pervade every program you write.  You should be able to define new types, but you shouldn't have to express every program as the definition of new types.

当下，面向对象编程（Object-oriented programming）似乎成了一种狂热的信仰，但我认识的那些顶尖高手，反而对此表现得最为淡定。我个人的看法是，面向对象固然是种好用的技巧，但没必要让它渗透进你写的每一行代码里。你能定义新类型（Types）固然重要，但也没必要非得把每一个程序都强行塞进定义新类型的框架里。

---

I think there are five reasons people like object-oriented programming, and three and a half of them are bad: Object-oriented programming is exciting if you have a statically-typed language without lexical closures or macros.  To some degree, it offers a way around these limitations.  (See Greenspun's Tenth Rule .) Object-oriented programming is popular in big companies, because it suits the way they write software.  At big companies, software tends to be written by large (and frequently changing) teams of mediocre programmers.  Object-oriented programming imposes a discipline on these programmers that prevents any one of them from doing too much damage.  The price is that the resulting code is bloated with protocols and full of duplication.

在我看来，人们痴迷于面向对象编程（OOP）的五个理由里，有三个半都站不住脚。如果你的编程语言是静态类型的，且缺失了词法闭包或宏，那么 OOP 确实显得很有吸引力——它在一定程度上成了填补这些缺陷的权宜之计（正如格林斯潘第十定律所言）。此外，OOP 在大厂备受青睐，其实是因为它完美契合了那种工业化的协作模式：软件开发往往依赖于规模庞大、流动性强且水平平庸的团队。OOP 像是一套强制性的纪律，箍住了每个人的手脚，确保谁也没法捅出太大的娄子。而代价则是代码变得臃肿不堪，塞满了繁琐的协议与大量重复的逻辑。

---

This is not too high a price for big companies, because their software is probably going to be bloated and full of duplication anyway. Object-oriented programming generates a lot of what looks like work.

这点代价对大厂而言算不了什么，反正他们的软件架构多半早已臃肿不堪，充斥着大量冗余。更何况，Object-oriented programming（面向对象编程）总能制造出一种“工作量满满”的繁荣假象。

---

Back in the days of fanfold, there was a type of programmer who would only put five or ten lines of code on a page, preceded by twenty lines of elaborately formatted comments. Object-oriented programming is like crack for these people: it lets you incorporate all this scaffolding right into your source code.  Something that a Lisp hacker might handle by pushing a symbol onto a list becomes a whole file of classes and methods.  So it is a good tool if you want to convince yourself, or someone else, that you are doing a lot of work.

在那个还用折叠纸打印代码的年代，有类程序员习惯在每页只写寥寥几行代码，却要在前面堆砌二十行装饰精美的注释。面向对象编程（OOP）简直是为这群人量身定制的“成瘾剂”：它允许你把那些虚张声势的脚手架结构通通塞进源码。某些在 Lisp 黑客看来只需往列表压入一个符号就能解决的琐事，到了他们手里竟能演变成由一堆类（classes）和方法（methods）构成的繁琐文件。如果你正愁没法证明自己（或让别人相信你）工作量饱满，这玩意儿倒真是个不错的工具。


---

If a language is itself an object-oriented program, it can be extended by users.  Well, maybe.  Or maybe you can do even better by offering the sub-concepts of object-oriented programming a la carte.  Overloading, for example, is not intrinsically tied to classes.  We'll see.

如果一门语言本身就是以面向对象（Object-oriented）构建的，用户自然能对其进行扩展。话虽如此，其实还有更妙的法子：将面向对象的各项特性拆解开来，像点菜（A la carte）一样供开发者灵活选用。就拿重载（Overloading）来说，它在本质上并不非得依附于类（Classes）。至于成效如何，我们往后看。

---

Object-oriented abstractions map neatly onto the domains of  certain specific kinds of programs, like simulations and CAD systems. I personally have never needed object-oriented abstractions. Common Lisp has an enormously powerful object system and I've never used it once.  I've done a lot of things (e.g. making hash tables full of closures) that would have required object-oriented techniques to do in wimpier languages, but I have never had to use CLOS.

面向对象这类抽象方式，确实能与模拟系统或 CAD 软件等特定领域的开发完美契合。但就我个人而言，从来没觉得非它不可。即便 Common Lisp 拥有一套极其强大的对象系统（CLOS），我也从未动用过它。我处理过许多任务（比如构建一个装满闭包的哈希表），在那些更“软弱”的语言里，这类需求非得动用面向对象技术不可，但在我的实践中，CLOS 始终不是必选项。

---

Maybe I'm just stupid, or have worked on some limited subset of applications.  There is a danger in designing a language based on one's own experience of programming.  But it seems more dangerous to put stuff in that you've never needed because it's thought to be a good idea.

也许是我太迟钝，亦或是接触的应用场景有限。固然，仅凭一己之见去设计语言难免偏颇，但如果仅仅因为某个功能听起来像个“好主意”，就将其硬塞进语言里，哪怕自己从未真正需要过它，这种做法显然更为冒险。

---

Rees Re: OO Spanish Translation

里斯（Rees）回信：谈谈关于 OO 项目的西班牙语翻译工作

---
