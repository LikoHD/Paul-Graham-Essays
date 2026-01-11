---
title: "The Hardest Lessons for Startups to Learn"
title_zh: "初创企业最难学到的教训"
slug: startuplessons
date: "April 2006"
url: https://www.paulgraham.com/startuplessons.html
---

# The Hardest Lessons for Startups to Learn
## 初创企业最难学到的教训

(This essay is derived from a talk at the 2006 Startup School .) The startups we've funded so far are pretty quick, but they seem quicker to learn some lessons than others.  I think it's because some things about startups are kind of counterintuitive.

(本文根据 2006 年 Startup School 的一次演讲整理而成。) 在我们资助过的初创公司里，大家行动力都很强，但在领悟某些道理时，总有些公司比其他公司开窍更快。我想，这大概是因为创业中的有些规律本身就是反直觉的。

---

We've now invested in enough companies that I've learned a trick for determining which points are the counterintuitive ones: they're the ones I have to keep repeating. So I'm going to number these points, and maybe with future startups I'll be able to pull off a form of Huffman coding. I'll make them all read this, and then instead of nagging them in detail, I'll just be able to say: number four!

投过的公司多了，我总结出一个判断哪些道理“反直觉”的小窍门：看哪些话是我必须翻来覆去讲的。因此，我决定给这些要点排上号。以后再带创业公司，我也许能玩点“霍夫曼编码”（Huffman coding）的套路——先让他们通读此文，往后我也省得磨破嘴皮子，直接甩出一句：看第四条！

---

1. Release Early. The thing I probably repeat most is this recipe for a startup: get a version 1 out fast, then improve it based on users' reactions. By "release early" I don't mean you should release something full of bugs, but that you should release something minimal.  Users hate bugs, but they don't seem to mind a minimal version 1, if there's more coming soon.

尽早交付。在创业这件事上，我念叨最多的秘诀就是：先快速捣鼓出一个 V1 版本，再根据用户的反馈迭代。我所谓的“尽早发布”并不是让你扔出一个满是 Bug 的半成品，而是要做一个足够精简的 MVP (Minimal Viable Product)。用户固然反感漏洞，但只要后续更新跟得上，他们其实并不介意初版的功能简陋一些。

---

There are several reasons it pays to get version 1 done fast.  One is that this is simply the right way to write software, whether for a startup or not.  I've been repeating that since 1993, and I haven't seen much since to contradict it.  I've seen a lot of startups die because they were too slow to release stuff, and none because they were too quick.

快速交付 1.0 版本之所以重要，原因有很多。首先，这本就是开发软件的正道，无论你是否在创业。自 1993 年起我就反复强调这一点，至今也没见到什么能推翻它的证据。在我的观察中，无数创业公司因动作太慢、迟迟不发布产品而折戟沉沙，但还没见过哪家公司是因为跑得太快而倒下的。

---

[ 1 ] One of the things that will surprise you if you build something popular is that you won't know your users. Reddit now has almost half a million unique visitors a month.  Who are all those people?  They have no idea.  No web startup does.  And since you don't know your users, it's dangerous to guess what they'll like.  Better to release something and let them tell you.

当你做出了一款爆红的产品，你会惊讶地发现，自己对用户其实一无所知。Reddit 现在的月独立访客（Unique Visitors）已接近五十万，但这群人究竟是谁？我们毫无头绪，其实任何一家互联网初创公司都一样。既然摸不透用户的底细，凭空揣测他们的喜好就很危险。更明智的做法是先跑出个原型，剩下的交给用户，让他们用脚投票来告诉你答案。

---

Wufoo took this to heart and released their form-builder before the underlying database.  You can't even drive the thing yet, but 83,000 people came to sit in the driver's seat and hold the steering wheel.  And Wufoo got valuable feedback from it: Linux users complained they used too much Flash, so they rewrote their software not to.  If they'd waited to release everything at once, they wouldn't have discovered this problem till it was more deeply wired in.

Wufoo 把这个理念记在了心里：在底层数据库还没影儿的时候，他们就先把表单生成器（form-builder）发布了。那时候这玩意儿甚至还没法发动，但居然有 8.3 万人兴致勃勃地钻进驾驶座，像模像样地握着方向盘体验。Wufoo 借此收获了极具价值的反馈：Linux 用户吐槽 Flash 用得太重了，于是他们果断重写代码把 Flash 撤了下来。试想一下，如果他们非要憋到大功告成才发布，恐怕等发现这个问题时，它早已深陷系统底层、积重难返了。

---

Even if you had no users, it would still be important to release quickly, because for a startup the initial release acts as a shakedown cruise.  If anything major is broken-- if the idea's no good, for example, or the founders hate one another-- the stress of getting that first version out will expose it.  And if you have such problems you want to find them early.

哪怕还没攒下半个用户，你也得尽快把产品推向市场。对创业公司（Startup）而言，首发版本就像是一场“拉练试航”。如果公司根基上有啥致命伤——比如点子本身就是个伪命题，或者创始成员之间已经貌合神离——那么冲刺首版时的那股高压，准能让这些烂摊子现出原形。既然隐患迟早要爆发，那自然是越早发现越好。

---

Perhaps the most important reason to release early, though, is that it makes you work harder.  When you're working on something that isn't released, problems are intriguing.  In something that's out there, problems are alarming.  There is a lot more urgency once you release.  And I think that's precisely why people put it off.  They know they'll have to work a lot harder once they do.

其实尽早发布最关键的一点在于，它能逼你一把。东西还没上线时，出点问题顶多算个值得琢磨的挑战；可一旦推向市场，任何瑕疵都会变成让人冷汗直流的警报。这种紧迫感在发布后会陡增，而这也正是大家迟迟不愿收尾的原因——潜意识里，谁都清楚一旦开了张，就得真正拼命了。


---

[ 2 ] 2. Keep Pumping Out Features. Of course, "release early" has a second component, without which it would be bad advice.  If you're going to start with something that doesn't do much, you better improve it fast.

[ 2 ] 2. 保持高频的功能产出。当然，“及早发布”（release early）还有另一层必要的含义，否则这就成了一个馊主意。既然你选择以一个尚显单薄的产品起步，那就必须跑得够快，不断对其进行迭代完善。

---

What I find myself repeating is "pump out features."  And this rule isn't just for the initial stages.  This is something all startups should do for as long as they want to be considered startups. I don't mean, of course, that you should make your application ever more complex.  By "feature" I mean one unit of hacking-- one quantum of making users' lives better.

我常挂在嘴边的一句话是：“别停下，去开发新功能。”这不只是给初创期公司的建议，只要一家公司还想保有初创公司（startups）的灵魂，就该始终如一。当然，我并不是在鼓吹把产品做得臃肿复杂。我所谓的“功能”（feature），是指一次纯粹的代码敲击（hacking）——一个改善用户体验的最小增量。

---

As with exercise, improvements beget improvements.  If you run every day, you'll probably feel like running tomorrow.  But if you skip running for a couple weeks, it will be an effort to drag yourself out.  So it is with hacking: the more ideas you implement, the more ideas you'll have.  You should make your system better at least in some small way every day or two.

进步就像健身，是会产生惯性的。当你坚持每天晨跑，明天出发便顺理成章；可一旦松懈几周，再想迈出门槛就得费九牛二虎之力。编程开发（Hacking）亦是同理：付诸实践的灵感越多，涌现的新思绪就越活跃。哪怕只是微小的修补，也请务必保持每一两日精进一次系统的节奏。

---

This is not just a good way to get development done; it is also a form of marketing.  Users love a site that's constantly improving. In fact, users expect a site to improve.  Imagine if you visited a site that seemed very good, and then returned two months later and not one thing had changed.  Wouldn't it start to seem lame?

这种做法不仅是推进开发的良方，更是一种高明的营销手段。用户天生青睐那些日新月异的网站。事实上，持续进化本就是用户的基本预期。试想一下，如果你发现一个网站初见时惊艳不已，两个月后重访却依然故我、毫无长进，你是否会觉得它已开始显得暮气沉沉，甚至有些索然无味？

---

[ 3 ] They'll like you even better when you improve in response to their comments, because customers are used to companies ignoring them. If you're the rare exception-- a company that actually listens-- you'll generate fanatical loyalty.  You won't need to advertise, because your users will do it for you.

若能针对用户的反馈不断迭代，他们对你的好感会倍增，毕竟大多数公司对用户心声都表现得极其冷漠。如果你能成为那个愿意俯下身子倾听的异类，便能收获一批死忠粉。到那时，你根本无需操心广告，用户自会成为你最狂热的代言人。

---

This seems obvious too, so why do I have to keep repeating it?  I think the problem here is that people get used to how things are. Once a product gets past the stage where it has glaring flaws, you start to get used to it, and gradually whatever features it happens to have become its identity.  For example, I doubt many people at Yahoo (or Google for that matter) realized how much better web mail could be till Paul Buchheit showed them.

这道理听起来显而易见，可为什么我还得翻来覆去地讲？我觉得症结在于人们太容易安于现状。当一款产品摆脱了那些如鲠在喉的硬伤，你就会慢慢对它习以为常，久而久之，它现有的那些功能反而成了它定义的边界。就拿网页邮件（Web Mail）来说，在 Paul Buchheit 把划时代的作品甩到桌上之前，恐怕连 Yahoo 甚至 Google 的精英们都没意识到，这东西竟然还能做得这么好。

---

I think the solution is to assume that anything you've made is far short of what it could be.  Force yourself, as a sort of intellectual exercise, to keep thinking of improvements.  Ok, sure, what you have is perfect.  But if you had to change something, what would it be?

我觉得秘诀在于，永远假设你的作品还有巨大的提升空间。把它当成一种头脑体操，强迫自己不停地去挖掘改进点。没错，眼下的东西确实已经很棒了，但如果非要你动一刀，你会从哪儿下手？

---

If your product seems finished, there are two possible explanations: (a) it is finished, or (b) you lack imagination.  Experience suggests (b) is a thousand times more likely. 3. Make Users Happy. Improving constantly is an instance of a more general rule: make users happy.  One thing all startups have in common is that they can't force anyone to do anything.  They can't force anyone to use their software, and they can't force anyone to do deals with them.

当你觉得产品已经大功告成时，原因通常只有两个：要么它真的完美了，要么是你缺乏想象力。而经验告诉我们，后者的概率往往比前者高出千倍。3. 讨好你的用户。持续的迭代其实遵循着一个更普适的准则：让用户感到满意。初创公司 (Startups) 都有一个共同的局限，那就是你无法强迫任何人做任何事——你没法强迫别人用你的软件，也没法强迫别人和你谈生意。

---

A startup has to sing for its supper.  That's why the successful ones make great things.  They have to, or die. When you're running a startup you feel like a little bit of debris blown about by powerful winds.  The most powerful wind is users.

创业公司（Startup）必须凭本事讨饭吃，这也是成功者总能成就伟业的原因：不登峰造极，便只有死路一条。经营一家公司时，你常会觉得自己宛如强风中飘摇的一粒微尘，而那股最强劲的风，便是用户。

---

They can either catch you and loft you up into the sky, as they did with Google, or leave you flat on the pavement, as they do with most startups.  Users are a fickle wind, but more powerful than any other.  If they take you up, no competitor can keep you down.

用户就像一阵变幻莫测的风，其伟力却胜过万物。他们既能像成就 Google 那样将你送上青云，也能像对待大多数初创公司（startups）一般，让你重重摔在路面。可一旦这股风带你腾飞，便再无对手能将你阻挡。

---

As a little piece of debris, the rational thing for you to do is not to lie flat, but to curl yourself into a shape the wind will catch. I like the wind metaphor because it reminds you how impersonal the stream of traffic is.  The vast majority of people who visit your site will be casual visitors.  It's them you have to design your site for.  The people who really care will find what they want by themselves.

作为一颗微不足道的尘埃，理性的选择并非原地躺平，而是要把自己蜷成一个容易乘风而起的形状。我钟情于“风”这个比喻，因为它能让你时刻清醒：流量的潮汐从不因人而异。造访你网站的绝大多数人不过是行色匆匆的过客，而你的设计正是要为他们服务。至于那些真正懂你的人，无论如何都会自己找到心之所向。


---

The median visitor will arrive with their finger poised on the Back button.  Think about your own experience: most links you follow lead to something lame.  Anyone who has used the web for more than a couple weeks has been trained to click on Back after following a link.  So your site has to say "Wait!  Don't click on Back.  This site isn't lame.  Look at this, for example." There are two things you have to do to make people pause.  The most important is to explain, as concisely as possible, what the hell your site is about.  How often have you visited a site that seemed to assume you already knew what they did?  For example, the corporate site that says the company makes enterprise content management solutions for business that enable organizations to unify people, content and processes to minimize business risk, accelerate time-to-value and sustain lower total cost of ownership.

大多数访客在进入你页面的一瞬间，手指其实就扣在“返回”键上。回想一下你自己的上网经历：点开的链接十有八九都挺令人失望的。只要冲浪超过两周，谁都会养成那种“点开即撤”的条件反射。因此，你的网站必须大声留住他们：“等等！先别走，这儿真有点东西，不信你看。”想让用户驻足，你得做对两件事，而重中之重就是用最精炼的语言讲清楚你到底是做什么的。你是不是经常遇到那种自视甚高的网站，默认你早就对他们了如指掌？比如那种典型的企业官网，满嘴都是：“我们为商务领域提供企业内容管理（ECM）解决方案，旨在整合人员、内容与流程，助力组织规避业务风险、加速价值实现并持续降低总体拥有成本（TCO）。”

---

An established company may get away with such an opaque description, but no startup can.  A startup should be able to explain in one or two sentences exactly what it does. [ 4 ] And not just to users.  You need this for everyone: investors, acquirers, partners, reporters, potential employees, and even current employees.  You probably shouldn't even start a company to do something that can't be described compellingly in one or two sentences.

根基深厚的大公司或许还能靠模棱两可的描述混过去，但初创公司（Startup）绝无此种特权。你必须能用一两句短小精悍的话，把公司业务说得透彻明白。[ 4 ] 这不仅是说给用户听的，你面对投资者、收购方、合作伙伴、媒体、潜在员工甚至自家员工时，都需要这套话术。说真的，如果一件事无法在寥寥数语间讲得动人，或许你从一开始就不该为了它去创业。

---

The other thing I repeat is to give people everything you've got, right away.  If you have something impressive, try to put it on the front page, because that's the only one most visitors will see. Though indeed there's a paradox here: the more you push the good stuff toward the front, the more likely visitors are to explore further.

我常挂在嘴边的另一件事是：别藏着掖着，好东西要立刻顶上去。如果你手头有拿得出手的成果，一定要放在首页（Front page），因为大多数访客也就看这一眼。这其实有个奇妙的悖论：你越是把精华往首页堆，访客反而越有兴致往深处挖。

---

[ 5 ] In the best case these two suggestions get combined: you tell visitors what your site is about by showing them.  One of the standard pieces of advice in fiction writing is "show, don't tell." Don't say that a character's angry; have him grind his teeth, or break his pencil in half.  Nothing will explain what your site does so well as using it.

[ 5 ] 最理想的做法是将这两条建议合二为一：与其空口介绍，不如直接向访客演示网站的用途。正如小说创作中那条金科玉律所言——“展示，而非直白陈述（Show, don't tell）”。与其苍白地描写角色正在生气，不如写他咬紧牙关，或是咔嚓一声折断手中的铅笔。没有什么比让用户亲身体验，更能直观地解释网站的价值了。

---

The industry term here is "conversion."  The job of your site is to convert casual visitors into users-- whatever your definition of a user is.  You can measure this in your growth rate.  Either your site is catching on, or it isn't, and you must know which.  If you have decent growth, you'll win in the end, no matter how obscure you are now.  And if you don't, you need to fix something.

行业内把这个过程称为“转化（conversion）”。你网站的核心使命，就是把那些随手点进来的访客变成真正的“用户”——至于你怎么定义用户并不重要。衡量这项工作成效的唯一指标就是增长率。你的产品到底是在风靡流行，还是在原地踏步，你心里必须有个准数。只要增长势头稳健，哪怕现在再默默无闻，最后赢的一定是你；反之，如果数据上不去，你就得赶紧找找问题出在哪了。

---

4. Fear the Right Things. Another thing I find myself saying a lot is "don't worry."  Actually, it's more often "don't worry about this; worry about that instead." Startups are right to be paranoid, but they sometimes fear the wrong things.

4. 敬畏该敬畏的事。我常挂在嘴边的另一句话是“别担心”。准确来说，应该是“别为这事发愁，去操心那件事”。初创公司（Startups）保持危机感固然没错，但他们有时会焦虑错了对象。

---

Most visible disasters are not so alarming as they seem.  Disasters are normal in a startup: a founder quits, you discover a patent that covers what you're doing, your servers keep crashing, you run into an insoluble technical problem, you have to change your name, a deal falls through-- these are all par for the course.  They won't kill you unless you let them.

大多数摆在明面上的危机，其实都没看上去那么吓人。在创业公司里，麻烦才是常态：创始人散伙、发现业务撞上了别人的专利、服务器宕机不断、技术瓶颈无法突破、被迫改名、合作谈崩……这些不过是必经的坎坷。只要你不认怂，这些坎儿就都要不了你的命。


---

Nor will most competitors.  A lot of startups worry "what if Google builds something like us?"  Actually big companies are not the ones you have to worry about-- not even Google.  The people at Google are smart, but no smarter than you; they're not as motivated, because Google is not going to go out of business if this one product fails; and even at Google they have a lot of bureaucracy to slow them down.

大多数竞争对手其实也不足为惧。很多初创公司总在担心：“要是 Google 也做这一块怎么办？”事实上，大公司从来不是你真正的威胁，即便是 Google 也一样。那里的人确实聪明，但绝不比你高明；他们的斗志也没你旺盛，毕竟哪怕这个产品做砸了，Google 也不会倒闭；更何况，即便强如 Google，内部错综复杂的官僚程序也会拖慢他们的脚步。

---

What you should fear, as a startup, is not the established players, but other startups you don't know exist yet.  They're way more dangerous than Google because, like you, they're cornered animals. Looking just at existing competitors can give you a false sense of security.  You should compete against what someone else could be doing, not just what you can see people doing.  A corollary is that you shouldn't relax just because you have no visible competitors yet.  No matter what your idea, there's someone else out there working on the same thing.

作为创业者，你的威胁并非来自那些成名已久的巨头，而是此时正潜伏在暗处、你甚至尚未察觉的初创同行。他们比 Google 危险得多，因为正如你一样，他们也是身处绝境、放手一搏的困兽。如果只盯着眼前的对手，你会产生一种虚假的安全感。你真正的竞争对手，是别人“可能”正在秘密筹划的动作，而非摆在台面上的招式。由此推论，即便放眼望去空无一人，你也不敢有丝毫懈怠。无论你的创意多么独特，这世上总有另一个人正和你钻研着同样的事情。


---

That's the downside of it being easier to start a startup: more people are doing it.  But I disagree with Caterina Fake when she says that makes this a bad time to start a startup.  More people are starting startups, but not as many more as could.  Most college graduates still think they have to get a job.  The average person can't ignore something that's been beaten into their head since they were three just because serving web pages recently got a lot cheaper.

降低创业门槛的代价显而易见：入场的人变多了。但我并不认同 Caterina Fake 的观点，她觉得这意味着创业的黄金时代已过。诚然，创业者在增加，但远未达到饱和。大多数毕业生依然被“找份正经工作”的执念所束缚。毕竟，即便如今托管网站的成本已大幅下降，普通人也很难仅凭这一点，就打破三岁起便被灌输进脑海的思维定式。


---

And in any case, competitors are not the biggest threat.  Way more startups hose themselves than get crushed by competitors.  There are a lot of ways to do it, but the three main ones are internal disputes, inertia, and ignoring users.  Each is, by itself, enough to kill you.  But if I had to pick the worst, it would be ignoring users.  If you want a recipe for a startup that's going to die, here it is: a couple of founders who have some great idea they know everyone is going to love, and that's what they're going to build, no matter what.

况且，竞争对手从来都不是最大的威胁。事实上，把自己搞砸的公司远比被对手干掉的要多。自毁长城的方式五花八门，但最致命的有三点：内耗、因循守旧以及无视用户。这三者中的任何一项都足以让一家公司夭折。但若要论谁最致命，莫过于对用户的漠视。如果你想要一份让初创公司必死无疑的“秘方”，那就是：几个创始人怀揣着自认为人见人爱的“天才创意”，然后不顾一切地闭门造车。

---

Almost everyone's initial plan is broken.  If companies stuck to their initial plans, Microsoft would be selling programming languages, and Apple would be selling printed circuit boards.  In both cases their customers told them what their business should be-- and they were smart enough to listen.

几乎没人能靠最初的蓝图一劳永逸。如果一味墨守成规，Microsoft 如今可能还在卖编程语言，Apple 也不过是个卖电路板的。事实上，是客户为它们指明了方向——而这两家公司的高明之处，就在于听得进劝。

---

As Richard Feynman said, the imagination of nature is greater than the imagination of man.  You'll find more interesting things by looking at the world than you could ever produce just by thinking. This principle is very powerful.  It's why the best abstract painting still falls short of Leonardo, for example.  And it applies to startups too.  No idea for a product could ever be so clever as the ones you can discover by smashing a beam of prototypes into a beam of users.

正如理查德·费曼 (Richard Feynman) 所言，自然的想象力远胜人类。比起闭门造车，观察世界总能让你撞见更有趣的发现。这条准则力量惊人，它解释了为何顶尖的抽象画在达芬奇 (Leonardo) 面前仍显逊色。创业亦是同理：再精妙的产品构思，也抵不过让原型与用户在真实碰撞中迸发出的灵感火花。

---

5. Commitment Is a Self-Fulfilling Prophecy. I now have enough experience with startups to be able to say what the most important quality is in a startup founder, and it's not what you might think.  The most important quality in a startup founder is determination.  Not intelligence-- determination.

5. 承诺是一种自我实现的预言。基于多年观察 Startup 的经验，我终于能对创业者最重要的特质下个定论了，而答案或许出乎你的意料。比起聪明才智，一位创始人身上最不可或缺的品质其实是“决心（Determination）”。

---

This is a little depressing.  I'd like to believe Viaweb succeeded because we were smart, not merely determined.  A lot of people in the startup world want to believe that.  Not just founders, but investors too.  They like the idea of inhabiting a world ruled by intelligence.  And you can tell they really believe this, because it affects their investment decisions.

这听起来难免让人有些心灰意冷。我其实更倾向于认为 Viaweb 的成功源于我们的聪明才智，而非仅仅靠一股子韧劲。在创业圈，很多人都抱有这种幻觉，不仅是创始人，投资人亦然。他们沉迷于“智慧主宰世界”的设定，且这种信念绝非虚言——从他们的投资决策中就能窥见一斑。

---

Time after time VCs invest in startups founded by eminent professors. This may work in biotech, where a lot of startups simply commercialize existing research, but in software you want to invest in students, not professors.  Microsoft, Yahoo, and Google were all founded by people who dropped out of school to do it.  What students lack in experience they more than make up in dedication.

风险投资人总是执着于那些名教授光环下的创业公司。在 Biotech（生物技术）领域，这或许奏效，毕竟很多公司只是在为现成的科研成果寻找商用出口；但在软件行业，真正的赌注应该押在学生身上。看看 Microsoft、Yahoo 和 Google，它们的创始人无一例外都是为了创业而离校的。学生们虽然缺少阅历，但那种破釜沉舟的投入感，足以弥补经验上的短板。

---

Of course, if you want to get rich, it's not enough merely to be determined.  You have to be smart too, right?  I'd like to think so, but I've had an experience that convinced me otherwise: I spent several years living in New York.

诚然，想发大财光靠决心可不够，总得脑子好使才行，对吧？我以前也这么想，直到在 New York 住过几年后，这段经历彻底打破了我的认知。

---

You can lose quite a lot in the brains department and it won't kill you.  But lose even a little bit in the commitment department, and that will kill you very rapidly. Running a startup is like walking on your hands: it's possible, but it requires extraordinary effort.  If an ordinary employee were asked to do the things a startup founder has to, he'd be very indignant.  Imagine if you were hired at some big company, and in addition to writing software ten times faster than you'd ever had to before, they expected you to answer support calls, administer the servers, design the web site, cold-call customers, find the company office space, and go out and get everyone lunch.

脑子不够用顶多让你少点胜算，不至于没命；但要是意志动摇了，哪怕只有一点点，也会让你迅速出局。经营一家 Startup（初创公司）就像在练习倒立行走：虽然行得通，但你得付出超乎常人的努力。如果把创始人肩上的担子压在普通员工身上，对方肯定会大发雷霆。试想一下，如果你入职一家大厂，除了要以十倍速疯狂写代码，公司还要求你兼任客服、运维和美工，甚至还得去跑业务、找办公室、给全员订外卖，你受得了吗？

---

And to do all this not in the calm, womb-like atmosphere of a big company, but against a backdrop of constant disasters.  That's the part that really demands determination.  In a startup, there's always some disaster happening.  So if you're the least bit inclined to find an excuse to quit, there's always one right there.

更难的是，你并非在大公司那种安稳如母体般的温室里完成这一切，而是要时刻面对接踵而至的烂摊子。这才是真正考验定力的地方。在创业公司（Startup）里，危机永远是常态。只要你动了哪怕一丝想放弃的念头，身边随处可见现成的借口。

---

But if you lack commitment, chances are it will have been hurting you long before you actually quit.  Everyone who deals with startups knows how important commitment is, so if they sense you're ambivalent, they won't give you much attention.  If you lack commitment, you'll just find that for some mysterious reason good things happen to your competitors but not to you.  If you lack commitment, it will seem to you that you're unlucky.

其实，如果你心志不坚，早在你彻底撒手不管之前，这种动摇就已在暗中损耗你了。圈子里的人都深知“破釜沉舟”对创业（startups）有多重要，一旦旁人察觉到你的迟疑，便不会在你身上倾注太多心力。若少了这份执着，你会莫名发现好运总是眷顾对手而非自己。到头来，你只会觉得自己命途多舛，却看不透这背后的因果。

---

Whereas if you're determined to stick around, people will pay attention to you, because odds are they'll have to deal with you later.  You're a local, not just a tourist, so everyone has to come to terms with you.

但如果你决定深耕于此，人们便无法再忽视你，因为他们迟早都要和你打交道。你不再是匆匆过客，而是扎根于此的“局内人”，每个人都必须学会如何与你共处。

---

At Y Combinator we sometimes mistakenly fund teams who have the attitude that they're going to give this startup thing a shot for three months, and if something great happens, they'll stick with it-- "something great" meaning either that someone wants to buy them or invest millions of dollars in them.  But if this is your attitude, "something great" is very unlikely to happen to you, because both acquirers and investors judge you by your level of commitment.

在 YC (Y Combinator)，我们偶尔也会看走眼，投了一些抱着‘试水’心态的团队。他们总想着先干三个月试试，除非撞了大运——比如有人开价收购，或是拿到了数百万美元的融资——否则就不打算长久干下去。可一旦你有了这种想法，好运就极难降临，因为无论是收购方还是投资人，都会通过你对事业的投入程度来衡量你的价值。

---

If an acquirer thinks you're going to stick around no matter what, they'll be more likely to buy you, because if they don't and you stick around, you'll probably grow, your price will go up, and they'll be left wishing they'd bought you earlier.  Ditto for investors.  What really motivates investors, even big VCs, is not the hope of good returns, but the fear of missing out.

如果收购方认定你是个无论如何都会死磕到底的人，他们反而更有动力买下你。因为一旦错过了你，而你又在这一行站稳了脚跟，你的身价只会水涨船高，到那时他们只会追悔莫及。对投资者而言亦是如此。真正能让投资者，甚至是那些顶级 VC（风险投资人）坐立难安的，往往不是对丰厚回报的憧憬，而是生怕错失良机的恐惧。

---

[ 6 ] So if you make it clear you're going to succeed no matter what, and the only reason you need them is to make it happen a little faster, you're much more likely to get money. You can't fake this.  The only way to convince everyone that you're ready to fight to the death is actually to be ready to.

所以，如果你能清晰地传递出一种“无论有没有你，我终将成功”的信念，而融资只是为了让进程快马加鞭，那么你拿到钱的概率会大得多。这种姿态是装不出来的。想要让所有人相信你已抱定必死的决心去战斗，唯一的办法就是你真的做好了破釜沉舟的准备。

---

You have to be the right kind of determined, though.  I carefully chose the word determined rather than stubborn, because stubbornness is a disastrous quality in a startup.  You have to be determined, but flexible, like a running back.  A successful running back doesn't just put his head down and try to run through people.  He improvises: if someone appears in front of him, he runs around them; if someone tries to grab him, he spins out of their grip; he'll even run in the wrong direction briefly if that will help.  The one thing he'll never do is stand still.

不过，你得选对那股子‘坚定’劲儿。我之所以字斟句酌地用‘坚定’而非‘固执’，是因为在创业（startup）世界里，固执往往是致命的。你既要坚定，又要像橄榄球跑卫（running back）那样灵活。优秀的跑卫绝不会只知埋头硬冲，他得随机应变：前有阻碍就绕道，侧有擒抱就闪转。为了寻找突破口，他甚至愿意暂时折返倒退。但他唯一绝不会做的，就是困在原地，无所作为。

---

[ 7 ] 6. There Is Always Room. I was talking recently to a startup founder about whether it might be good to add a social component to their software.  He said he didn't think so, because the whole social thing was tapped out.

[ 7 ] 6. 机会永远存在。最近我正和一位 Startup 创始人讨论，是否该给他们的软件加点社交功能。他却觉得没戏，认为社交这条赛道早已被瓜分完毕，再无红利可言。

---

Really?  So in a hundred years the only social networking sites will be the Facebook, MySpace, Flickr, and Del.icio.us?  Not likely. There is always room for new stuff.  At every point in history, even the darkest bits of the dark ages, people were discovering things that made everyone say "why didn't anyone think of that before?"  We know this continued to be true up till 2004, when the Facebook was founded-- though strictly speaking someone else did think of that.

真的吗？难道一百年后，社交网络就只剩下 Facebook、MySpace、Flickr 和 Del.icio.us 这几家了吗？这几乎不可能，新事物总有破土而出的空间。回望历史，哪怕是在最沉闷荒芜的黑暗时代，也总有人能倒腾出一些新发现，让大家惊呼：“以前怎么就没人想到呢？”这种创新的惯例一直延续到了 2004 年 Facebook 创立之时——虽说严谨点看，那个点子确实也不是第一个想出来的。

---

The reason we don't see the opportunities all around us is that we adjust to however things are, and assume that's how things have to be.  For example, it would seem crazy to most people to try to make a better search engine than Google.  Surely that field, at least, is tapped out.  Really?  In a hundred years-- or even twenty-- are people still going to search for information using something like the current Google?  Even Google probably doesn't think that.

我们之所以对周遭的机会视而不见，是因为我们太容易对现状安之若素，总觉得世界理所当然就该是这个样子。拿 Google 来说，大多数人可能觉得，想做一个比它更好的搜索引擎简直是痴人说梦，毕竟这个领域早已被开垦得无利可图。但事实果真如此吗？一百年后，哪怕只是二十年后，人们还会用现在这种方式搜索信息吗？恐怕连 Google 自己都不敢这么想。

---

In particular, I don't think there's any limit to the number of startups.  Sometimes you hear people saying "All these guys starting startups now are going to be disappointed. How many little startups are Google and Yahoo going to buy, after all?" That sounds cleverly skeptical, but I can prove it's mistaken.  No one proposes that there's some limit to the number of people who can be employed in an economy consisting of big, slow-moving companies with a couple thousand people each.  Why should there be any limit to the number who could be employed by small, fast-moving companies with ten each?

我尤其不觉得创业公司的数量会有什么天花板。你可能偶尔听到这种论调：‘现在这帮折腾创业的最后准得落空，毕竟 Google 和 Yahoo 这类巨头能收多少家小公司呢？’这种质疑听着挺老练，但我能证明它根本站不住脚。没人会觉得一个由几千人规模、步履蹒跚的大公司构成的经济体存在雇佣上限，既然如此，为什么由十来个人组成、反应灵敏的小公司所能承载的就业量，就非得有个限度呢？

---

It seems to me the only limit would be the number of people who want to work that hard. The limit on the number of startups is not the number that can get acquired by Google and Yahoo-- though it seems even that should be unlimited, if the startups were actually worth buying-- but the amount of wealth that can be created.  And I don't think there's any limit on that, except cosmological ones.

我觉得，真正的门槛只在于有多少人愿意付出那种程度的努力。创业公司的天花板并不取决于 Google 或 Yahoo 能收编多少成员——说实话，只要公司真有价值，这种收购本该是无上限的——真正的边界其实在于财富创造的潜能。而在我看来，除了宇宙规律这种终极限制，财富的创造根本没有尽头。

---

So for all practical purposes, there is no limit to the number of startups.  Startups make wealth, which means they make things people want, and if there's a limit on the number of things people want, we are nowhere near it.  I still don't even have a flying car.

因此，从现实层面来看，初创公司（startups）的赛道并没有天花板。
初创公司的本质是创造财富，也就是创造人们渴望的事物。如果说人类的欲望终有边界，那我们也还远未触及那条红线。
毕竟，我心心念念的飞行汽车到现在还没个影子呢。

---

7. Don't Get Your Hopes Up. This is another one I've been repeating since long before Y Combinator. It was practically the corporate motto at Viaweb. Startup founders are naturally optimistic.  They wouldn't do it otherwise.  But you should treat your optimism the way you'd treat the core of a nuclear reactor: as a source of power that's also very dangerous.  You have to build a shield around it, or it will fry you.

7. 别高兴得太早。这句话我在成立 Y Combinator 之前就常挂在嘴边，甚至算得上是 Viaweb 的企业座右铭。创业者天生都是乐观派，否则压根不会走上这条路。但你对待乐观的态度，应当像对待核反应堆的堆芯一样：它既是能量的源泉，也蕴含着巨大的危险。你必须给它筑起一道防护墙，否则这股狂热迟早会把你灼伤。

---

The shielding of a reactor is not uniform; the reactor would be useless if it were.  It's pierced in a few places to let pipes in. An optimism shield has to be pierced too.  I think the place to draw the line is between what you expect of yourself, and what you expect of other people.  It's ok to be optimistic about what you can do, but assume the worst about machines and other people.

反应堆的屏蔽罩并非密不透风，否则它将毫无用处——为了铺设管道，必须在特定位置预留孔位。对待“乐观主义”的防御心也应如此。我认为，这道防线的界限应划在自我要求与他人预期之间：你可以对自己的潜力满怀信心，但对于机器的可靠性和他人的行为，请务必预设最坏的情况。

---

This is particularly necessary in a startup, because you tend to be pushing the limits of whatever you're doing.  So things don't happen in the smooth, predictable way they do in the rest of the world.  Things change suddenly, and usually for the worse.

在初创公司（Startup）里，这种素质几乎是刚需，因为你总是在挑战各种极限。在这里，生活不像外界那样平稳且有迹可循。变故总是突如其来，而且往往是雪上加霜。

---

Shielding your optimism is nowhere more important than with deals. If your startup is doing a deal, just assume it's not going to happen.  The VCs who say they're going to invest in you aren't. The company that says they're going to buy you isn't.  The big customer who wants to use your system in their whole company won't.

在商谈交易时，最需要谨慎安置的就是你的乐观情绪。如果你的初创公司（Startup）正在推进某项合作，最好先做最坏的打算。那些口头承诺投资的风险投资人（VC）往往会食言；声称要收购你的公司大多只是说说而已；而那个看似要在全公司推广你系统的大客户，最后多半也会不了了之。

---

Then if things work out you can be pleasantly surprised. The reason I warn startups not to get their hopes up is not to save them from being disappointed when things fall through.  It's for a more practical reason: to prevent them from leaning their company against something that's going to fall over, taking them with it.

若能水到渠成，权当是意外之喜。我之所以告诫初创公司（startups）不要寄予厚望，并非为了帮他们在希望落空时免受挫败感。这其实是出于一个更务实的考量：防止他们把整间公司的命脉押在一个并不稳固的支点上，以免一旦那个支点倒塌，公司也会随之崩盘。

---

For example, if someone says they want to invest in you, there's a natural tendency to stop looking for other investors.  That's why people proposing deals seem so positive: they want you to stop looking.  And you want to stop too, because doing deals is a pain.  Raising money, in particular, is a huge time sink.  So you have to consciously force yourself to keep looking.

打个比方，一旦有人流露出投资意向，你本能地就想收手，不再去接触其他投资人。这正是那些抛出橄榄枝的人表现得极其热忱的原因：他们想让你终止对比。而你呢，多半也顺水推舟，毕竟谈生意太磨人了。尤其是融资（Raising money），简直是个吞噬时间的黑洞。因此，你必须时刻提醒并逼自己一把，绝不能就此停下寻找的脚步。

---

Even if you ultimately do the first deal, it will be to your advantage to have kept looking, because you'll get better terms.  Deals are dynamic; unless you're negotiating with someone unusually honest, there's not a single point where you shake hands and the deal's done. There are usually a lot of subsidiary questions to be cleared up after the handshake, and if the other side senses weakness-- if they sense you need this deal-- they will be very tempted to screw you in the details.

哪怕你最后还是选择了最初的那个方案，多去外面看看也总没坏处，这能帮你争取到更优厚的筹码。商业博弈本就是瞬息万变的；除非对方是个罕见的厚道人，否则别指望握个手就能一劳永逸。在达成初步意向后，往往还有一堆细枝末节要处理，一旦让对方嗅到你内心的底气不足——或是察觉到你迫切需要这笔交易——他们难免会动歪心思，在后续的条款细节里压榨你。

---

VCs and corp dev guys are professional negotiators.  They're trained to take advantage of weakness. [ 8 ] So while they're often nice guys, they just can't help it.  And as pros they do this more than you.  So don't even try to bluff them.  The only way a startup can have any leverage in a deal is genuinely not to need it.  And if you don't believe in a deal, you'll be less likely to depend on it.

VC（风险投资人）和 Corp Dev（企业发展部）那帮人全是职业谈判老手，天生就擅长嗅出并利用你的弱点。即便他们私下里人品不错，但在商言商，这是职业本能。作为身经百战的专家，他们的套路远比你深，所以别动虚张声势的歪脑筋。一家初创公司在谈判桌上唯一的筹码，就是真心实意地觉得这笔钱可有可无。只要你打心底里不迷信某笔交易，你就不会被它拿捏。

---

So I want to plant a hypnotic suggestion in your heads: when you hear someone say the words "we want to invest in you" or "we want to acquire you," I want the following phrase to appear automatically in your head: don't get your hopes up.

我想在各位脑子里植入一个“催眠指令”：每当你听到对方说“我们打算投你”或者“我们想收购你”时，请务必在心底自动回响这样一句话——别高兴得太早，更别寄予厚望。

---

Just continue running your company as if this deal didn't exist.  Nothing is more likely to make it close. The way to succeed in a startup is to focus on the goal of getting lots of users, and keep walking swiftly toward it while investors and acquirers scurry alongside trying to wave money in your face.

你就当这笔交易不存在，照常经营你的公司。其实，这才是促成交易最有效的手段。创业成功的秘诀在于心无旁骛地追求用户增长，并朝着这个目标大步流星地迈进；至于那些投资者和收购方，随他们在你身边鞍前马后地挥舞着钞票就好。

---

Speed, not Money The way I've described it, starting a startup sounds pretty stressful. It is.  When I talk to the founders of the companies we've funded, they all say the same thing: I knew it would be hard, but I didn't realize it would be this hard.

速度才是关键，而非金钱。听我这么一描述，创办一家 Startup（创业公司）似乎压力重重。事实也的确如此。当我与那些我们投资过的创始人交谈时，他们给出的反馈如出一辙：“我预料到这条路会很艰辛，但真没想到会难到这种程度。”

---

So why do it?  It would be worth enduring a lot of pain and stress to do something grand or heroic, but just to make money?  Is making money really that important? No, not really.  It seems ridiculous to me when people take business too seriously.  I regard making money as a boring errand to be got out of the way as soon as possible.  There is nothing grand or heroic about starting a startup per se.

所以何必呢？如果为了成就某种宏大或英雄式的壮举，忍受剧痛和高压尚且值得，但若只为逐利，真的有必要吗？赚钱其实没那么重要。看到有人把生意看得天大，我觉得挺荒谬的。在我眼里，赚钱就像一件乏味的琐事，只想尽快了结。创办一家 Startup 并没有什么天生的英雄光环。

---

So why do I spend so much time thinking about startups?  I'll tell you why.  Economically, a startup is best seen not as a way to get rich, but as a way to work faster.  You have to make a living, and a startup is a way to get that done quickly, instead of letting it drag on through your whole life.

那么，为什么我总在琢磨创业（startups）这件事？原因很简单：从经济学角度看，创业与其说是发财的捷径，不如说是一种“高密度”的工作方式。人总归要谋生，而创业能让你在短时间内集中解决掉生计问题，而不必让它消磨掉你的一辈子。

---

[ 9 ] We take it for granted most of the time, but human life is fairly miraculous.  It is also palpably short.  You're given this marvellous thing, and then poof, it's taken away.  You can see why people invent gods to explain it.  But even to people who don't believe in gods, life commands respect.  There are times in most of our lives when the days go by in a blur, and almost everyone has a sense, when this happens, of wasting something precious.  As Ben Franklin said, if you love life, don't waste time, because time is what life is made of.

[ 9 ] 多数时候我们对此习以为常，但人的生命本质上是个奇迹。它亦是转瞬即逝的：这份馈赠如此奇妙，却在转眼间烟消云散。你大抵能理解人们为何要创造神明来解释这一切。但即便是不信神的人，也会对生命心生敬畏。我们大多经历过浑浑噩噩虚度光阴的时刻，而每当此时，几乎所有人都会自觉是在暴殄天物。诚如 Ben Franklin（本·富兰克林）所言：如果你热爱生命，就请珍惜光阴，因为生命正是由时间凝聚而成的。


---

So no, there's nothing particularly grand about making money.  That's not what makes startups worth the trouble.  What's important about startups is the speed.  By compressing the dull but necessary task of making a living into the smallest possible time, you show respect for life, and there is something grand about that.

说实话，赚钱本身并无什么了不起，单靠金钱也并不足以支撑创业（Startups）路上的艰辛。创业真正的价值在于“速度”。当你将谋生这种乏味却又无法回避的琐事，压缩进极其短暂的时光中，你其实是在表达对生命本身的敬畏，而这才是真正的伟大。

---

Notes [ 1 ] Startups can die from releasing something full of bugs, and not fixing them fast enough, but I don't know of any that died from releasing something stable but minimal very early, then promptly improving it.

对于 Startups（初创公司）而言，产品满是 Bug 且修复迟缓确实会招致灭顶之灾；但我从未见过哪家公司，会因为过早发布了一个虽然极简但足够稳定的版本，并在此后紧锣密鼓地迭代优化而走向倒闭。

---

[ 2 ] I know this is why I haven't released Arc.  The moment I do, I'll have people nagging me for features. [ 3 ] A web site is different from a book or movie or desktop application in this respect.  Users judge a site not as a single snapshot, but as an animation with multiple frames.  Of the two, I'd say the rate of improvement is more important to users than where you currently are.

[ 2 ] 我深知这就是我迟迟未发布 Arc 的症结所在。一旦面世，各种功能需求便会接踵而至，让人应接不暇。[ 3 ] 网站与书籍、电影或桌面软件（Desktop application）截然不同。用户审视一个网站时，并非将其视为定格的快照，而是看作一段动态的影像。相比于你当下的起点，用户往往更看重产品进化的速率。

---

[ 4 ] It should not always tell this to users, however.  For example, MySpace is basically a replacement mall for mallrats.  But it was wiser for them, initially, to pretend that the site was about bands.

不过，创业者没必要总对用户实话实说。拿 MySpace 来说，它本质上是给“街溜子”或“商场混混”们换了个线上的社交据点，但团队在起步阶段很聪明，选择对外包装成一个专门为乐队（bands）打造的平台。

---

[ 5 ] Similarly, don't make users register to try your site.  Maybe what you have is so valuable that visitors should gladly register to get at it.  But they've been trained to expect the opposite. Most of the things they've tried on the web have sucked-- and probably especially those that made them register.

同理，别让注册成为用户试用网站的门槛。也许你的产品确实价值连城，值得访客心甘情愿地交出信息，但现实是，长久以来的互联网体验早已让他们心生戒备。毕竟，他们在网上试过的绝大多数产品都很糟糕，而那些强制要求注册的，往往烂得更出奇。

---

[ 6 ] VCs have rational reasons for behaving this way. They don't make their money (if they make money) off their median investments. In a typical fund, half the companies fail, most of the rest generate mediocre returns, and one or two "make the fund" by succeeding spectacularly.  So if they miss just a few of the most promising opportunities, it could hose the whole fund.

风险投资人（VCs）这么做并非意气用事，背后有其理性的逻辑。他们的利润（如果真能赚到钱的话）并不指望那些表现平平的中间项目。在一支典型的基金里，半数公司会折戟沉沙，剩下的绝大多数也只能勉强维持，真正能“撑起整支基金”的，往往是那一两个获得史诗级成功的独角兽。所以，只要错失了那寥寥几个最顶尖的机会，整支基金的业绩就可能付诸东流。

---

[ 7 ] The attitude of a running back doesn't translate to soccer. Though it looks great when a forward dribbles past multiple defenders, a player who persists in trying such things will do worse in the long term than one who passes.

橄榄球跑卫（running back）那种横冲直撞的劲头，在足球场上并不奏效。虽说前锋连过数人的场面确实养眼，但如果一个球员总想着单打独斗，他的长远表现终究比不上那些懂得配合传球的队友。

---

[ 8 ] The reason Y Combinator never negotiates valuations is that we're not professional negotiators, and don't want to turn into them. [ 9 ] There are two ways to do work you love : (a) to make money, then work on what you love, or (b) to get a job where you get paid to work on stuff you love.  In practice the first phases of both consist mostly of unedifying schleps, and in (b) the second phase is less secure.

[ 8 ] YC (Y Combinator) 从不在估值上讨价还价，原因很简单：我们不是职业谈判客，也不想让自己变成那种人。[ 9 ] 投身热爱的事业通常有两条路：(a) 先财务自由，再追逐梦想；(b) 找份差事，让别人为你的爱好买单。实际上，这两条路的起步阶段大多充斥着乏味且消磨意志的苦活 (schleps)；而选择后者的风险在于，当你进入第二阶段时，这种安稳往往并不牢靠。


---

Thanks to Sam Altman, Trevor Blackwell, Beau Hartshorne, Jessica Livingston, and Robert Morris for reading drafts of this. Romanian Translation Russian Translation French Translation Japanese Translation

特别感谢 Sam Altman、Trevor Blackwell、Beau Hartshorne、Jessica Livingston 和 Robert Morris，感谢他们为本文草稿提出的宝贵建议。此外，本文另有罗马尼亚语、俄语、法语及日语译本可供参考。

---
