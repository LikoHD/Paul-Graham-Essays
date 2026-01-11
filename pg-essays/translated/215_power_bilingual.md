---
title: "Succinctness is Power"
title_zh: "简洁即力量"
slug: power
date: "May 2002"
url: https://www.paulgraham.com/power.html
---

# Succinctness is Power
## 简洁即力量

"The quantity of meaning compressed into a small space by algebraic signs, is another circumstance that facilitates the reasonings we are accustomed to carry on by their aid." - Charles Babbage, quoted in Iverson's Turing Award Lecture In the discussion about issues raised by Revenge of the Nerds on the LL1 mailing list, Paul Prescod wrote something that stuck in my mind.

“代数符号能将极其丰富的含义浓缩在方寸之间，这正是我们习惯于借助它来简化推理过程的关键。”——查尔斯·巴贝奇（Charles Babbage）这段话曾出现在艾弗森（Iverson）图灵奖演说的引用中。后来，在 LL1 邮件列表关于《大牛的复仇》（Revenge of the Nerds）的讨论里，保罗·普雷斯科特（Paul Prescod）的一番见解也让我至今难忘。

---

Python's goal is regularity and readability, not succinctness. On the face of it, this seems a rather damning thing to claim about a programming language.  As far as I can tell, succinctness = power. If so, then substituting, we get Python's goal is regularity and readability, not power.

Python 追求的是规整与可读，而非极致的精简。乍一看，这对一门编程语言来说简直是某种“差评”。毕竟在我的认知里，简洁往往与强大划等号。若果真如此，那等式代换后的结论便显得有些刺眼：Python 的目标是规整与可读，而非力量。

---

and this doesn't seem a tradeoff (if it is a tradeoff) that you'd want to make. It's not far from saying that Python's goal is not to be effective as a programming language. Does succinctness = power?  This seems to me an important question, maybe the most important question for anyone interested in language design, and one that it would be useful to confront directly.  I don't feel sure yet that the answer is a simple yes, but it seems a good hypothesis to begin with.

况且，即便这算作一种权衡，也绝非明智之选。这种说法几乎是在暗示 Python 的目标并非成为一门高效的编程语言。简洁是否就等同于力量？在我看来，这不仅是个严肃的命题，甚至可能是每一位语言设计爱好者必须直面的核心挑战。虽然我目前还不敢断言答案就是肯定的，但将其作为研究的起点，显然是个极具价值的假设。

---

Hypothesis My hypothesis is that succinctness is power, or is close enough that except in pathological examples you can treat them as identical. It seems to me that succinctness is what programming languages are for.

我的假说是：简洁即力量。即便两者不完全对等，其亲缘关系也近到足以让你在绝大多数情况下（除去那些极端个例）将其混为一谈。在我眼中，追求简洁本就是编程语言（Programming Languages）的终极使命。

---

Computers would be just as happy to be told what to do directly in machine language.  I think that the main reason we take the trouble to develop high-level languages is to get leverage, so that we can say (and more importantly, think) in 10 lines of a high-level language what would require 1000 lines of machine language.  In other words, the main point of high-level languages is to make source code smaller.

其实，计算机并不挑剔，直接听命于机器语言（Machine language）它也照样乐意。我觉得我们之所以折腾出高级语言（High-level languages），本质上是为了寻找一个“杠杆”：让我们能用区区 10 行代码，去表达（更关键的是去构思）那些在机器语言中得写上 1000 行才能搞定的逻辑。说白了，高级语言存在的头等大事，就是把源代码的体量降下来。

---

If smaller source code is the purpose of high-level languages, and the power of something is how well it achieves its purpose, then the measure of the power of a programming language is how small it makes your programs.

如果高级语言（high-level languages）存在的意义是让代码更精炼，而评价一种工具性能的标准在于它达成目标的效率，那么衡量一门编程语言是否强大的唯一尺度，就是看它能把你的程序代码浓缩到何种程度。

---

Conversely, a language that doesn't make your programs small is doing a bad job of what programming languages are supposed to do, like a knife that doesn't cut well, or printing that's illegible. Metrics Small in what sense though?  The most common measure of code size is lines of code.  But I think that this metric is the most common because it is the easiest to measure.  I don't think anyone really believes it is the true test of the length of a program. Different languages have different conventions for how much you should put on a line; in C a lot of lines have nothing on them but a delimiter or two.

反过来说，如果一门编程语言无法让你的程序变得精简，那它就没尽到本分——就像钝刀切不开肉，字迹模糊没法读一样。
不过，所谓的“精简”到底该如何定义？虽然大家最习惯用代码行数（Lines of code）来衡量规模，但这恐怕只是因为这种方法最省事。我觉得没谁会真把它当成衡量程序长度的终极标准。毕竟每种语言的代码规范各异：比如在 C 语言里，很多行其实只占了一两个分隔符，根本没实质内容。

---

Another easy test is the number of characters in a program, but this is not very good either; some languages (Perl, for example) just use shorter identifiers than others. I think a better measure of the size of a program would be the number of elements, where an element is anything that would be a distinct node if you drew a tree representing the source code. The name of a variable or function is an element; an integer or a floating-point number is an element; a segment of literal text is an element; an element of a pattern, or a format directive, is an element; a new block is an element.  There are borderline cases (is -5 two elements or one?) but I think most of them are the same for every language, so they don't affect comparisons much.

另一种简便的评估方式是统计程序的字符数，但这同样不够严谨；毕竟有些语言（比如 Perl）天生就比其他语言更倾向于使用短标识符。我倒觉得，衡量程序规模更好的尺度应该是“元素”的数量。所谓元素，就是当你为源代码绘制语法树（Tree）时，每一个独立的节点。变量或函数的名称、整数或浮点数、一段字符串字面量（Literal text）、正则模式里的组件、格式化指令，乃至一个新的代码块（Block），都算作一个元素。虽然这中间存在一些模糊地带（比如 -5 到底算一个还是两个元素？），但这类情况在各种语言中基本大同小异，并不会对横向对比产生太大干扰。

---

This metric needs fleshing out, and it could require interpretation in the case of specific languages, but I think it tries to measure the right thing, which is the number of parts a program has.  I think the tree you'd draw in this exercise is what you have to make in your head in order to conceive of the program, and so its size is proportionate to the amount of work you have to do to write or read it.

这个指标尚需打磨，面对特定语言时或许也需要因地制宜地解读，但它确实抓住了核心：即衡量一个程序究竟由多少“零件”组成。我想，你在练习中画出的那棵树，本质上就是构思程序时在脑海中勾勒的蓝图；这棵树的规模，正对应着你读写代码时所需投入的心力。

---

Design This kind of metric would allow us to compare different languages, but that is not, at least for me, its main value.  The main value of the succinctness test is as a guide in designing languages.

诚然，这种指标能让我们横向对比各类语言，但在我看来，这并非其核心价值所在。简洁性测试（succinctness test）真正的意义，是为我们设计语言时提供指引。

---

The most useful comparison between languages is between two potential variants of the same language.  What can I do in the language to make programs shorter? If the conceptual load of a program is proportionate to its complexity, and a given programmer can tolerate a fixed conceptual load, then this is the same as asking, what can I do to enable programmers to get the most done?  And that seems to me identical to asking, how can I design a good language?

对比编程语言最有效的方法，莫过于去权衡同一种语言的两种演进可能。我该如何改进这门语言，好让代码更简洁？如果说程序的复杂度决定了理解它所需的认知负荷（conceptual load），而每个人的脑力带宽又是有限的，那么缩短代码本质上就是在问：如何才能让程序员的产出最大化？在我眼中，这其实就是设计一门优秀语言的核心命题。

---

(Incidentally, nothing makes it more patently obvious that the old chestnut "all languages are equivalent" is false than designing languages.  When you are designing a new language, you're constantly comparing two languages-- the language if I did x, and if I didn't-- to decide which is better.  If this were really a meaningless question, you might as well flip a coin.) Aiming for succinctness seems a good way to find new ideas.

（顺便提一句，要反驳“所有语言都殊途同归”这种老掉牙的论调，没有什么比亲手设计一门语言更有说服力的了。在设计过程中，你得反复权衡两个版本——做了某项改动的语言和没做改动的语言——并评判孰优孰劣。如果这真是个伪命题，那还不如扔硬币碰运气。）追求极致的简洁，似乎是挖掘新灵感的绝佳路径。

---

If you can do something that makes many different programs shorter, it is probably not a coincidence: you have probably discovered a useful new abstraction.  You might even be able to write a program to help by searching source code for repeated patterns.  Among other languages, those with a reputation for succinctness would be the ones to look to for new ideas: Forth, Joy, Icon.

如果你能通过某种方式缩减许多不同程序的代码量，这多半不是巧合，而是你触碰到了某种极具价值的新型“抽象”。你甚至可以试着写个小程序，去源码里搜寻那些反复出现的模式。若想寻找灵感，不妨去翻翻那些以简洁著称的编程语言，比如 Forth、Joy 或 Icon。

---

Comparison The first person to write about these issues, as far as I know, was Fred Brooks in the Mythical Man Month .  He wrote that programmers seemed to generate about the same amount of code per day regardless of the language.

据我所知，最早探讨这些问题的先驱是《人月神话》(The Mythical Man Month) 的作者 Fred Brooks。他曾指出一个有趣的现象：无论选用哪种编程语言，程序员每天能产出的代码行数似乎都相差无几。

---

When I first read this in my early twenties, it was a big surprise to me and seemed to have huge implications. It meant that (a) the only way to get software written faster was to use a more succinct language, and (b) someone who took the trouble to do this could leave competitors who didn't in the dust.

二十出头初读此言时，我深受震撼，其背后的深意不言而喻。这说明：其一，提升软件开发效率的唯一途径是采用更简洁的语言；其二，谁若愿意在这方面下苦功，就能将那些墨守成规的竞争对手远远甩在身后。

---

Brooks' hypothesis, if it's true, seems to be at the very heart of hacking. In the years since, I've paid close attention to any evidence I could get on the question, from formal studies to anecdotes about individual projects.   I have seen nothing to contradict him.

如果 Brooks 的假设成立，那它无疑切中了黑客精神（hacking）的最深处。这些年来，我始终留心搜集相关的蛛丝马迹，无论是严谨的学术研究，还是某位老兄在项目里的道听途说，都没有发现任何能推翻他结论的证据。

---

I have not yet seen evidence that seemed to me conclusive, and I don't expect to.  Studies like Lutz Prechelt's comparison of programming languages, while generating the kind of results I expected, tend to use problems that are too short to be meaningful tests.  A better test of a language is what happens in programs that take a month to write.  And the only real test, if you believe as I do that the main purpose of a language is to be good to think in (rather than just to tell a computer what to do once you've thought of it) is what new things you can write in it.

至今我仍未见到足够一锤定音的证据，也并不指望能在未来看到。虽说 Lutz Prechelt 等人对编程语言的对比研究印证了我的直觉，但这类研究选取的案例往往过于琐碎，难以构成真正有意义的检验。衡量一门语言优劣更好的方式，是看它在长达一个月的开发周期中表现如何。如果你也和我一样，坚信语言的核心价值在于辅助思考——而非仅仅作为你构思完成后的传声筒——那么真正的试金石只有一个：它是否能带你抵达前所未有的创作边界。


---

So any language comparison where you have to meet a predefined spec is testing slightly the wrong thing. The true test of a language is how well you can discover and solve new problems, not how well you can use it to solve a problem someone else has already formulated.  These two are quite different criteria.

其实，任何基于预设规格（spec）进行的编程语言对比，都有点南辕北辙。衡量一门语言真正的成色，看的是它能否帮你敏锐地洞察并攻克新挑战，而非仅仅看你如何熟练地用它去复刻一个现成的答案。这两者之间，其实有着本质的区别。

---

In art, mediums like embroidery and mosaic work well if you know beforehand what you want to make, but are absolutely lousy if you don't.  When you want to discover the image as you make it-- as you have to do with anything as complex as an image of a person, for example-- you need to use a more fluid medium like pencil or ink wash or oil paint.  And indeed, the way tapestries and mosaics are made in practice is to make a painting first, then copy it.  (The word "cartoon" was originally used to describe a painting intended for this purpose).

在艺术创作中，像刺绣或马赛克（mosaic）这类媒介，只有当你胸有成竹时才好使；若是想边做边琢磨，它们就显得笨拙无比。如果你希望在动手的过程中逐渐勾勒出构思——比如画人像这种复杂活儿，你非得这么干不可——那就得用铅笔、水墨（ink wash）或油画这类更灵活的媒介。实际上，挂毯和马赛克的传统做法通常是先画好底稿再去临摹复刻。（“Cartoon”这个词，最初指的就是这种用途的草图底稿）。

---

What this means is that we are never likely to have accurate comparisons of the relative power of programming languages.  We'll have precise comparisons, but not accurate ones.  In particular, explicit studies for the purpose of comparing languages, because they will probably use small problems, and will necessarily use predefined problems, will tend to underestimate the power of the more powerful languages.

这预示着我们可能永远无法真正洞察编程语言（Programming Languages）之间高下之分的真相。虽然我们能得出详尽的对比数据，却往往与现实南辕北辙。尤其是那些专门为此设计的评测，由于受限于小规模的实验模型和预设的命题，往往会抹杀掉那些真正强大的语言在处理复杂问题时所展现出的降维打击能力。

---

Reports from the field, though they will necessarily be less precise than "scientific" studies, are likely to be more meaningful.  For example, Ulf Wiger of Ericsson did a study that concluded that Erlang was 4-10x more succinct than C++, and proportionately faster to develop software in: Comparisons between Ericsson-internal development projects indicate similar line/hour productivity, including all phases of software development, rather independently of which language (Erlang, PLEX, C, C++, or Java) was used.  What differentiates the different languages then becomes source code volume.

一线实践的反馈虽不及“科学”研究那般严谨，却往往更具参考价值。以 Ericsson 的 Ulf Wiger 为例，他在研究中发现，Erlang 的代码量比 C++ 精简 4 到 10 倍，开发效率也随之成倍提升。通过对比公司内部的开发项目，他发现无论使用哪种语言（Erlang、PLEX、C、C++ 或 Java），软件全生命周期的“时均产出代码行数”其实大差不差。如此一来，不同语言之间的生产力差距，本质上就体现为实现相同功能所需的代码规模。

---

The study also deals explictly with a point that was only implicit in Brooks' book (since he measured lines of debugged code): programs written in more powerful languages tend to have fewer bugs. That becomes an end in itself, possibly more important than programmer productivity, in applications like network switches.

这项研究还点破了 Brooks 在书中点到为止的一个观点——由于 Brooks 当时衡量的是“调试后的代码行数”，他并未明说：编程语言越强大，写出的程序 Bug 就越少。在网络交换机（network switches）这类应用场景中，减少 Bug 本身就是终极目标，其重要性甚至超过了程序员的开发效率。

---

The Taste Test Ultimately, I think you have to go with your gut.  What does it feel like to program in the language?  I think the way to find (or design) the best language is to become hypersensitive to how well a language lets you think, then choose/design the language that feels best.  If some language feature is awkward or restricting, don't worry, you'll know about it.

聊聊‘品味测试’。说到底，我觉得写代码还是得跟从直觉。用一门语言编程时，你的真实体感是怎样的？想要找到（或设计出）最棒的语言，秘诀在于让自己变得极度敏锐，去捕捉语言在多大程度上契合了你的思维，然后选出那个让你写起来最痛快、最自然的选择。如果某个特性用起来别扭或束手束脚，别担心，你的直觉会第一时间告诉你答案。

---

Such hypersensitivity will come at a cost.  You'll find that you can't stand programming in clumsy languages.   I find it unbearably restrictive to program in languages without macros, just as someone used to dynamic typing finds it unbearably restrictive to have to go back to programming in a language where you have to declare the type of every variable, and can't make a list of objects of different types.

这种“精神洁癖”并非没有代价。你会发现自己再也无法忍受那些笨拙的编程语言。对我来说，在没有宏（macros）的语言里写代码简直束手束脚，那种窒息感，就像习惯了动态类型（dynamic typing）的人被迫回到老路——每个变量都得死板地声明类型，想在一个列表里塞进不同类型的对象都成了奢望。

---

I'm not the only one.  I know many Lisp hackers that this has happened to.  In fact, the most accurate measure of the relative power of programming languages might be the percentage of people who know the language who will take any job where they get to use that language, regardless of the application domain.

我并非孤例，许多我认识的 Lisp 黑客（hackers）都有过同样的遭遇。事实上，衡量一种编程语言力量的“硬指标”，或许正是看那些掌握它的人是否愿意为了在工作中使用它，而完全无视行业领域的限制。

---

Restrictiveness I think most hackers know what it means for a language to feel restrictive. What's happening when you feel that?  I think it's the same feeling you get when the street you want to take is blocked off, and you have to take a long detour to get where you wanted to go.  There is something you want to say, and the language won't let you.

聊聊“束缚感” (Restrictiveness)。我想，大多数黑客都明白编程语言带来的束缚感究竟是怎么回事。当你产生这种感觉时，内心在经历什么？这就像你本想走某条路，却发现它被封死了，不得不为了抵达目的地而大费周章地绕远路。你想表达的意图就在那里，可语言偏偏成了你的绊脚石。

---

What's really going on here, I think, is that a restrictive language is one that isn't succinct enough.  The problem is not simply that you can't say what you planned to.  It's that the detour the language makes you take is longer.

在我看来，所谓的编程语言限制性强，本质上是因为它不够简洁。
这种局限性不仅在于它让你无法直抒胸臆，更在于它强迫你为了实现目标，不得不绕上一大段弯路。

---

Try this thought experiment.  Suppose there were some program you wanted to write, and the language wouldn't let you express it the way you planned to, but instead forced you to write the program in some other way that was shorter.

不妨做个思想实验：假设你正准备写一段程序，但手头的语言并不支持你构思的那套写法，而是逼着你换一种更精简的方式去实现它。

---

For me at least, that wouldn't feel very restrictive.  It would be like the street you wanted to take being blocked off, and the policeman at the intersection directing you to a shortcut instead of a detour.  Great!

于我而言，这倒谈不上什么束缚。它更像是一种奇妙的指引：当你发现想走的路被封死时，路口的交警并未让你绕远路（Detour），而是指给你一条捷径。这种感觉简直太棒了。

---

I think most (ninety percent?) of the feeling of restrictiveness comes from being forced to make the program you write in the language longer than one you have in your head. Restrictiveness is mostly lack of succinctness.

我觉得那种被束缚的感觉，大半（或许有九成？）是因为你不得不把脑中的构思，在特定语言里写成一长串冗余的代码。说到底，这种束缚感其实就是因为不够简洁。

---

So when a language feels restrictive, what that (mostly) means is that it isn't succinct enough, and when a language isn't succinct, it will feel restrictive. Readability The quote I began with mentions two other qualities, regularity and readability.  I'm not sure what regularity is, or what advantage, if any, code that is regular and readable has over code that is merely readable.  But I think I know what is meant by readability, and I think it is also related to succinctness.

所以，当一门编程语言让你觉得束手束脚时，根源往往在于它不够精炼；反之，一旦语言变得啰嗦，束缚感便随之而来。
聊聊可读性。我开头引用的那段话还提到了另外两个特性：规律性（regularity）和可读性（readability）。我不太清楚所谓的“规律性”具体指什么，也不确定一段既有规律又易读的代码，比一段单纯易读的代码高明在哪里。但我自认读懂了什么是可读性，在我看来，它本质上同样指向了简洁性。

---

We have to be careful here to distinguish between the readability of an individual line of code and the readability of the whole program. It's the second that matters.  I agree that a line of Basic is likely to be more readable than a line of Lisp.  But a program written in Basic is is going to have more lines than the same program written in Lisp (especially once you cross over into Greenspunland). The total effort of reading the Basic program will surely be greater.

这里我们需要明确区分两个概念：单行代码的可读性与整个程序的可读性。真正关键的是后者。不可否认，单看一行代码，Basic 确实可能比 Lisp 更直观易懂。但问题在于，实现同样的功能，Basic 程序的代码量要远超 Lisp（尤其是当你进入格林斯潘定律所描述的 Greenspunland 境地后）。因此，读完整个 Basic 程序所花费的总精力，绝对要比 Lisp 多得多。

---

total effort  = effort per line x number of lines I'm not as sure that readability is directly proportionate to succinctness as I am that power is, but certainly succinctness is a factor (in the mathematical sense; see equation above) in readability.

总开发成本等于单行代码成本与行数的乘积。我不确定“可读性”是否像“编程表现力（power）”那样，与代码的简洁程度完全成正比，但简洁性无疑是决定可读性的关键因子之一——就像我在上面的公式里所表达的那样。

---

So it may not even be meaningful to say that the goal of a language is readability, not succinctness; it could be like saying the goal was readability, not readability. What readability-per-line does mean, to the user encountering the language for the first time, is that source code will look unthreatening .  So readability-per-line could be a good marketing decision, even if it is a bad design decision.  It's isomorphic to the very successful technique of letting people pay in installments: instead of frightening them with a high upfront price, you tell them the low monthly payment.  Installment plans are a net lose for the buyer, though, as mere readability-per-line probably is for the programmer.

因此，将语言的目标定位于“可读性”而非“简洁性”，或许本身就是个伪命题；这听起来就像是在说，目标是可读性，而不是可读性本身。对于初学者而言，所谓的“单行可读性”其实是一种心理按摩，让代码显得平易近人、毫无威胁。从营销角度看，这无疑是高明的，哪怕在设计上并不划算。这和风靡全球的“分期付款”如出一辙：与其用巨额的总价吓跑客户，不如展示诱人的每月低价。但别忘了，分期付款对买家而言终究是亏本买卖，而这种牺牲密度的单行可读性，对程序员来说恐怕亦是如此。

---

The buyer is going to make a lot of those low, low payments; and the programmer is going to read a lot of those individually readable lines. This tradeoff predates programming languages.  If you're used to reading novels and newspaper articles, your first experience of reading a math paper can be dismaying.  It could take half an hour to read a single page.

就像分期付款的买家要还那一笔笔零头小钱一样，程序员也得反复咀嚼那一行行看似简单的代码。这种在“单次投入”与“长期负担”之间的权衡，早在编程语言诞生前就存在了。如果你平时读惯了小说或报纸，初次翻开数学论文时准会感到挫败——哪怕只是读透区区一页，可能都要耗上你半个钟头。

---

And yet, I am pretty sure that the notation is not the problem, even though it may feel like it is.  The math paper is hard to read because the ideas are hard.  If you expressed the same ideas in prose (as mathematicians had to do before they evolved succinct notations), they wouldn't be any easier to read, because the paper would grow to the size of a book.

话虽如此，我敢肯定晦涩的符号并非症结所在，哪怕直觉上总觉得是它们在作祟。数学论文之所以难啃，本质上是因为其承载的思想过于硬核。如果你试着用大白话去拆解这些逻辑（就像数学符号体系尚未成型前的前辈们那样），阅读体验并不会好转——为了把一件事讲透，原本薄薄的论文恐怕会膨胀成一块板砖。

---

To What Extent? A number of people have rejected the idea that succinctness = power.  I think it would be more useful, instead of simply arguing that they are the same or aren't, to ask: to what extent does succinctness = power?

这种力量究竟有多少？不少人并不认同“简洁即力量”的说法。但在我看来，与其纠结于两者是否划等号，倒不如换个更有意义的视角去思考：简洁（succinctness）究竟能在多大程度上转化为力量？

---

Because clearly succinctness is a large part of what higher-level languages are for.  If it is not all they're for, then what else are they for, and how important, relatively, are these other functions?

毕竟，高级语言（higher-level languages）的一大初衷显然就是为了追求简洁。如果这还不是全部，那它们到底还有哪些使命？而相比之下，这些其他功能又占多大的分量呢？

---

I'm not proposing this just to make the debate more civilized.  I really want to know the answer.  When, if ever,  is a language too succinct for its own good? The hypothesis I began with was that, except in pathological examples, I thought succinctness could be considered identical with power.  What I meant was that in any language anyone would design, they would be identical, but that if someone wanted to design a language explicitly to disprove this hypothesis, they could probably do it.  I'm not even sure of that, actually.

我抛出这个话题，并非只是想让讨论显得更温文尔雅，而是真的想探个究竟：一种语言究竟何时会因为走向简洁的极端而过犹不及？起初我有个假设：除去那些极端的病态案例，简洁度几乎就等同于语言的表达力（Power）。换句话说，在任何遵循正常设计逻辑的语言里，两者本该是一回事；除非有人处心积虑想设计一种语言来推翻这个结论，或许能成，但说实话，我连这一点都深表怀疑。

---

Languages, not Programs We should be clear that we are talking about the succinctness of languages, not of individual programs. It certainly is possible for individual programs to be written too densely.

我们要聊的是语言（Languages），而非具体的程序（Programs）。有一点必须明确：我们追求的是编程语言本身的精炼，而非代码个体的堆砌。毕竟，如果把单个程序写得太密，反而会过犹不及。

---

I wrote about this in On Lisp . A complex macro may have to save many times its own length to be justified.  If writing some hairy macro could save you ten lines of code every time you use it, and the macro is itself ten lines of code, then you get a net saving in lines if you use it more than once.  But that could still be a bad move, because macro definitions are harder to read than ordinary code.  You might have to use the macro ten or twenty times before it yielded a net improvement in readability.

我在《On Lisp》里曾聊过这个观点：一个复杂的宏（macro）必须能省下数倍于自身长度的代码，才称得上名副其实。假设你写了一个挺费脑细胞的宏，它有十行长，但每次调用都能帮你省下十行代码，那只要用两次，代码行数确实减少了。可即便如此，这买卖也未必划算，因为宏定义读起来远比普通代码费劲。你可能得反复用上它一二十次，才能在提升代码可读性这件事上真正看到回头钱。

---

I'm sure every language has such tradeoffs (though I suspect the stakes get higher as the language gets more powerful).  Every programmer must have seen code that some clever person has made marginally shorter by using dubious programming tricks.

我相信任何语言都难免在这些地方做取舍（而且我直觉认为，功能越强大的语言，这种博弈的代价就越高）。想必每位开发者都遇见过那种代码：某些“聪明人”为了追求极致的精简，不惜动用一些旁门左道的奇技淫巧，结果也只是让代码短了那么一丁点而已。

---

So there is no argument about that-- at least, not from me.  Individual programs can certainly be too succinct for their own good.  The question is, can a language be?  Can a language compel programmers to write code that's short (in elements) at the expense of overall readability?

关于这一点，我完全赞同，没什么好争论的。单个程序如果追求极致的简练，往往会弄巧成拙。但问题的核心在于：编程语言本身也会存在这种缺陷吗？是否存在某种语言，会迫使开发者为了追求代码的短小精悍，而不惜牺牲掉整体的可读性？

---

One reason it's hard to imagine a language being too succinct is that if there were some excessively compact way to phrase something, there would probably also be a longer way.  For example, if you felt Lisp programs using a lot of macros or higher-order functions were too dense,  you could, if you preferred, write code that was isomorphic to Pascal.  If you don't want to express factorial in Arc as a call to a higher-order function (rec zero 1 * 1-) you can also write out a recursive definition: (rfn fact (x) (if (zero x) 1 (* x (fact (1- x))))) Though I can't off the top of my head think of any examples, I am interested in the question of whether a language could be too succinct.  Are there languages that force you to write code in a way that is crabbed and incomprehensible?

我们很难想象一门语言会简洁过头。毕竟，就算某种表达方式精炼到了极点，通常也总有更啰嗦的替代方案。
打个比方，如果你觉得那些满是宏（macros）或高阶函数（higher-order functions）的 Lisp 程序读起来太费脑子，你大可以按 Pascal 的逻辑去写代码，两者在结构上是等价的。
如果你不想在 Arc 语言里用高阶函数 (rec zero 1 * 1-) 这种极简写法来算阶乘，也完全可以老老实实写出完整的递归定义。
虽然目前我还没见过反例，但我一直在思考：一门语言到底会不会因为太简洁而适得其反？有没有哪种语言，会逼着程序员写出那种扭曲且不可理喻的代码？

---

If anyone has examples, I would be very interested to see them. (Reminder: What I'm looking for are programs that are very dense according to the metric of "elements" sketched above, not merely programs that are short because delimiters can be omitted and everything has a one-character name.) Japanese Translation Russian Translation Lutz Prechelt: Comparison of Seven Languages Erann Gat: Lisp vs. Java Peter Norvig Tries Prechelt's Test Matthias Felleisen: Expressive Power of Languages Kragen Sitaker: Redundancy and Power Forth Joy Icon J K

如果你手头有这类案例，还请不吝分享，我非常期待一睹为快。（温馨提示：我所追求的“高密度”程序，是基于前文构思的“元素”度量衡定义的，而非那些仅靠省掉分隔符或把变量名缩减成单字符来强行“瘦身”的代码。）
日语译本
俄语译本
Lutz Prechelt：七种编程语言横向评测
Erann Gat：Lisp 与 Java 的巅峰对决
Peter Norvig 对 Prechelt 测试的复现与挑战
Matthias Felleisen：论编程语言的表达力 (Expressive Power)
Kragen Sitaker：冗余度与语言效能
Forth
Joy
Icon
J
K

---
