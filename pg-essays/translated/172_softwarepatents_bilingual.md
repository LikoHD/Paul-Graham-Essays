---
title: "Are Software Patents Evil?"
title_zh: "软件专利是邪恶的吗？"
slug: softwarepatents
date: "March 2006"
url: https://www.paulgraham.com/softwarepatents.html
---

# Are Software Patents Evil?
## 软件专利是邪恶的吗？

(This essay is derived from a talk at Google.) A few weeks ago I found to my surprise that I'd been granted four patents . This was all the more surprising because I'd only applied for three.  The patents aren't mine, of course.  They were assigned to Viaweb, and became Yahoo's when they bought us.  But the news set me thinking about the question of software patents generally.

（本文根据我在 Google 的一次演讲整理而成。）前几周我意外发现，自己名下竟然多了四项专利。之所以说「意外」，是因为我当初明明只申请了三项。当然，这些专利权并不属于我个人，它们先是归属于 Viaweb，后来随着公司被收购而转到了 Yahoo 名下。不过，这件事倒是勾起了我对软件专利制度的通盘思考。

---

Patents are a hard problem.  I've had to advise most of the startups we've funded about them, and despite years of experience I'm still not always sure I'm giving the right advice. One thing I do feel pretty certain of is that if you're against software patents, you're against patents in general.  Gradually our machines consist more and more of software.  Things that used to be done with levers and cams and gears are now done with loops and trees and closures.  There's nothing special about physical embodiments of control systems that should make them patentable, and the software equivalent not.

专利这事儿挺让人头疼的。我常得给那些我们投过的初创公司支招，但说实话，哪怕摸爬滚打这么多年，我也不敢保证自己的建议回回都对。不过有一点我深信不疑：如果你抵制软件专利，那你本质上就是在抵制专利制度。如今，机器的内涵正逐渐被软件吞噬。过去靠杠杆、凸轮和齿轮驱动的逻辑，现在全变成了代码里的循环（loops）、树（trees）和闭包（closures）。控制系统的物理实体并没有什么高人一等的地方，没理由说实物能申专利，而实现同样功能的软件就不行。

---

Unfortunately, patent law is inconsistent on this point.  Patent law in most countries says that algorithms aren't patentable.  This rule is left over from a time when "algorithm" meant something like the Sieve of Eratosthenes.  In 1800, people could not see as readily as we can that a great many patents on mechanical objects were really patents on the algorithms they embodied.

遗憾的是，专利法在这一问题上的立场自相矛盾。多数国家的法律依然规定算法不可申请专利，这一旧制可追溯至“算法”还等同于埃拉托斯特尼筛法（Sieve of Eratosthenes）的年代。在1800年，人们很难像现代人这般敏锐地察觉到：那些看似针对机械装置的专利，其内核其实正是它们所承载的算法。

---

Patent lawyers still have to pretend that's what they're doing when they patent algorithms.  You must not use the word "algorithm" in the title of a patent application, just as you must not use the word "essays" in the title of a book.  If you want to patent an algorithm, you have to frame it as a computer system executing that algorithm.

如今的专利律师在为算法（algorithms）申请专利时，仍得装装样子。在专利申请的标题里，你绝不能提到“算法”二字，这就像写书时绝不会在书名里加上“散文集”一样。如果你想让某个算法获得专利保护，就得换个说法，把它包装成一套正在运行该算法的计算机系统。

---

Then it's mechanical; phew.  The default euphemism for algorithm is "system and method."  Try a patent search for that phrase and see how many results you get. Since software patents are no different from hardware patents, people who say "software patents are evil" are saying simply "patents are evil."  So why do so many people complain about software patents specifically?

既然如此，事情就变得刻板程序化了，真让人松口气。在专利界，人们习惯把“算法”委婉地称为“系统与方法”（system and method）。你不妨去搜搜这个词组，看看能跳出多少专利结果。本质上，软件专利和硬件专利并无二致，所以那些高喊“软件专利误国”的人，其实是在否定整个专利制度。可问题就在这儿：为什么唯独软件专利招致了如此多的口诛笔伐呢？

---

I think the problem is more with the patent office than the concept of software patents.  Whenever software meets government, bad things happen, because software changes fast and government changes slow.

在我看来，症结其实不在于软件专利（software patents）这一构想，而在于专利局。每当软件撞上政府，准没好事——毕竟软件迭代日新月异，而政府的转身总是慢条斯理。

---

The patent office has been overwhelmed by both the volume and the novelty of applications for software patents, and as a result they've made a lot of mistakes. The most common is to grant patents that shouldn't be granted.  To be patentable, an invention has to be more than new.  It also has to be non-obvious.  And this, especially, is where the USPTO has been dropping the ball. Slashdot has an icon that expresses the problem vividly: a knife and fork with the words "patent pending" superimposed.

面对软件专利申请如潮水般的涌入及其前所未有的复杂性，专利局早已不堪重负，错漏百出。最典型的问题就是滥发专利。要知道，一项发明若想获得保护，光有新意还不够，还得具备“非显而易见性”。恰恰在这一点上，USPTO（美国专利商标局）表现得有失水准。Slashdot 网站上有一个图标对此讽刺得入木三分：那是一副稀松平常的餐具刀叉，上头却赫然印着“专利申请中”。

---

The scary thing is, this is the only icon they have for patent stories.  Slashdot readers now take it for granted that a story about a patent will be about a bogus patent. That's how bad the problem has become.

细思极恐的是，他们竟然只有这一种图标来标注专利报道。Slashdot 的读者早已形成思维定式，默认只要是专利新闻，就准是那些荒唐的垃圾专利。专利制度的崩坏程度，由此可见一斑。

---

The problem with Amazon's notorious one-click patent, for example, is not that it's a software patent, but that it's obvious.  Any online store that kept people's shipping addresses would have implemented this.  The reason Amazon did it first was not that they were especially smart, but because they were one of the earliest sites with enough clout to force customers to log in before they could buy something.

拿亚马逊那项声名狼藉的“一键下单”（one-click）专利来说，槽点并不在于它属于软件专利，而在于它太稀松平常了。任何一家存有用户收货地址的网店，迟早都会想到这一招。亚马逊能占得先机，倒不是因为他们智力超群，纯粹是因为他们资历够深、话语权够大，是首批有底气要求用户“先登录，后下单”的网站。

---

[ 1 ] We, as hackers, know the USPTO is letting people patent the knives and forks of our world.  The problem is, the USPTO are not hackers. They're probably good at judging new inventions for casting steel or grinding lenses, but they don't understand software yet.

同为 Hacker，我们心知肚明，USPTO 正任由人们将数字世界里的“锅碗瓢盆”据为己有。症结在于，USPTO 的官员们并非圈内人。评审炼钢工艺或镜片磨制等传统发明，他们或许在行，但对软件这一领域，他们还没入行。

---

At this point an optimist would be tempted to add "but they will eventually."  Unfortunately that might not be true.  The problem with software patents is an instance of a more general one: the patent office takes a while to understand new technology.  If so, this problem will only get worse, because the rate of technological change seems to be increasing.  In thirty years, the patent office may understand the sort of things we now patent as software, but there will be other new types of inventions they understand even less.

此时，乐观派或许会忍不住补上一句：“但他们迟早会搞明白的。”遗憾的是，事实未必如此。软件专利（Software Patents）所面临的困境其实是一个普适性问题的缩影：专利局对新技术的认知总是存在滞后。如果这一规律成立，情况只会愈演愈烈，因为技术更迭的步调正在不断加快。三十年后，专利局也许终于弄懂了今天这些所谓的软件专利，但届时势必会涌现出更多令他们更觉云里雾里的新兴发明。

---

Applying for a patent is a negotiation.  You generally apply for a broader patent than you think you'll be granted, and the examiners reply by throwing out some of your claims and granting others.  So I don't really blame Amazon for applying for the one-click patent.

申请专利本质上是一场博弈。你通常会抛出一个比预期更大的胃口，而审查员（examiners）则会砍掉一部分诉求，再放行另一部分。所以，我并不觉得 Amazon 申请“一键下单”（one-click）专利有什么不对，这不过是按商业规则出牌罢了。

---

The big mistake was the patent office's, for not insisting on something narrower, with real technical content.  By granting such an over-broad patent, the USPTO in effect slept with Amazon on the first date.  Was Amazon supposed to say no?

整件事错在专利局，他们本该把关严一点，要求专利范围更精准、技术含量更扎实。可 USPTO 倒好，随手就给了这么个大而无当的授权，简直像是在初次约会就跟 Amazon 滚了床单。既然人家投怀送抱，Amazon 又怎会拒绝呢？

---

Where Amazon went over to the dark side was not in applying for the patent, but in enforcing it.  A lot of companies (Microsoft, for example) have been granted large numbers of preposterously over-broad patents,  but they keep them mainly for defensive purposes.  Like nuclear weapons, the main role of big companies' patent portfolios is to threaten anyone who attacks them with a counter-suit.  Amazon's suit against Barnes & Noble was thus the equivalent of a nuclear first strike.

亚马逊之所以被视作误入歧途，错不在申请专利，而在于它真的拿专利当武器。虽然像 Microsoft（微软）这样的巨头手里也攥着一大堆荒唐且宽泛的专利，但大多只是为了防身。对大公司而言，专利储备更像核威慑，核心作用是让对手在发起诉讼前投鼠忌器。相比之下，亚马逊对 Barnes & Noble（巴诺书店）发起的诉讼，无异于率先发动了一场核打击。

---

That suit probably hurt Amazon more than it helped them.  Barnes & Noble was a lame site; Amazon would have crushed them anyway.  To attack a rival they could have ignored, Amazon put a lasting black mark on their own reputation.  Even now I think if you asked hackers to free-associate about Amazon, the one-click patent would turn up in the first ten topics.

那场官司对 Amazon 而言，恐怕是损人不利己。当时的 Barnes & Noble 网站做得一塌糊涂，即便 Amazon 坐视不管，也照样能把它打得落花流水。可 Amazon 偏要对一个本不足挂齿的对手大动干戈，结果反倒给自己的名声留下了难以磨灭的污点。时至今日，我想如果让黑客们聊聊对 Amazon 的直观印象，‘一键下单’（one-click）专利官司多半还能排进前十。

---

Google clearly doesn't feel that merely holding patents is evil. They've applied for a lot of them.  Are they hypocrites?  Are patents evil? There are really two variants of that question, and people answering it often aren't clear in their own minds which they're answering.

显然，Google 并不觉得坐拥专利是什么恶行，毕竟他们自己就申请了一大堆。那么，这算双标吗？专利制度本身真的邪恶吗？这类问题其实藏着两种不同的逻辑，而很多在辩论的人，恐怕连自己到底在针对哪一点都没搞清楚。


---

There's a narrow variant: is it bad, given the current legal system, to apply for patents? and also a broader one: is it bad that the current legal system allows patents? These are separate questions.  For example, in preindustrial societies like medieval Europe, when someone attacked you, you didn't call the police.  There were no police.  When attacked, you were supposed to fight back, and there were conventions about how to do it.  Was this wrong?  That's two questions: was it wrong to take justice into your own hands, and was it wrong that you had to?  We tend to say yes to the second, but no to the first.  If no one else will defend you, you have to defend yourself.

这个问题可以拆解成两个维度：一个是狭义的视角，即在现行的法律框架内，申请专利（patents）算不算一件坏事？另一个则是更宏观的追问：现行法律允许专利存在，这本身合理吗？这两个问题不可混为一谈。打个比方，在像中世纪欧洲那样的前工业社会，如果有人袭击你，你没法报警，因为警察制度根本不存在。那时公认的法则就是奋起反抗，而且如何还击还有一套约定俗成的规矩。这种做法错了吗？这其实也是双重命题：私了（take justice into your own hands）是错的吗？以及，被迫陷入这种境地是错的吗？对于后者，我们通常会给出肯定的回答；但对于前者，答案往往是否定的。毕竟，当法律无法为你撑腰时，你只能选择自我防卫。

---

[ 2 ] The situation with patents is similar.  Business is a kind of ritualized warfare.  Indeed, it evolved from actual warfare: most early traders switched on the fly from merchants to pirates depending on how strong you seemed.  In business there are certain rules describing how companies may and may not compete with one another, and someone deciding that they're going to play by their own rules is missing the point.  Saying "I'm not going to apply for patents just because everyone else does" is not like saying "I'm not going to lie just because everyone else does."  It's more like saying "I'm not going to use TCP/IP just because everyone else does." Oh yes you are.

专利领域的情况如出一辙。商业本质上是一场仪式化的战争，它本就脱胎于真实的杀伐：早期的贸易者大多见机行事，看你实力弱就化身为海盗掠夺，看你实力强便坐下来做生意。商界自有其竞争准则，若有人想另搞一套，那真是没看清局势。标榜“我不随大流去申请专利”，这可不像坚守“我不随波逐流去撒谎”那般高尚，而更像是宣称“我不打算像别人那样使用 TCP/IP 协议”。别天真了，你迟早得用。

---

A closer comparison might be someone seeing a hockey game for the first time, realizing with shock that the players were deliberately bumping into one another, and deciding that one would on no account be so rude when playing hockey oneself.

这就像是一个初次观看冰球（hockey）比赛的人，当他惊讶地发现球员们竟在场上蓄意冲撞时，便暗下决心，觉得自己打球时绝不能如此失礼。

---

Hockey allows checking.  It's part of the game.  If your team refuses to do it, you simply lose.  So it is in business.  Under the present rules, patents are part of the game. What does that mean in practice?  We tell the startups we fund not to worry about infringing patents, because startups rarely get sued for patent infringement.  There are only two reasons someone might sue you: for money, or to prevent you from competing with them.

在冰球赛场上，身体冲撞（checking）是规则默许的一部分。如果你的球队拒绝对抗，那注定会输掉比赛。商业世界亦是如此，在现行的游戏规则下，专利（patents）就是竞争的一环。这在实际操作中意味着什么？我们常叮嘱旗下的初创公司（startups）不必为侵权风险而畏首畏尾，因为初创公司极少成为此类诉讼的目标。毕竟，别人起诉你无外乎两个目的：要么图财，要么为了排挤竞争对手。

---

Startups are too poor to be worth suing for money. And in practice they don't seem to get sued much by competitors, either.  They don't get sued by other startups because (a) patent suits are an expensive distraction, and (b) since the other startups are as young as they are, their patents probably haven't issued yet.

初创公司大多囊中羞涩，还没到值得让人为了钱去对簿公堂的地步。在现实中，同行竞争者也很少找它们麻烦。至于初创公司之间为何不互诉，原因有二：一是专利诉讼（Patent suits）既烧钱又耗神，纯属浪费精力；二是大家都是刚起步的新手，手里的专利大概率还没批下来呢。

---

[ 3 ] Nor do startups, at least in the software business, seem to get sued much by established competitors.  Despite all the patents Microsoft holds, I don't know of an instance where they sued a startup for patent infringement.

而在软件领域，初创公司似乎也很少被那些老牌巨头盯上。就拿 Microsoft（微软）来说，虽然他们手握海量专利，但我还没见过他们为了专利侵权去为难哪家初创公司的先例。

---

Companies like Microsoft and Oracle don't win by winning lawsuits. That's too uncertain.  They win by locking competitors out of their sales channels.  If you do manage to threaten them, they're more likely to buy you than sue you.

像 Microsoft（微软）和 Oracle（甲骨文）这类巨头，从不把输赢押在诉讼上，毕竟变数太大。他们真正的胜招是封锁销售渠道，让对手无路可走。如果你真能撼动他们的地位，比起对簿公堂，他们更倾向于直接把你收编。

---

When you read of big companies filing patent suits against smaller ones, it's usually a big company on the way down, grasping at straws.  For example, Unisys's attempts to enforce their patent on LZW compression.  When you see a big company threatening patent suits, sell.  When a company starts fighting over IP, it's a sign they've lost the real battle, for users.

每当你读到大公司起诉小公司侵犯专利，通常意味着这家巨头已日薄西山，正试图抓牢最后的救命稻草。Unisys 当年强推 LZW 压缩算法专利便是前车之鉴。一旦看到大公司开始挥舞专利大棒，就赶紧抛售它的股票吧。当一家公司沦落到要在知识产权（IP）上斤斤计较时，说明他们已经在真正的战场——也就是用户争夺战中——败下阵来。

---

A company that sues competitors for patent infringement is like a defender who has been beaten so thoroughly that he turns to plead with the referee.  You don't do that if you can still reach the ball, even if you genuinely believe you've been fouled.  So a company threatening patent suits is a company in trouble .

如果一家公司开始控告竞争对手专利侵权，那它就像是在赛场上被过得干干净净、只能转头向裁判求救的防守球员。
只要你还有机会断球，哪怕真觉得自己被撞倒了，也绝不会停下来申诉。
所以，当一家公司祭出专利诉讼作为威胁时，说明它已经深陷泥潭了。

---

When we were working on Viaweb, a bigger company in the e-commerce business was granted a patent on online ordering, or something like that.  I got a call from a VP there asking if we'd like to license it.  I replied that I thought the patent was completely bogus, and would never hold up in court.  "Ok," he replied.  "So, are you guys hiring?" If your startup grows big enough, however, you'll start to get sued, no matter what you do.  If you go public, for example, you'll be sued by multiple patent trolls who hope you'll pay them off to go away.  More on them later.

当年我们在做 Viaweb 的时候，电商领域的一家大公司拿到了一项关于“在线下单”之类的专利。对方的一位副总裁打来电话，问我们要不要买授权。我直接怼了回去，说这专利纯属胡扯，真要对簿公堂绝对站不住脚。他听完回了句：“行吧，那你们公司招人吗？”
不过话说回来，只要初创公司规模做得够大，无论你多守规矩，麻烦都会找上门。比如公司一旦上市，各路“专利流氓”（patent trolls）就会接踵而至，无非是想敲笔竹杠让你破财消灾。关于这帮人，咱们稍后再细聊。

---

In other words, no one will sue you for patent infringement till you have money, and once you have money, people will sue you whether they have grounds to or not.  So I advise fatalism.  Don't waste your time worrying about patent infringement.  You're probably violating a patent every time you tie your shoelaces.  At the start, at least, just worry about making something great and getting lots of users.  If you grow to the point where anyone considers you worth attacking, you're doing well.

说白了，没钱的时候没人理你，可一旦你发了财，不管有没有由头，麻烦都会找上门。所以我劝你佛系一点。别把大好时光浪费在担心专利侵权（Patent Infringement）上，说不定你每系一次鞋带都在侵权。起步阶段，你唯一该操心的是怎么把产品打磨好、把用户量做大。如果哪天你强大到让别人觉得值得动用法律武器来对付你，那说明你确实混出名堂来了。

---

We do advise the companies we fund to apply for patents, but not so they can sue competitors.  Successful startups either get bought or grow into big companies.  If a startup wants to grow into a big company, they should apply for patents to build up the patent portfolio they'll need to maintain an armed truce with other big companies.  If they want to get bought, they should apply for patents because patents are part of the mating dance with acquirers.

我们确实会建议被投公司去申请专利，但这绝非为了鼓励他们四处兴讼。一家成功的初创公司（startup）最终要么走向被收购，要么壮大为行业巨头。若想问鼎大公司之林，就必须通过专利申请来构建防御性的专利组合（patent portfolio），这是与其他大厂维持“武装休战”状态的筹码。而若是为了寻求出售，专利申请同样必不可少，因为它是初创公司与潜在收购者之间博弈试探、暗送秋波的“求偶舞”中不可或缺的一环。

---

Most startups that succeed do it by getting bought, and most acquirers care about patents.  Startup acquisitions are usually a build-vs-buy decision for the acquirer.  Should we buy this little startup or build our own?  And two things, especially, make them decide not to build their own: if you already have a large and rapidly growing user base, and if you have a fairly solid patent application on critical parts of your software.

多数创业公司的成功终点是“被收购”，而买家们往往对专利情有独钟。对收购方而言，这本质上是一场“自研还是外购”的博弈：是亲自动手搞一套，还是直接把这间小公司买下来？通常有两张王牌能打消他们自研的念头：一是你已手握规模庞大且飞速增长的用户群；二是你针对软件的核心环节，早已筑起了坚实的专利（Patent）护城河。

---

There's a third reason big companies should prefer buying to building: that if they built their own, they'd screw it up.  But few big companies are smart enough yet to admit this to themselves.  It's usually the acquirer's engineers who are asked how hard it would be for the company to build their own, and they overestimate their abilities.

大公司宁愿买也不愿做的第三个理由其实很简单：真要自己动手，他们准会搞砸。可惜，没几家大公司能清醒地意识到这一点。每当这种时候，管理层总会去咨询自家的工程师，问问自己研发难度有多大，而那些工程师们又总是迷之自信，高估了自己的本事。

---

[ 4 ] A patent seems to change the balance.  It gives the acquirer an excuse to admit they couldn't copy what you're doing. It may also help them to grasp what's special about your technology. Frankly, it surprises me how small a role patents play in the software business.  It's kind of ironic, considering all the dire things experts say about software patents stifling innovation, but when one looks closely at the software business, the most striking thing is how little patents seem to matter.

[ 4 ] 专利的出现似乎打破了某种平衡。它给了收购方一个台阶下，让他们可以名正言顺地承认自己确实搞不定你的核心技术；同时，它也能帮对方看清你的技术到底“贵”在哪里。坦白说，专利在软件圈的地位之低，一直让我挺意外的。专家们总在危言耸听，说软件专利（Software Patents）会扼杀创新，这事儿听起来挺讽刺——因为当你深挖软件行业就会发现，最离奇的一点恰恰是专利居然如此微不足道。

---

In other fields, companies regularly sue competitors for patent infringement.  For example, the airport baggage scanning business was for many years a cozy duopoly shared between two companies, InVision and L-3.  In 2002 a startup called Reveal appeared, with new technology that let them build scanners a third the size.  They were sued for patent infringement before they'd even released a product.

在其他行业里，公司间因专利纠纷对簿公堂是家常便饭。以机场行李扫描业务为例，这一领域曾长期被 InVision 和 L-3 两大巨头把持，过着舒坦的垄断日子。直到 2002 年，一家叫 Reveal 的初创公司闯入赛道，凭借新技术将扫描仪体积缩减到了原来的三分之一。结果，还没等产品正式面世，Reveal 就被这两家老牌公司以专利侵权为由告上了法庭。

---

You rarely hear that kind of story in our world.  The one example I've found is, embarrassingly enough, Yahoo, which filed a patent suit against a gaming startup called Xfire in 2005.  Xfire doesn't seem to be a very big deal, and it's hard to say why Yahoo felt threatened.  Xfire's VP of engineering had worked at Yahoo on similar stuff-- in fact, he was listed as an inventor on the patent Yahoo sued over-- so perhaps there was something personal about it.  My guess is that someone at Yahoo goofed.  At any rate they didn't pursue the suit very vigorously.

在我们的圈子里，这类故事鲜有耳闻。我能找到的唯一案例，说来挺尴尬，竟然是 Yahoo。2005 年，他们对一家叫 Xfire 的游戏初创公司发起了专利诉讼。Xfire 当时名不见经传，很难理解 Yahoo 为何会感到受威胁。不过，Xfire 的工程副总裁曾在 Yahoo 负责过类似业务，甚至还是那项涉案专利的共同发明人之一，这让整件事带上了一点私人恩怨的味道。我猜可能是 Yahoo 内部有人搞砸了，总之，他们后来并没怎么卖力地打这场官司。

---

Why do patents play so small a role in software?  I can think of three possible reasons. One is that software is so complicated that patents by themselves are not worth very much.  I may be maligning other fields here, but it seems that in most types of engineering you can hand the details of some new technique to a group of medium-high quality people and get the desired result.  For example, if someone develops a new process for smelting ore that gets a better yield, and you assemble a team of qualified experts and tell them about it, they'll be able to get the same yield.  This doesn't seem to work in software.

为什么专利在软件界如此无足轻重？我想大概有三个原因。首先，软件的复杂程度极高，导致单凭专利本身并没有多少含金量。我这么说可能会招致其他领域的不满，但在多数工程学科里，你只要把一项新技术的细节交给一群水准尚可的专业人士，通常就能达成预期目标。比方说，有人发明了一种能提高产出的矿石冶炼（Smelting）新工艺，你只需召集一队专家并告知方案，他们就能复现出同样的产率。然而，这套逻辑在软件世界里似乎完全行不通。

---

Software is so subtle and unpredictable that "qualified experts" don't get you very far. That's why we rarely hear phrases like "qualified expert" in the software business.  What that level of ability can get you is, say, to make your software compatible with some other piece of software-- in eight months, at enormous cost.  To do anything harder you need individual brilliance.  If you assemble a team of qualified experts and tell them to make a new web-based email program, they'll get their asses kicked by a team of inspired nineteen year olds.

软件这东西既玄妙又变幻莫测，光靠所谓的“合格专家”根本成不了气候。这也是为什么在软件圈子里，咱们很少把这个词挂在嘴边。那点儿本事顶多能让你花上八个月的时间和惊人的成本，去搞定两个软件之间的兼容。真要挑战更高难度的活儿，非得靠个人的才华横溢不可。要是你只凑了一帮合格专家去开发一套 Web 端的邮件程序，遇到那群灵感爆发的十九岁天才少年，保准会被虐得体无完肤。

---

Experts can implement, but they can't design . Or rather, expertise in implementation is the only kind most people, including the experts themselves, can measure. [ 5 ] But design is a definite skill.  It's not just an airy intangible.

专家往往长于执行，却拙于设计。更准确地说，执行力是包括专家自身在内的大多数人唯一能量化的指标。然而，设计（Design）其实是一项实实在在的硬技能，绝非那种虚无缥缈、难以捉摸的玄学。

---

Things always seem intangible when you don't understand them. Electricity seemed an airy intangible to most people in 1800.  Who knew there was so much to know about it?  So it is with design. Some people are good at it and some people are bad at it, and there's something very tangible they're good or bad at.

未曾识得庐山真面目时，万物皆如云烟。正如1800年的电，在多数人眼中不过是种虚无的幻象，谁能料到其背后竟藏着如此深奥的乾坤？设计（Design）亦是同理。有人天赋异禀，有人难得其门，但这优劣之分的背后，其实有着实实在在、有迹可循的门道。

---

The reason design counts so much in software is probably that there are fewer constraints than on physical things.  Building physical things is expensive and dangerous.  The space of possible choices is smaller; you tend to have to work as part of a larger group; and you're subject to a lot of regulations.  You don't have any of that if you and a couple friends decide to create a new web-based application.

设计之所以在软件领域举足轻重，大概是因为这里不像物理世界那样束手束脚。制造实物既烧钱又伴随着风险，可供选择的余地很小；你往往得在大团队里循规蹈矩，还要应对层层监管。但如果你只是和三两好友想搞个 Web 应用（Web-based application），这些条条框框便都不复存在了。

---

Because there's so much scope for design in software, a successful application tends to be way more than the sum of its patents.  What protects little companies from being copied by bigger competitors is not just their patents, but the thousand little things the big company will get wrong if they try.

软件设计的世界广阔无垠，一款成功的应用绝非专利的简单堆砌。让小公司在巨头面前站稳脚跟的，除了专利，更是那成百上千个细节——这些微妙之处，大公司即便想抄，也多半会画虎类犬。

---

The second reason patents don't count for much in our world is that startups rarely attack big companies head-on, the way Reveal did. In the software business, startups beat established companies by transcending them.  Startups don't build desktop word processing programs to compete with Microsoft Word.

专利在我们的圈子里没那么重磅，第二个原因在于初创公司很少会像 Reveal 那样去硬刚大公司。在软件行业，后来者击败老牌巨头的秘诀通常是“降维打击”：初创公司绝不会为了挑战 Microsoft Word，而去傻傻地再做一个桌面文档软件。

---

[ 6 ] They build Writely. If this paradigm is crowded, just wait for the next one; they run pretty frequently on this route. Fortunately for startups, big companies are extremely good at denial. If you take the trouble to attack them from an oblique angle, they'll meet you half-way and maneuver to keep you in their blind spot.  To sue a startup would mean admitting it was dangerous, and that often means seeing something the big company doesn't want to see.  IBM used to sue its mainframe competitors regularly, but they didn't bother much about the microcomputer industry because they didn't want to see the threat it posed.  Companies building web based apps are similarly protected from Microsoft, which even now doesn't want to imagine a world in which Windows is irrelevant.

他们打造了 Writely。如果当下的范式已挤满了竞争者，别担心，只需静待下一个；在这个赛道上，机遇的班车往来频繁。初创公司的一大幸事，便是大公司极其擅长“拒绝面对现实”。只要你愿意费些心思从侧翼切入，他们甚至会半推半就地配合你，让自己始终处于你的盲区之中。毕竟，起诉一家初创公司等同于承认其威胁性，而这通常意味着大公司必须直面那些他们避之唯恐不及的真相。当年 IBM 频繁起诉大型机（Mainframe）领域的对手，却对微机（Microcomputer）行业不甚在意，正是因为他们不愿正视其背后的杀机。如今，那些开发 Web 应用的公司也正享受着类似的保护，因为即便是现在的 Microsoft，也依然不愿去想象一个 Windows 变得无足轻重的世界。

---

The third reason patents don't seem to matter very much in software is public opinion-- or rather, hacker opinion.  In a recent interview , Steve Ballmer coyly left open the possibility of attacking Linux on patent grounds.  But I doubt Microsoft would ever be so stupid.

软件专利之所以显得无足轻重，第三个原因在于公众舆论，或者更精准地说，是 Hacker 群体的态度。Steve Ballmer 在近期的采访中含蓄地暗示，不排除会对 Linux 发起专利战，但我怀疑 Microsoft 还不至于蠢到那个份上。

---

They'd face the mother of all boycotts.  And not just from the technical community in general; a lot of their own people would rebel. Good hackers care a lot about matters of principle, and they are highly mobile.  If a company starts misbehaving, smart people won't work there.  For some reason this seems to be more true in software than other businesses.  I don't think it's because hackers have intrinsically higher principles so much as that their skills are easily transferrable.  Perhaps we can split the difference and say that mobility gives hackers the luxury of being principled.

一旦如此，他们将面临史无前例的集体抵制。这不仅源于外部的技术社区，连自家员工也会揭竿而起。顶尖的黑客（hackers）极其看重原则，且有着极强的职场流动性。如果一家公司开始作恶，聪明人绝不会委身其中。不知为何，这种现象在软件业比其他行业更为普遍。我倒不觉得黑客天生就比别人高尚，更多是因为他们的技能极易迁移。或许我们可以换种说法：正是这种来去自如的底气，让黑客们拥有了坚守原则的资本。

---

Google's "don't be evil" policy may for this reason be the most valuable thing they've discovered.  It's very constraining in some ways.  If Google does do something evil, they get doubly whacked for it: once for whatever they did, and again for hypocrisy.  But I think it's worth it.  It helps them to hire the best people, and it's better, even from a purely selfish point of view, to be constrained by principles than by stupidity.

谷歌那条“不作恶”（Don't be evil）的信条，或许正是他们发掘出的最有价值的财富。从某些角度看，这无异于作茧自缚——一旦谷歌真的晚节不保，就会遭到双重清算：一是因为恶行本身，二是因为言行不一。但我认为这代价花得值。它能帮公司招揽到顶尖人才；而且即便退一万步说，纯粹从利己的角度出发，受制于原则也总好过受困于愚蠢。

---

(I wish someone would get this point across to the present administration.) I'm not sure what the proportions are of the preceding three ingredients, but the custom among the big companies seems to be not to sue the small ones, and the startups are mostly too busy and too poor to sue one another.  So despite the huge number of software patents there's not a lot of suing going on.  With one exception: patent trolls.

(我真希望有人能把这层意思带给当届政府。)我拿不准上述三个因素的具体配比，但大公司之间似乎有个不成文的规矩，就是不去难为小公司；而初创公司(startups)大多正处于疲于奔命又囊中羞涩的阶段，根本没心思互相掐架。所以，哪怕软件专利多如牛毛，法庭上其实还算清静。当然，这得除去一个例外：那些专门碰瓷的专利流氓(patent trolls)。

---

Patent trolls are companies consisting mainly of lawyers whose whole business is to accumulate patents and threaten to sue companies who actually make things.  Patent trolls, it seems safe to say, are evil.  I feel a bit stupid saying that, because when you're saying something that Richard Stallman and Bill Gates would both agree with, you must be perilously close to tautologies.

所谓的“专利流氓”（Patent trolls），其实就是一群由律师撑起的公司。他们不搞生产，专门靠囤积专利去敲诈那些实干的企业。可以毫不夸张地说，这帮人简直是行业毒瘤。说这话时我甚至觉得自己有点冒傻气——毕竟，能让 Richard Stallman 和 Bill Gates 这两位死对头都达成共识的事，那基本就是显而易见的废话了。

---

The CEO of Forgent, one of the most notorious patent trolls, says that what his company does is "the American way." Actually that's not true. The American way is to make money by creating wealth , not by suing people.

作为臭名昭著的“专利流氓”（patent troll），Forgent 公司的 CEO 标榜自家的行径是所谓的“美国精神”。但这纯属无稽之谈。真正的美国精神，应当是靠创造财富来立身，而非靠打官司发财。

---

[ 7 ] What companies like Forgent do is actually the proto-industrial way.  In the period just before the industrial revolution, some of the greatest fortunes in countries like England and France were made by courtiers who extracted some lucrative right from the crown-- like the right to collect taxes on the import of silk-- and then used this to squeeze money from the merchants in that business.  So when people compare patent trolls to the mafia, they're more right than they know, because the mafia too are not merely bad, but bad specifically in the sense of being an obsolete business model.

Forgent 这类公司的行径，本质上是前工业时代的做派。回溯工业革命前夕，英法等国的大笔财富往往掌握在弄臣手中，他们通过从王室攫取某种特许经营权（如丝绸进口的征税权），转头便向圈内的正经商人敲骨吸髓。所以，当人们把专利流氓（Patent Trolls）比作黑手党时，这比喻比预想的还要传神——黑手党之恶不只是在于坏，更在于他们本质上是一种早已过时的商业模式。

---

Patent trolls seem to have caught big companies by surprise.  In the last couple years they've extracted hundreds of millions of dollars from them.  Patent trolls are hard to fight precisely because they create nothing.  Big companies are safe from being sued by other big companies because they can threaten a counter-suit.  But because patent trolls don't make anything, there's nothing they can be sued for.  I predict this loophole will get closed fairly quickly, at least by legal standards.  It's clearly an abuse of the system, and the victims are powerful.

这些专利流氓（Patent trolls）打得大公司们有点措手不及，短短几年就从这些巨头身上刮走了数亿美元。之所以难缠，关键在于他们压根不搞生产：大公司之间往往能达成某种互不侵犯的平衡，毕竟谁被告了都能反手诉回去，但专利流氓手里没实业，你根本抓不到他们的痛脚。我估计这个法律漏洞很快就会被堵上，至少在法律程序的推进范围内会很快，因为这明摆着是在钻制度的空子，而且这次吃亏的可是那些惹不起的权势巨头。

---

[ 8 ] But evil as patent trolls are, I don't think they hamper innovation much.  They don't sue till a startup has made money, and by that point the innovation that generated it has already happened.  I can't think of a startup that avoided working on some problem because of patent trolls.

尽管专利流氓（patent trolls）声名狼藉，但我并不觉得他们对创新构成了多大阻碍。这类人往往不见兔子不撒网，非得等初创公司赚了钱才找上门来，而此时那些驱动增长的创新早已尘埃落定。在我的印象里，还没有哪家公司会因为畏惧专利流氓，就对某个技术难题绕道而行。

---

So much for hockey as the game is played now.  What about the more theoretical question of whether hockey would be a better game without checking?  Do patents encourage or discourage innovation? This is a very hard question to answer in the general case.  People write whole books on the topic.  One of my main hobbies is the history of technology, and even though I've studied the subject for years, it would take me several weeks of research to be able to say whether patents have in general been a net win.

聊完现行的冰球规则，我们不妨探讨一个更具理论色彩的话题：如果冰球赛场上不再有身体冲撞（checking），这项运动是否会变得更有魅力？这就像在问，专利制度究竟是在推动还是在阻碍创新？在宏观层面，这实在是个无解的难题，甚至有人为此著书立说。我平日里的一大爱好就是钻研技术史，可即便在这个领域浸淫多年，若真要给专利制度的利弊得失（net win）盖棺定论，恐怕也得关起门来研究上好几周才行。

---

One thing I can say is that 99.9% of the people who express opinions on the subject do it not based on such research, but out of a kind of religious conviction.  At least, that's the polite way of putting it; the colloquial version involves speech coming out of organs not designed for that purpose.

说实话，这类话题下 99.9% 的言论并非源自严谨的研究，而更像是一种“宗教信仰”式的执念。这还是往好听了说；要是按大白话来讲，那些话简直就像是没长嘴的地方喷出来的。

---

Whether they encourage innovation or not, patents were at least intended to.  You don't get a patent for nothing.  In return for the exclusive right to use an idea, you have to publish it, and it was largely to encourage such openness that patents were established.

且不论专利在现实中是否真的推动了创新，其初衷至少是好的。
专利并非无偿的馈赠。作为获得一项创意排他性使用权（Exclusive right）的代价，你必须向公众披露其细节；而专利制度之所以诞生，很大程度上正是为了鼓励这种毫无保留的分享。

---

Before patents, people protected ideas by keeping them secret.  With patents, central governments said, in effect, if you tell everyone your idea, we'll protect it for you.  There is a parallel here to the rise of civil order, which happened at roughly the same time.

在专利制度诞生前，守住秘密是保护创意的唯一手段。后来，政府通过专利法向世人许诺：只要你愿意公开创意，国家便为你保驾护航。这种逻辑的转变，恰好与那个时代社会秩序（civil order）的构建逻辑如出一辙。

---

Before central governments were powerful enough to enforce order, rich people had private armies.  As governments got more powerful, they gradually compelled magnates to cede most responsibility for protecting them.  (Magnates still have bodyguards, but no longer to protect them from other magnates.) Patents, like police, are involved in many abuses.  But in both cases the default is something worse. The choice is not "patents or freedom?" any more than it is "police or freedom?" The actual questions are respectively "patents or secrecy?" and "police or gangs?" As with gangs, we have some idea what secrecy would be like, because that's how things used to be.  The economy of medieval Europe was divided up into little tribes, each jealously guarding their privileges and secrets.  In Shakespeare's time, "mystery" was synonymous with "craft."   Even today we can see an echo of the secrecy of medieval guilds, in the now pointless secrecy of the Masons.

在中央政府尚不足以维持秩序的年代，有钱人往往豢养私兵。随着政权壮大，政府逐渐迫使这些权贵（Magnates）交出大部分防卫权。虽说权贵如今仍有保镖，但那已不再是为了防范同类。专利制度与警察系统类似，都存在诸多弊端，但若失去它们，现状只会更糟。我们面临的选择并非“要专利还是要自由”，正如我们不会问“要警察还是要自由”。真正的博弈在于：是选择“专利还是守秘”，以及“警察还是帮派”。正如我们对帮派并不陌生，我们也见识过“守秘”统治下的世界，因为历史本就如此。中世纪欧洲的经济被割裂成一个个小部落，各方都小心翼翼地守护着自家的特权与秘辛。在莎士比亚（Shakespeare）时代，“mystery”（奥秘）一词甚至就是“craft”（手艺）的同义词。即便在今天，透过共济会（Masons）那些已无实际意义的仪式，我们仍能窥见中世纪行会时代那种守口如瓶的遗风。

---

The most memorable example of medieval industrial secrecy is probably Venice, which forbade glassblowers to leave the city, and sent assassins after those who tried.  We might like to think we wouldn't go so far, but the movie industry has already tried to pass laws prescribing three year prison terms just for putting movies on public networks.  Want to try a frightening thought experiment? If the movie industry could have any law they wanted, where would they stop?  Short of the death penalty, one assumes, but how close would they get?

聊到中世纪对工业机密的严防死守，最出名的例子莫过于威尼斯（Venice）了。当年，城邦严禁玻璃吹制工擅自离境，甚至会派刺客跨国追杀逃跑者。我们或许觉得现代社会不至于如此极端，但看看电影产业吧，他们曾试图推动立法，仅因在公共网络上传电影就要判处三年徒刑。不妨大胆做个令人胆寒的思想实验：如果法律能完全按电影大亨们的意志来制定，他们的贪婪会有底线吗？想必除了死刑，他们什么都干得出来，但问题是，他们离那条红线究竟还差几步？

---

Even worse than the spectacular abuses might be the overall decrease in efficiency that would accompany increased secrecy.  As anyone who has dealt with organizations that operate on a "need to know" basis can attest, dividing information up into little cells is terribly inefficient.  The flaw in the "need to know" principle is that you don't know who needs to know something.  An idea from one area might spark a great discovery in another.  But the discoverer doesn't know he needs to know it.

相比那些令人咋舌的权力滥用，更隐蔽的代价或许是保密制度对效率的全面侵蚀。正如那些曾与“按需知密（need to know）”组织打交道的人所感叹的那样，将信息切碎并封锁在孤岛中简直是效率的噩梦。这种原则存在一个逻辑死结：你无法预判谁才是那个真正需要信息的人。某个领域的灵光一现，往往能点燃另一个领域的伟大发现；可悲的是，那位天才甚至无从知晓，自己正渴求着那份被锁起来的灵感。

---

If secrecy were the only protection for ideas, companies wouldn't just have to be secretive with other companies; they'd have to be secretive internally.  This would encourage what is already the worst trait of big companies.

假如保护创意的手段只剩下了“保密”这一条，那么公司不仅得防着对手，还得在内部严防死守。这只会让大公司本就存在的那些积弊变本加厉。

---

I'm not saying secrecy would be worse than patents, just that we couldn't discard patents for free.  Businesses would become more secretive to compensate, and in some fields this might get ugly. Nor am I defending the current patent system.  There is clearly a lot that's broken about it.   But the breakage seems to affect software less than most other fields.

我并非断言保密比专利更糟糕，只是想说明废除专利制度并非没有代价。为了弥补损失，企业会变得愈发谨小慎微，在某些领域，这种过度保密的倾向可能会演变得相当难看。我同样无意为现行的专利制度（Patents）辩护，它显然已是积重难返。只不过，这种制度性的崩坏对软件行业的影响，似乎比对其他大多数领域要轻微一些。

---

In the software business I know from experience whether patents encourage or discourage innovation, and the answer is the type that people who like to argue about public policy least like to hear: they don't affect innovation much, one way or the other.  Most innovation in the software business happens in startups, and startups should simply ignore other companies' patents.  At least, that's what we advise, and we bet money on that advice.

深耕软件行业多年，专利对创新到底是推手还是绊脚石，我心里很清楚。但这个答案恐怕会让那些热衷政策辩论的人大失所望：专利其实无关痛痒，怎么看影响都微乎其微。
毕竟，软件行业的创新火种大都藏在初创公司（startups）里，而对这些公司来说，无视大厂的专利屏障才是上策。
至少我们一直是这么建议的，而且我们正拿着真金白银的投资，为这个观点买单。

---

The only real role of patents, for most startups, is as an element of the mating dance with acquirers.  There patents do help a little. And so they do encourage innovation indirectly, in that they give more power to startups, which is where, pound for pound, the most innovation happens.  But even in the mating dance, patents are of secondary importance.  It matters more to make something great and get a lot of users.

对多数初创公司而言，专利唯一的实效在于增加被收购时的谈判筹码，就像求偶舞中的一种点缀。在这种场合，专利确实能帮上一点忙，也因此间接推动了创新——通过为初创公司赋能，毕竟论及单位产出，这里才是创新最密集的高地。不过，即便在这一博弈过程中，专利也并非主角。真正要紧的，始终是打造出惊艳的产品并赢得海量用户。

---

Notes [ 1 ] You have to be careful here, because a great discovery often seems obvious in retrospect.  One-click ordering, however, is not such a discovery. [ 2 ] "Turn the other cheek" skirts the issue; the critical question is not how to deal with slaps, but sword thrusts.

这点你得留神，因为伟大的发现事后看往往都像秃子上的虱子一样显而易见。但“一键下单”（One-click ordering）可不属于这类发现。

---

[ 3 ] Applying for a patent is now very slow, but it might actually be bad if that got fixed.  At the moment the time it takes to get a patent is conveniently just longer than the time it takes a startup to succeed or fail.

如今申请专利的周期漫长得惊人，但如果这种低效被治好了，恐怕反而是件坏事。目前这种节奏其实挺“凑巧”：拿到专利的时间，恰好比一家初创公司（startup）决出胜负的时间还要长那么一点。

---

[ 4 ] Instead of the canonical "could you build this?" maybe the corp dev guys should be asking "will you build this?" or even "why haven't you already built this?" [ 5 ] Design ability is so hard to measure that you can't even trust the design world's internal standards.  You can't assume that someone with a degree in design is any good at design, or that an eminent designer is any better than his peers.  If that worked, any company could build products as good as Apple's just by hiring sufficiently qualified designers.

[ 4 ] 与其纠结于那句老掉牙的“你们能造出这玩意儿吗？”，企业发展（Corp Dev）部门或许更该追问：“你们打算造吗？”甚至，“为什么你们还没把它造出来？” [ 5 ] 设计水平这件事实在太难量化，甚至连设计圈的那套内部标准都不靠谱。你不能想当然地认为拿了学位就懂设计，或是成名大师就一定比同行高明。如果真能按图索骥，那任何公司只要雇几个资历够深的专家，不就能做出像苹果（Apple）那样惊艳的产品了吗？

---

[ 6 ] If anyone wanted to try, we'd be interested to hear from them. I suspect it's one of those things that's not as hard as everyone assumes. [ 7 ] Patent trolls can't even claim, like speculators, that they "create" liquidity.

如果有谁愿意放手一试，我们随时欢迎来聊聊。我直觉这事儿其实没大家想的那么棘手。
说到底，那些专利流氓（Patent trolls）还不如投机客，起码后者还能厚着脸皮说自己在“创造流动性”，而他们连这块遮羞布都没有。

---

[ 8 ] If big companies don't want to wait for the government to take action, there is a way to fight back themselves.  For a long time I thought there wasn't, because there was nothing to grab onto. But there is one resource patent trolls need: lawyers.  Big technology companies between them generate a lot of legal business.  If they agreed among themselves never to do business with any firm employing anyone who had worked for a patent troll, either as an employee or as outside counsel, they could probably starve the trolls of the lawyers they need.

[ 8 ] 若大公司不愿坐等政府出手，完全可以主动反击。我曾一度认为这事无解，因为对方就像泥鳅一样让人抓不住把柄。但别忘了，专利流氓（Patent Trolls）命脉里少不了一样资源：律师。科技巨头们手握海量的法律业务，如果大家能达成同盟，集体封杀那些雇佣过“流氓帮凶”——无论对方曾是其内部员工还是外部顾问——的律所，或许就能釜底抽薪，让这些专利流氓陷入无律所可用的境地。

---

Thanks to Dan Bloomberg, Paul Buchheit, Sarah Harlin, Jessica Livingston, and Peter Norvig for reading drafts of this, to Joel Lehrer and Peter Eng for answering my questions about patents, and to Ankur Pansari for inviting me to speak.

这里的成文离不开许多朋友的帮助：感谢 Dan Bloomberg、Paul Buchheit、Sarah Harlin、Jessica Livingston 以及 Peter Norvig 费心审阅草稿；感谢 Joel Lehrer 和 Peter Eng 悉心解答我关于专利方面的疑问；最后，还要特别感谢 Ankur Pansari 的盛情邀约，让我有机会在此分享。

---

Japanese Translation

日文译稿

---
