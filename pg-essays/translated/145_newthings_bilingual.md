---
title: "Six Principles for Making New Things"
title_zh: "创造新事物的六项原则"
slug: newthings
date: "February 2008"
url: https://www.paulgraham.com/newthings.html
---

# Six Principles for Making New Things
## 创造新事物的六项原则

The fiery reaction to the release of Arc had an unexpected consequence: it made me realize I had a design philosophy.  The main complaint of the more articulate critics was that Arc seemed so flimsy. After years of working on it, all I had to show for myself were a few thousand lines of macros?  Why hadn't I worked on more substantial problems?

Arc 发布后引发的轩然大波带来了一个意想不到的收获：它让我察觉到，自己其实一直秉持着某种设计哲学。在那些言辞犀利的批评中，最核心的指责在于 Arc 显得太过“轻飘”。投入多年心血，难道最终呈现的就只是区区几千行宏（macros）？他们不解，我为何不去钻研那些更为宏大、深刻的技术难题。

---

As I was mulling over these remarks it struck me how familiar they seemed.  This was exactly the kind of thing people said at first about Viaweb, and Y Combinator, and most of my essays. When we launched Viaweb, it seemed laughable to VCs and e-commerce "experts."  We were just a couple guys in an apartment, which did not seem cool in 1995 the way it does now.  And the thing we'd built, as far as they could tell, wasn't even software.

咂摸着这些话，我猛然发觉这种调调再熟悉不过了。当年人们评价 Viaweb、Y Combinator 以及我写的大多数文章时，口吻如出一辙。Viaweb 刚问世那会儿，风险投资人（VCs）和所谓的电商“专家”们都觉得我们荒唐可笑。那时我们不过是窝在公寓里的两个无名小卒，在 1995 年，这可没有现在听起来这么酷。而且在他们看来，我们捣鼓出的那个玩意儿，甚至连软件都算不上。

---

Software, to them, equalled big, honking Windows apps.  Since Viaweb was the first web-based app they'd seen, it seemed to be nothing more than a website.  They were even more contemptuous when they discovered that Viaweb didn't process credit card transactions (we didn't for the whole first year).  Transaction processing seemed to them what e-commerce was all about.  It sounded serious and difficult.

在这些人的认知里，软件得是 Windows 平台上那种笨重庞大的大家伙才行。Viaweb 是他们见过的首个 Web 应用，所以他们觉得这充其量就是个网页。后来，当他们发现 Viaweb 居然连信用卡交易都处理不了时（事实上，我们头一年确实没碰这块），眼神里的轻蔑就更藏不住了。在他们眼中，交易处理才是电子商务的核心所在，毕竟那听起来才像是正经且高难度的硬活儿。

---

And yet, mysteriously, Viaweb ended up crushing all its competitors. The initial reaction to Y Combinator was almost identical.  It seemed laughably lightweight.  Startup funding meant series A rounds: millions of dollars given to a small number of startups founded by people with established credentials after months of serious, businesslike meetings, on terms described in a document a foot thick.  Y Combinator seemed inconsequential.  It's too early to say yet whether Y Combinator will turn out like Viaweb, but judging from the number of imitations, a lot of people seem to think we're on to something.

然而，不可思议的是，Viaweb 最终竟横扫了所有对手。当初 Y Combinator (YC) 问世时，遭遇的眼光如出一辙——它简陋得近乎儿戏。在那个年代，创业融资指的就是 A 轮：那得是出身名门的创始人，经历数月正儿八经的商务谈判，最终签下厚如字典的合同，才拿得到百万美金。相比之下，YC 显得无足轻重。虽然现在断定 YC 是否会重演 Viaweb 的奇迹还为时尚早，但看看那成群的效仿者，显然不少人都觉得我们抓住了某种未来的先机。

---

I can't measure whether my essays are successful, except in page views, but the reaction to them is at least different from when I started.  At first the default reaction of the Slashdot trolls was (translated into articulate terms): "Who is this guy and what authority does he have to write about these topics?  I haven't read the essay, but there's no way anything so short and written in such an informal style could have anything useful to say about such and such topic, when people with degrees in the subject have already written many thick books about it." Now there's a new generation of trolls on a new generation of sites, but they have at least started to omit the initial "Who is this guy?" Now people are saying the same things about Arc that they said at first about Viaweb and Y Combinator and most of my essays.  Why the pattern?  The answer, I realized, is that my m.o. for all four has been the same.

除了点击量，我很难量化文章的成败，但读者的反馈确实与早年间大不相同。最初，Slashdot 上的杠精们典型的反应（翻译成体面的话）是：‘这人谁啊？他凭什么觉得自己有资格聊这些？文章我还没看，但这么短小、随性的东西，怎么可能在专家们都出了大部头专著的领域里讲出什么真知灼见？’ 如今，新一代的平台催生了新一代的杠精，但好在他们不再纠结‘这人是谁’了。现在人们对 Arc 的质疑，和我当初搞 Viaweb、Y Combinator 以及写大多数文章时听到的如出一辙。这种循环为何一再出现？我意识到，是因为这四件事的底层逻辑（m.o.）其实如出一辙。

---

Here it is: I like to find (a) simple solutions (b) to overlooked problems (c) that actually need to be solved, and (d) deliver them as informally as possible, (e) starting with a very crude version 1, then (f) iterating rapidly.

说白了，我的做事风格就是：针对那些真正亟待解决却往往被忽视的痛点，寻找最简单的解法；不去搞那些形式主义，而是怎么简单怎么来。先拿出一个甚至有些简陋的 V1 原型，然后通过快速迭代不断进化。

---

When I first laid out these principles explicitly, I noticed something striking: this is practically a recipe for generating a contemptuous initial reaction.  Though simple solutions are better, they don't seem as impressive as complex ones.  Overlooked problems are by definition problems that most people think don't matter.  Delivering solutions in an informal way means that instead of judging something by the way it's presented, people have to actually understand it, which is more work.  And starting with a crude version 1 means your initial effort is always small and incomplete.

当我第一次梳理出这些原则时，我发现了一个有趣的现象：这套法门简直是在成心招人白眼。虽然大道至简，但简单的方案往往不如复杂的看起来那么“高级”；而被忽视的问题，其本质就是绝大多数人觉得无关痛痒的小事。如果你用不修边幅的形式抛出方案，人们就没法只看皮相，而必须费劲去钻研内核，这无疑增加了他们的认知负担。再加上你是从一个粗糙的 V1 (Version 1) 版本起步，这注定了你的起手式总是显得既单薄又不成熟。


---

I'd noticed, of course, that people never seemed to grasp new ideas at first.  I thought it was just because most people were stupid. Now I see there's more to it than that. Like a contrarian investment fund, someone following this strategy will almost always be doing things that seem wrong to the average person.

我以前当然也发现过，人们对新事物的接受总是慢半拍。当时我觉得这纯粹是因为大多数人太蠢，但现在我意识到，这背后另有乾坤。就像运作一家逆向投资基金（contrarian investment fund），奉行这种策略的人，其所作所为在旁人眼里几乎总是显得不可理喻。

---

As with contrarian investment strategies, that's exactly the point. This technique is successful (in the long term) because it gives you all the advantages other people forgo by trying to seem legit.  If you work on overlooked problems, you're more likely to discover new things, because you have less competition.  If you deliver solutions informally, you (a) save all the effort you would have had to expend to make them look impressive, and (b) avoid the danger of fooling yourself as well as your audience.  And if you release a crude version 1 then iterate, your solution can benefit from the imagination of nature, which, as Feynman pointed out, is more powerful than your own.

这和逆向投资策略是一个道理，关键点正在于此。这种方法之所以能在大周期中胜出，是因为它让你占据了某种先机——这种优势，正是其他人为了维持所谓的“专业体面”而亲手放弃的。当你聚焦于那些无人问津的冷门问题，竞争的稀缺会让你更容易撞见新发现。采取非正式的交付方式，一方面能帮你省去那些为了撑场面而耗费的无谓精力；另一方面，也避免了在自我包装的过程中，连带把自己也给忽悠了。如果你先拿出一个粗糙的 1.0 版本再不断迭代，你的方案就能汲取“自然之力”的灵感，正如 Feynman 所言，大自然的想象力远比个人的闭门造车要宏大得多。

---

In the case of Viaweb, the simple solution was to make the software run on the server.  The overlooked problem was to generate web sites automatically; in 1995, online stores were all made by hand by human designers, but we knew this wouldn't scale.  The part that actually mattered was graphic design, not transaction processing.

对于 Viaweb 来说，解决办法很简单：让软件直接在服务器上跑。当时大家都没意识到，真正的难题在于如何自动生成网站。1995 年那会儿，网店全是靠设计师手工搭建的，但我们深知这种模式根本无法做大。其实，核心的挑战一直在于视觉设计，而非后台的交易处理。

---

The informal delivery mechanism was me, showing up in jeans and a t-shirt at some retailer's office.  And the crude version 1 was, if I remember correctly, less than 10,000 lines of code when we launched.

当年的交付方式其实很随意，就是我穿着牛仔裤和 T 恤，直接登门去零售商的办公室。至于那个略显粗糙的 version 1（1.0 版本），如果没记错的话，上线时代码量还不到一万行。

---

The power of this technique extends beyond startups and programming languages and essays.  It probably extends to any kind of creative work.  Certainly it can be used in painting: this is exactly what Cezanne and Klee did.

这种技巧的威力远不止于打理初创公司、设计编程语言或撰写随笔，它或许能贯穿于一切创造性活动之中。在绘画领域，这同样行之有效——Cezanne（塞尚）和 Klee（克利）正是这一法门的践行者。

---

At Y Combinator we bet money on it, in the sense that we encourage the startups we fund to work this way. There are always new ideas right under your nose.  So look for simple things that other people have overlooked—things people will later claim were "obvious"—especially when they've been led astray by obsolete conventions, or by trying to do things that are superficially impressive.  Figure out what the real problem is, and make sure you solve that.  Don't worry about trying to look corporate; the product is what wins in the long term.  And launch as soon as you can, so you start learning from users what you should have been making.

在 YC (Y Combinator)，我们不仅以此为信条，更真金白银地支持初创公司按这种方式去闯。伟大的灵感往往近在咫尺。试着去挖掘那些被大众忽视的简单逻辑——即那些成名后会被人马后炮式地评价为“显而易见”的机会——尤其是当旁人仍被陈规旧俗束缚，或沉溺于表面光鲜的虚活时。看透本质，直击痛点。别急着给公司贴上“专业、体面”的标签，长远来看，产品力才是硬道理。尽早发布，在与用户的实战互动中，你才会真正明白自己该做什么。

---

Reddit is a classic example of this approach.  When Reddit first launched, it seemed like there was nothing to it.  To the graphically unsophisticated its deliberately minimal design seemed like no design at all.  But Reddit solved the real problem, which was to tell people what was new and otherwise stay out of the way.  As a result it became massively successful.  Now that conventional ideas have caught up with it, it seems obvious.  People look at Reddit and think the founders were lucky.  Like all such things, it was harder than it looked.  The Reddits pushed so hard against the current that they reversed it; now it looks like they're merely floating downstream.

Reddit 是实践这种思路的典型代表。刚面世时，它简陋得几乎不值一提。在那些对视觉设计不敏感的人眼中，Reddit 这种刻意为之的极简风格简直称不上设计。然而，它精准地解决了核心痛点：既能让用户第一时间获取新鲜资讯，又绝不喧宾夺主。正是这种克制，成就了它的辉煌。如今，主流审美终于跟上了它的步伐，一切才显得理所当然。很多人盯着 Reddit，觉得创始人不过是撞了大运；殊不知，凡事皆是看人挑担不吃力。Reddit 的创始人们曾顶着风浪艰难前行，直到彻底扭转了潮水的方向。以至于在旁人眼中，现在的他们倒像是轻轻松松地顺流而行了。

---

So when you look at something like Reddit and think "I wish I could think of an idea like that," remember: ideas like that are all around you.  But you ignore them because they look wrong.

所以，当你盯着 Reddit 这种成功案例感叹“我要是能有这种创意就好了”时，请别忘了：这类灵感其实俯拾皆是。你之所以与它们擦肩而过，仅仅是因为它们最初看起来并不像个好主意。

---
