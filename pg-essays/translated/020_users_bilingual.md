---
title: "What I've Learned from Users"
title_zh: "我从用户身上学到的东西"
slug: users
date: "September 2022"
url: https://www.paulgraham.com/users.html
---

# What I've Learned from Users
## 我从用户身上学到的东西

I recently told applicants to Y Combinator that the best advice I could give for getting in, per word, was Explain what you've learned from users. That tests a lot of things: whether you're paying attention to users, how well you understand them, and even how much they need what you're making.

最近我给 Y Combinator (YC) 的申请者们提了个建议。如果按字数折算含金量，这绝对是入选秘籍里的头条：说清楚你从用户身上学到了什么。这句话背后藏着不少考量：你有没有把用户放在心上？你到底多懂他们？甚至，他们是否真的迫切需要你的产品？

---

Afterward I asked myself the same question. What have I learned from YC's users, the startups we've funded? The first thing that came to mind was that most startups have the same problems. No two have exactly the same problems, but it's surprising how much the problems remain the same, regardless of what they're making. Once you've advised 100 startups all doing different things, you rarely encounter problems you haven't seen before.

事后我也在反思：从 YC 投资的这些初创公司身上，我究竟学到了什么？我首先想到的是，尽管每家公司的情况不尽相同，但初创公司的烦恼往往是大同小异的。令人惊讶的是，无论业务方向如何，核心痛点其实都差不多。当你辅导过上百家赛道迥异的公司后，就很难再碰到什么新鲜问题了。

---

This fact is one of the things that makes YC work. But I didn't know it when we started YC. I only had a few data points: our own startup, and those started by friends. It was a surprise to me how often the same problems recur in different forms. Many later stage investors might never realize this, because later stage investors might not advise 100 startups in their whole career, but a YC partner will get this much experience in the first year or two.

YC 之所以能成功，很大程度上归功于此。但在初创之时，我并未察觉。那时我掌握的样本极少：无非是我们自己的创业经历，以及身边朋友的尝试。令我惊讶的是，同样的问题总会改头换面、周而复始。许多后期投资者（Later stage investors）或许终其一生都无法参透其中奥妙，因为他们整个职业生涯指导的公司可能都不到 100 家，而 YC 的合伙人只需一两年就能攒够这份阅历。

---

That's one advantage of funding large numbers of early stage companies rather than smaller numbers of later-stage ones. You get a lot of data. Not just because you're looking at more companies, but also because more goes wrong.

广撒网投资早期公司，而非重仓少数后期项目，优势之一便在于此：你能获得海量的数据样本。这不仅是因为你接触的企业基数大，更因为在初创阶段，各种状况百出，反而让你看透了更多变数。

---

But knowing (nearly) all the problems startups can encounter doesn't mean that advising them can be automated, or reduced to a formula. There's no substitute for individual office hours with a YC partner.

即便我们（几乎）看遍了创业路上的所有坑，也不代表创业指导能被自动化或公式化。YC 合伙人那种一对一的 Office Hours（办公时间/面谈），始终是无可替代的。

---

Each startup is unique, which means they have to be advised by specific partners who know them well. [ 1 ] We learned that the hard way, in the notorious "batch that broke YC" in the summer of 2012. Up till that point we treated the partners as a pool. When a startup requested office hours, they got the next available slot posted by any partner. That meant every partner had to know every startup. This worked fine up to 60 startups, but when the batch grew to 80, everything broke. The founders probably didn't realize anything was wrong, but the partners were confused and unhappy because halfway through the batch they still didn't know all the companies yet.

初创公司千差万别，因此必须由懂行的特定合伙人进行针对性指导。这个教训是我们付出了惨痛代价才换来的——那是 2012 年夏天，YC 历史上那个臭名昭著的“崩盘批次”。此前，我们将合伙人视为一个共享资源池，创业者预约 office hours（办公时间）时，谁有空就排谁的班。这就要求每位合伙人必须对所有项目了如指掌。在规模尚处于 60 家以内时，这套模式尚能维系，可一旦扩招到 80 家，整个体系便分崩离析。尽管创始人可能察觉不到异样，但合伙人们却叫苦不迭、满心焦虑，因为即便进程过半，他们仍对眼前的公司感到陌生。

---

[ 2 ] At first I was puzzled. How could things be fine at 60 startups and broken at 80? It was only a third more. Then I realized what had happened. We were using an O(n 2 ) algorithm. So of course it blew up.

起初我百思不得其解：明明 60 家公司时还运作良好，怎么增加到 80 家就瘫痪了？规模不过才涨了三分之一。后来我才恍然大悟，原来我们一直在运行一套复杂度为 O(n 2 ) 的算法。规模稍一扩张，系统自然就彻底崩盘了。

---

The solution we adopted was the classic one in these situations. We sharded the batch into smaller groups of startups, each overseen by a dedicated group of partners. That fixed the problem, and has worked fine ever since. But the batch that broke YC was a powerful demonstration of how individualized the process of advising startups has to be.

面对这种局面，我们采取了最经典的应对方案：将当季批次（batch）拆解成若干个更小的创业公司小组，并由专属的合伙人团队分头带队。问题迎刃而解，这套机制也沿用至今。然而，正是那次让 YC 触及极限的规模扩张，给我们上了一课：创业导师的指导过程必须做到极度个性化，没有任何捷径可走。

---

Another related surprise is how bad founders can be at realizing what their problems are. Founders will sometimes come in to talk about some problem, and we'll discover another much bigger one in the course of the conversation. For example (and this case is all too common), founders will come in to talk about the difficulties they're having raising money, and after digging into their situation, it turns out the reason is that the company is doing badly, and investors can tell. Or founders will come in worried that they still haven't cracked the problem of user acquisition, and the reason turns out to be that their product isn't good enough. There have been times when I've asked "Would you use this yourself, if you hadn't built it?" and the founders, on thinking about it, said "No." Well, there's the reason you're having trouble getting users.

还有一个挺让人意外的现象：创始人们往往看不清自己真正的症结所在。他们有时找我聊某个困扰，聊着聊着，我们就会撞见一个更致命的大坑。比如，最常见的情况是，创始人跑来抱怨融资太难，可深挖下去才发现，根本原因是公司本身经营得一团糟，而投资人一眼就看穿了。又或者，他们正为搞不定用户增长（user acquisition）而发愁，结果发现其实是产品本身就不行。我有时会直接问：‘如果这东西不是你做的，你自己会用吗？’创始人们想了想说：‘不会。’看吧，这就是你留不住用户的真相。

---

Often founders know what their problems are, but not their relative importance. [ 3 ] They'll come in to talk about three problems they're worrying about. One is of moderate importance, one doesn't matter at all, and one will kill the company if it isn't addressed immediately. It's like watching one of those horror movies where the heroine is deeply upset that her boyfriend cheated on her, and only mildly curious about the door that's mysteriously ajar. You want to say: never mind about your boyfriend, think about that door!

创业者通常很清楚自己面临哪些难题，却往往分不清主次。他们常会带着三个烦恼来找你：一个尚属重要，一个无足轻重，还有一个如果不马上解决就会让公司倒闭。这场面像极了恐怖片里的情节：女主角正为男友的背叛伤心欲绝，却对那扇神秘虚掩的房门视而不见。你恨不得冲进屏幕对她大喊：别管那渣男了，快看看那扇门吧！

---

Fortunately in office hours you can. So while startups still die with some regularity, it's rarely because they wandered into a room containing a murderer. The YC partners can warn them where the murderers are.

好在通过 Office Hours 这种交流机制，你可以避开这些坑。所以，尽管创业公司依旧会接二连三地离场，但很少有人是因为误闯虎穴而丢了性命。YC 的合伙人们总能提前指路，告诉他们哪里潜伏着危险。

---

Not that founders listen. That was another big surprise: how often founders don't listen to us. A couple weeks ago I talked to a partner who had been working for YC for a couple batches and was starting to see the pattern. "They come back a year later," she said, "and say 'We wish we'd listened to you.'" It took me a long time to figure out why founders don't listen. At first I thought it was mere stubbornness. That's part of the reason, but another and probably more important reason is that so much about startups is counterintuitive .

倒不是说创始人真能听得进去。那是另一件让我大跌眼镜的事：创始人们不听劝的频率之高。几周前，我同一位在 YC 带过几届创业营的合伙人聊天，她也开始察觉到了这种规律。她说：“他们一年后跑回来感叹，‘要是当初听你们的就好了’。”我花了很久才琢磨透创始人为何总是充耳不闻。起初我以为这只是单纯的固执，这固然是原因之一，但更核心的原因或许在于，创业中的许多道理本就是反直觉的。

---

And when you tell someone something counterintuitive, what it sounds to them is wrong. So the reason founders don't listen to us is that they don't believe us. At least not till experience teaches them otherwise.

当你向他人传达反直觉的观点时，对方的第一反应往往是你在胡说。创业者之所以对我们的建议置若罔闻，本质上是因为他们并不认同——除非有一天，现实的毒打让他们不得不醒悟。

---

[ 4 ] The reason startups are so counterintuitive is that they're so different from most people's other experiences. No one knows what it's like except those who've done it. Which is why YC partners should usually have been founders themselves. But strangely enough, the counterintuitiveness of startups turns out to be another of the things that make YC work. If it weren't counterintuitive, founders wouldn't need our advice about how to do it.

[ 4 ] 创业这件事之所以让人觉得“反直觉”，是因为它与绝大多数人的生活经验背道而驰。这种滋味，没亲身经历过的人根本无法体会。正因如此，YC 的合伙人通常必须由创始人出身的人来担任。不过说来也怪，这种“反直觉”的特性，恰恰是 YC 赖以成功的基石之一。如果创业处处符合常理，创始人们也就不需要向我们寻求建议了。

---

Focus is doubly important for early stage startups, because not only do they have a hundred different problems, they don't have anyone to work on them except the founders. If the founders focus on things that don't matter, there's no one focusing on the things that do. So the essence of what happens at YC is to figure out which problems matter most, then cook up ideas for solving them — ideally at a resolution of a week or less — and then try those ideas and measure how well they worked. The focus is on action, with measurable, near-term results.

对于初创早期的公司，专注的重要性是不言而喻的。你不仅要面对接踵而至的繁杂琐事，更关键的是，除了创始人自己，根本没人能替你分担。要是创始人都把心思耗在无关痛痒的小事上，那真正要命的核心问题就彻底没人管了。
在 YC，我们做的事本质上就是帮创业者拎清轻重缓急，找出最关键的症结，再琢磨出应对方案——最好是那种一周之内就能见效的法子。然后直接上手去试，看看反馈如何。说白了，一切都要落实到行动上，并且要能在短期内看到实实在在的效果。

---

This doesn't imply that founders should rush forward regardless of the consequences. If you correct course at a high enough frequency, you can be simultaneously decisive at a micro scale and tentative at a macro scale. The result is a somewhat winding path, but executed very rapidly, like the path a running back takes downfield. And in practice there's less backtracking than you might expect. Founders usually guess right about which direction to run in, especially if they have someone experienced like a YC partner to bounce their hypotheses off. And when they guess wrong, they notice fast, because they'll talk about the results at office hours the next week.

这并非鼓吹创始人要不计后果地蛮干。只要你修正航向的频率够快，就能做到微观上雷厉风行，宏观上如履薄冰。这会跑出一条类似橄榄球跑卫（running back）那样的曲折路径：虽然路线迂回，但推进极快。实际操作中，走回头路的情况远比想象中少。创始人对大方向的判断通常是敏锐的，尤其是当他们能找 YC 合伙人这类老手反复切磋（bounce off）预判时。即便偶尔跑偏，他们也能迅速察觉，因为下周的 Office Hours（办公时间）就是复盘成败的时刻。

---

[ 5 ] A small improvement in navigational ability can make you a lot faster, because it has a double effect: the path is shorter, and you can travel faster along it when you're more certain it's the right one. That's where a lot of YC's value lies, in helping founders get an extra increment of focus that lets them move faster. And since moving fast is the essence of a startup, YC in effect makes startups more startup-like.

指路能力即便只提升一点，也能让你事半功倍，因为这带来了双重红利：路不仅变短了，而且当你笃信方向正确时，步伐也会更轻快。YC 的核心价值就在于此——它帮创始人拨开迷雾，多匀出一份专注，从而跑出加速度。既然“快”是创业公司的灵魂，那么 YC 的作用，本质上就是让这些公司更具创业本色。

---

Speed defines startups. Focus enables speed. YC improves focus. Why are founders uncertain about what to do? Partly because startups almost by definition are doing something new, which means no one knows how to do it yet, or in most cases even what "it" is. Partly because startups are so counterintuitive generally. And partly because many founders, especially young and ambitious ones, have been trained to win the wrong way. That took me years to figure out. The educational system in most countries trains you to win by hacking the test instead of actually doing whatever it's supposed to measure. But that stops working when you start a startup. So part of what YC does is to retrain founders to stop trying to hack the test. (It takes a surprisingly long time. A year in, you still see them reverting to their old habits.) YC is not simply more experienced founders passing on their knowledge.

天下武功，唯快不破，而速度源于专注。YC 的价值，就在于帮创始人找回专注。为什么创业者总会陷入迷茫？一方面，初创公司本质上就在开辟荒原，没人知道路在哪，甚至不知道终点是什么。另一方面，创业这件事本身就极其反直觉。更深层的原因在于，许多心怀壮志的年轻创始人，一直以来都在用错误的方式追求成功。这一点我花了数年才参透。大多数国家的教育体系都在教你如何通过“应试技巧”拿高分，而非真正掌握考试背后的能力。但在创业的世界里，这种投机取巧彻底失效了。因此，YC 的一部分工作就是重塑创始人，让他们戒掉“刷题”思维。（这个过程漫长得惊人，哪怕过了一年，你仍能看到他们习惯性地跑偏。）YC 绝非仅仅是老前辈传授经验那么简单。


---

It's more like specialization than apprenticeship. The knowledge of the YC partners and the founders have different shapes: It wouldn't be worthwhile for a founder to acquire the encyclopedic knowledge of startup problems that a YC partner has, just as it wouldn't be worthwhile for a YC partner to acquire the depth of domain knowledge that a founder has. That's why it can still be valuable for an experienced founder to do YC, just as it can still be valuable for an experienced athlete to have a coach.

这种关系与其说是学徒带教，倒不如说是专业分工。YC 合伙人与创始人各自的知识结构并不相同：创始人没必要像 YC 合伙人那样去死磕百科全书般的创业杂症，正如合伙人也没必要像创始人那样在特定领域钻研得那么深。所以，即便是老练的创始人，参加 YC 依然获益匪浅，这就像顶尖的运动员也依然需要教练的指点。

---

The other big thing YC gives founders is colleagues, and this may be even more important than the advice of partners. If you look at history, great work clusters around certain places and institutions: Florence in the late 15th century, the University of Göttingen in the late 19th, The New Yorker under Ross, Bell Labs, Xerox PARC.

除了合伙人的建议，YC 为创始人带来的另一项财富——或许也是更重要的一项——是志同道合的同侪。纵观历史，伟大的事业总是成群结队地出现在特定的时空：15 世纪末的佛罗伦萨，19 世纪末的 University of Göttingen，Ross 执掌下的《纽约客》，以及传奇般的 Bell Labs 和 Xerox PARC。

---

However good you are, good colleagues make you better. Indeed, very ambitious people probably need colleagues more than anyone else, because they're so starved for them in everyday life. Whether or not YC manages one day to be listed alongside those famous clusters, it won't be for lack of trying. We were very aware of this historical phenomenon and deliberately designed YC to be one. By this point it's not bragging to say that it's the biggest cluster of great startup founders. Even people trying to attack YC concede that.

哪怕你天赋异禀，优秀的同伴也能让你更进一步。事实上，越是志向远大的人，往往越渴求同类，因为在平庸的日常里，这种共鸣实在太稀缺了。无论 YC 未来能否跻身那些传奇的“创新集群”之列，至少我们已经倾尽全力。我们深谙这种历史逻辑，并在设计 YC 之初就以此为目标。事到如今，说 YC 汇聚了全球最顶尖的创业者并非自夸，这一点，连那些对我们口诛笔伐的人也无法否认。

---

Colleagues and startup founders are two of the most powerful forces in the world, so you'd expect it to have a big effect to combine them. Before YC, to the extent people thought about the question at all, most assumed they couldn't be combined — that loneliness was the price of independence. That was how it felt to us when we started our own startup in Boston in the 1990s. We had a handful of older people we could go to for advice (of varying quality), but no peers. There was no one we could commiserate with about the misbehavior of investors, or speculate with about the future of technology. I often tell founders to make something they themselves want, and YC is certainly that: it was designed to be exactly what we wanted when we were starting a startup.

同行与创业者是这世上两股最强悍的力量，将二者合而为一，其爆发出的能量可想而知。在 YC 成立前，即便有人偶尔思及此，大多也认为这两者水火不容——似乎想要独立，就必须以孤独为代价。90 年代我们在波士顿创业时，这种感觉尤为真切。当时我们虽有几位长辈可供咨询，但建议质量良莠不齐，更关键的是身边缺乏同辈。没人能让我们聚在一起吐槽投资人的离谱行径，也没人能同我们并肩畅想技术的未来。我常叮嘱创业者要‘做自己想要的东西’，YC 便是这一理念的化身：它的诞生，正是为了填补我们创业之初曾极度渴求的那份空白。

---

One thing we wanted was to be able to get seed funding without having to make the rounds of random rich people. That has become a commodity now, at least in the US. But great colleagues can never become a commodity, because the fact that they cluster in some places means they're proportionally absent from the rest.

我们当初的一个夙愿，就是无需再去挨个拜访那些素昧平生的有钱人，就能拿到种子轮融资。如今在美国，资金早已成了随处可见的标准化资源。但优秀的同侪永远不可能被商品化——正是因为顶尖人才总是扎堆出现，才注定了他们在其他地方是何其稀缺。

---

Something magical happens where they do cluster though. The energy in the room at a YC dinner is like nothing else I've experienced. We would have been happy just to have one or two other startups to talk to. When you have a whole roomful it's another thing entirely.

当这群人聚在一起时，某种奇妙的化学反应发生了。YC 晚宴现场那种沸腾的能量，是我在其他任何地方都从未感受过的。哪怕只是找一两家初创公司聊聊，我们本就心满意足了；可当你置身于满屋子的同行之中，那种震撼感完全是另一个量级。

---

YC founders aren't just inspired by one another. They also help one another. That's the happiest thing I've learned about startup founders: how generous they can be in helping one another. We noticed this in the first batch and consciously designed YC to magnify it.

在 YC，创始人之间不只是精神上的彼此激励，更有着实实在在的互助。这是我在创业者身上发现的最让人欣慰的特质：他们从不吝啬向同袍伸出援手。从孵化第一批项目时，我们就敏锐地观察到了这种特质，并有意识地将这种“互助基因”植入 YC 的机制中，使其发扬光大。

---

The result is something far more intense than, say, a university. Between the partners, the alumni, and their batchmates, founders are surrounded by people who want to help them, and can. Notes [ 1 ] This is why I've never liked it when people refer to YC as a "bootcamp." It's intense like a bootcamp, but the opposite in structure. Instead of everyone doing the same thing, they're each talking to YC partners to figure out what their specific startup needs.

这种环境营造出的氛围，远比大学校园要紧凑得多。从合伙人、往届校友到同期同窗，创始人们被一群既有热忱又有能力助其一臂之力的人紧紧环绕。注[ 1 ]这也是为什么我一直很反感把 YC 称为“创业营（bootcamp）”。虽然它在强度上确实像特训营，但在组织结构上却背道而驰。这里并非让所有人整齐划一地操练，而是让每位创始人都能与 YC 合伙人深入探讨，精准挖掘出自家初创公司真正所需。

---

[ 2 ] When I say the summer 2012 batch was broken, I mean it felt to the partners that something was wrong. Things weren't yet so broken that the startups had a worse experience. In fact that batch did unusually well.

我说 2012 年夏季那一期（batch）出了状况，其实是指合伙人们直觉上感到不对劲。当时局面还没崩坏到影响创业公司的体验，事实上，那批公司的表现反而出奇地好。

---

[ 3 ] This situation reminds me of the research showing that people are much better at answering questions than they are at judging how accurate their answers are. The two phenomena feel very similar. [ 4 ] The Airbnbs were particularly good at listening — partly because they were flexible and disciplined, but also because they'd had such a rough time during the preceding year. They were ready to listen.

这不禁让我联想到一项研究：比起评估答案的准确度，人们其实更擅长回答问题本身。这两者给我的感觉如出一辙。
在那段日子里，Airbnb 团队表现出了极佳的倾听姿态——这固然源于他们的灵活与自律，但更多是因为经历了前一年的风雨洗礼，他们终于沉下心来，做好了倾听的准备。

---

[ 5 ] The optimal unit of decisiveness depends on how long it takes to get results, and that depends on the type of problem you're solving. When you're negotiating with investors, it could be a couple days, whereas if you're building hardware it could be months.

所谓‘果断’，其最合适的衡量周期取决于反馈回路的长短，而这又由你所处理的问题类型决定。比如，与投资者谈判（Negotiating with investors）可能几天就有定论，但若是投身硬件研发（Building hardware），结果的显现往往需要数月之久。

---

Thanks to Trevor Blackwell, Jessica Livingston, Harj Taggar, and Garry Tan for reading drafts of this.

感谢 Trevor Blackwell、Jessica Livingston、Harj Taggar 和 Garry Tan，他们曾为本文的草稿悉心审阅并提出建议。

---
