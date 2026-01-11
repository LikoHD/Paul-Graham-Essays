---
title: "What Made Lisp Different"
title_zh: "Lisp 的独特之处"
slug: diff
date: "December 2001"
url: https://www.paulgraham.com/diff.html
---

# What Made Lisp Different
## Lisp 的独特之处

December 2001 (rev. May 2002) (This article came about in response to some questions on the LL1 mailing list.  It is now incorporated in Revenge of the Nerds .) When McCarthy designed Lisp in the late 1950s, it was a radical departure from existing languages, the most important of which was Fortran .

2001年12月（2002年5月修订）。（本文最初源于对LL1邮件列表上一些提问的回应，现已收录进《黑客与画家》一书中。）上世纪50年代末，当麦卡锡（John McCarthy）着手设计Lisp时，这种语言对当时的编程界而言不啻为一场激进的叛逆，而它所挑战的对象，正是当时如日中天的Fortran。

---

Lisp embodied nine new ideas: 1. Conditionals. A conditional is an if-then-else construct.  We take these for granted now.  They were invented by McCarthy in the course of developing Lisp. (Fortran at that time only had a conditional goto, closely based on the branch instruction in the underlying hardware.)  McCarthy, who was on the Algol committee, got conditionals into Algol, whence they spread to most other languages.

Lisp 赋予了编程世界九个灵感，其一便是“条件表达式”（Conditionals）。这种 if-then-else 结构在今天看来稀松平常，但在当时却是 McCarthy 在开发 Lisp 时的首创。要知道，那会儿的 Fortran 只有基于底层硬件分支指令的“条件跳转”（conditional goto）。后来，McCarthy 凭借 Algol 委员会成员的身份，将这一概念引入了 Algol，条件表达式才由此在各类编程语言中开枝散叶。


---

2. A function type. In Lisp, functions are first class objects-- they're a data type just like integers, strings, etc, and have a literal representation, can be stored in variables, can be passed as arguments, and so on.

2. 函数类型。在 Lisp 的世界里，函数是所谓的一等公民（First-class object）。它们和整数、字符串一样，本身就是一种数据类型：不仅拥有字面量表达方式（Literal representation），还能像普通变量一样被存储、被当作参数传递，甚至在程序间自由往来。

---

3. Recursion. Recursion existed as a mathematical concept before Lisp of course, but Lisp was the first programming language to support it.  (It's arguably implicit in making functions first class objects.) 4. A new concept of variables.

3. 递归（Recursion）。早在 Lisp 问世前，递归便已是成熟的数学概念，但 Lisp 率先将其引入了编程语言的世界。（从某种程度上说，当你决定将函数视作“一等公民”时，递归的支持便已伏于其中了。）4. 变量定义的新范式。

---

In Lisp, all variables are effectively pointers. Values are what have types, not variables, and assigning or binding variables means copying pointers, not what they point to. 5. Garbage-collection. 6. Programs composed of expressions.

在 Lisp 的世界里，变量本质上都是指针。类型归属于“值”而非变量本身，无论是赋值还是绑定变量，操作的都是指针的复制，而非其指向的具体内容。此外，它还具备：5. 垃圾回收（Garbage-collection）机制；6. 程序完全由表达式（Expressions）构成的特性。

---

Lisp programs are trees of expressions, each of which returns a value. (In some Lisps expressions can return multiple values.)  This is in contrast to Fortran and most succeeding languages, which distinguish between expressions and statements.

Lisp 程序本质上是由表达式构成的树状结构，其中的每一处表达都会产生一个值（在某些 Lisp 方言里，甚至能返回多个值）。这与 Fortran 及后续的大多数编程语言截然不同，后者在表达式（Expressions）与语句（Statements）之间划出了一道清晰的界限。

---

It was natural to have this distinction in Fortran because (not surprisingly in a language where the input format was punched cards) the language was line-oriented.  You could not nest statements.  And so while you needed expressions for math to work, there was no point in making anything else return a value, because there could not be anything waiting for it.

Fortran 会区分这两者并不奇怪，毕竟在那个以打孔卡片（punched cards）为输入媒介的年代，它本质上是一种面向行的语言。由于语句无法嵌套，除了数学运算必须依赖表达式外，让其他任何代码返回数值都毫无意义——因为在那个语境下，根本没有后续环节能接住这个返回值。

---

This limitation went away with the arrival of block-structured languages, but by then it was too late. The distinction between expressions and statements was entrenched.  It spread from Fortran into Algol and thence to both their descendants.

虽然后来块结构（block-structured）语言的出现打破了这一限制，但终究晚了一步。表达式与语句之间的鸿沟早已根深蒂固，从 Fortran 一路蔓延至 Algol，并深深烙印在后续涌现的各类派生语言之中。

---

When a language is made entirely of expressions, you can compose expressions however you want.  You can say either (using Arc syntax) (if foo (= x 1) (= x 2)) or (= x (if foo 1 2)) 7. A symbol type. Symbols differ from strings in that you can test equality by comparing a pointer.

如果一门语言完全由表达式（expressions）构筑，你便能随心所欲地进行组合。以 Arc 语法为例，你既可以写成 (if foo (= x 1) (= x 2))，也可以写成 (= x (if foo 1 2))。
7. 符号（Symbol）类型。符号与字符串的区别在于，你只需通过比较指针就能判断它们是否相等。

---

8. A notation for code using trees of symbols. 9. The whole language always available. There is no real distinction between read-time, compile-time, and runtime. You can compile or run code while reading, read or run code while compiling, and read or compile code at runtime.

8. 一种以符号树来构建代码的表示法。9. 语言的全部功能始终触手可及。在这里，读取时、编译时与运行时之间并无鸿沟。你可以在读取代码的同时进行编译或运行，在编译时读取或执行，甚至在程序运行时，依然能随心所欲地读取或编译代码。

---

Running code at read-time lets users reprogram Lisp's syntax; running code at compile-time is the basis of macros; compiling at runtime is the basis of Lisp's use as an extension language in programs like Emacs; and reading at runtime enables programs to communicate using s-expressions, an idea recently reinvented as XML.

读取时的代码执行赋予了用户重塑 Lisp 语法的自由；编译时的代码执行则构成了宏（macros）的基石；运行时的即时编译让 Lisp 成为了像 Emacs 这类程序的理想扩展语言；而运行时的读取能力，则让程序间能通过 S-表达式（s-expressions）自如对话——这一天才构思在多年后被重新包装成了我们熟知的 XML。

---

When Lisp was first invented, all these ideas were far removed from ordinary programming practice, which was dictated largely by the hardware available in the late 1950s. Over time, the default language, embodied in a succession of popular languages, has gradually evolved toward Lisp.  1-5 are now widespread.

在 Lisp 诞生之初，它所蕴含的超前理念与主流编程实践格格不入，因为那时的编程方式很大程度上受限于 50 年代末的硬件水平。然而，随着时代更迭，那些在流行语言演进中沉淀下来的通用规范，都在一步步向 Lisp 靠拢。如今，文中所述的 1 到 5 点早已随处可见。

---

6 is starting to appear in the mainstream. Python has a form of 7, though there doesn't seem to be any syntax for it. 8, which (with 9) is what makes Lisp macros possible, is so far still unique to Lisp, perhaps because (a) it requires those parens, or something just as bad, and (b) if you add that final increment of power, you can no longer claim to have invented a new language, but only to have designed a new dialect of Lisp ; -) Though useful to present-day programmers, it's strange to describe Lisp in terms of its variation from the random expedients other languages adopted.  That was not, probably, how McCarthy thought of it.  Lisp wasn't designed to fix the mistakes in Fortran; it came about more as the byproduct of an attempt to axiomatize computation .

6 正逐渐步入主流。Python 虽具备 7 的某种形态，却似乎缺乏相应的语法支撑。而 8（连同 9）作为 Lisp 宏（macros）的灵魂所在，至今仍为 Lisp 所独有。这或许是因为：其一，它离不开那些为人诟病的括号（或类似糟糕的东西）；其二，一旦你补齐了这最后一点威力，就再也无法自称发明了新语言，而只能算设计了一种 Lisp 的新方言 ;-) 尽管对比差异对当今程序员很有参考价值，但若仅从 Lisp 对其他语言各种随机权宜之计的改进来描述它，总显得有些怪异。麦卡锡（McCarthy）当年恐怕并非如此构思。Lisp 的诞生并非为了修补 Fortran 的缺陷，它更像是试图将计算过程公理化时，顺带产生的一个副产品。

---

Japanese Translation

日文译制

---
