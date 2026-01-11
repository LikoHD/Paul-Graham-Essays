---
title: "Holding a Program in One's Head"
title_zh: "胸中自有丘壑"
slug: head
date: "August 2007"
url: https://www.paulgraham.com/head.html
---

# Holding a Program in One's Head
## 胸中自有丘壑

A good programmer working intensively on his own code can hold it in his mind the way a mathematician holds a problem he's working on.  Mathematicians don't answer questions by working them out on paper the way schoolchildren are taught to.  They do more in their heads: they try to understand a problem space well enough that they can walk around it the way you can walk around the memory of the house you grew up in.  At its best programming is the same.  You hold the whole program in your head, and you can manipulate it at will.

顶尖的程序员在潜心工作时，代码会像数学家眼中的难题一样，在脑中全然铺开。数学家解题从不靠学生时代那种死板的笔头推演，他们更擅长“心算”：通过构建完整的逻辑空间，让自己能像凭记忆穿过童年旧居的走廊一样，在问题中游刃有余。编程的最高境界亦是如此。当你将程序的全局脉络了然于胸，万千代码便皆可随心调遣、信手拈来。

---

That's particularly valuable at the start of a project, because initially the most important thing is to be able to change what you're doing.  Not just to solve the problem in a different way, but to change the problem you're solving.

在项目起步阶段，这种灵活性尤为珍贵。因为此时的首要任务是保持航向的可调性——你不仅需要尝试用不同的路径去解决问题，甚至要做好准备，去重新定义你真正要解决的问题。

---

Your code is your understanding of the problem you're exploring. So it's only when you have your code in your head that you really understand the problem. It's not easy to get a program into your head.  If you leave a project for a few months, it can take days to really understand it again when you return to it.  Even when you're actively working on a program it can take half an hour to load into your head when you start work each day.  And that's in the best case.  Ordinary programmers working in typical office conditions never enter this mode.  Or to put it more dramatically, ordinary programmers working in typical office conditions never really understand the problems they're solving.

代码本质上是你对所探究问题的认知折射。因此，唯有当你能将代码烂熟于心，才算真正洞察了问题本身。然而，想要在脑海中构建起程序的完整模型绝非易事。若是一个项目搁置数月，重拾时往往要耗费数日才能找回感觉。即便是在高频开发期间，每天开工也得花上半小时进行“脑力预热”，才能将逻辑重新加载回大脑。这还只是最理想的情况。实际上，在平庸办公环境下工作的普通程序员，根本无法进入这种深度沉浸的状态。更犀利点说，他们其实从未真正看透自己正在解决的问题。

---

Even the best programmers don't always have the whole program they're working on loaded into their heads.   But there are things you can do to help: Avoid distractions. Distractions are bad for many types of work, but especially bad for programming, because programmers tend to operate at the limit of the detail they can handle.

哪怕是顶尖的程序员，也无法时刻在脑中复刻整套程序的蓝图。
好在有些方法能帮你应对这种局限，其中最关键的就是：屏蔽干扰。虽说分心是各类工作的公敌，但对编程而言尤甚，因为程序员总是在挑战大脑处理细节的极限。

---

The danger of a distraction depends not on how long it is, but on how much it scrambles your brain.  A programmer can leave the office and go and get a sandwich without losing the code in his head.  But the wrong kind of interruption can wipe your brain in 30 seconds.

分心的杀伤力不在于时间长短，而在于它对思绪的搅乱程度。程序员即便离开办公室去买个三明治，脑中的核心逻辑依然清晰；可若是遇上那种“不对位”的打断，哪怕只有30秒，也足以让大脑瞬间清空。

---

Oddly enough, scheduled distractions may be worse than unscheduled ones.  If you know you have a meeting in an hour, you don't even start working on something hard. Work in long stretches. Since there's a fixed cost each time you start working on a program, it's more efficient to work in a few long sessions than many short ones.  There will of course come a point where you get stupid because you're tired.  This varies from person to person.  I've heard of people hacking for 36 hours straight, but the most I've ever been able to manage is about 18, and I work best in chunks of no more than 12.

说来也怪，那些“计划内”的干扰往往比突发情况更糟糕。如果你深知一小时后有个会，恐怕连钻研难题的念头都不会有。所以，试着拉长单次工作的步调吧。毕竟进入编程状态（Hacking）是有“启动成本”的，与其把时间切得细碎，不如集中火力长线作战。当然，人的精力总有极限，累到脑子转不动的时间点因人而异。我听过有人能连续奋战 36 小时，但我极限也就 18 小时，而最能出活的黄金时段，通常不超过 12 小时。

---

The optimum is not the limit you can physically endure.  There's an advantage as well as a cost of breaking up a project.  Sometimes when you return to a problem after a rest, you find your unconscious mind has left an answer waiting for you.

所谓的最优状态，并不是要把身体逼到极限。
拆解项目虽有裨益，却也伴随着转换成本。
有时候，当你小憩片刻再回到问题中，会惊喜地发现潜意识早已为你留好了答案。

---

Use succinct languages. More powerful programming languages make programs shorter. And programmers seem to think of programs at least partially in the language they're using to write them. The more succinct the language, the shorter the program, and the easier it is to load and keep in your head.

编程要追求精炼。语言越强大，代码就越简短。程序员在构思时，很大程度上受限于所用的编程语言。语言越是简洁，程序就越精干，也就越容易在大脑中全局掌控，信手拈来。

---

You can magnify the effect of a powerful language by using a style called bottom-up programming, where you write programs in multiple layers, the lower ones acting as programming languages for those above.  If you do this right, you only have to keep the topmost layer in your head.

想要发挥出强大语言的极致威力，你可以尝试“自底向上”（bottom-up programming）的开发方式：将程序拆解为多个层级，让下层自然地演化为支撑上层的专用语言。只要构建得当，你的大脑只需专注于最顶层的逻辑即可。

---

Keep rewriting your program. Rewriting a program often yields a cleaner design.  But it would have advantages even if it didn't: you have to understand a program completely to rewrite it, so there is no better way to get one loaded into your head.

永远不要停止重写你的程序。重写不仅通常能打磨出更优雅的设计，即便抛开这点不谈，它也大有裨益：重写的前提是彻底的理解，因此，想要将程序的逻辑精髓烂熟于心，这便是最好的修行。

---

Write rereadable code. All programmers know it's good to write readable code.  But you yourself are the most important reader. Especially in the beginning; a prototype is a conversation with yourself.  And when writing for yourself you have different priorities.  If you're writing for other people, you may not want to make code too dense.  Some parts of a program may be easiest to read if you spread things out, like an introductory textbook.  Whereas if you're writing code to make it easy to reload into your head, it may be best to go for brevity.

写代码要追求“可回味性”。大家都知道代码要易读，但别忘了，你自己才是那个最核心的读者。尤其在起步阶段，写 Prototype（原型）更像是一场跨越时空的自我对话，此时的侧重点自然与往常不同。如果是写给别人看，你可能会刻意避免代码过于稠密，像入门教材那样铺陈开来以方便理解；但若是为了让自己能快速重拾思路、把逻辑“装回”脑子里，那么言简意赅、直击要害的简洁，才是最高级的易读。

---

Work in small groups. When you manipulate a program in your head, your vision tends to stop at the edge of the code you own. Other parts you don't understand as well, and more importantly, can't take liberties with.  So the smaller the number of programmers, the more completely a project can mutate.  If there's just one programmer, as there often is at first, you can do all-encompassing redesigns.

尽量保持小规模团队协作。在脑中推演程序时，人的视野往往受限于自身负责的代码边界；对于他人的领地，你既缺乏深度理解，更无法放开手脚。因此，团队成员越少，项目彻底重构（Mutate）的灵活性就越高。若只有一名开发者——正如许多项目起步时那样——你完全可以随心所欲地对整体架构进行推倒重来。

---

Don't have multiple people editing the same piece of code. You never understand other people's code as well as your own.  No matter how thoroughly you've read it, you've only read it, not written it.  So if a piece of code is written by multiple authors, none of them understand it as well as a single author would.

尽量避免多人共同打磨同一块代码。毕竟，对他人的逻辑再怎么熟稔，也终究隔了一层，难抵亲手写就时的那份透彻。无论你研读得多么细致，那也只是“读过”而非“创作”。因此，一段经由多人之手的代码，其认知的完整性往往碎片化，谁都无法像独立作者那样，对每一个细节了然于胸。

---

And of course you can't safely redesign something other people are working on.  It's not just that you'd have to ask permission. You don't even let yourself think of such things.  Redesigning code with several authors is like changing laws; redesigning code you alone control is like seeing the other interpretation of an ambiguous image.

况且，你很难在不惊动他人的情况下，贸然重构那些并非由你独掌的代码。这倒不全是因为程序上的越权，而是你潜意识里根本就不会动这个念头。重构多人协作的代码无异于修订法律，牵一发而动全身；只有面对完全属于自己的代码时，你才能像观察双关图一样，灵光一现，瞥见重塑它的另一种可能。

---

If you want to put several people to work on a project, divide it into components and give each to one person. Start small. A program gets easier to hold in your head as you become familiar with it.  You can start to treat parts as black boxes once you feel confident you've fully explored them.  But when you first start working on a project, you're forced to see everything.  If you start with too big a problem, you may never quite be able to encompass it.  So if you need to write a big, complex program, the best way to begin may not be to write a spec for it, but to write a prototype that solves a subset of the problem.  Whatever the advantages of planning, they're often outweighed by the advantages of being able to keep a program in your head.

若要多人协作，最好的办法是将项目拆解，让每个人各司其职。起步要小。随着对程序的熟悉，你对全局的掌控感会油然而生。当你摸透了某些模块，便能放心地将其视为“黑盒（black boxes）”置于脑后。但在项目伊始，你必须眼观六路。如果切入点太大，你可能永远无法真正吃透它。因此，面对复杂的大型程序，与其先写一份详尽的规格说明书（spec），不如先动手写个原型（prototype）去解决其中的一小部分问题。无论事前的规划显得多么周全，都抵不过那种“一切尽在掌握”的直觉带来的裨益。

---

It's striking how often programmers manage to hit all eight points by accident.  Someone has an idea for a new project, but because it's not officially sanctioned, he has to do it in off hours—which turn out to be more productive because there are no distractions.

说来也巧，程序员们往往在不经意间就能集齐这八要素。当某人脑海中浮现出一个新项目的雏形，却因未获公司正式立项而不得不转入“地下”，利用业余时间单干时，那种心无旁骛的状态反而催生了更高的产出效率。

---

Driven by his enthusiasm for the new project he works on it for many hours at a stretch.  Because it's initially just an experiment, instead of a "production" language he uses a mere "scripting" language—which is in fact far more powerful.  He completely rewrites the program several times; that wouldn't be justifiable for an official project, but this is a labor of love and he wants it to be perfect.  And since no one is going to see it except him, he omits any comments except the note-to-self variety.

满腔热忱投身新项目后，他常常一坐就是几个小时。起初这不过是个试验，他并未动用“生产级”（production）语言，而是随手选了门“脚本”（scripting）语言——殊不知，后者的威力远胜前者。期间他将程序推倒重写了好几遍；若是正经差事，这种折腾断难获准，但这本就是他的心血结晶，他只求尽善尽美。既然代码唯他独览，除了几处自言自语般的备忘，他连半行注释也懒得写。

---

He works in a small group perforce, because he either hasn't told anyone else about the idea yet, or it seems so unpromising that no one else is allowed to work on it.  Even if there is a group, they couldn't have multiple people editing the same code, because it changes too fast for that to be possible.  And the project starts small because the idea is small at first; he just has some cool hack he wants to try out.

他不得不独自或在小圈子里摸索，这多半是因为他还没向人吐露过这个念头，又或者这想法在外人眼中实在太不靠谱，根本拿不到人力支持。即便真有搭档，他们也没法在同一块代码上并肩作战，因为由于思路迭代太快，多人协作只会乱了套。项目起步时总是微不足道的，毕竟最初的念头往往只是他想动手尝试的一个酷炫 Hack 罢了。

---

Even more striking are the number of officially sanctioned projects that manage to do all eight things wrong .  In fact, if you look at the way software gets written in most organizations, it's almost as if they were deliberately trying to do things wrong. In a sense, they are.  One of the defining qualities of organizations since there have been such a thing is to treat individuals as interchangeable parts.  This works well for more parallelizable tasks, like fighting wars.  For most of history a well-drilled army of professional soldiers could be counted on to beat an army of individual warriors, no matter how valorous.  But having ideas is not very parallelizable.

更离谱的是，竟然有这么多“名正言顺”的项目能把这八条雷区踩个遍。其实，观察下大多数公司写代码的现状，你会觉得他们简直是在变着法儿地作死。某种程度上，事实也的确如此。组织这种形式自诞生起，其核心逻辑就是把人当成可以随时替换的零件。这种模式在处理“人多力量大”的并行任务（比如打仗）时无往不利。纵观历史，一支纪律严明的职业军队总能碾压那些单打独斗的草莽英雄，无论后者多么勇猛。可问题在于，灵感的迸发（Having ideas）根本无法像这样简单地堆人头、搞并行。

---

And that's what programs are: ideas. It's not merely true that organizations dislike the idea of depending on individual genius, it's a tautology.  It's part of the definition of an organization not to.  Of our current concept of an organization, at least.

这就是程序的本质：它们是思想的结晶。组织机构天生排斥对“个人天才”的依赖，这不仅是事实，更是一种同义反复（tautology）——因为组织的定义本身就包含了“去个人化”。至少，在我们现有的组织架构概念中，情况确实如此。

---

Maybe we could define a new kind of organization that combined the efforts of individuals without requiring them to be interchangeable. Arguably a market is such a form of organization, though it may be more accurate to describe a market as a degenerate case—as what you get by default when organization isn't possible.

或许我们可以构想一种新型组织，它既能汇聚众人的力量，又不以抹杀个体的独特性（interchangeable）为代价。从某种意义上说，市场正是这样一种组织形式，但更严谨的表达是将其视为一种“退化方案”——即在常规组织手段失效时，我们退而求其次的保底选择。

---

Probably the best we'll do is some kind of hack, like making the programming parts of an organization work differently from the rest. Perhaps the optimal solution is for big companies not even to try to develop ideas in house, but simply to buy them.  But regardless of what the solution turns out to be, the first step is to realize there's a problem.  There is a contradiction in the very phrase "software company."   The two words are pulling in opposite directions.

我们能做到的极限，恐怕也只是某种程度上的“打补丁”，比如让技术部门在组织架构中特立独行。或许对大公司而言，最优解根本不是折腾内部创新，而是直接挥金收购。但无论出路何在，首要任务是正视现状：其实“软件公司”（Software Company）这个说法本身就自相矛盾，这两个词的内在逻辑完全是南辕北辙。

---

Any good programmer in a large organization is going to be at odds with it, because organizations are designed to prevent what programmers strive for. Good programmers manage to get a lot done anyway. But often it requires practically an act of rebellion against the organizations that employ them.  Perhaps it will help if more people understand that the way programmers behave is driven by the demands of the work they do.

在任何大公司里，优秀的程序员注定会与环境格格不入，因为体制的设计初衷往往与程序员的追求背道而驰。即便如此，高手们总能排除万难交付成果。但这通常意味着他们不得不采取某种“反叛”姿态，去对抗供职的机构。如果大家能明白，程序员那些看似古怪的行为其实都是被工作性质逼出来的，或许彼此的关系就能缓和许多。

---

It's not because they're irresponsible that they work in long binges during which they blow off all other obligations, plunge straight into programming instead of writing specs first, and rewrite code that already works.  It's not because they're unfriendly that they prefer to work alone, or growl at people who pop their head in the door to say hello.  This apparently random collection of annoying habits has a single explanation: the power of holding a program in one's head.

他们会没日没夜地埋头苦干，抛下一切琐事，甚至跳过设计文档（specs）直接上手写代码，或是执着于重构那些本已跑通的逻辑——这并非源于不负责任。他们习惯独来独往，甚至对进屋打招呼的人面露愠色，也并非因为生性孤傲。这些看似古怪的行为背后，其实指向同一个核心：为了在脑海中构建并维系一整套复杂的程序逻辑，他们必须倾尽全力。

---

Whether or not understanding this can help large organizations, it can certainly help their competitors.  The weakest point in big companies is that they don't let individual programmers do great work.  So if you're a little startup, this is the place to attack them.  Take on the kind of problems that have to be solved in one big brain.

无论这种洞察能否点醒大公司，它对竞争对手而言绝对是件好事。
大公司的软肋在于，它们不给程序员单枪匹马创造伟业的空间。
因此，如果你正经营一家初创公司（Startup），这便是你的切入点：
去攻克那些必须由一个天才大脑独立完成的复杂难题。

---

Thanks to Sam Altman, David Greenspan, Aaron Iba, Jessica Livingston, Robert Morris, Peter Norvig, Lisa Randall, Emmett Shear, Sergei Tsarev, and Stephen Wolfram for reading drafts of this. Japanese Translation Simplified Chinese Translation Portuguese Translation Bulgarian Translation Russian Translation

诚挚感谢 Sam Altman、David Greenspan、Aaron Iba、Jessica Livingston、Robert Morris、Peter Norvig、Lisa Randall、Emmett Shear、Sergei Tsarev 以及 Stephen Wolfram，感谢他们为本文草稿提出的宝贵建议。
本文另有日文、简体中文、葡萄牙文、保加利亚文及俄文译本供参考。

---
