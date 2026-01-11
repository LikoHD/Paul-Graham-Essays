---
title: "What I've Learned from Hacker News"
title_zh: "我在 Hacker News 上学到的东西"
slug: hackernews
date: "February 2009"
url: https://www.paulgraham.com/hackernews.html
---

# What I've Learned from Hacker News
## 我在 Hacker News 上学到的东西

Hacker News was two years old last week.  Initially it was supposed to be a side project—an application to sharpen Arc on, and a place for current and future Y Combinator founders to exchange news.  It's grown bigger and taken up more time than I expected, but I don't regret that because I've learned so much from working on it.

上周，Hacker News 刚满两岁。起初，这只是个随手为之的副业：既是为了通过实战来打磨 Arc 编程语言，也是想给 Y Combinator 现任和未来的创始人们留个互通有无的领地。没想到它后来的发展规模和耗费的精力远超预期，但我对此毫无怨言，因为在这一路走来的打磨中，我受益匪浅。

---

Growth When we launched in February 2007, weekday traffic was around 1600 daily uniques.  It's since grown to around 22,000.  This growth rate is a bit higher than I'd like.  I'd like the site to grow, since a site that isn't growing at least slowly is probably dead.

关于增长：2007年2月刚上线那会儿，我们工作日的日活（Daily Uniques）只有1600左右，现在已经涨到了2.2万。坦白说，这个增长速度比我预想的快了点。我当然希望网站能壮大，毕竟一个连缓慢增长都做不到的网站，离关门大吉也就不远了。

---

But I wouldn't want it to grow as large as Digg or Reddit—mainly because that would dilute the character of the site, but also because I don't want to spend all my time dealing with scaling. I already have problems enough with that.  Remember, the original motivation for HN was to test a new programming language, and moreover one that's focused on experimenting with language design, not performance.  Every time the site gets slow, I fortify myself by recalling McIlroy and Bentley's famous quote The key to performance is elegance, not battalions of special cases.

但我并不希望它扩张到 Digg 或 Reddit 那样的规模——这不仅会冲淡社区的独特氛围，我也不想整天被系统扩容的琐事缠身，现在的麻烦已经够我受了。别忘了，创建 HN 的初衷是为了测试一门新语言，而且这门语言的核心在于探索设计之美，而非单纯追求性能。每当网站运行缓慢，我都会想起 McIlroy 和 Bentley 的那句名言来给自己打气：“性能的关键在于优雅，而非堆砌补丁。”

---

and look for the bottleneck I can remove with least code.  So far I've been able to keep up, in the sense that performance has remained consistently mediocre despite 14x growth. I don't know what I'll do next, but I'll probably think of something.

我一直在寻找那些只需动动小手术就能解决的瓶颈。目前来看，我还算应付得来——即便业务量翻了14倍，系统性能倒也始终稳定在“平庸”的水准，没出大乱子。至于下一步该往哪走，我还没头绪，但总归能憋出点法子来。

---

This is my attitude to the site generally.  Hacker News is an experiment, and an experiment in a very young field.  Sites of this type are only a few years old.  Internet conversation generally is only a few decades old.  So we've probably only discovered a fraction of what we eventually will.

这也是我对这个网站的一贯态度。Hacker News 是一场实验，且植根于一个尚在襁褓中的领域。这类网站兴起不过数年，而互联网社交的历史也不过短短几十年。可以说，对于未来的全貌，我们目前所窥见的仅是冰山一角。


---

That's why I'm so optimistic about HN.  When a technology is this young, the existing solutions are usually terrible; which means it must be possible to do much better; which means many problems that seem insoluble aren't. Including, I hope, the problem that has afflicted so many previous communities: being ruined by growth.

正因如此，我对 HN (Hacker News) 的前景充满信心。当一项技术尚处于萌芽期，现有的方案往往差强人意，但这恰恰预示着巨大的提升空间，也意味着许多看似死结的问题其实都有解。我希望这其中也包含那个令无数先驱社区折戟的魔咒：因扩张而走向平庸。

---

Dilution Users have worried about that since the site was a few months old. So far these alarms have been false, but they may not always be. Dilution is a hard problem. But probably soluble; it doesn't mean much that open conversations have "always" been destroyed by growth when "always" equals 20 instances.

聊聊“稀释” (Dilution)。其实从网站创立之初，用户们就在担心社区水分被摊薄。虽说目前看来都是虚惊一场，但谁也不敢保证警报永远不会成真。稀释确实是个棘手的难题，但并非无解。尽管人们常说开放式的讨论“注定”会随规模增长而崩塌，可如果这个“注定”仅仅是基于过去 20 个案例总结出的规律，那它其实并没有多大的参考价值。

---

But it's important to remember we're trying to solve a new problem, because that means we're going to have to try new things, most of which probably won't work.  A couple weeks ago I tried displaying the names of users with the highest average comment scores in orange.

不过别忘了，我们正面对着一个全新的挑战。这意味着我们必须不断试错，尽管大部分尝试注定会以失败告终。就在前两周，我还试过把平均评论得分（comment scores）最高的那些用户名字标成橙色，看看效果如何。

---

[ 1 ] That was a mistake.  Suddenly a culture that had been more or less united was divided into haves and have-nots.  I didn't realize how united the culture had been till I saw it divided.  It was painful to watch.

事后看来，那是个错误的决定。原本浑然一体的文化氛围，瞬间割裂成了“优越感”与“匮乏感”对立的两个世界。直到亲眼目睹这种分崩离析，我才惊觉曾经的凝聚力是多么弥足珍贵。这种眼睁睁看着它走向崩塌的过程，实在令人揪心。

---

[ 2 ] So orange usernames won't be back.  (Sorry about that.)  But there will be other equally broken-seeming ideas in the future, and the ones that turn out to work will probably seem just as broken as those that don't.

橙色用户名（orange usernames）终究是回不来了，对此我深感抱歉。不过，未来肯定还会冒出各种看起来同样“不靠谱”的念头；而且那些最终被证明是神来之笔的创意，在萌芽阶段往往和那些彻底搞砸的废案一样，显得荒诞不经。

---

Probably the most important thing I've learned about dilution is that it's measured more in behavior than users. It's bad behavior you want to keep out more than bad people. User behavior turns out to be surprisingly malleable.  If people are expected to behave well, they tend to; and vice versa.

聊到社区氛围的“稀释” (dilution)，我感触最深的一点是：衡量它的尺度其实不在于人，而在于行为。你真正该防范的是变味的行为，而非所谓的“坏人”。人的行为其实有极强的可塑性：当你营造出一种文明的预期，大家往往会表现得体；反之，环境也会诱发恶意。

---

Though of course forbidding bad behavior does tend to keep away bad people, because they feel uncomfortably constrained in a place where they have to behave well.  But this way of keeping them out is gentler and probably also more effective than overt barriers.

诚然，明令禁止恶行确实能起到驱逐宵小的作用，毕竟在必须循规蹈矩的地方，他们总会觉得束手束脚、浑身不自在。不过相比于设下显眼的硬性门槛，这种软性的约束反而更显体面，效果往往也更胜一筹。

---

It's pretty clear now that the broken windows theory applies to community sites as well.  The theory is that minor forms of bad behavior encourage worse ones: that a neighborhood with lots of graffiti and broken windows becomes one where robberies occur.  I was living in New York when Giuliani introduced the reforms that made the broken windows theory famous, and the transformation was miraculous. And I was a Reddit user when the opposite happened there, and the transformation was equally dramatic.

现在看来，‘破窗理论’在社区网站同样奏效。这一理论的核心在于，微小的恶习往往是堕落的开端：当一个街区满墙涂鸦、窗户破碎却无人问津，抢劫便会随之滋生。当年朱利安尼（Giuliani）推行改革让这一理论名声大噪时，我正生活在纽约，亲眼见证了那场奇迹般的蜕变。后来，我又以用户的身份经历了 Reddit 走向反面的过程，那种急转直下的剧变同样令人心惊。

---

I'm not criticizing Steve and Alexis.  What happened to Reddit didn't happen out of neglect.  From the start they had a policy of censoring nothing except spam.  Plus Reddit had different goals from Hacker News.  Reddit was a startup, not a side project; its goal was to grow as fast as possible.  Combine rapid growth and zero censorship, and the result is a free for all.  But I don't think they'd do much differently if they were doing it again.

我这番话并非针对 Steve 和 Alexis。Reddit 后来演变成那样，绝非因为他们撒手不管。实际上，他们从起步阶段就定下了死规矩：除了垃圾信息，绝不干涉任何言论。再加上 Reddit 和 Hacker News 的定位本就不同，它是一家背负增长压力的初创公司，而非随性而为的边角项目，扩张速度就是它的生命线。野蛮生长撞上言论不设防，场面自然失控成了大乱斗。不过我想，即便让他们推倒重来，他们的做法恐怕也不会有太大改变。

---

Measured by traffic, Reddit is much more successful than Hacker News. But what happened to Reddit won't inevitably happen to HN. There are several local maxima.  There can be places that are free for alls and places that are more thoughtful, just as there are in the real world; and people will behave differently depending on which they're in, just as they do in the real world.

如果单看流量，Reddit 显然比 Hacker News (HN) 要成功得多。但 Reddit 的轨迹并非 HN 的宿命。正如现实世界的多样性，互联网也存在多个“局部最优解”：既有供大众信马由缰的广场，也有更重深度与思考的雅座。身处不同的环境，人们的行为模式自然会随之改变，这一点在虚拟空间与现实世界如出一辙。

---

I've observed this in the wild.  I've seen people cross-posting on Reddit and Hacker News who actually took the trouble to write two versions, a flame for Reddit and a more subdued version for HN. Submissions There are two major types of problems a site like Hacker News needs to avoid: bad stories and bad comments.  So far the danger of bad stories seems smaller.  The stories on the frontpage now are still roughly the ones that would have been there when HN started.

这种现象在现实中并不少见。我见过不少人在 Reddit 和 Hacker News 跨平台发帖时，会特意打磨两个版本：给 Reddit 的通常火药味十足，而给 HN 的则明显收敛许多。像 HN 这种社区，最核心的任务就是规避两类风险：烂帖子和烂评论。目前看来，烂帖子的威胁尚在可控范围内。毕竟，现在能登上首页的内容，基本还保持着 HN 创立之初的那种水准。

---

I once thought I'd have to weight votes to keep crap off the frontpage, but I haven't had to yet.  I wouldn't have predicted the frontpage would hold up so well, and I'm not sure why it has. Perhaps only the more thoughtful users care enough to submit and upvote links, so the marginal cost of one random new user approaches zero.  Or perhaps the frontpage protects itself, by advertising what type of submission is expected.

我曾一度担心必须引入加权投票机制，才能把那些垃圾内容挡在首页（Frontpage）之外，但好在至今还没走到那一步。说实话，我没预料到首页的质量能维持得如此稳健，也吃不准背后的真正原因。或许，只有那些更有想法的用户才会花心思去提交链接、参与投票，所以多出一个随机新用户带来的负面影响几乎可以忽略不计。又或者，首页本身就有一种“防御机制”：它通过展示现有的内容，无形中界定了这里欢迎什么样的投稿。

---

The most dangerous thing for the frontpage is stuff that's too easy to upvote.  If someone proves a new theorem, it takes some work by the reader to decide whether or not to upvote it.  An amusing cartoon takes less.  A rant with a rallying cry as the title takes zero, because people vote it up without even reading it.

一个社区首页最大的威胁，莫过于那些「骗赞」门槛太低的内容。如果有人推导出了一个新定理，读者得费不少脑细胞去琢磨，才敢按下点赞键；看一张逗乐的漫画就轻松多了；而如果是那种标题自带煽动性、自带归属感的愤激之言，点赞几乎成了条件反射——人们甚至连正文都不看，就直接推上了首页。

---

Hence what I call the Fluff Principle: on a user-voted news site, the links that are easiest to judge will take over unless you take specific measures to prevent it. Hacker News has two kinds of protections against fluff.  The most common types of fluff links are banned as off-topic.  Pictures of kittens, political diatribes, and so on are explicitly banned.  This keeps out most fluff, but not all of it.  Some links are both fluff, in the sense of being very short, and also on topic.

这就是我所谓的‘水化原则’：在靠用户投票驱动的新闻社区里，如果不刻意干预，那些一眼就能看完、最容易评判的内容终将反客为主。Hacker News 准备了两套方案来对抗这种趋势。首先，最常见的水化内容会因‘离题’（off-topic）被直接封杀，比如那些萌猫图或政治口水战。这固然能过滤掉大部分杂质，但并非万无一失。因为总有些内容虽短小单薄，但在题材上却又确实切中了社区的主题。

---

There's no single solution to that.  If a link is just an empty rant, editors will sometimes kill it even if it's on topic in the sense of being about hacking, because it's not on topic by the real standard, which is to engage one's intellectual curiosity.  If the posts on a site are characteristically of this type I sometimes ban it, which means new stuff at that url is auto-killed.  If a post has a linkbait title, editors sometimes rephrase it to be more matter-of-fact.  This is especially necessary with links whose titles are rallying cries, because otherwise they become implicit "vote up if you believe such-and-such" posts, which are the most extreme form of fluff.

解决这类问题没有万灵药。如果一个链接通篇只是空洞的宣泄，即便它在技术范畴内，编辑们有时也会果断清理掉——因为它违背了我们真正的准则：能否激发求知欲（intellectual curiosity）。若某个网站习惯性产出此类内容，我会直接封禁域名，让后续链接自动失效。针对那些标题党（linkbait），编辑会将其修改得更有实感、更客观。尤其是那些带有煽动号召意味的标题，必须严加修饰，否则它们就会演变成变相的“认同请点赞”，沦为最无可救药的注水（fluff）贴。

---

The techniques for dealing with links have to evolve, because the links do. The existence of aggregators has already affected what they aggregate. Writers now deliberately write things to draw traffic from aggregators—sometimes even specific ones.  (No, the irony of this statement is not lost on me.)  Then there are the more sinister mutations, like linkjacking—posting a paraphrase of someone else's article and submitting that instead of the original.

应对链接的手段必须与时俱进，因为链接的生态本身就在变。聚合站（aggregators）的存在，反过来重塑了被它收割的内容。如今，创作者们会为了从这些平台——甚至是特定的某一家——博取流量而量身定制内容。（放心，我听得出这话里的讽刺意味。）更有甚者，还演化出了像链接劫持（linkjacking）这种更恶劣的手段：洗稿别人的文章再堂而皇之地发布，以此取代原作的传播。

---

These can get a lot of upvotes, because a lot of what's good in an article often survives; indeed, the closer the paraphrase is to plagiarism, the more survives. [ 3 ] I think it's important that a site that kills submissions provide a way for users to see what got killed if they want to.  That keeps editors honest, and just as importantly, makes users confident they'd know if the editors stopped being honest. HN users can do this by flipping a switch called showdead in their profile.

这类内容往往能收获不少点赞，毕竟原作的精华大多被保留了下来；甚至可以说，改写得越接近抄袭，留下的干货就越多。[ 3 ] 我始终觉得，如果一个网站拥有屏蔽投稿的权力，就必须为用户提供查看这些“被杀”内容的渠道。这不仅是对编辑的一种约束，更重要的是能给用户吃下定心丸——让他们确信，一旦编辑部开始暗箱操作，自己是有知情权的。在 HN，用户只需在个人设置里开启 showdead 选项，就能看到这些消失的内容。

---

[ 4 ] Comments Bad comments seem to be a harder problem than bad submissions. While the quality of links on the frontpage of HN hasn't changed much, the quality of the median comment may have decreased somewhat.

[ 4 ] 关于评论
治理“烂评论”似乎比处理“烂帖子”更棘手。尽管 Hacker News (HN) 首页的链接质量依然稳健，但评论区的平均水准（中位数质量）恐怕确实大不如前了。

---

There are two main kinds of badness in comments: meanness and stupidity.  There is a lot of overlap between the two—mean comments are disproportionately likely also to be dumb—but the strategies for dealing with them are different.  Meanness is easier to control.  You can have rules saying one shouldn't be mean, and if you enforce them it seems possible to keep a lid on meanness.

糟糕的评论往往源于两点：要么是刻薄，要么是愚蠢。这两者常如影随形——言辞刻薄的人，观点往往也高明不到哪去。不过，对付它们的法子却大不相同。刻薄其实更好控制，你大可以立下规矩禁止出口伤人，只要执行得当，总归能把这股戾气给压下去。

---

Keeping a lid on stupidity is harder, perhaps because stupidity is not so easily distinguishable.  Mean people are more likely to know they're being mean than stupid people are to know they're being stupid.

想要防范愚蠢可就难多了，或许是因为它总让人难以察觉。刻薄的人往往心知肚明，而愚蠢的人却很难意识到自己正身陷愚昧之中。

---

The most dangerous form of stupid comment is not the long but mistaken argument, but the dumb joke.  Long but mistaken arguments are actually quite rare.  There is a strong correlation between comment quality and length; if you wanted to compare the quality of comments on community sites, average length would be a good predictor.  Probably the cause is human nature rather than anything specific to comment threads. Probably it's simply that stupidity more often takes the form of having few ideas than wrong ones.

在所有愚蠢的评论中，最危险的并非那些长篇大论却漏洞百出的辩解，而是那种毫无营养的烂梗。事实上，逻辑严密却结论错误的论证并不多见。评论的质量往往与其长度成正比；若要衡量一个社区的讨论水平，平均字数通常是个极佳的观测点。这背后的根源或许不在于评论机制本身，而在于人性。大概是因为，真正的平庸往往并非源于见解偏颇，而是源于大脑空空。

---

Whatever the cause, stupid comments tend to be short.  And since it's hard to write a short comment that's distinguished for the amount of information it conveys, people try to distinguish them instead by being funny.  The most tempting format for stupid comments is the supposedly witty put-down, probably because put-downs are the easiest form of humor.

不管出于什么缘故，那些没营养的评论大抵都很短。既然很难在寥寥数语间凭真知灼见出彩，大家就总想靠抖机灵来刷存在感。这种情况下，最招人成瘾的莫过于那种自作聪明的挖苦，毕竟，损人大概是幽默里门槛最低的一种了。

---

[ 5 ] So one advantage of forbidding meanness is that it also cuts down on these. Bad comments are like kudzu: they take over rapidly. Comments have much more effect on new comments than submissions have on new submissions.  If someone submits a lame article, the other submissions don't all become lame.  But if someone posts a stupid comment on a thread, that sets the tone for the region around it.  People reply to dumb jokes with dumb jokes.

因此，禁止刻薄言论的一大好处在于能从源头上遏制连锁反应。糟糕的评论就像葛藤（kudzu）一样，具有极强的侵蚀性，能迅速反客为主。评论对社区氛围的影响力，远比投稿本身要大得多：如果有人投了一篇烂文章，其他投稿并不会随之变烂；可一旦有人在讨论区留下愚蠢的评论，整个帖子的基调就毁了。毕竟，人们总会习惯性地用烂梗去回应烂梗。

---

Maybe the solution is to add a delay before people can respond to a comment, and make the length of the delay inversely proportional to some prediction of its quality.  Then dumb threads would grow slower.

或许可以试试在评论回复前设个“冷静期”，延迟的长短取决于对内容质量的预判——质量越差，等待越久。如此一来，那些毫无营养的烂贴自然就刷不动了。

---

[ 6 ] People I notice most of the techniques I've described are conservative: they're aimed at preserving the character of the site rather than enhancing it.  I don't think that's a bias of mine.  It's due to the shape of the problem.  Hacker News had the good fortune to start out good, so in this case it's literally a matter of preservation.

大家可能会发现，我提到的多数手段都偏向保守：其核心在于维系网站的原汁原味，而非刻意去拔高。这并非源于我的个人偏见，而是由问题本身的性质决定的。Hacker News 足够幸运，从诞生之初就表现出色，因此对它而言，运营的本质确实就在于“守成”。

---

But I think this principle would also apply to sites with different origins. The good things in a community site come from people more than technology; it's mainly in the prevention of bad things that technology comes into play. Technology certainly can enhance discussion.  Nested comments do, for example.  But I'd rather use a site with primitive features and smart, nice users than a more advanced one whose users were idiots or trolls .

不过在我看来，无论网站背景如何，这一准则都是通用的。一个社区的魅力终究在于人，而非技术；技术手段更多是用来防患未然，而非创造美好。诚然，技术能为交流增色，比如嵌套评论（Nested comments）这类功能。但在做选择时，我宁愿守着一个功能原始却聚集了聪明、友善读者的老阵地，也不愿去一个技术先进、却满是杠精与喷子的新地盘。

---

So the most important thing a community site can do is attract the kind of people it wants.  A site trying to be as big as possible wants to attract everyone.  But a site aiming at a particular subset of users has to attract just those—and just as importantly, repel everyone else.  I've made a conscious effort to do this on HN.  The graphic design is as plain as possible, and the site rules discourage dramatic link titles.  The goal is that the only thing to interest someone arriving at HN for the first time should be the ideas expressed there.

对于一个社区网站来说，头等大事就是筛选出志同道合的人。如果目标是做大做强，那自然要海纳百川；但若想深耕特定圈层，就必须精准获客——更关键的是，要学会把“不对路”的人挡在门外。我在 HN (Hacker News) 上一直刻意践行这一点：视觉设计极尽素雅，规约上也严禁标题党。我希望当一个人初次造访时，能留住他的只有思想本身，而非其他任何噱头。

---

The downside of tuning a site to attract certain people is that, to those people, it can be too attractive.  I'm all too aware how addictive Hacker News can be.  For me, as for many users, it's a kind of virtual town square.  When I want to take a break from working, I walk into the square, just as I might into Harvard Square or University Ave in the physical world.

刻意将网站打造成某些人的心头好，副作用就是会让他们深陷其中，甚至无法自拔。
我太清楚 Hacker News 有多让人上瘾了。对我而言，它就像是一座虚拟的城市广场，许多用户也有同感。
每当我想从工作中抽身喘口气，就会去那里逛逛，那种感觉就像现实生活中漫步在 Harvard Square 或 University Ave 的街头一样自然。

---

[ 7 ] But an online square is more dangerous than a physical one.  If I spent half the day loitering on University Ave, I'd notice.  I have to walk a mile to get there, and sitting in a cafe feels different from working. But visiting an online forum takes just a click, and feels superficially very much like working.  You may be wasting your time, but you're not idle.  Someone is wrong on the Internet, and you're fixing the problem.

但比起现实中的广场，网络广场要危险得多。如果我把半天时间都耗在 University Ave 闲逛，我很容易就能察觉到——毕竟得走上一英里才能走到那儿，而且坐在咖啡馆里的状态和工作截然不同。但在网上逛论坛只需轻点鼠标，且在感官上与工作极其相似。你或许在虚度光阴，却并不觉得无所事事：毕竟互联网上总有人在发表谬论，而你正忙着拨乱反正。

---

Hacker News is definitely useful.  I've learned a lot from things I've read on HN.  I've written several essays that began as comments there.  So I wouldn't want the site to go away.  But I would like to be sure it's not a net drag on productivity.  What a disaster that would be, to attract thousands of smart people to a site that caused them to waste lots of time.  I wish I could be 100% sure that's not a description of HN.

Hacker News 的价值毋庸置疑，我从这里获益良多，甚至有几篇随笔最初只是我在上面的评论。我不希望这个网站消失，但我更想确认它不会演变成一种对生产力的消耗。如果将成千上万的聪明人聚在一起，却只是让他们在上面虚度光阴，那简直是一场灾难。我真希望自己能百分之百地确信，HN (Hacker News) 绝非如此。

---

I feel like the addictiveness of games and social applications is still a mostly unsolved problem.  The situation now is like it was with crack in the 1980s: we've invented terribly addictive new things, and we haven't yet evolved ways to protect ourselves from them.  We will eventually, and that's one of the problems I hope to focus on next.

在我看来，游戏与社交应用的成瘾机制至今仍是一个悬而未决的难题。当下的处境正如 80 年代“可卡因”泛滥时那样：我们亲手创造了极具成瘾性的新物种，却尚未进化出相应的防御机制。我们终究会找到应对之道，而这正是我下一阶段想要攻克的重点方向之一。

---

Notes [ 1 ] I tried ranking users by both average and median comment score, and average (with the high score thrown out) seemed the more accurate predictor of high quality.  Median may be the more accurate predictor of low quality though.

注 [ 1 ] 我曾尝试分别按评论的平均分和中位数 (Median) 对用户进行排位，结果发现，去掉最高分后的平均分似乎更能准确预判谁是高质量用户；而若要识别低质量用户，中位数或许是个更靠谱的指标。

---

[ 2 ] Another thing I learned from this experiment is that if you're going to distinguish between people, you better be sure you do it right.  This is one problem where rapid prototyping doesn't work. Indeed, that's the intellectually honest argument for not discriminating between various types of people.  The reason not to do it is not that everyone's the same, but that it's bad to do wrong and hard to do right.

这次实验教给我的另一点是：如果你非要给人分类，那最好有绝对的把握能分对。
在区分人这件事上，“快速迭代（rapid prototyping）”是行不通的。事实上，这也是反对歧视各类人最坦诚的逻辑支点：
我们之所以不该厚此薄彼，并非因为众生皆同，而是因为分错了后果很严重，而想分对又实在太难。

---

[ 3 ] When I catch egregiously linkjacked posts I replace the url with that of whatever they copied.  Sites that habitually linkjack get banned. [ 4 ] Digg is notorious for its lack of transparency.  The root of the problem is not that the guys running Digg are especially sneaky, but that they use the wrong algorithm for generating their frontpage.

[ 3 ] 每次撞见那些吃相难看的“洗稿式”转发（linkjacking），我都会直接把链接改回原出处。至于那些以此为生的惯犯网站，我会直接封禁。[ 4 ] Digg 在透明度方面的口碑极差。但问题的核心并不在于管理层有多阴险，纯粹是因为他们生成首页的算法打从一开始就选错了。

---

Instead of bubbling up from the bottom as they get more votes, as on Reddit, stories start at the top and get pushed down by new arrivals. The reason for the difference is that Digg is derived from Slashdot, while Reddit is derived from Delicious/popular.  Digg is Slashdot with voting instead of editors, and Reddit is Delicious/popular with voting instead of bookmarking.  (You can still see fossils of their origins in their graphic design.) Digg's algorithm is very vulnerable to gaming, because any story that makes it onto the frontpage is the new top story.  Which in turn forces Digg to respond with extreme countermeasures.  A lot of startups have some kind of secret about the subterfuges they had to resort to in the early days, and I suspect Digg's is the extent to which the top stories were de facto chosen by human editors.

Reddit 的帖文靠投票热度从底部往上“冒”，Digg 则截然不同：新故事空降榜首，再被后来者逐层下压。这种逻辑差异源于它们的血统——Digg 继承自 Slashdot，而 Reddit 则流淌着 Delicious/popular 的血液。简单来说，Digg 是用投票取代了编辑权的 Slashdot，Reddit 则是把收藏行为升级为投票的 Delicious/popular。（时至今日，你仍能从两者的视觉设计中窥见这些历史“化石”。）由于任何冲上首页的帖子都会直接登顶，Digg 的算法极易被刷票者钻空子。这反过来又迫使平台不得不祭出极端手段。许多初创公司都对早期迫不得已的“暗箱操作”讳莫如深，我怀疑 Digg 秘而不宣的往事，就是那些所谓的头条其实很大程度上仍是由人工编辑钦定的。


---

[ 5 ] The dialog on Beavis and Butthead was composed largely of these, and when I read comments on really bad sites I can hear them in their voices. [ 6 ] I suspect most of the techniques for discouraging stupid comments have yet to be discovered.  Xkcd implemented a particularly clever one in its IRC channel: don't allow the same thing twice.

《瘪四与大头蛋》里的对话基本全由这类废话组成，以至于每当我读到那些烂网站上的评论，脑海里都会自动浮现出那两个活宝的腔调。
我想，对抗此类蠢话的手段大多还有待开发。不过 Xkcd 在其 IRC 频道里用过一招，倒是非常精妙：禁止任何人复读已经出现过的内容。

---

Once someone has said "fail," no one can ever say it again.  This would penalize short comments especially, because they have less room to avoid collisions in. Another promising idea is the stupid filter , which is just like a probabilistic spam filter, but trained on corpora of stupid and non-stupid comments instead.

倘若某个词（如“fail”）被占了先机，后来者便不得再用。这对短评尤为不利，毕竟篇幅越短，避开“撞词”的空间就越局促。另一个值得期待的方案是“愚蠢过滤器”（stupid filter）——其原理与概率型垃圾邮件过滤器如出一辙，只不过它喂给算法的是“蠢话”与“非蠢话”的语料库。

---

You may not have to kill bad comments to solve the problem.  Comments at the bottom of a long thread are rarely seen, so it may be enough to incorporate a prediction of quality in the comment sorting algorithm.

解决评论区的乱象，未必非得痛下杀手直接删帖。毕竟那些沉在长帖底部的言论鲜有人问津，我们只需在排序算法中引入质量预测机制，或许就能起到四两拨千斤的效果。

---

[ 7 ] What makes most suburbs so demoralizing is that there's no center to walk to. Thanks to Justin Kan, Jessica Livingston, Robert Morris, Alexis Ohanian, Emmet Shear, and Fred Wilson for reading drafts of this.

大多数郊区之所以让人感到乏味且压抑，是因为在那儿你根本找不到一个可以步行抵达的生活中心。感谢 Justin Kan、Jessica Livingston、Robert Morris、Alexis Ohanian、Emmet Shear 和 Fred Wilson 对本文草稿提出的审阅建议。

---

Comment on this essay.

聊聊你对这篇随笔的看法。

---
