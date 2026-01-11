---
title: "Beating the Averages"
title_zh: "战胜算术平均水平"
slug: avg
date: ""
url: https://www.paulgraham.com/avg.html
---

# Beating the Averages
## 战胜算术平均水平

Want to start a startup? Get funded by Y Combinator . April 2001, rev. April 2003 (This article is derived from a talk given at the 2001 Franz Developer Symposium.) In the summer of 1995, my friend Robert Morris and I started a startup called Viaweb .

想创业吗？来 Y Combinator 拿投资吧。本文最初发表于 2001 年 4 月，2003 年 4 月修订（基于 2001 年 Franz 开发者研讨会的一场演讲）。回想起 1995 年的夏天，我和好友 Robert Morris 一起创办了 Viaweb。

---

Our plan was to write software that would let end users build online stores. What was novel about this software, at the time, was that it ran on our server, using ordinary Web pages as the interface. A lot of people could have been having this idea at the same time, of course, but as far as I know, Viaweb was the first Web-based application.  It seemed such a novel idea to us that we named the company after it: Viaweb, because our software worked via the Web, instead of running on your desktop computer.

我们当时的计划是开发一套软件，让普通用户也能轻松搭建在线商店。在那个年代，这套软件最奇特的地方在于它运行在我们的服务器上，用户只需通过常规网页就能操作。当然，这种念头可能同时在很多人的脑海中萌生过，但就我所知，Viaweb 才是史上第一个基于 Web 的应用程序。这个点子在当时看来太超前了，我们甚至直接以此为公司命名：之所以叫 Viaweb，就是因为我们的软件是“通过网络”运行的，而不是安装在你的个人电脑桌面上。

---

Another unusual thing about this software was that it was written primarily in a programming language called Lisp. It was one of the first big end-user applications to be written in Lisp, which up till then had been used mostly in universities and research labs. [1] The Secret Weapon Eric Raymond has written an essay called "How to Become a Hacker," and in it, among other things, he tells would-be hackers what languages they should learn.  He suggests starting with Python and Java, because they are easy to learn.  The serious hacker will also want to learn C, in order to hack Unix, and Perl for system administration and cgi scripts.  Finally, the truly serious hacker should consider learning Lisp: Lisp is worth learning for the profound enlightenment experience you will have when you finally get it; that experience will make you a better programmer for the rest of your days, even if you never actually use Lisp itself a lot.

这款软件的另一个异类之处，在于它主要是用 Lisp 语言编写的。它是首批投入大规模商业应用、面向终端用户的 Lisp 程序之一，而在此之前，这种语言大多还只在高校和实验室里流行。[1] 秘密武器。埃里克·雷蒙德曾在《如何成为一名黑客》（How to Become a Hacker）中，为那些向往黑客世界的年轻人指点迷津。他建议先从 Python 和 Java 入门，因为起步容易。如果你想更进一步，就得掌握 C 语言以便钻研 Unix 系统，再学学 Perl 来处理系统管理和 CGI 脚本。而对于那些追求极致的顶级黑客，他认为 Lisp 是必修课：学习 Lisp 的价值在于，当你最终参透它的那一刻，会感受到一种醍醐灌顶的深刻启迪。这种体验将终身受益，即便你日后并不经常直接使用 Lisp，它也会让你在编程造诣上脱胎换骨。

---

This is the same argument you tend to hear for learning Latin.  It won't get you a job, except perhaps as a classics professor, but it will improve your mind, and make you a better writer in languages you do want to use, like English.

这种说法与人们劝学拉丁语（Latin）的理由异曲同工：它或许无法直接换来一份差事——除非你打算投身古典学——但它能深度拓宽你的思维边界，让你在操持英语（English）等日常语言写作时，笔触变得更为精妙老道。

---

But wait a minute.  This metaphor doesn't stretch that far.  The reason Latin won't get you a job is that no one speaks it.  If you write in Latin, no one can understand you.  But Lisp is a computer language, and computers speak whatever language you, the programmer, tell them to.

不过且慢，这个类比其实并不完全成立。拉丁语（Latin）之所以没法帮你找工作，是因为它已经成了无人使用的死语；如果你坚持用它写作，根本没人能读懂。但 Lisp 毕竟是一门计算机语言，而计算机永远是忠实的听众——无论你作为程序员选择哪种语言，它们都会照单全收。

---

So if Lisp makes you a better programmer, like he says, why wouldn't you want to use it? If a painter were offered a brush that would make him a better painter, it seems to me that he would want to use it in all his paintings, wouldn't he? I'm not trying to make fun of Eric Raymond here.  On the whole, his advice is good.  What he says about Lisp is pretty much the conventional wisdom.  But there is a contradiction in the conventional wisdom:  Lisp will make you a better programmer, and yet you won't use it.

既然如他所言，Lisp 能精进你的编程技艺，那你还有什么理由拒绝它呢？这就好比给画家一支神来之笔，他理所当然会想在每一幅作品中都用上它，难道不是吗？我无意调侃 Eric Raymond，他的建议大体上是非常中肯的。他对 Lisp 的评价也基本符合主流认知。可这种“主流认知”本身就藏着一个悖论：大家都承认 Lisp 能让你脱胎换骨，却又都对它敬而远之。

---

Why not?  Programming languages are just tools, after all.  If Lisp really does yield better programs, you should use it.  And if it doesn't, then who needs it? This is not just a theoretical question.  Software is a very competitive business, prone to natural monopolies.  A company that gets software written faster and better will, all other things being equal, put its competitors out of business.  And when you're starting a startup, you feel this very keenly.  Startups tend to be an all or nothing proposition.  You either get rich, or you get nothing.  In a startup, if you bet on the wrong technology, your competitors will crush you.

有什么不可以的呢？说到底，编程语言（Programming languages）无非是工具。如果 Lisp 确实能打磨出更优秀的程序，你理应选择它；否则，谁会稀罕？这绝非纸上谈兵。软件行业竞争极其残酷，天然倾向于赢家通吃的垄断局面。在同等条件下，谁的代码写得更稳、交付更快，谁就能把对手挤出市场。当你投身创业（Startup）浪潮时，这种危机感会尤为刻骨铭心。创业往往是一场非赢即死的豪赌：要么功成名就，要么满盘皆输。在这里，一旦选错了技术栈，对手就会将你彻底碾碎。

---

Robert and I both knew Lisp well, and we couldn't see any reason not to trust our instincts and go with Lisp.  We knew that everyone else was writing their software in C++ or Perl.  But we also knew that that didn't mean anything.  If you chose technology that way, you'd be running Windows.  When you choose technology, you have to ignore what other people are doing, and consider only what will work the best.

罗伯特和我对 Lisp 都了如指掌，既然直觉告诉我们该选它，那就没理由畏首畏尾。没错，当时圈子里几乎所有人都在用 C++ 或 Perl 开发，但我们深知随大流毫无意义——如果选技术只看市场占有率，那大家都该去用 Windows 了。选技术时，你必须屏蔽外界的嘈杂，只盯着核心目标：到底哪一个才是最强有力的利器。

---

This is especially true in a startup.  In a big company, you can do what all the other big companies are doing.  But a startup can't do what all the other startups do.  I don't think a lot of people realize this, even in startups.

这种特质在创业公司（startup）身上体现得尤为明显。在大公司，你大可以随大流，跟着行业巨头的脚步走；但创业公司绝不能盲目模仿同行。即便身处创业浪潮之中，恐怕很多人也并未真正参透这个道理。

---

The average big company grows at about ten percent a year.  So if you're running a big company and you do everything the way the average big company does it, you can expect to do as well as the average big company-- that is, to grow about ten percent a year.

大公司的年均增长率通常维持在 10% 左右。所以，如果你正执掌一家大公司，且事事都墨守成规、按部就班，那么你的预期回报也只能止步于此——也就是守住那 10% 的平均增速。

---

The same thing will happen if you're running a startup, of course. If you do everything the way the average startup does it, you should expect average performance.  The problem here is, average performance means that you'll go out of business.  The survival rate for startups is way less than fifty percent.  So if you're running a startup, you had better be doing something odd.  If not, you're in trouble.

经营创业公司（Startup）也是一个道理。如果你步人后尘，凡事都按部就班地照搬平庸公司的套路，那结果自然也难逃平庸。可问题是，对于创业者来说，平庸就等同于出局。毕竟创业公司的存活率远不足半数，如果你不另辟蹊径做点“出格”的事，恐怕很难在这场残酷的淘汰赛中活下来。

---

Back in 1995, we knew something that I don't think our competitors understood, and few understand even now:  when you're writing software that only has to run on your own servers, you can use any language you want.  When you're writing desktop software, there's a strong bias toward writing applications in the same language as the operating system.  Ten years ago, writing applications meant writing applications in C.  But with Web-based software, especially when you have the source code of both the language and the operating system, you can use whatever language you want.

回看 1995 年，我们洞察到了一些竞争对手当时未曾察觉、甚至至今仍被主流忽视的逻辑：如果软件只需运行在自家的服务器上，编程语言的选择便能随心所欲。在那个桌面软件统治的时代，开发者往往会被锁死在操作系统的原生语言里——十年前，写程序几乎就等同于写 C 语言。但 Web 软件打破了这种枷锁，尤其是当你手中握有编程语言和操作系统的底层源码时，你完全可以自由定义自己的开发语言。

---

This new freedom is a double-edged sword, however.  Now that you can use any language, you have to think about which one to use. Companies that try to pretend nothing has changed risk finding that their competitors do not.

然而，这种新获得的自由也是一把双刃剑。当语言不再是障碍，选择哪种语言反而成了一道必答题。如果企业仍想固步自封，假装一切如旧，恐怕很快就会发现，竞争对手早已在新的赛道上绝尘而去。

---

If you can use any language, which do you use?  We chose Lisp. For one thing, it was obvious that rapid development would be important in this market.  We were all starting from scratch, so a company that could get new features done before its competitors would have a big advantage.  We knew Lisp was a really good language for writing software quickly, and server-based applications magnify the effect of rapid development, because you can release software the minute it's done.

如果可以随心所欲地选择编程语言，你会选哪种？我们的答案是 Lisp。首先，在这个领域，开发效率就是生命线。由于大家都是白手起家，谁能抢在对手之前推出新功能，谁就占得先机。我们深知 Lisp 是快速开发的利器，而基于服务器的应用模式（Server-based applications）又进一步放大了这种优势——毕竟软件只要一写完，你立刻就能上线发布。

---

If other companies didn't want to use Lisp, so much the better. It might give us a technological edge, and we needed all the help we could get.  When we started Viaweb, we had no experience in business.  We didn't know anything about marketing, or hiring people, or raising money, or getting customers.  Neither of us had ever even had what you would call a real job.  The only thing we were good at was writing software.  We hoped that would save us.

如果其他公司对 Lisp 敬而远之，那对我们来说反而是一件好事。这或许能为我们带来梦寐以求的技术护城河，毕竟当时的我们正处于孤注一掷的境地。创办 Viaweb 时，我们对经商完全是门外汉，无论是做营销、招人、融资还是获客，通通一窍不通。说实话，我们俩甚至连一天班都没正经上过。写代码是我们唯一拿得出的本事，我们也只能把全部筹码都押在这上面，指望它能让我们反败为胜。

---

Any advantage we could get in the software department, we would take. So you could say that using Lisp was an experiment.  Our hypothesis was that if we wrote our software in Lisp, we'd be able to get features done faster than our competitors, and also to do things in our software that they couldn't do.  And because Lisp was so high-level, we wouldn't need a big development team, so our costs would be lower.  If this were so, we could offer a better product for less money, and still make a profit.  We would end up getting all the users, and our competitors would get none, and eventually go out of business.  That was what we hoped would happen, anyway.

在软件开发上，只要能占得先机，我们绝不放过任何机会。因此，选择 Lisp 算是一场豪赌。当时我们假设，若用 Lisp 编写软件，功能迭代速度就能甩开对手一大截，甚至能实现他们根本无法企及的功能。加之 Lisp 极其高端（high-level），我们无需臃肿的团队，开发成本也随之降低。如此一来，我们便能以更低的价格提供更优质的产品，同时保持盈利。理想的情况下，用户会全倒向我们，竞争对手则会因颗粒无收而最终出局。至少，这是我们当时设想的蓝图。

---

What were the results of this experiment?  Somewhat surprisingly, it worked.  We eventually had many competitors, on the order of twenty to thirty of them, but none of their software could compete with ours.  We had a wysiwyg online store builder that ran on the server and yet felt like a desktop application.  Our competitors had cgi scripts.  And we were always far ahead of them in features.

这场实验的结果如何？说来有些惊喜，它竟然成功了。后来我们涌现了二三十个竞争对手，但没人的软件能与我们抗衡。我们开发了一款运行在服务器端、体验却媲美桌面应用的 WYSIWYG（所见即所得）在线开店系统。相比之下，对手们手里只有简陋的 CGI 脚本。在功能迭代上，我们始终甩开他们一大截。

---

Sometimes, in desperation, competitors would try to introduce features that we didn't have.  But with Lisp our development cycle was so fast that we could sometimes duplicate a new feature within a day or two of a competitor announcing it in a press release.  By the time journalists covering the press release got round to calling us, we would have the new feature too.

有时对手被逼急了，会抢着推出一些我们尚不具备的新功能。但得益于 Lisp 极高的开发效率，我们往往在对方刚发完稿的一两天内，就能把新功能复刻出来。以至于当记者们循着新闻稿回过头来采访我们时，我们早已补齐了短板，并驾齐驱了。

---

It must have seemed to our competitors that we had some kind of secret weapon-- that we were decoding their Enigma traffic or something.  In fact we did have a secret weapon, but it was simpler than they realized.  No one was leaking news of their features to us.   We were just able to develop software faster than anyone thought possible.

在对手眼中，我们仿佛握有某种杀手锏——就好像我们破解了他们的 Enigma 密码通讯一样。事实上，我们确实有一件秘密武器，但它远比他们想象的要简单：没人给我们通风报信，泄露对方的产品特性。我们只是做到了以常人难以想象的速度去迭代软件。

---

When I was about nine I happened to get hold of a copy of The Day of the Jackal, by Frederick Forsyth.  The main character is an assassin who is hired to kill the president of France.  The assassin has to get past the police to get up to an apartment that overlooks the president's route.  He walks right by them, dressed up as an old man on crutches, and they never suspect him.

九岁那年，我偶然读到了 Frederick Forsyth（弗雷德里克·福赛斯）的小说《豺狼的日子》（The Day of the Jackal）。书里的主角是个受雇刺杀法国总统的职业杀手。为了潜入那间能俯瞰总统行进路线的公寓，他必须穿过警察的重重戒备。最终，他伪装成一个拄着拐杖的蹒跚老人，就在警察的眼皮底下大摇大摆地走了过去，没引起任何人的怀疑。

---

Our secret weapon was similar.  We wrote our software in a weird AI language, with a bizarre syntax full of parentheses.  For years it had annoyed me to hear Lisp described that way.  But now it worked to our advantage.  In business, there is nothing more valuable than a technical advantage your competitors don't understand.  In business, as in war, surprise is worth as much as force.

我们的秘密武器也如出一辙：我们用一种画风清奇的 AI 语言来写软件，它的语法里满是层层叠叠的括号。多年来，这种对 Lisp 的刻板印象一直让我耿耿于怀，但现在，这反倒成了我们的胜算所在。
在商场上，最值钱的莫过于那种让对手看不懂的技术优势。生意场如战场，出奇制胜带来的杀伤力，往往并不亚于正面硬拼。

---

And so, I'm a little embarrassed to say, I never said anything publicly about Lisp while we were working on Viaweb.  We never mentioned it to the press, and if you searched for Lisp on our Web site, all you'd find were the titles of two books in my bio.  This was no accident.  A startup should give its competitors as little information as possible.  If they didn't know what language our software was written in, or didn't care, I wanted to keep it that way.[2] The people who understood our technology best were the customers.

说来惭愧，在经营 Viaweb 期间，我从未公开谈论过 Lisp。我们对媒体只字未提，即便你在官网上搜索 Lisp，也只能在我的个人简介里翻出两本书名。这绝非疏忽，初创公司理应尽可能封锁情报。既然对手不知道、甚至不在乎我们的底层语言，我也乐得让他们一直蒙在鼓里。说到底，最能洞察我们技术价值的，还得是那些掏钱的用户。

---

They didn't care what language Viaweb was written in either, but they noticed that it worked really well.  It let them build great looking online stores literally in minutes.  And so, by word of mouth mostly, we got more and more users.  By the end of 1996 we had about 70 stores online.  At the end of 1997 we had 500.  Six months later, when Yahoo bought us, we had 1070 users.  Today, as Yahoo Store, this software continues to dominate its market.  It's one of the more profitable pieces of Yahoo, and the stores built with it are the foundation of Yahoo Shopping.  I left Yahoo in 1999, so I don't know exactly how many users they have now, but the last I heard there were about 20,000.

用户其实并不关心 Viaweb 背后的开发语言，他们只看重一点：这东西极其好用。它能让你在短短几分钟内，就亲手搭建起一个像模像样的网店。就这样，靠着口口相传，我们的用户群滚雪球般壮大起来。1996 年底，我们平台上还只有 70 家店，一年后就涨到了 500 家。到了被 Yahoo（雅虎）收购时，用户数已经达到 1070 户。时至今日，更名后的 Yahoo Store 依然在行业内占据统治地位，不仅是 Yahoo 最赚钱的业务之一，更是 Yahoo Shopping 的根基所在。虽然我 1999 年就离开了，不清楚当下的确切数据，但据我所知，用户规模早已突破了两万大关。

---

The Blub Paradox What's so great about Lisp?  And if Lisp is so great, why doesn't everyone use it?  These sound like rhetorical questions, but actually they have straightforward answers.  Lisp is so great not because of some magic quality visible only to devotees, but because it is simply the most powerful language available.  And the reason everyone doesn't use it is that programming languages are not merely technologies, but habits of mind as well, and nothing changes slower.  Of course, both these answers need explaining.

布鲁伯悖论（The Blub Paradox）。Lisp 究竟好在哪？如果它真如传闻中那样出色，为何没能大行其道？这听起来像是在发问，实则答案就在眼前。Lisp 的卓越并非源于某种唯有“信徒”可见的神秘力量，而在于一个纯粹的事实：它就是现有的最强编程语言。至于人们为何对其敬而远之，是因为编程语言不仅是一项技术，更是一种思维范式，而世间最难改变的莫过于思维定势。当然，这两点都需要我细细道来。

---

I'll begin with a shockingly controversial statement:  programming languages vary in power. Few would dispute, at least, that high level languages are more powerful than machine language.  Most programmers today would agree that you do not, ordinarily, want to program in machine language.

先说一个可能会让大家大吃一惊甚至引发争议的观点：编程语言的“威力”其实是有高下之分的。至少大家公认的一点是，高级语言（High-level languages）要比机器语言（Machine language）强大得多。现在的程序员大多也会认同，在常规开发中，谁也不想去啃那枯涩难懂的机器语言。

---

Instead, you should program in a high-level language, and have a compiler translate it into machine language for you.  This idea is even built into the hardware now: since the 1980s, instruction sets have been designed for compilers rather than human programmers.

与其在底层死磕，不如用高级语言（high-level language）编写代码，剩下的交给编译器（compiler）去翻译成机器语言就好。这种思路甚至早已刻进了硬件的基因：从 20 世纪 80 年代起，指令集（instruction sets）的设计初衷就变成了迎合编译器，而非方便人类程序员手工编写。

---

Everyone knows it's a mistake to write your whole program by hand in machine language.  What's less often understood is that there is a more general principle here: that if you have a choice of several languages, it is, all other things being equal, a mistake to program in anything but the most powerful one. [3] There are many exceptions to this rule.  If you're writing a program that has to work very closely with a program written in a certain language, it might be a good idea to write the new program in the same language.  If you're writing a program that only has to do something very simple, like number crunching or bit manipulation, you may as well use a less abstract language, especially since it may be slightly faster.  And if you're writing a short, throwaway program, you may be better off just using whatever language has the best library functions for the task.  But in general, for application software, you want to be using the most powerful (reasonably efficient) language you can get, and using anything else is a mistake, of exactly the same kind, though possibly in a lesser degree, as programming in machine language.

众所周知，纯手工用机器语言（machine language）撸起袖子写程序纯属自讨苦吃。但大家往往忽略了一个更普适的道理：当你面对多种语言选项时，只要其他条件对等，不选最强大的那门语言就是个错误。[3] 当然，规矩是死的，例外也很多。比如，若新程序必须与某种特定语言编写的代码深度耦合，那顺着对方的语言来写准没错。又或者，你只是想搞点数值计算（number crunching）或位操作（bit manipulation）之类的简单活计，用抽象程度低一点的语言也无妨，毕竟性能上可能还占点便宜。要是写个用完即弃的小工具，哪种语言的库函数（library functions）最趁手就选哪种。但话说回来，开发应用软件时，你理应追求手中能搞到的最强大、且效率尚可的语言。除此之外的任何选择，本质上都和退回到机器语言时代一样，犯了同一种逻辑错误，无非是陷进去的深浅不同罢了。

---

You can see that machine language is very low level.  But, at least as a kind of social convention, high-level languages are often all treated as equivalent.  They're not.  Technically the term "high-level language" doesn't mean anything very definite.  There's no dividing line with machine languages on one side and all the high-level languages on the other.  Languages fall along a continuum [4] of abstractness, from the most powerful all the way down to machine languages, which themselves vary in power.

显而易见，机器语言（machine language）处于极底层。但在大众的刻板印象里，高级语言（high-level languages）似乎都被归为一类，不分彼此。事实并非如此。从技术角度看，“高级语言”其实是个模糊的概念。机器语言与所谓的高级语言之间，并没有一道泾渭分明的分界线。各种语言其实分布在一个关于“抽象程度”的连续谱 [4] 上：从功能最强悍的语言一直延伸到最底层的机器语言，甚至连机器语言彼此之间的效能也高下有别。

---

Consider Cobol.  Cobol is a high-level language, in the sense that it gets compiled into machine language.  Would anyone seriously argue that Cobol is equivalent in power to, say, Python?  It's probably closer to machine language than Python.

聊聊 Cobol 吧。虽说它能被编译成机器语言，算是一门高级语言，但真的会有人觉得它的功能强大到能与 Python 这种语言平起平坐吗？事实上，它可能比 Python 更接近底层机器码。

---

Or how about Perl 4?  Between Perl 4 and Perl 5, lexical closures got added to the language.  Most Perl hackers would agree that Perl 5 is more powerful than Perl 4.  But once you've admitted that, you've admitted that one high level language can be more powerful than another.  And it follows inexorably that, except in special cases, you ought to use the most powerful you can get.

再拿 Perl 4 举个例子。从 Perl 4 到 Perl 5 的演进中，语言引入了词法闭包（lexical closures）这一特性。绝大多数 Perl 开发者都会认同 Perl 5 远比 Perl 4 强悍。可一旦你接受了这个事实，就等于承认了高级语言之间确实存在高下之分。那么逻辑推演下去，结论便不言而喻：除非情况特殊，否则你理应选择手中最强大的那件武器。

---

This idea is rarely followed to its conclusion, though.  After a certain age, programmers rarely switch languages voluntarily. Whatever language people happen to be used to, they tend to consider just good enough.

遗憾的是，这种想法很少有人能真正践行到底。一旦过了某个岁数，程序员便很难再有动力去主动习得新语言。无论手头用惯的是哪种语言，他们大都觉得差强人意，也就这么凑合下去了。

---

Programmers get very attached to their favorite languages, and I don't want to hurt anyone's feelings, so to explain this point I'm going to use a hypothetical language called Blub.  Blub falls right in the middle of the abstractness continuum.  It is not the most powerful language, but it is more powerful than Cobol or machine language.

程序员大都对自己心仪的语言情有独钟，为了避免厚此薄彼伤了大家的感情，我打算用一种虚构的语言 Blub 来做类比。在语言抽象性的光谱上，Blub 恰好处于中游。它虽称不上顶尖，但比起 Cobol 或机器语言（machine language）来，还是要更胜一筹。

---

And in fact, our hypothetical Blub programmer wouldn't use either of them.  Of course he wouldn't program in machine language.  That's what compilers are for.  And as for Cobol, he doesn't know how anyone can get anything done with it.  It doesn't even have x (Blub feature of your choice).

实际上，我们假想中这位钟情于 Blub 语言的程序员，对这两者都看不上眼。他当然不会去写机器语言（machine language），毕竟那是编译器该操心的活儿。至于 Cobol，他完全无法想象竟然有人能用这玩意儿干出点什么，因为它甚至连 x（随便挑一个 Blub 里的特性）都没有。

---

As long as our hypothetical Blub programmer is looking down the power continuum, he knows he's looking down.  Languages less powerful than Blub are obviously less powerful, because they're missing some feature he's used to.  But when our hypothetical Blub programmer looks in the other direction, up the power continuum, he doesn't realize he's looking up.  What he sees are merely weird languages.

只要这位假想中的 Blub 程序员俯瞰编程语言的表达力光谱，他很清楚自己在向下俯视。那些不如 Blub 强大的语言在他眼中平庸至极，因为它们缺失了他早已习以为常的功能。然而，当他转头望向光谱的另一端，也就是更强大的语言时，他并没意识到自己在仰望。在他看来，那些语言不过是些奇形怪状的异类罢了。

---

He probably considers them about equivalent in power to Blub, but with all this other hairy stuff thrown in as well.  Blub is good enough for him, because he thinks in Blub. When we switch to the point of view of a programmer using any of the languages higher up the power continuum, however, we find that he in turn looks down upon Blub.  How can you get anything done in Blub? It doesn't even have y.

在他眼中，这些语言的功力或许与 Blub 旗鼓相当，却平添了许多乱七八糟的干扰。对他而言，Blub 已然够用，毕竟他早已习惯了 Blub 式的思维。可一旦我们将视角切换到那些掌握了更高端语言的程序员身上，就会发现他们反过来对 Blub 不屑一顾：‘用 Blub 怎么写得出东西？它甚至连 y 都不支持。’

---

By induction, the only programmers in a position to see all the differences in power between the various languages are those who understand the most powerful one.  (This is probably what Eric Raymond meant about Lisp making you a better programmer.) You can't trust the opinions of the others, because of the Blub paradox: they're satisfied with whatever language they happen to use, because it dictates the way they think about programs.

推而广之，只有掌握了最强语言的人，才有资格洞察不同编程语言在表达力上的高下。这大概就是 Eric Raymond 所谓“Lisp 能让你脱胎换骨”的真意。至于其他人的见解，你大可不必尽信。受限于“Blub 悖论”，他们往往会对现状感到满足，毕竟他们思考编程的思维模式，早已被手中固有的语言所框定了。

---

I know this from my own experience, as a high school kid writing programs in Basic.  That language didn't even support recursion. It's hard to imagine writing programs without using recursion, but I didn't miss it at the time.  I thought in Basic.  And I was a whiz at it.  Master of all I surveyed.

这是我的亲身感悟。回想高中时代，我还在用 Basic 语言写程序，那会儿它甚至不支持递归（Recursion）。如今很难想象写程序能不用递归，但当时我并没觉得有什么不便。那时我的思维完全是 Basic 式的，而且我还是个中高手，目之所及，皆在掌控之中。

---

The five languages that Eric Raymond recommends to hackers fall at various points on the power continuum.  Where they fall relative to one another is a sensitive topic.  What I will say is that I think Lisp is at the top.  And to support this claim I'll tell you about one of the things I find missing when I look at the other four languages.  How can you get anything done in them, I think, without macros? [5] Many languages have something called a macro.  But Lisp macros are unique.  And believe it or not, what they do is related to the parentheses.  The designers of Lisp didn't put all those parentheses in the language just to be different.  To the Blub programmer, Lisp code looks weird.  But those parentheses are there for a reason.

在 Eric Raymond 推荐给黑客的五种语言里，它们在“编程能力”的光谱上各据一端。至于谁高谁低，向来是个敏感话题。但我直说吧：我认为 Lisp 稳坐头把交椅。为了证明这一点，我想聊聊其他四种语言里缺失的一项灵魂功能。我常在想，如果没有宏（macros），人们到底是怎么用那些语言干活的？[5] 虽然很多语言都自称有宏，但 Lisp 的宏却是独一份的。说出来你可能不信，宏的威力正源于那些括号。Lisp 的设计者加入那么多括号可不是为了标新立异，尽管在平庸的 Blub 程序员眼里，Lisp 代码看起来怪怪的，但每一对括号都有它存在的深意。

---

They are the outward evidence of a fundamental difference between Lisp and other languages. Lisp code is made out of Lisp data objects.  And not in the trivial sense that the source files contain characters, and strings are one of the data types supported by the language.  Lisp code, after it's read by the parser, is made of data structures that you can traverse.

这些括号直观地昭示了 Lisp 与其他语言的本质区别：Lisp 代码本身就是由 Lisp 数据对象构成的。这并非指“源码由字符组成”或“支持字符串类型”这种流于表象的共性。更深层的意义在于，当解析器（Parser）读取 Lisp 代码后，它会转化为一种你可以直接遍历的数据结构。

---

If you understand how compilers work, what's really going on is not so much that Lisp has a strange syntax as that Lisp has no syntax.  You write programs in the parse trees that get generated within the compiler when other languages are parsed.  But these parse trees are fully accessible to your programs.  You can write programs that manipulate them.  In Lisp, these programs are called macros.  They are programs that write programs.

如果你懂得编译器背后的逻辑，就会明白 Lisp 的奥秘：它并非语法怪异，而是根本没有语法。
写 Lisp 程序本质上是在直接操作解析树（parse trees）——也就是其他语言在编译阶段隐式生成的中间产物。
最妙的是，这些解析树对你完全敞开，你可以随心所欲地编写代码去操纵它们。
在 Lisp 的世界里，这种“编写程序的程序”被称为宏（macros）。

---

Programs that write programs?  When would you ever want to do that? Not very often, if you think in Cobol.  All the time, if you think in Lisp.  It would be convenient here if I could give an example of a powerful macro, and say there! how about that?  But if I did, it would just look like gibberish to someone who didn't know Lisp; there isn't room here to explain everything you'd need to know to understand what it meant.  In Ansi Common Lisp I tried to move things along as fast as I could, and even so I didn't get to macros until page 160.

让程序去写程序？这种事谁会想干？如果你满脑子都是 Cobol 思维，那确实闻所未闻；但若换作 Lisp 思维，这简直是家常便饭。我倒是很想随手甩出一个强大的宏（macro）示例，然后得意地问：“瞧，这招如何？”。可问题是，对不懂 Lisp 的人来说，那无异于天书，而我在这里也没篇幅去铺垫所有的背景知识。即便是在《Ansi Common Lisp》里，我已经尽可能地加快节奏了，可讲到“宏”的时候，书都已经翻到了第 160 页。

---

But I think I can give a kind of argument that might be convincing. The source code of the Viaweb editor was probably about 20-25% macros.  Macros are harder to write than ordinary Lisp functions, and it's considered to be bad style to use them when they're not necessary.  So every macro in that code is there because it has to be.  What that means is that at least 20-25% of the code in this program is doing things that you can't easily do in any other language.  However skeptical the Blub programmer might be about my claims for the mysterious powers of Lisp, this ought to make him curious.  We weren't writing this code for our own amusement.  We were a tiny startup, programming as hard as we could in order to put technical barriers between us and our competitors.

不过，我想我能给出一个颇具说服力的理由。在 Viaweb 编辑器的源代码里，宏（Macros）的占比大约在 20% 到 25% 之间。要知道，编写宏比普通的 Lisp 函数要难得多，而且在非必要的情况下使用宏会被视为拙劣的编程风格。因此，代码里的每一个宏都是为了解决特定问题而不得不存在的。这意味着，这套程序中至少有四分之一的代码，正在实现其他语言极难完成的功能。即便那些只懂底层语言（Blub）的程序员对我口中 Lisp 的“神秘力量”深表怀疑，看到这个比例也该产生好奇了。我们可不是为了自嗨才写这些代码的。当时我们只是一家规模极小的初创公司，唯一能做的就是拼命写代码，好在竞争对手面前筑起一道难以逾越的技术护城河。

---

A suspicious person might begin to wonder if there was some correlation here.  A big chunk of our code was doing things that are very hard to do in other languages.  The resulting software did things our competitors' software couldn't do.  Maybe there was some kind of connection.  I encourage you to follow that thread.

生性敏锐的人或许已经察觉到其中的玄机：我们的代码库中有很大一部分功能，若换作其他编程语言（Languages）极难实现；而正是这些代码，让我们的软件拥有了竞品望尘莫及的实力。这绝非巧合，我建议你顺着这条线索深挖下去。

---

There may be more to that old man hobbling along on his crutches than meets the eye. Aikido for Startups But I don't expect to convince anyone ( over 25 ) to go out and learn Lisp.  The purpose of this article is not to change anyone's mind, but to reassure people already interested in using Lisp-- people who know that Lisp is a powerful language, but worry because it isn't widely used.  In a competitive situation, that's an advantage.

那位拄着拐杖、步履蹒跚的老者，或许深藏不露，这便是创业公司的“合气道”哲学。我并不奢望能说服那些年过 25 岁的人去尝试 Lisp，本文的初衷并非改变谁的成见，而是想给那些已经对 Lisp 产生兴趣的人打一剂强心针。他们深知 Lisp 的强大，却又因其小众而心存顾虑。然而在商业竞争中，这种“非主流”恰恰是你的制胜优势。

---

Lisp's power is multiplied by the fact that your competitors don't get it. If you think of using Lisp in a startup, you shouldn't worry that it isn't widely understood.  You should hope that it stays that way. And it's likely to.  It's the nature of programming languages to make most people satisfied with whatever they currently use.

Lisp 的威力源于一种降维打击：你的对手根本看不透它。如果你打算在创业公司中使用 Lisp，完全不必担心它过于小众；相反，你该庆幸这种现状，并祈祷它一直小众下去。事实也极大概率会如你所愿，因为编程语言自带一种魔力，总能让大多数人安于现状，对正使用的工具感到心满意足。


---

Computer hardware changes so much faster than personal habits that programming practice is usually ten to twenty years behind the processor.  At places like MIT they were writing programs in high-level languages in the early 1960s, but many companies continued to write code in machine language well into the 1980s.  I bet a lot of people continued to write machine language until the processor, like a bartender eager to close up and go home, finally kicked them out by switching to a risc instruction set.

硬件进化的速度总是让人的惯性思维望尘莫及，这也导致编程实践往往比处理器技术滞后一二十年。早在 20 世纪 60 年代初，MIT 等前沿机构就已跨入高级语言时代，可不少公司直到 80 年代仍守着机器语言不放。我敢说，还有一大批人会一直死磕机器语言，直到处理器像个急着打烊赶人的酒保，通过全面转向 RISC 指令集，才算彻底把这帮老主顾“扫地出门”。

---

Ordinarily technology changes fast.  But programming languages are different: programming languages are not just technology, but what programmers think in.  They're half technology and half religion.[6] And so the median language, meaning whatever language the median programmer uses, moves as slow as an iceberg.  Garbage collection, introduced by Lisp in about 1960, is now widely considered to be a good thing.  Runtime typing, ditto, is growing in popularity.

技术迭代通常日新月异。但编程语言是个例外：它不仅是一项技术，更是程序员思考的底层逻辑。它们一半是技术属性，一半则带有宗教色彩。[6] 正因如此，那些大众程序员所使用的“主流语言”，演进速度慢得像冰川挪动。比如 Lisp 在 1960 年左右引入的垃圾回收（Garbage collection）机制，直到现在才被公认为是个好东西。运行时类型（Runtime typing）也是一样，普及速度极其缓慢。

---

Lexical closures, introduced by Lisp in the early 1970s, are now, just barely, on the radar screen.  Macros, introduced by Lisp in the mid 1960s, are still terra incognita. Obviously, the median language has enormous momentum.  I'm not proposing that you can fight this powerful force.  What I'm proposing is exactly the opposite: that, like a practitioner of Aikido, you can use it against your opponents.

早在 70 年代初就由 Lisp 引入的词法闭包（Lexical closures），直到现在才勉强引起主流关注；而 60 年代中期的产物——宏（Macros），至今仍像是一片无人涉足的处女地。显而易见，编程语言的演进存在着巨大的惯性。我并非要教你如何硬抗这股洪流，恰恰相反，我建议你像合气道（Aikido）大师那样，顺势而为，借力打力，反过来利用对手的这股力量。

---

If you work for a big company, this may not be easy.  You will have a hard time convincing the pointy-haired boss to let you build things in Lisp, when he has just read in the paper that some other language is poised, like Ada was twenty years ago, to take over the world.  But if you work for a startup that doesn't have pointy-haired bosses yet, you can, like we did, turn the Blub paradox to your advantage:  you can use technology that your competitors, glued immovably to the median language, will never be able to match.

身处大公司，追求卓越往往阻力重重。当你试图用 Lisp 打造产品时，很难说服那些外行的“尖头老板”——他们刚从报纸上看到某种新兴语言正叫嚣着要统治世界，就像二十年前的 Ada 那样。然而，如果你是在一家还没被官僚气息染指的初创公司，大可以像我们当年那样，将“平庸（Blub）悖论”转化为竞争优势：当对手仍固步自封于平庸的主流语言时，你手中的利器将令他们望尘莫及。

---

If you ever do find yourself working for a startup, here's a handy tip for evaluating competitors.  Read their job listings.  Everything else on their site may be stock photos or the prose equivalent, but the job listings have to be specific about what they want, or they'll get the wrong candidates.

如果你正身处创业公司（Startup），这儿有个评估对手的实战窍门：去读他们的招聘启事。公司官网上别的板块可能全是些精修的样板图或冠冕堂皇的场面话，唯独招聘需求必须写得真切具体，否则他们就招不到对的人。

---

During the years we worked on Viaweb I read a lot of job descriptions. A new competitor seemed to emerge out of the woodwork every month or so.  The first thing I would do, after checking to see if they had a live online demo, was look at their job listings.  After a couple years of this I could tell which companies to worry about and which not to.  The more of an IT flavor the job descriptions had, the less dangerous the company was.  The safest kind were the ones that wanted Oracle experience.  You never had to worry about those.  You were also safe if they said they wanted C++ or Java developers.  If they wanted Perl or Python programmers, that would be a bit frightening-- that's starting to sound like a company where the technical side, at least, is run by real hackers.  If I had ever seen a job posting looking for Lisp hackers, I would have been really worried.

当年经营 Viaweb 时，我研究过无数的招聘简章。那时候竞争对手层出不穷，几乎每月都有新面孔。每当发现对手，我除了看他们有没有在线演示，第一件事就是研究他们的招人需求。几年下来，我练就了一双火眼金睛，一眼就能看出谁是劲敌，谁不足挂齿。简而言之，职位描述里的“IT 爹味”越重，这公司就越没威胁。最让人省心的莫过于招 Oracle 高手的，这种公司根本构不成挑战；招 C++ 或 Java 开发者的，通常也掀不起什么风浪。可要是对方在找 Perl 或 Python 程序员，那就有点吓人了——这说明该公司的技术底层至少是由真正的黑客（Hackers）在把关。至于招 Lisp 黑客的公司，如果真让我撞见一个，我恐怕会彻夜难眠。

---

Notes [1] Viaweb at first had two parts: the editor, written in Lisp, which people used to build their sites, and the ordering system, written in C, which handled orders.  The first version was mostly Lisp, because the ordering system was small.  Later we added two more modules, an image generator written in C, and a back-office manager written mostly in Perl.

注：[1] Viaweb 最初分为两个部分：一个是基于 Lisp 编写的编辑器，用户通过它来搭建站点；另一个则是用 C 语言开发的订购系统，负责处理交易订单。由于初期的订购系统规模不大，首个版本绝大部分代码都是 Lisp。随后，我们又扩充了两个模块：一个是 C 语言编写的图像生成器，另一个则是主要以 Perl 实现的后台管理系统。

---

In January 2003, Yahoo released a new version of the editor written in C++ and Perl.  It's hard to say whether the program is no longer written in Lisp, though, because to translate this program into C++ they literally had to write a Lisp interpreter: the source files of all the page-generating templates are still, as far as I know,  Lisp code.  (See Greenspun's Tenth Rule .) [2] Robert Morris says that I didn't need to be secretive, because even if our competitors had known we were using Lisp, they wouldn't have understood why:  "If they were that smart they'd already be programming in Lisp." [3] All languages are equally powerful in the sense of being Turing equivalent, but that's not the sense of the word programmers care about. (No one wants to program a Turing machine.)  The kind of power programmers care about may not be formally definable, but one way to explain it would be to say that it refers to features you could only get in the less powerful language by writing an interpreter for the more powerful language in it. If language A has an operator for removing spaces from strings and language B doesn't, that probably doesn't make A more powerful, because you can probably write a subroutine to do it in B.  But if A supports, say, recursion, and B doesn't, that's not likely to be something you can fix by writing library functions.

2003年1月，雅虎（Yahoo）推出了一个由C++和Perl重写的新版编辑器。但要说这程序从此就告别了Lisp，恐怕还真不见得——为了把原有的逻辑转成C++，他们竟然硬生生地写了一个Lisp解释器。据我所知，那些生成页面的模板源文件，骨子里依然是Lisp代码（这正印证了Greenspun第十定律）。Robert Morris曾劝我没必要藏着掖着，他说就算对手知道我们在用Lisp，他们也琢磨不透其中奥妙：“要是他们真有那份聪明才智，早就在用Lisp开发了。”诚然，从“图灵等价”（Turing equivalent）的理论视角看，所有编程语言的威力并无二致，但程序员在乎的显然不是这种纸面上的平等——毕竟没人想对着图灵机写代码。程序员眼中的“语言威力”或许难以给出一个形式化的定义，但我们可以这样理解：如果某种特性在A语言里是原生支持的，而在B语言里你非得亲手写个A语言的解释器才能实现，那么A就比B更强大。比如，即便A语言比B语言多了一个去除空格的运算符，也谈不上更有威力，因为在B语言里写个子程序就能搞定；但如果A支持递归而B不支持，这可就不是写几个库函数（Library functions）能补救得了的了。

---

[4] Note to nerds: or possibly a lattice, narrowing toward the top; it's not the shape that matters here but the idea that there is at least a partial order. [5] It is a bit misleading to treat macros as a separate feature.

[4] 程序员请留意：这种结构或许该称作“格”（lattice），越靠近顶端越收敛。不过形状本身并不打紧，关键在于其背后蕴含的偏序（partial order）逻辑。[5] 此外，若将宏（macros）剥离出来视作一项独立功能，其实多少带有误导性。

---

In practice their usefulness is greatly enhanced by other Lisp features like lexical closures and rest parameters. [6] As a result, comparisons of programming languages either take the form of religious wars or undergraduate textbooks so determinedly neutral that they're really works of anthropology.  People who value their peace, or want tenure, avoid the topic.  But the question is only half a religious one; there is something there worth studying, especially if you want to design new languages.

在实际应用中，lexical closures（词法闭包）和 rest parameters（剩余参数）等 Lisp 特性让它们如虎添翼。[6] 这导致编程语言优劣的讨论走向了两个极端：要么像是一场狂热的宗教战争，要么就像那些为了保持绝对中立而写得像人类学报告一样的本科教材。那些追求清静或是想混个终身教职的人，通常对这类话题避之不及。但这个课题并非纯粹的信仰之争，它背后蕴含着极具价值的学问，尤其是当你打算设计一门新语言时，更值得深挖。

---

More Technical Details Japanese Translation Turkish Translation Uzbek Translation Orbitz Uses Lisp Too How To Become A Hacker A Scheme Story Italian Translation You'll find this essay and 14 others in Hackers & Painters .

想了解更多技术细节？这里有日文、土耳其文、乌兹别克文以及意大利文的译本供参考。
此外，你还可以读读《Orbitz 也在使用 Lisp》、《如何成为一名黑客 (How To Become A Hacker)》或是那个关于 Scheme 的故事。
这篇随笔连同另外 14 篇佳作，均收录在我的《黑客与画家 (Hackers & Painters)》一书中。

---
