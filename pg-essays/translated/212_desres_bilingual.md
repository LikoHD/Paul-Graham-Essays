---
title: "Design and Research"
title_zh: "设计与研究"
slug: desres
date: "January 2003"
url: https://www.paulgraham.com/desres.html
---

# Design and Research
## 设计与研究

(This article is derived from a keynote talk at the fall 2002 meeting of NEPLS.) Visitors to this country are often surprised to find that Americans like to begin a conversation by asking "what do you do?" I've never liked this question.  I've rarely had a neat answer to it.  But I think I have finally solved the problem.

(本文根据 2002 年秋季 NEPLS 会议的主题演讲整理而成。) 初到美国的人常会感到诧异：美国人打招呼时，总爱递上一句“你是做什么工作的？”。老实说，我一直对这种开场白敬而远之，也从未给出一个体面的标准答案。不过，我想我最近总算找到了化解这个尴尬局面的法子。

---

Now, when someone asks me what I do, I look them straight in the eye and say "I'm designing a new dialect of Lisp ." I recommend this answer to anyone who doesn't like being asked what they do.  The conversation will turn immediately to other topics.

如今，每当有人打听我的职业，我都会直视对方的眼睛，淡定地回答：“我正忙着设计一种新的 Lisp 方言。”我强烈建议那些讨厌被问及工作的人也试试这招，因为只要这句话一出口，对方保准会立刻换个话题。

---

I don't consider myself to be doing research on programming languages. I'm just designing one, in the same way that someone might design a building or a chair or a new typeface. I'm not trying to discover anything new.  I just want to make a language that will be good to program in.  In some ways, this assumption makes life a lot easier.

我从不觉得自己是在搞什么编程语言（Programming Languages）研究。我只是在设计一门语言，正如有人设计建筑、家具或一套新字体一样。我并不追求发现某种真理，只是单纯想打造一门写起来顺手的语言。从某种程度上说，这种心态反而让我如释重负。

---

The difference between design and research seems to be a question of new versus good.  Design doesn't have to be new, but it has to be good.  Research doesn't have to be good, but it has to be new. I think these two paths converge at the top: the best design surpasses its predecessors by using new ideas, and the best research solves problems that are not only new, but actually worth solving.

设计与研究的博弈，本质上是‘求好’与‘求新’的区别。设计未必非要标新立异，却必须出类拔萃；研究未必非要尽善尽美，却必须前所未见。但在我看来，这两条路最终会在顶峰相遇：最顶尖的设计总能以新锐的灵感超越前人，而最卓越的研究则是在探索新知的同时，解决那些真正有价值的难题。

---

So ultimately we're aiming for the same destination, just approaching it from different directions. What I'm going to talk about today is what your target looks like from the back.  What do you do differently when you treat programming languages as a design problem instead of a research topic?

说到底，我们殊途同归，只是切入的角度有所不同。今天我想聊聊那个目标的“另一面”：如果不再把编程语言（programming languages）视为纯粹的科研课题，而是将其当作一个设计问题来对待，你的做法会有什么不同？

---

The biggest difference is that you focus more on the user. Design begins by asking, who is this for and what do they need from it?  A good architect, for example, does not begin by creating a design that he then imposes on the users, but by studying the intended users and figuring out what they need.

核心的差异在于你对用户的全情投入。设计的起点永远是这两个问题：受众是谁？他们的诉求是什么？以优秀的建筑师（Architect）为例，他绝不会闭门造车后将方案强加于人，而是会先深潜入用户的生活，洞察并梳理出他们内心真正的渴望。


---

Notice I said "what they need," not "what they want."  I don't mean to give the impression that working as a designer means working as a sort of short-order cook, making whatever the client tells you to.  This varies from field to field in the arts, but I don't think there is any field in which the best work is done by the people who just make exactly what the customers tell them to.

请留意，我用词是“所需”而非“所求”。我并不希望你误以为设计师就像快餐店的短板厨师（Short-order cook），只会照单全收。虽然艺术各界的规则不尽相同，但我坚信，在任何领域，真正顶尖的作品绝非出自那些只会对客户言听计从的人之手。

---

The customer is always right in the sense that the measure of good design is how well it works for the user.  If you make a novel that bores everyone, or a chair that's horribly uncomfortable to sit in, then you've done a bad job, period.  It's no defense to say that the novel or the chair is designed according to the most advanced theoretical principles.

所谓“顾客永远是对的”，本质上是说设计的优劣唯有用户体验这一把标尺。如果你写的小说索然无味，或是做的椅子让人如坐针毡，那就是彻底的失败。此时即便搬出再高端的理论原则来为作品背书，也显得苍白无力。

---

And yet, making what works for the user doesn't mean simply making what the user tells you to.  Users don't know what all the choices are, and are often mistaken about what they really want. The answer to the paradox, I think, is that you have to design for the user, but you have to design what the user needs, not simply what he says he wants.

话虽如此，顺应用户并不等于盲从他们的指令。用户往往并不清楚备选项有哪些，甚至对自己的真实渴望也存在误判。要解开这个悖论，我认为核心在于：你要为用户而设计，但这种设计应当直击他们的底层需求，而非仅仅止步于他们口头表达的诉求。

---

It's much like being a doctor.  You can't just treat a patient's symptoms.  When a patient tells you his symptoms, you have to figure out what's actually wrong with him, and treat that. This focus on the user is a kind of axiom from which most of the practice of good design can be derived, and around which most design issues center.

做设计其实和当医生很像。你不能头痛医头脚痛医脚，当病人描述病情时，你得穿透表象揪出病灶，然后对症下药。这种“以用户为中心”的准则就像是设计的底层公理，所有的好设计都由此衍生，而几乎所有的设计难题也都绕不开它。

---

If good design must do what the user needs, who is the user?  When I say that design must be for users, I don't mean to imply that good design aims at some kind of lowest common denominator.  You can pick any group of users you want.  If you're designing a tool, for example, you can design it for anyone from beginners to experts, and what's good design for one group might be bad for another.  The point is, you have to pick some group of users.  I don't think you can even talk about good or bad design except with reference to some intended user.

既然好的设计必须以满足用户需求为前提，那么我们首先要搞清楚：谁才是你的用户？我所说的“设计须回归用户”，并非指要去迎合某种平庸的“最大公约数”。用户群体的选择权在你手中。以工具设计为例，受众既可以是初学者，也可以是资深专家；对前者而言精妙的设计，在后者眼中可能并不好用。问题的核心在于，你必须明确自己的受众。因为脱离了特定的目标用户（Intended user），谈论设计的优劣根本毫无意义。

---

You're most likely to get good design if the intended users include the designer himself.  When you design something for a group that doesn't include you, it tends to be for people you consider to be less sophisticated than you, not more sophisticated.

最好的设计往往诞生于设计师本身就是用户的情况。若是为一个不包含自己的群体做设计，你往往会下意识地把对方预设得比你平庸，而不是比你更睿智。

---

That's a problem, because looking down on the user, however benevolently, seems inevitably to corrupt the designer. I suspect that very few housing projects in the US were designed by architects who expected to live in them.   You can see the same thing in programming languages.  C, Lisp, and Smalltalk were created for their own designers to use.  Cobol, Ada, and Java, were created for other people to use.

这种居高临下的心态是个大麻烦，因为即便设计师心怀善意，俯视用户的姿态也终究会使其初衷变质。我敢说，美国那些廉租房项目的设计者，恐怕没几个想过自己会搬进去住。编程语言界亦是如此：C、Lisp 和 Smalltalk 是设计师写给自己用的，而 Cobol、Ada 和 Java，打从诞生起就是写给别人用的。

---

If you think you're designing something for idiots, the odds are that you're not designing something good, even for idiots. Even if you're designing something for the most sophisticated users, though, you're still designing for humans.  It's different in research.  In math you don't choose abstractions because they're easy for humans to understand; you choose whichever make the proof shorter.  I think this is true for the sciences generally.

如果你抱着“为蠢才设计”的心态，那么大概率你做不出什么好作品，即便受众真是蠢才也一样。反之，哪怕你的目标用户是极其资深的专家，你本质上仍是在为“人”而设计。但在科研领域，情况就变了。以数学为例，选择某种抽象模型（abstractions）并非为了迁就人类的理解力，而是为了追求证明过程的极致简洁。我想，科学界大抵皆是如此。

---

Scientific ideas are not meant to be ergonomic. Over in the arts, things are very different.  Design is all about people.  The human body is a strange thing, but when you're designing a chair, that's what you're designing for, and there's no way around it.

科学思想从不以舒适顺手为目的，艺术领域则全然不同。设计始终以人为本。人的身体构造虽有些古怪，但当你着手设计一把椅子时，你本质上就是在为这具躯体服务，这一点无可回避。


---

All the arts have to pander to the interests and limitations of humans.   In painting, for example, all other things being equal a painting with people in it will be more interesting than one without.  It is not merely an accident of history that the great paintings of the Renaissance are all full of people.

任何艺术形式都难免要迁就人类的兴致与局限。拿绘画来说，倘若其他条件不相上下，画面里只要有人，总归比空无一人的构图更抓人眼球。回看 Renaissance（文艺复兴）时期那些传世名作，画面中总是人头攒动，这绝非历史的巧合。

---

If they hadn't been, painting as a medium wouldn't have the prestige that it does. Like it or not, programming languages are also for people, and I suspect the human brain is just as lumpy and idiosyncratic as the human body.  Some ideas are easy for people to grasp and some aren't.  For example, we seem to have a very limited capacity for dealing with detail.  It's this fact that makes programing languages a good idea in the first place; if we could handle the detail, we could just program in machine language.

倘若并非如此，绘画作为一种艺术媒介，恐怕也难以拥有今日的崇高地位。不论你是否接受，编程语言终究是为人服务的，而我怀疑人类的大脑就像我们的身体一样，不仅生来就有局限，还充满了各种怪癖。有些概念我们一听就懂，有些则晦涩难辨。比如，人类处理细节的能力其实非常有限，而这正是编程语言存在的意义——如果我们真能驾驭那些繁琐的细节，直接写机器语言（Machine Language）不就好了吗？

---

Remember, too, that languages are not primarily a form for finished programs, but something that programs have to be developed in.  Anyone in the arts could tell you that you might want different mediums for the two situations.  Marble, for example, is a nice, durable medium for finished ideas, but a hopelessly inflexible one for developing new ideas.

别忘了，编程语言的本质并非承载成品的容器，而是孕育程序的土壤。艺术界的朋友都会告诉你，创作过程与最终展示往往需要不同的媒介。就像大理石，它固然是定型作品的绝佳载体，既美观又经久，可若想用它来打磨灵感、捕捉新思，那种无法回头的僵硬感只会让人绝望。

---

A program, like a proof, is a pruned version of a tree that in the past has had false starts branching off all over it.  So the test of a language is not simply how clean the finished program looks in it, but how clean the path to the finished program was.

程序正如数学证明，是一株经过修剪的树；在它成形之前，枝干上曾生出过无数无疾而终的歧路。因此，评价一门编程语言优劣的标准，不应只看最终的代码表现得多么简洁优雅，更要看它能否让通往终点的探索之路同样清爽顺畅。

---

A design choice that gives you elegant finished programs may not give you an elegant design process.  For example, I've written a few macro-defining macros full of nested backquotes that look now like little gems, but writing them took hours of the ugliest trial and error, and frankly, I'm still not entirely sure they're correct.

有些设计抉择虽能成就优雅的代码成品，却未必能让开发过程同样体面。
比如我写过几个嵌套了大量反引号（backquotes）的“宏定义宏”（macro-defining macros），它们如今读来玲珑剔透，像艺术品一般；可当初为了写出它们，我经历了数小时最笨拙的试错，而且说实话，直到现在我也不敢百分之百保证它们运行得毫无差池。

---

We often act as if the test of a language were how good finished programs look in it. It seems so convincing when you see the same program written in two languages, and one version is much shorter. When you approach the problem from the direction of the arts, you're less likely to depend on this sort of test.  You don't want to end up with a programming language like marble.

我们习惯于把程序的“卖相”当作衡量语言好坏的标准。尤其是当同一个程序在两种语言下的实现天差地别，其中一个版本显得格外精炼时，这种感官冲击确实极具说服力。但如果你从艺术创作的视角去审视，便不会轻易被这种表象迷惑。毕竟，谁也不想把编程语言变成一块虽然精美却难以雕琢的大理石。

---

For example, it is a huge win in developing software to have an interactive toplevel, what in Lisp is called a read-eval-print loop.  And when you have one this has real effects on the design of the language.  It would not work well for a language where you have to declare variables before using them, for example.  When you're just typing expressions into the toplevel, you want to be able to set x to some value and then start doing things to x.  You don't want to have to declare the type of x first.  You may dispute either of the premises, but if a language has to have a toplevel to be convenient, and mandatory type declarations are incompatible with a toplevel, then no language that makes type declarations mandatory could be convenient to program in.

以软件开发为例，拥有交互式顶层（即 Lisp 中所谓的 REPL）堪称一项重大利好。一旦引入这种机制，语言设计的走向也会随之改变。比方说，如果一门语言要求变量必须“先声明后使用”，那么它与 REPL 就很难合拍。毕竟当你随手在顶层环境输入表达式时，图的就是能直接给 x 赋值并立刻上手操作，而不是还得先死板地声明它的类型。你大可以对这些前提不以为然，但如果便捷的编程体验离不开 REPL，而强制类型声明又与其格格不入，那么任何规定必须声明类型的语言，用起来恐怕都难言顺手。

---

In practice, to get good design you have to get close, and stay close, to your users.  You have to calibrate your ideas on actual users constantly, especially in the beginning.  One of the reasons Jane Austen's novels are so good is that she read them out loud to her family.  That's why she never sinks into self-indulgently arty descriptions of landscapes, or pretentious philosophizing.  (The philosophy's there, but it's woven into the story instead of being pasted onto it like a label.) If you open an average "literary" novel and imagine reading it out loud to your friends as something you'd written, you'll feel all too keenly what an imposition that kind of thing is upon the reader.

想要做出好的设计，秘诀在于深入用户群体，并与他们保持紧密联系。你得不断用真实用户的反馈来修正自己的构思，初期阶段尤为关键。简·奥斯汀（Jane Austen）的作品之所以流传千古，很大程度上归功于她习惯向家人朗读草稿。有了这层互动，她的文字便不会陷入孤芳自赏的辞藻堆砌，或是故弄玄虚的哲学说教。（她的作品并非没有思想，而是将哲理润物无声地揉进了剧情，而非生硬地贴上标签。）试想一下，如果你随手翻开一本平庸的“文学”小说，并假装那是你写的，试着读给朋友听，你瞬间就能体会到那种空洞的文字对读者而言是多么大的折磨。


---

In the software world, this idea is known as Worse is Better. Actually, there are several ideas mixed together in the concept of Worse is Better, which is why people are still arguing about whether worse is actually better or not.  But one of the main ideas in that mix is that if you're building something new, you should get a prototype in front of users as soon as possible.

在软件圈子里，这种理念被总结为“Worse is Better”（以简为贵）。事实上，这个概念融合了多重含义，也正因如此，关于“简陋”是否真的优于“完美”，大家至今仍争论不休。不过其核心精髓之一就在于：当你打磨一件新作品时，务必尽早将原型交付到用户手中。

---

The alternative approach might be called the Hail Mary strategy. Instead of getting a prototype out quickly and gradually refining it, you try to create the complete, finished, product in one long touchdown pass.  As far as I know, this is a recipe for disaster.  Countless startups destroyed themselves this way during the Internet bubble.  I've never heard of a case where it worked.

另一种做法可以被称作‘孤注一掷（Hail Mary）’策略。这种方式并非快速推出原型再小步快跑，而是试图通过一次长传达阵，直接交付完美的最终产品。但在我看来，这无异于自寻死路。在互联网泡沫（Internet bubble）时期，无数创业公司因此折戟沉沙。在我的印象里，还从未有过靠这种策略成功的先例。

---

What people outside the software world may not realize is that Worse is Better is found throughout the arts. In drawing, for example, the idea was discovered during the Renaissance.  Now almost every drawing teacher will tell you that the right way to get an accurate drawing is not to work your way slowly around the contour of an object, because errors will accumulate and you'll find at the end that the lines don't meet.

软件圈外的人或许很难想象，“以简御繁”（Worse is Better）的哲学其实贯穿了整个艺术史。以绘画为例，早在文艺复兴时期，艺术家们就参透了这一真谛。如今，几乎每位绘画老师都会告诫你：想要画得准，千万别死磕物体的轮廓线一点点挪动。因为误差会随之累积，等你绕画一圈，只会发现线条根本对不上。

---

Instead you should draw a few quick lines in roughly the right place, and then gradually refine this initial sketch. In most fields, prototypes have traditionally been made out of different materials. Typefaces to be cut in metal were initially designed with a brush on paper.  Statues to be cast in bronze were modelled in wax.  Patterns to be embroidered on tapestries were drawn on paper with ink wash.  Buildings to be constructed from stone were tested on a smaller scale in wood.

与其追求一步到位，不如先在大概的位置勾勒几笔，再循序渐进地打磨这初稿。在大多数领域，原型的材质往往与成品迥异。比如，金属活字（Typefaces）在切割前，先是用毛笔在纸上落稿；青铜雕像在浇铸前，要先用易塑的蜡来捏制；挂毯上的绣花图案，起初不过是纸上的水墨草图；而那些宏伟的石造建筑，最初也是通过小巧的木模来验证方案的。

---

What made oil paint so exciting, when it first became popular in the fifteenth century, was that you could actually make the finished work from the prototype. You could make a preliminary drawing if you wanted to, but you weren't held to it; you could work out all the details, and even make major changes, as you finished the painting.

油画（oil paint）在 15 世纪初露锋芒时，最让人着迷的地方在于，它让“即兴创作”成为了可能。你大可不必被最初的草图捆住手脚，哪怕动笔画了，也能在完善作品的过程中不断推敲细节，甚至推倒重来，在画布上直接打磨出最终的模样。

---

You can do this in software too.  A prototype doesn't have to be just a model; you can refine it into the finished product. I think you should always do this when you can.  It lets you take advantage of new insights you have along the way.  But perhaps even more important, it's good for morale.

这种策略在软件领域同样奏效。原型不应只是个一次性的模型，你完全可以边打磨边进化，将其锻造成最终的成品。只要条件允许，我建议始终坚持这种做法。这不仅能让你随手捕捉开发过程中闪现的灵感，更关键的是，这种不断推进的成就感对团队士气是极大的鼓舞。

---

Morale is key in design.  I'm surprised people don't talk more about it.  One of my first drawing teachers told me: if you're bored when you're drawing something, the drawing will look boring. For example, suppose you have to draw a building, and you decide to draw each brick individually.  You can do this if you want, but if you get bored halfway through and start making the bricks mechanically instead of observing each one, the drawing will look worse than if you had merely suggested the bricks.

在设计领域，心境（Morale）至关重要。令我意外的是，大家似乎很少提及这一点。我的一位启蒙老师曾教导我：如果你在作画时心生倦怠，笔下的作品也定会索然无味。打个比方，若你要画一栋楼并打算细描每一块砖，这当然没问题；可一旦你画到中途开始不耐烦，不再用心观察而是机械地应付了事，那么最终的画面效果，反而不如当初只寥寥数笔勾勒出神韵来得动人。


---

Building something by gradually refining a prototype is good for morale because it keeps you engaged.  In software, my rule is: always have working code.  If you're writing something that you'll be able to test in an hour, then you have the prospect of an immediate reward to motivate you.

通过不断打磨原型来创造产品，能让人始终沉浸其中，极大地提振士气。在软件开发（Software）中，我有一条准则：确保代码始终处于运行状态（Working code）。如果你手头的工作能在短短一小时内看到测试反馈，这种“即时反馈”的成就感将成为你最好的动力。

---

The same is true in the arts, and particularly in oil painting. Most painters start with a blurry sketch and gradually refine it. If you work this way, then in principle you never have to end the day with something that actually looks unfinished.  Indeed, there is even a saying among painters: "A painting is never finished, you just stop working on it."  This idea will be familiar to anyone who has worked on software.

艺术创作亦是同理，在油画中尤为明显。多数画师习惯从寥寥几笔草图起笔，再逐层细化。按这种节奏工作，理论上你每天收工时，手头都不会留下一件看起来半途而废的残次品。画界甚至有种说法：“画作从无完工之时，有的只是戛然而止。”这种心境，任何写过软件（software）的人听了想必都会心生共鸣。

---

Morale is another reason that it's hard to design something for an unsophisticated user.   It's hard to stay interested in something you don't like yourself.  To make something good, you have to be thinking, "wow, this is really great," not "what a piece of shit; those fools will love it." Design means making things for humans.  But it's not just the user who's human.  The designer is human too.

士气，是为‘小白’用户设计产品的另一大障碍。如果你自己都不认同某个产品，就很难对其保持热忱。想要打造精品，你的心声应该是‘天呐，这简直太酷了’，而非‘真是堆垃圾，不过那帮蠢货肯定买账’。设计的本质是为人服务，而这里的‘人’不仅指用户，也包括设计师自己。

---

Notice all this time I've been talking about "the designer." Design usually has to be under the control of a single person to be any good.   And yet it seems to be possible for several people to collaborate on a research project.  This seems to me one of the most interesting differences between research and design.

你会发现，我通篇都在强调“设计师”这个个体。因为好的设计往往出自灵魂人物的集权，而非群策群力。可奇怪的是，科研项目却能容纳多人的协作。这在我眼中，正是研究与设计之间最耐人寻味的差别之一。

---

There have been famous instances of collaboration in the arts, but most of them seem to have been cases of molecular bonding rather than nuclear fusion.  In an opera it's common for one person to write the libretto and another to write the music.   And during the Renaissance, journeymen from northern Europe were often employed to do the landscapes in the backgrounds of Italian paintings.  But these aren't true collaborations.

艺术史上不乏名家联手的佳话，但大多只是“分子结合”式的搭伙，而非“核聚变”般的熔炼。比如歌剧创作，词曲分工是常态；又如文艺复兴时期，意大利画作里的背景山水，往往出自北欧雇工（journeymen）之手。但在我看来，这些都算不上真正的深度协作。

---

They're more like examples of Robert Frost's "good fences make good neighbors."  You can stick instances of good design together, but within each individual project, one person has to be in control. I'm not saying that good design requires that one person think of everything.  There's nothing more valuable than the advice of someone whose judgement you trust.  But after the talking is done, the decision about what to do has to rest with one person.

这更像是罗伯特·弗罗斯特（Robert Frost）那句“好篱笆才有好邻居”的写照。你可以将各种优秀的设计元素组合起来，但在每一个独立的项目里，必须得有一个人说了算。我并不是说好设计全靠一个人的脑袋去包揽万象，毕竟在这个世界上，最珍贵莫过于你所信任的人给出的真知灼见。然而，当所有的讨论尘埃落定，最终拍板决定如何执行的那个人，只能有一个。

---

Why is it that research can be done by collaborators and design can't?  This is an interesting question.  I don't know the answer.  Perhaps, if design and research converge, the best research is also good design, and in fact can't be done by collaborators.

为什么研究工作可以群策群力，设计却往往无法假手于人？这确实是个耐人寻味的问题。我也没有确切的答案。或许当设计与研究（Research）走向融合时，最顶尖的研究本身就是一种精妙的设计，而这种境界，单靠多人协作恐怕是无法达成的。

---

A lot of the most famous scientists seem to have worked alone. But I don't know enough to say whether there is a pattern here.  It could be simply that many famous scientists worked when collaboration was less common.

许多名垂青史的科学家似乎总是单打独斗，但我还不敢断言这背后是否存在某种必然的规律。或许原因很简单：在那些科学巨匠活跃的年代，跨领域的 Collaboration（协作）远没有今天这样流行。

---

Whatever the story is in the sciences, true collaboration seems to be vanishingly rare in the arts.  Design by committee is a synonym for bad design.  Why is that so?  Is there some way to beat this limitation?

且不论科学界现状如何，在艺术领域，真正的深度协作似乎已近乎绝迹。人们常说“集体创作必出平庸”，这几乎成了烂设计的代名词。究竟缘何至此？我们又是否有办法打破这一魔咒？

---

I'm inclined to think there isn't-- that good design requires a dictator.  One reason is that good design has to be all of a piece.  Design is not just for humans, but for individual humans.  If a design represents an idea that fits in one person's head, then the idea will fit in the user's head too.

我总觉得，好设计离不开某种意义上的“独裁”。原因之一在于，优秀的设计必须浑然一体。设计不只是为了虚构的大众，而是为了每一个鲜活的个体。如果一个设计理念能完整地装进设计师一个人的脑海里，那么它也一定能引起用户的共鸣，顺畅地进入他们的心里。

---

Related: Japanese Translation Taste for Makers Romanian Translation Spanish Translation

延伸阅读：面向创作者（Makers）的日语翻译审美，以及罗马尼亚语和西班牙语的翻译实践

---
