---
title: "Weird Languages"
title_zh: "奇特的语言"
slug: weird
date: "August 2021"
url: https://www.paulgraham.com/weird.html
---

# Weird Languages
## 奇特的语言

When people say that in their experience all programming languages are basically equivalent, they're making a statement not about languages but about the kind of programming they've done. 99.5% of programming consists of gluing together calls to library functions. All popular languages are equally good at this. So one can easily spend one's whole career operating in the intersection of popular programming languages.

如果有人凭经验认为所有编程语言都大同小异，这其实并不代表语言本身没有差别，而是在说明他所从事的工作类型。
毕竟，九成以上的编程本质上都是在“做胶水”，即把各种库函数（library functions）串联起来。
在这一点上，任何主流语言都难分伯仲。所以，一个人确实很容易在不同语言的共有特性里，平稳地度过整个职业生涯。

---

But the other .5% of programming is disproportionately interesting. If you want to learn what it consists of, the weirdness of weird languages is a good clue to follow. Weird languages aren't weird by accident. Not the good ones, at least. The weirdness of the good ones usually implies the existence of some form of programming that's not just the usual gluing together of library calls.

然而，编程中剩下的那 0.5% 却有着超乎比例的趣味。若你想一探究竟，那些小众语言的“怪”便是极佳的切入点。优秀的怪异语言绝非走火入魔，其独特的逻辑往往预示着某种更高阶的编程形态——在那层境界里，程序不再只是对库调用（library calls）进行索然无味的缝缝补补。

---

A concrete example: Lisp macros. Lisp macros seem weird even to many Lisp programmers. They're not only not in the intersection of popular languages, but by their nature would be hard to implement properly in a language without turning it into a dialect of Lisp. And macros are definitely evidence of techniques that go beyond glue programming. For example, solving problems by first writing a language for problems of that type, and then writing your specific application in it. Nor is this all you can do with macros; it's just one region in a space of program-manipulating techniques that even now is far from fully explored.

举个具体的例子：Lisp 宏（Macros）。即便在 Lisp 程序员圈子里，宏也常被视为一种“异类”。它不仅游离于主流编程语言的共性之外，而且从本质上讲，除非你打算把某种语言直接改造成 Lisp 的变体，否则几乎无法完美实现它。宏的存在，有力地证明了编程绝非只是简单的“胶水式”逻辑堆砌。比如，你可以先针对某一类问题构建一套专属语言，再用这套语言去编写具体的应用。但这远非宏的全部潜力，在程序操纵（Program-manipulating）这片至今仍充满未知的技术领域里，它仅仅揭开了冰山一角。


---

So if you want to expand your concept of what programming can be, one way to do it is by learning weird languages. Pick a language that most programmers consider weird but whose median user is smart, and then focus on the differences between this language and the intersection of popular languages. What can you say in this language that would be impossibly inconvenient to say in others? In the process of learning how to say things you couldn't previously say, you'll probably be learning how to think things you couldn't previously think.

若想拓宽你对编程边界的认知，不妨去接触一些“怪异”的语言。选一门大众眼中特立独行、但核心用户群却极具智慧的语言，去钻研它与主流语言共性之外的独特之处。试着寻找那些在其他语言里难以言表、唯有在此处才能挥洒自如的表达方式。当你学会了如何表达那些曾经“不可言说”的代码逻辑，你的思维方式或许也将随之突破以往的禁锢。

---

Thanks to Trevor Blackwell, Patrick Collison, Daniel Gackle, Amjad Masad, and Robert Morris for reading drafts of this. Japanese Translation

诚挚感谢 Trevor Blackwell、Patrick Collison、Daniel Gackle、Amjad Masad 以及 Robert Morris 为本文草稿提出的审阅建议。文中另附日语译本。

---
