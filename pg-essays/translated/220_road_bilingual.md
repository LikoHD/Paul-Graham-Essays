---
title: "The Other Road Ahead"
title_zh: "另一条前路"
slug: road
date: "September 2001"
url: https://www.paulgraham.com/road.html
---

# The Other Road Ahead
## 另一条前路

(This article explains why much of the next generation of software may be server-based, what that will mean for programmers, and why this new kind of software is a great opportunity for startups. It's derived from a talk at BBN Labs.) In the summer of 1995, my friend Robert Morris and I decided to start a startup.  The PR campaign leading up to Netscape's IPO was running full blast then, and there was a lot of talk in the press about online commerce.  At the time there might have been thirty actual stores on the Web, all made by hand.  If there were going to be a lot of online stores, there would need to be software for making them, so we decided to write some.

(本文旨在探讨为何下一代软件将全面转向云端/服务器端，这一变革对开发者意味着什么，以及这种新形态软件如何为初创公司创造机遇。内容整理自作者在 BBN Labs 的演讲。) 1995 年夏天，我和好友 Robert Morris 琢磨着折腾一家初创公司。彼时正值 Netscape IPO 前夕，铺天盖地的公关宣传让“电子商务”成了媒体热词。但环顾四周，当时 Web 上真正称得上商店的不过三十来家，还全是纯手工搭建的。我们意识到，如果未来在线商店遍地开花，必然需要一套自动化的建站软件，于是我们决定动手写一个。

---

For the first week or so we intended to make this an ordinary desktop application.  Then one day we had the idea of making the software run on our Web server, using the browser as an interface.  We tried rewriting the software to work over the Web, and it was clear that this was the way to go.

刚开始那一周，我们还一心想把它做成传统的桌面软件（Desktop application）。
直到有一天，我们灵光一现：为什么不让软件跑在 Web 服务器上，直接把浏览器当成交互界面呢？
于是我们试着重写了代码，而事实证明，这条路确实走对了。

---

If we wrote our software to run on the server, it would be a lot easier for the users and for us as well. This turned out to be a good plan.  Now, as Yahoo Store , this software is the most popular online store builder, with about 14,000 users.

当初我们觉得，如果把软件直接跑在服务器端，无论是对用户还是对我们自己，省下的麻烦都不止一点半点。后来的事实证明，这步棋确实走对了。如今，它已更名为 Yahoo Store，凭借约 1.4 万名用户的信赖，成为了市面上最主流的在线开店工具。

---

When we started Viaweb, hardly anyone understood what we meant when we said that the software ran on the server.  It was not until Hotmail was launched a year later that people started to get it. Now everyone knows that this is a valid approach.  There is a name now for what we were: an Application Service Provider, or ASP.

早年我们创办 Viaweb 的时候，“软件运行在服务器端”这个概念几乎没人听得懂。
直到一年后 Hotmail 问世，大家才逐渐回过味来。如今天下人都知道这条路走得通，
而我们当年的这种模式也终于有了正式的定名：应用服务提供商（Application Service Provider，简称 ASP）。

---

I think that a lot of the next generation of software will be written on this model.  Even Microsoft, who have the most to lose, seem to see the inevitablity of moving some things off the desktop. If software moves off the desktop and onto servers, it will mean a very different world for developers.  This article describes the surprising things we saw, as some of the first visitors to this new world.

我觉得下一代软件大多会沿着这个路子走下去。哪怕是家大业大、最输不起的 Microsoft，似乎也看清了软件脱离桌面端是大势所趋。一旦软件的阵地从桌面转向 Server（服务器），开发者眼中的世界将发生翻天覆地的变化。作为这片新大陆的首批拓荒者，我们在文中记录了那些超乎预料的见闻。

---

To the extent software does move onto servers, what I'm describing here is the future. The Next Thing? When we look back on the desktop software era, I think we'll marvel at the inconveniences people put up with, just as we marvel now at what early car owners put up with.  For the first twenty or thirty years, you had to be a car expert to own a car.  But cars were such a big win that lots of people who weren't car experts wanted to have them as well.

只要软件向云端服务器迁移的大势不变，我所描绘的便是未来。所谓的“下一波浪潮”是什么？回望桌面软件（Desktop Software）时代，我想我们会感叹当时的人们竟能忍受如此多的不便，正如我们如今唏嘘早期车主的遭遇一样。在最初的二三十年里，拥有一辆车的前提是你得是个修车专家。可即便门槛如此之高，汽车带来的便利实在太具诱惑力，让无数门外汉也心甘情愿地卷入其中。

---

Computers are in this phase now.  When you own a desktop computer, you end up learning a lot more than you wanted to know about what's happening inside it.  But more than half the households in the US own one.  My mother has a computer that she uses for email and for keeping accounts.  About a year ago she was alarmed to receive a letter from Apple, offering her a discount on a new version of the operating system.  There's something wrong when a sixty-five year old woman who wants to use a computer for email and accounts has to think about installing new operating systems.  Ordinary users shouldn't even know the words "operating system," much less "device driver" or "patch." There is now another way to deliver software that will save users from becoming system administrators.  Web-based applications are programs that run on Web servers and use Web pages as the user interface.  For the average user this new kind of software will be easier, cheaper, more mobile, more reliable, and often more powerful than desktop software.

如今的计算机正处于这样一个尴尬的阶段。如果你有一台台式机，你懂的往往比你想懂的要多得多——你被迫去钻研那些复杂的内部原理。美国超过半数的家庭都配了电脑，我母亲也不例外，她平时也就用电脑发发邮件、记记账。可大约一年前，她收到 Apple 寄来的一封信，说是升级操作系统（Operating System）有优惠，这把她吓得不轻。如果一个六十五岁的老太太只想安安静静地发个邮件、记个账，却还得操心怎么装系统，那这产品逻辑肯定出了问题。普通用户根本不该听说过“操作系统”这种词，更别提什么“设备驱动程序（Device Driver）”或“补丁（Patch）”了。好在现在有了另一种软件交付方式，能让用户告别“系统管理员”的苦差事。那就是 Web 应用程序，它们运行在远程服务器上，用户只需通过网页就能操作。对普通人而言，这种新形态的软件比传统的桌面软件更简单、更省钱、更随处可用，也更稳定可靠，而且功能往往还更强大。


---

With Web-based software, most users won't have to think about anything except the applications they use.  All the messy, changing stuff will be sitting on a server somewhere, maintained by the kind of people who are good at that kind of thing.  And so you won't ordinarily need a computer, per se, to use software.  All you'll need will be something with a keyboard, a screen, and a Web browser.

在 Web 软件时代，大多数用户只需关注应用本身。至于那些繁琐多变的底层维护，统统交由远端服务器上那群专业人士去操心。如此一来，你不再需要守着一台传统意义上的电脑（computer per se）才能使用软件，只要手边有一件带键盘、屏幕且能运行 Web 浏览器（Web browser）的设备，便已足够。

---

Maybe it will have wireless Internet access.  Maybe it will also be your cell phone.  Whatever it is, it will be consumer electronics: something that costs about $200, and that people choose mostly based on how the case looks.  You'll pay more for Internet services than you do for the hardware, just as you do now with telephones. [1] It will take about a tenth of a second for a click to get to the server and back, so users of heavily interactive software, like Photoshop, will still want to have the computations happening on the desktop.  But if you look at the kind of things most people use computers for, a tenth of a second latency would not be a problem.  My mother doesn't really need a desktop computer, and there are a lot of people like her.

也许它能无线联网，也许它本身就是你的手机。无论最终形态如何，它都将归于消费电子产品的范畴：单价在 200 美元左右，而人们选购时大多只看颜值。就像现在的电话费一样，你在互联网服务上的开销将远超硬件本身。由于指令往返服务器大约有 0.1 秒的延迟，那些重度依赖交互的软件（如 Photoshop）用户仍会倾向于本地运算。但纵观大多数人的日常用途，0.1 秒的延迟根本无伤大雅。我母亲其实并不需要一台台式电脑，而像她这样的人不在少数。

---

The Win for Users Near my house there is a car with a bumper sticker that reads "death before inconvenience."  Most people, most of the time, will take whatever choice requires least work.  If Web-based software wins, it will be because it's more convenient.  And it looks as if it will be, for users and developers both.

用户终将胜出。我家附近有一辆车，保险杠贴纸上赫然写着“不省事，宁求死”。这道出了一个真理：绝大多数人在绝大多数时候，都会遵循“阻力最小原则”。Web 软件之所以能大行其道，归根结底在于它更便捷。而现在的趋势也愈发清晰，无论是对用户还是开发者，Web 化都是那个更省心的选择。

---

To use a purely Web-based application, all you need is a browser connected to the Internet.  So you can use a Web-based application anywhere.  When you install software on your desktop computer, you can only use it on that computer.  Worse still, your files are trapped on that computer.  The inconvenience of this model becomes more and more evident as people get used to networks.

想要运行纯网页端（Web-based）应用，只需一个能联网的浏览器，这意味着你随时随地都能开启工作。相比之下，安装在桌面电脑上的传统软件就显得局限重重：你不仅被拴在了特定的设备前，连文件也被“囚禁”其中。随着我们对网络的依赖日益加深，这种传统模式的局限与不便正变得愈发扎眼。


---

The thin end of the wedge here was Web-based email.  Millions of people now realize that you should have access to email messages no matter where you are.  And if you can see your email, why not your calendar?

基于网页的电子邮件（Web-based email）正是撕开局面的那个切口。如今，数百万人已经习惯了无论身在何处都能随时查收邮件。既然邮件已经触手可及，那么查阅日历（Calendar）不也理应如此吗？

---

If you can discuss a document with your colleagues, why can't you edit it?  Why should any of your data be trapped on some computer sitting on a faraway desk? The whole idea of "your computer" is going away, and being replaced with "your data."  You should be able to get at your data from any computer.  Or rather, any client, and a client doesn't have to be a computer.

既然你能与同事隔空讨论文档，为何不能随手编辑它？你的数据凭什么非得困在远方某张办公桌上的电脑里？其实，“个人电脑”的概念正在消亡，取而代之的是“个人数据”。无论身处何地，你都应该能通过任何设备读取数据。或者准确地说，是通过任何客户端（client）——而它早已不再局限于电脑这一种形态。

---

Clients shouldn't store data; they should be like telephones.  In fact they may become telephones, or vice versa.  And as clients get smaller, you have another reason not to keep your data on them: something you carry around with you can be lost or stolen.   Leaving your PDA in a taxi is like a disk crash, except that your data is handed to someone else instead of being vaporized.

终端设备不该是数据的仓库，而应更像是一部电话。事实上，两者正在合二为一。随着设备形态日趋轻盈，不在本地存数据的理由又多了一个：随身之物极易遗失或被盗。把 PDA（掌上电脑）落在出租车上，其后果不亚于一场硬盘崩溃，区别仅在于你的数据并未凭空蒸发，而是落入了他人之手。

---

With purely Web-based software, neither your data nor the applications are kept on the client.  So you don't have to install anything to use it.  And when there's no installation, you don't have to worry about installation going wrong.  There can't be incompatibilities between the application and your operating system, because the software doesn't run on your operating system.

对于纯网页版（Web-based）软件而言，数据和应用都无需驻留在本地客户端。这意味着你随开随用，彻底告别了繁琐的安装步骤。既然无需安装，自然也就没了“安装失败”的烦恼；更重要的是，软件并不运行在你的操作系统（OS）之上，那些让人头疼的兼容性问题也就此烟消云散了。

---

Because it needs no installation, it will be easy, and common, to try Web-based software before you "buy" it.  You should expect to be able to test-drive any Web-based application for free, just by going to the site where it's offered.  At Viaweb our whole site was like a big arrow pointing users to the test drive.

由于无需安装，在正式“入手”前先体验网页端软件（Web-based software）将变得既轻松又普遍。你应该习惯于这种模式：只需访问官网，就能免费试驾任何网页应用。当年在 Viaweb，我们整个网站的设计初衷，本质上就是指引用户去亲身体验的一个巨大箭头。

---

After trying the demo, signing up for the service should require nothing more than filling out a brief form (the briefer the better). And that should be the last work the user has to do.  With Web-based software, you should get new releases without paying extra, or doing any work, or possibly even knowing about it.

体验完 Demo 后，注册流程理应简单到只需填个表单——当然是越短越好。这之后，用户就不该再操心任何琐事了。基于 Web 的软件本就该如此：无需额外付费，不必亲自动手，甚至在你毫无察觉间，系统就已经悄然完成了升级。

---

Upgrades won't be the big shocks they are now.  Over time applications will quietly grow more powerful.  This will take some effort on the part of the developers.  They will have to design software so that it can be updated without confusing the users.  That's a new problem, but there are ways to solve it.

软件升级将告别过去那种翻天覆地的剧变。
随着岁月流转，应用的功能只会润物无声地日益精进。
当然，这对开发者提出了更高的要求：
他们得重新审视设计逻辑，确保每一次迭代都能在用户毫无违和感的情况下完成。
这虽是全新的挑战，但并非无解之题。

---

With Web-based applications, everyone uses the same version, and bugs can be fixed as soon as they're discovered.  So Web-based software should have far fewer bugs than desktop software.  At Viaweb, I doubt we ever had ten known bugs at any one time.  That's orders of magnitude better than desktop software.

由于 Web 应用让所有用户都运行在同一版本上，任何 Bug 都能在发现瞬间被修复。理论上，Web 软件的稳定性应远超桌面端。回想在 Viaweb 的日子，我印象中已知的 Bug 同时从未超过十个，这种质量表现比传统桌面软件高出了几个量级。

---

Web-based applications can be used by several people at the same time.  This is an obvious win for collaborative applications, but I bet users will start to want this in most applications once they realize it's possible.  It will often be useful to let two people edit the same document, for example.  Viaweb let multiple users edit a site simultaneously, more because that was the right way to write the software than because we expected users to want to, but it turned out that many did.

Web 应用程序天然支持多人在线。这对协作类软件来说固然是显而易见的优势，但我敢打赌，一旦用户发现这种模式可行，他们就会希望所有应用都能如此。比如，让两人共修一份文档往往大有裨益。当年我们在开发 Viaweb 时就实现了多用户同步编辑，这倒不是预见了用户的需求，纯粹是因为我们觉得软件本就该这么写，结果证明，这确实切中了许多人的痛点。

---

When you use a Web-based application, your data will be safer. Disk crashes won't be a thing of the past, but users won't hear about them anymore.  They'll happen within server farms.  And companies offering Web-based applications will actually do backups-- not only because they'll have real system administrators worrying about such things, but because an ASP that does lose people's data will be in big, big trouble.  When people lose their own data in a disk crash, they can't get that mad, because they only have themselves to be mad at.  When a company loses their data for them, they'll get a lot madder.

转向 Web 应用后，你的数据安全将更有保障。尽管磁盘故障（Disk crashes）无法彻底根除，但对用户而言，它们将销声匿迹。这类故障会被消化在远端的服务器集群（Server farms）里。同时，Web 服务商会真正落实数据备份——这不仅是因为有专业的系统管理员在为此操心，更因为任何一家弄丢客户数据的 ASP（应用服务提供商）都将面临灭顶之灾。毕竟，如果是自家的硬盘坏了，用户往往只能自认倒霉；可要是服务商把数据弄丢了，那排山倒海般的怒火可不是闹着玩的。

---

Finally, Web-based software should be less vulnerable to viruses. If the client doesn't run anything except a browser, there's less chance of running viruses, and no data locally to damage.  And a program that attacked the servers themselves should find them very well defended. [2] For users, Web-based software will be less stressful.

此外，Web 软件在抵御病毒方面更具天然优势。只要客户端只运行浏览器，病毒就很难找到可乘之机，即便中招，本地也没有数据可供破坏。至于那些直冲服务器而来的攻击程序，则会撞上一堵严阵以待的防御高墙。[2] 对用户而言，这种模式带来的心理负担会小得多。

---

I think if you looked inside the average Windows user you'd find a huge and pretty much untapped desire for software meeting that description. Unleashed, it could be a powerful force. City of Code To developers, the most conspicuous difference between Web-based and desktop software is that a Web-based application is not a single piece of code.  It will be a collection of programs of different types rather than a single big binary.  And so designing Web-based software is like desiging a city rather than a building: as well as buildings you need roads, street signs, utilities, police and fire departments, and plans for both growth and various kinds of disasters.

我觉得，如果你能洞察普通 Windows 用户的内心，就会发现他们对这类软件有着极其强烈却未被满足的渴望。这种需求一旦释放，将迸发出惊人的力量。
代码之城
在开发者眼中，Web 应用与桌面软件（Desktop Software）最本质的区别在于，它并非由一段孤立的代码构成。它更像是各种不同类型程序的集合体，而非一个臃肿的二进制（Binary）大块头。因此，设计 Web 软件更像是在规划一座城市，而非仅仅盖一栋楼：除了建筑本身，你还得考虑道路、路标、市政设施、安防消防，甚至要为未来的扩张和各种突发灾难预留方案。

---

At Viaweb, software included fairly big applications that users talked to directly, programs that those programs used, programs that ran constantly in the background looking for problems, programs that tried to restart things if they broke, programs that ran occasionally to compile statistics or build indexes for searches, programs we ran explicitly to garbage-collect resources or to move or restore data, programs that pretended to be users (to measure performance or expose bugs), programs for diagnosing network troubles, programs for doing backups, interfaces to outside services, software that drove an impressive collection of dials displaying real-time server statistics (a hit with visitors, but indispensable for us too), modifications (including bug fixes) to open-source software, and a great many configuration files and settings.  Trevor Blackwell wrote a spectacular program for moving stores to new servers across the country, without shutting them down, after we were bought by Yahoo. Programs paged us, sent faxes and email to users, conducted transactions with credit card processors, and talked to one another through sockets, pipes, http requests, ssh, udp packets, shared memory, and files.  Some of Viaweb even consisted of the absence of programs, since one of the keys to Unix security is not to run unnecessary utilities that people might use to break into your servers.

在 Viaweb，所谓的“软件”涵盖了一个庞大的家族：既有用户直接打交道的大型应用，也有支撑这些应用运行的底层程序；既有在后台时刻盯着故障的监控，也有出事后自动重启的自愈脚本。有些程序偶尔露面，负责跑统计或建索引；有些则由我们手动触发，去回收资源、迁移或恢复数据。我们还写了模拟用户的程序来压测和捉虫，写了网络诊断工具、备份程序，以及对接外部服务的接口。甚至还有一套专门驱动仪表盘的软件，实时显示服务器各项指标，那场面不仅让访客惊叹，对我们更是不可或缺。此外，还有对开源软件的魔改（包括修补漏洞）以及海量的配置项。被 Yahoo 收购后，Trevor Blackwell 还写过一个神作，能在不停机的前提下，把线上店铺跨国迁移到新服务器上。程序会给我们打传呼，给用户发传真和邮件，找信用卡机构结账，还会通过 Sockets、Pipes、HTTP 请求、SSH、UDP 包、共享内存和文件等各种手段互相“推心置腹”。甚至于，Viaweb 的一部分是由“空缺”构成的——毕竟 Unix 安全的一大秘诀，就是绝不运行任何可能被黑客利用的多余工具。


---

It did not end with software.  We spent a lot of time thinking about server configurations.  We built the servers ourselves, from components-- partly to save money, and partly to get exactly what we wanted.  We had to think about whether our upstream ISP had fast enough connections to all the backbones.  We serially dated RAID suppliers.

折腾完软件还没完，我们又在服务器配置上倾注了大量心血。为了省钱，也为了精准定制出理想的设备，我们硬是买来零件亲手组装。那时我们得反复琢磨，上游 ISP（互联网服务提供商）与各条骨干网的带宽是否够快；甚至为了找到靠谱的 RAID（磁盘阵列）供应商，我们像走马灯似的试了一家又一家。

---

But hardware is not just something to worry about.  When you control it you can do more for users.  With a desktop application, you can specify certain minimum hardware, but you can't add more.  If you administer the servers, you can in one step enable all your users to page people, or send faxes, or send commands by phone, or process credit cards, etc, just by installing the relevant hardware.  We always looked for new ways to add features with hardware, not just because it pleased users, but also as a way to distinguish ourselves from competitors who (either because they sold desktop software, or resold Web-based applications through ISPs) didn't have direct control over the hardware.

其实，硬件并不只是个让人头疼的包袱。一旦你掌握了硬件控制权，就能为用户创造更多可能。在开发桌面软件时，你最多只能规定最低配置需求，却没法给用户的电脑加装零件。但如果你亲自打理服务器，只需在机房里装好相应的硬件，就能瞬间让所有用户拥有呼叫寻呼机、发传真、语音指令控制或处理信用卡支付等功能。我们总是变着法儿地通过硬件来增加新特性，这不仅是为了讨好用户，更是为了和对手拉开差距——毕竟那些卖桌面软件或是通过 ISP（互联网服务提供商）转售 Web 应用的同行，根本没机会直接碰触到硬件。

---

Because the software in a Web-based application will be a collection of programs rather than a single binary, it can be written in any number of different languages.  When you're writing desktop software, you're practically forced to write the application in the same language as the underlying operating system-- meaning C and C++.

Web 应用程序本质上是多个程序的集合，而非孤立的二进制文件，因此开发者可以随心所欲地混用各类编程语言。相比之下，开发桌面软件时你就没那么自由了，几乎只能向底层操作系统看齐，被困在 C 或 C++ (C/C++) 的世界里。

---

And so these languages (especially among nontechnical people like managers and VCs) got to be considered as the languages for "serious" software development.  But that was just an artifact of the way desktop software had to be delivered.  For server-based software you can use any language you want. [3]  Today a lot of the top hackers are using languages far removed from C and C++:  Perl, Python, and even Lisp.

正因如此，这些语言在管理层和 VC 圈等外行眼中，成了开发“正经”软件的代名词。但这不过是受限于当年桌面软件交付方式而产生的历史遗留产物。到了服务器软件时代，语言的选择早已不再受限。[3] 如今，许多顶尖黑客（hackers）早已不再固守 C 或 C++，转而投向了 Perl、Python 甚至 Lisp 的怀抱。

---

With server-based software, no one can tell you what language to use, because you control the whole system, right down to the hardware.  Different languages are good for different tasks.  You can use whichever is best for each.  And when you have competitors, "you can" means "you must" (we'll return to this later), because if you don't take advantage of this possibility, your competitors will.

由于服务端软件（Server-based software）让你拥有从底层硬件到上层应用的绝对掌控权，在编程语言的选择上，你完全可以自己说了算。既然每种语言各有所长，你大可针对不同的需求“见招拆招”，选出最优解。而在商业竞争的语境下，这种“自主选型”的权利往往会演变成一种“必须执行”的义务（这一点稍后详述）——毕竟，如果你不主动榨取这些技术红利，你的对手也绝不会坐失良机。

---

Most of our competitors used C and C++, and this made their software visibly inferior because (among other things), they had no way around the statelessness of CGI scripts.  If you were going to change something, all the changes had to happen on one page, with an Update button at the bottom.  As I've written elsewhere, by using Lisp , which many people still consider a research language, we could make the Viaweb editor behave more like desktop software.

当时大多数竞争对手还在用 C 和 C++ 编程，这让他们的软件显得相当笨重。究其原因，主要是他们跨不过 CGI 脚本“无状态”这道坎。如果你想改点什么，必须在单页上填完所有内容，再拉到最下面点那个“更新”按钮。正如我之前提到的，我们反其道而行之，选了 Lisp 这种在很多人眼里还待在实验室里的语言，却也因此让 Viaweb 的编辑器用起来就像桌面软件一样流畅自然。

---

Releases One of the most important changes in this new world is the way you do releases. In the desktop software business, doing a release is a huge trauma, in which the whole company sweats and strains to push out a single, giant piece of code.  Obvious comparisons suggest themselves, both to the process and the resulting product.

版本发布
在这个全新的领域里，最深刻的变革莫过于发布软件的方式。在以往的桌面软件时代，每一次 Release（发布）都像是一场惨烈的“阵痛”，全公司上下精疲力竭、严阵以待，只为交付那一坨臃肿沉重的代码。无论是发布的过程还是最终交付的产品，其艰辛程度都不禁让人联想起某些不仅形象、甚至有些狼狈的类比。

---

With server-based software, you can make changes almost as you would in a program you were writing for yourself.  You release software as a series of incremental changes instead of an occasional big explosion. A typical desktop software company might do one or two releases a year.  At Viaweb we often did three to five releases a day.

开发基于服务器的软件（Server-based software）时，修改代码就像在写私人程序一样随性自然。软件的更迭不再是憋大招式的偶尔爆发，而是细水长流的增量更新。普通的桌面软件公司一年也就发布一两次，但在 Viaweb，我们一天就能更新三到五次。

---

When you switch to this new model, you realize how much software development is affected by the way it is released.  Many of the nastiest problems you see in the desktop software business are due to catastrophic nature of releases.

一旦切换到这种新模式，你就会发现发布方式竟然如此深地塑造着软件开发。在桌面软件领域（Desktop Software），许多让人头疼不已的顽疾，归根结底都源于那种“一锤子买卖”式的、破坏性的发布机制。

---

When you release only one new version a year, you tend to deal with bugs wholesale.  Some time before the release date you assemble a new version in which half the code has been torn out and replaced, introducing countless bugs.  Then a squad of QA people step in and start counting them, and the programmers work down the list, fixing them.  They do not generally get to the end of the list, and indeed, no one is sure where the end is.  It's like fishing rubble out of a pond.  You never really know what's happening inside the software.

如果一年才发布一个新版本，Bug 往往是成堆出现的。在发布前夕，你会拼凑出一个新版本，由于其中半数代码都被推倒重来，自然会引入数不清的新问题。随后，QA（测试）团队入场开始清点这些 Bug，程序员则盯着列表逐一修复。他们通常忙不到头，甚至没人知道终点在哪。这感觉就像在池塘里打捞碎石，你永远无法看透软件内部到底发生了什么。

---

At best you end up with a statistical sort of correctness. With server-based software, most of the change is small and incremental.  That in itself is less likely to introduce bugs.  It also means you know what to test most carefully when you're about to release software: the last thing you changed.  You end up with a much firmer grip on the code.  As a general rule, you do know what's happening inside it.  You don't have the source code memorized, of course, but when you read the source you do it like a pilot scanning the instrument panel, not like a detective trying to unravel some mystery.

这种开发模式充其量只能保证一种概率上的正确性。相比之下，由于服务端软件的迭代大多是小步快跑、循序渐进的，这从源头上就降低了引入 Bug (漏洞) 的风险。这也意味着在发布前夕，你很清楚哪里才是测试的重中之重——也就是你刚刚动过的地方。如此一来，你对代码的掌控力会大大增强。通常情况下，你对内部逻辑了如指掌。虽然不至于对源码倒背如流，但当你审视代码时，那种感觉就像飞行员扫视仪表盘般笃定，而非像侦探面对一桩迷案那般毫无头绪。

---

Desktop software breeds a certain fatalism about bugs.  You know that you're shipping something loaded with bugs, and you've even set up mechanisms to compensate for it (e.g. patch releases).  So why worry about a few more?  Soon you're releasing whole features you know are broken.

做桌面软件久了，难免会产生一种对 Bug 的宿命论。你心知肚明，发布的产品里肯定藏着不少漏洞，甚至还专门搞了一套补救机制（比如发布 Patch 版本）。既然如此，多几个少几个又何必纠结呢？久而久之，哪怕明知某些功能还没修好，你也照样敢把它们推上线。

---

Apple did this earlier this year.  They felt under pressure to release their new OS, whose release date had already slipped four times, but some of the software (support for CDs and DVDs) wasn't ready. The solution?  They released the OS without the unfinished parts, and users will have to install them later.

今年早些时候，Apple（苹果）也陷入过这种境地。当时新系统的发布日期已经跳票了四次，迫于压力他们必须得交卷了，可偏偏像 CD 和 DVD 支持这类功能还没开发完。你猜他们怎么解决的？Apple 直接砍掉了没写完的部分，先把 OS 裸机发出来，剩下的功能让用户以后自己打补丁。

---

With Web-based software, you never have to release software before it works, and you can release it as soon as it does work. The industry veteran may be thinking, it's a fine-sounding idea to say that you never have to release software before it works, but what happens when you've promised to deliver a new version of your software by a certain date?  With Web-based software, you wouldn't make such a promise, because there are no versions.  Your software changes gradually and continuously.  Some changes might be bigger than others, but the idea of versions just doesn't naturally fit onto Web-based software.

在 Web 软件的时代，你再也不必在产品成熟前仓促上线，而一旦成型，又能立刻推向用户。老练的业内人士或许会嘀咕：‘说得倒轻巧，可要是已经答应了客户在某天交付新版本，该怎么办？’事实上，开发 Web 软件时你根本不会许下这种承诺，因为‘版本’（Version）的概念已不复存在。软件的更迭是细水长流、连绵不断的。即便某些改动规模较大，‘版本号’这种生硬的刻度也早已无法契合 Web 软件持续进化的特质了。

---

If anyone remembers Viaweb this might sound odd, because we were always announcing new versions.  This was done entirely for PR purposes.  The trade press, we learned, thinks in version numbers. They will give you major coverage for a major release, meaning a new first digit on the version number, and generally a paragraph at most for a point release, meaning a new digit after the decimal point.

对于还记得 Viaweb 的人来说，这番话听起来或许有些违和，因为那时我们总在马不停蹄地发布新版本。但这其实完全是出于公关策略。我们后来发现，行业媒体（Trade press）是盯着版本号看菜下饭的：如果是大版本更新（即版本号首位数字变了），他们会大写特写；但如果是小版本更迭（即小数点后的数字变了），通常顶多也就分到一个段落的篇幅。

---

Some of our competitors were offering desktop software and actually had version numbers.  And for these releases, the mere fact of which seemed to us evidence of their backwardness, they would get all kinds of publicity.  We didn't want to miss out, so we started giving version numbers to our software too.  When we wanted some publicity, we'd make a list of all the features we'd added since the last "release," stick a new version number on the software, and issue a press release saying that the new version was available immediately.  Amazingly, no one ever called us on it.

那时，一些竞争对手还在卖那种带版本号的桌面软件（desktop software）。在我们看来，光是“发布新版”这种形式本身就显得过时，可他们偏偏能借此赚足眼球。为了不落下风，我们也依样画葫芦给软件定起了版本。每当需要造点势，我们就把自上次“发布”以来新增的功能列个清单，贴上个新版本号，然后发篇通稿宣布新版本即刻上线。神奇的是，竟然从来没人戳穿过这套把戏。

---

By the time we were bought, we had done this three times, so we were on Version 4.  Version 4.1 if I remember correctly.  After Viaweb became Yahoo Store, there was no longer such a desperate need for publicity, so although the software continued to evolve, the whole idea of version numbers was quietly dropped.

公司被收购那会儿，产品已经历经三次迭代，正跑在 4.0 版本上——如果我没记错，准确说是 4.1 版。随着 Viaweb 正式更名为 Yahoo Store，我们不再像以前那样渴望曝光，虽说软件还在不断进化，但“版本号”这种说法也就被大家心照不宣地淡忘了。

---

Bugs The other major technical advantage of Web-based software is that you can reproduce most bugs.  You have the users' data right there on your disk.  If someone breaks your software, you don't have to try to guess what's going on, as you would with desktop software: you should be able to reproduce the error while they're on the phone with you.  You might even know about it already, if you have code for noticing errors built into your application.

聊聊 Bug。Web 软件在技术上的另一大杀手锏，在于它能让大多数 Bug 无所遁形。毕竟，用户数据就躺在你的硬盘里。当软件出故障时，你再也不用像修桌面软件那样苦思冥想、瞎碰运气；甚至对方电话还没挂，你就能在本地复现那个错误。要是你在程序里预埋了监控代码，恐怕还没等用户开口，你早就对问题了然于胸了。

---

Web-based software gets used round the clock, so everything you do is immediately put through the wringer.  Bugs turn up quickly. Software companies are sometimes accused of letting the users debug their software.  And that is just what I'm advocating.  For Web-based software it's actually a good plan, because the bugs are fewer and transient.  When you release software gradually you get far fewer bugs to start with.  And when you can reproduce errors and release changes instantly, you can find and fix most bugs as soon as they appear.  We never had enough bugs at any one time to bother with a formal bug-tracking system.

Web 软件全天候在线，这意味着你的每一行代码都会立刻被推向实战，接受最严苛的打磨。Bug 总是现形得很快。虽然常有人诟病软件公司把用户当成“测试员”，但这恰恰是我所倡导的策略。对 Web 软件而言，这其实非常高明，因为此时的 Bug 往往数量有限且转瞬即逝。通过灰度发布（Release gradually），你从源头上就减少了 Bug 的滋生；再加上能够即时复现错误并秒速推送更新，大部分问题在露头的一瞬间就能被解决。在我们的经历中，从未有过 Bug 堆积如山的时候，自然也用不着那一套繁琐正式的 Bug 追踪系统（Bug-tracking system）。

---

You should test changes before you release them, of course, so no major bugs should get released.  Those few that inevitably slip through will involve borderline cases and will only affect the few users that encounter them before someone calls in to complain.  As long as you fix bugs right away, the net effect, for the average user, is far fewer bugs.  I doubt the average Viaweb user ever saw a bug.

发布前的测试自然是必经之路，这能确保重大 Bug 不至于流向市场。至于那些不可避免的“漏网之鱼”，大多只存在于极端边缘的场景中，且仅会在有人反馈投诉前的空窗期，波及极少数撞上它们的倒霉用户。只要你坚持即发现即修复，对绝大多数用户而言，最终体感到的 Bug 反而会大幅减少。我甚至怀疑，Viaweb 的普通用户压根就没见过 Bug 长什么样。

---

Fixing fresh bugs is easier than fixing old ones.  It's usually fairly quick to find a bug in code you just wrote.  When it turns up you often know what's wrong before you even look at the source, because you were already worrying about it subconsciously. Fixing a bug in something you wrote six months ago (the average case if you release once a year) is a lot more work.  And since you don't understand the code as well, you're more likely to fix it in an ugly way, or even introduce more bugs. [4] When you catch bugs early, you also get fewer compound bugs.

修复刚出炉的 Bug 总是比对付陈年旧账要轻松得多。在手感尚热的代码里找错通常飞快，Bug 一冒头，你甚至不用翻源码就能心领神会——毕竟你的潜意识早就在为那个隐患捏着把汗了。可要是去修半年前写的代码（如果你一年才发一个版本，这就是常态），那可就费劲了。由于对代码已经生疏，你不仅修复手段可能不够优雅，甚至还容易按下葫芦浮起瓢，滋生出更多新问题。[4] 此外，及早发现 Bug 还能有效避免它们交织成更复杂的“复合型 Bug”。

---

Compound bugs are two separate bugs that interact:  you trip going downstairs, and when you reach for the handrail it comes off in your hand.  In software this kind of bug is the hardest to find, and also tends to have the worst consequences. [5]  The traditional "break everything and then filter out the bugs" approach inherently yields a lot of compound bugs.  And software that's released in a series of small changes inherently tends not to. The floors are constantly being swept clean of any loose objects that might later get stuck in something.

复合缺陷（Compound bugs）本质上是两个独立缺陷的连锁反应：就像你下楼时打了个趔趄，本想伸手抓扶手稳住身体，结果扶手也跟着掉了下来。
在软件开发中，这类缺陷最难被察觉，造成的后果也往往最惨重。[5]
传统的“推倒重来再排查缺陷”模式，由于步子迈得太大，天然容易滋生大量的复合缺陷。
相比之下，采取小步快跑、持续迭代发布的软件则很少遇到这种情况。这就像是有人在不停地清扫地面，随时清理掉那些可能绊倒人或卡住机器的杂物。

---

It helps if you use a technique called functional programming. Functional programming means avoiding side-effects.  It's something you're more likely to see in research papers than commercial software, but for Web-based applications it turns out to be really useful.  It's hard to write entire programs as purely functional code, but you can write substantial chunks this way.  It makes those parts of your software easier to test, because they have no state, and that is very convenient in a situation where you are constantly making and testing small modifications.  I wrote much of Viaweb's editor in this style, and we made our scripting language, RTML , a purely functional language.

采用函数式编程（functional programming）技术会让你事半功倍。所谓函数式编程，核心在于规避“副作用”。虽然这种范式常出现在学术论文而非商业软件中，但事实证明，它在 Web 应用开发中大放异彩。尽管很难将整套程序完全写成纯函数式代码，但你完全可以这样编写大部分核心模块。由于不涉及“状态”，这些模块的测试变得轻而易举，这对于需要频繁微调、快速迭代的开发场景来说简直是福音。当年在开发 Viaweb 的编辑器时，我就大量运用了这种风格，甚至将我们的脚本语言 RTML 直接设计成了纯函数式语言。

---

People from the desktop software business will find this hard to credit, but at Viaweb bugs became almost a game.  Since most released bugs involved borderline cases, the users who encountered them were likely to be advanced users, pushing the envelope.  Advanced users are more forgiving about bugs, especially since you probably introduced them in the course of adding some feature they were asking for.  In fact, because bugs were rare and you had to be doing sophisticated things to see them, advanced users were often proud to catch one.  They would call support in a spirit more of triumph than anger, as if they had scored points off us.

对于习惯了开发桌面软件的人来说，这听起来可能有些匪夷所思：在 Viaweb，找 Bug 几乎成了一种游戏。
由于在线上版本中漏掉的 Bug 大多只出现在极端场景，能撞见它们的多半是那些爱“折腾”的高级用户。这类用户对 Bug 的容忍度很高，尤其是当你为了实现他们点名要的功能而不小心引入了 Bug 时。事实上，正因为 Bug 难得一见，且非得深钻业务逻辑才能触发，高级用户反而以此为荣。他们给客服打电话时毫无怒意，倒像是大获全胜一般，仿佛在跟我们的博弈中又得了一分。

---

Support When you can reproduce errors, it changes your approach to customer support.  At most software companies, support is offered as a way to make customers feel better.  They're either calling you about a known bug, or they're just doing something wrong and you have to figure out what.  In either case there's not much you can learn from them.  And so you tend to view support calls as a pain in the ass that you want to isolate from your developers as much as possible.

客户支持
当你能够重现那些错误时，你对客户支持的认知将发生质变。在大多数软件公司，客服更像是一种安抚手段。客户找上门来，要么是碰上了已知的 Bug，要么是自己操作不当，而你得费劲去猜他们到底哪儿做错了。无论哪种情况，你都很难从中获得什么有价值的反馈。久而久之，你就会把客户的求助电话看作一种避之不及的麻烦，恨不得在客服与开发人员（developers）之间筑起一道高墙。

---

This was not how things worked at Viaweb.  At Viaweb, support was free, because we wanted to hear from customers.  If someone had a problem, we wanted to know about it right away so that we could reproduce the error and release a fix.

Viaweb 的做法则完全不同。在这里，客户支持不收一分钱，因为我们渴望听到用户的反馈。只要有人遇到麻烦，我们都希望第一时间知晓，以便能迅速复现问题并发布修复补丁。

---

So at Viaweb the developers were always in close contact with support.  The customer support people were about thirty feet away from the programmers, and knew that they could always interrupt anything with a report of a genuine bug.  We would leave a board meeting to fix a serious bug.

在 Viaweb，开发团队与客服部门始终保持着紧密的联结。客服同事就在离程序员不到十米远的地方，他们很清楚，只要发现了实实在在的 Bug，随时可以打断任何人的工作。哪怕正开着董事会，我们也会为了修复严重漏洞而中途离席。

---

Our approach to support made everyone happier.  The customers were delighted.  Just imagine how it would feel to call a support line and be treated as someone bringing important news.  The customer support people liked it because it meant they could help the users, instead of reading scripts to them.  And the programmers liked it because they could reproduce bugs instead of just hearing vague second-hand reports about them.

我们对技术支持模式的革新让每个人都皆大欢喜。客户感到备受礼遇——试想一下，当你拨通热线时，对方并非把你当成麻烦，而是视作一位带来重要情报的贵客，那是种怎样的体验？客服团队也乐在其中，因为他们终于能实实在在地解决问题，而非机械地背诵话术。至于程序员们更是拍手称快，因为他们能直接复现 Bug，再也不必被那些语焉不详的二手报告搞得焦头烂额了。

---

Our policy of fixing bugs on the fly changed the relationship between customer support people and hackers.  At most software companies, support people are underpaid human shields, and hackers are little copies of God the Father, creators of the world.  Whatever the procedure for reporting bugs, it is likely to be one-directional: support people who hear about bugs fill out some form that eventually gets passed on (possibly via QA) to programmers, who put it on their list of things to do.  It was very different at Viaweb.

我们这种随时随地修复 Bug 的做法，彻底改变了客服与 Hacker 之间的关系。在大多数软件公司，客服人员更像是拿着微薄薪水的“人肉盾牌”，而 Hacker 则是高高在上的创世神。无论漏洞反馈流程如何设计，通常都是单向的：客服听到反馈后填张表，层层传递（可能还要经过 QA 质检环节）到程序员手里，最后被塞进那份长长的待办清单。但在 Viaweb，一切都截然不同。

---

Within a minute of hearing about a bug from a customer, the support people could be standing next to a programmer hearing him say "Shit, you're right, it's a bug." It delighted the support people to hear that "you're right" from the hackers.  They used to bring us bugs with the same expectant air as a cat bringing you a mouse it has just killed.   It also made them more careful in judging the seriousness of a bug, because now their honor was on the line.

刚从客户那儿听说一个 Bug，客服转头就能站到程序员跟前，亲耳听见对方嘟囔一句：“该死，你是对的，这真是个 Bug。” 能从这帮 Hackers 嘴里讨到一句“你是对的”，简直让客服们乐开了花。他们以前跑来报 Bug 时的那股期待劲儿，活像家猫显摆战利品一样，叼着刚抓的老鼠送到你面前。同时，这套机制也让他们在定性 Bug 严重程度时慎之又慎，毕竟这回赌上的可是他们自己的名誉。

---

After we were bought by Yahoo, the customer support people were moved far away from the programmers.  It was only then that we realized that they were effectively QA and to some extent marketing as well.  In addition to catching bugs, they were the keepers of the knowledge of vaguer, buglike things, like features that confused users. [6]  They were also a kind of proxy focus group; we could ask them which of two new features users wanted more, and they were always right.

被 Yahoo 收购后，客服团队被迁往了远离程序员办公区的地方。直到那时我们才后知后觉：这群人其实不仅是客服，还实质性地扮演着 QA 甚至是部分市场调研的角色。他们不仅能揪出 Bug，还像“活字典”一样熟知那些界定模糊的体验问题，比如哪些功能会让用户一头雾水。他们甚至成了我们身边的“民间调研组”，每当我们纠结于两个新功能孰优孰劣并去征询他们的意见时，他们的直觉总是惊人地准确。

---

Morale Being able to release software immediately is a big motivator. Often as I was walking to work I would think of some change I wanted to make to the software, and do it that day.  This worked for bigger features as well.  Even if something was going to take two weeks to write (few projects took longer), I knew I could see the effect in the software as soon as it was done.

成就感（Morale） 能够即时发布软件，本身就是一种莫大的激励。以前走在上班路上，我脑子里常会蹦出一些修改软件的点子，当天就能把它写出来。开发大功能时也是如此。即便某个功能需要写上两周（很少有项目会超过这个周期），我心里也很有底：只要一完工，我就能立刻在软件中看到改动后的成果。

---

If I'd had to wait a year for the next release, I would have shelved most of these ideas, for a while at least.  The thing about ideas, though, is that they lead to more ideas.  Have you ever noticed that when you sit down to write something, half the ideas that end up in it are ones you thought of while writing it?  The same thing happens with software.  Working to implement one idea gives you more ideas.  So shelving an idea costs you not only that delay in implementing it, but also all the ideas that implementing it would have led to.  In fact, shelving an idea probably even inhibits new ideas: as you start to think of some new feature, you catch sight of the shelf and think "but I already have a lot of new things I want to do for the next release." What big companies do instead of implementing features is plan them.  At Viaweb we sometimes ran into trouble on this account.

如果非要等上一年才能发布新版本，我多半会把这些念头先搁在一边。但灵感这东西有个特性：它能催生更多灵感。你发现没？当你提笔写作时，最终跃然纸上的内容，有一半都是在写的那一刻才蹦出来的。写软件也一个样，动手实现一个想法的过程，本身就会不断带出新思路。所以，把想法束之高阁，代价可不仅仅是进度延后，你还丢掉了那些本该由它繁衍出来的‘子子孙孙’。甚至，这种拖延还会扼杀创造力：每当你萌生新功能的火花，转头看到积压的任务清单，心气儿就没了——‘下个版本要做的已经够多了’。大公司往往不是在做功能，而是在‘规划’功能。以前在 Viaweb，我们也没少因为这种思维定式吃苦头。

---

Investors and analysts would ask us what we had planned for the future.  The truthful answer would have been, we didn't have any plans.  We had general ideas about things we wanted to improve, but if we knew how we would have done it already.  What were we going to do in the next six months? Whatever looked like the biggest win.  I don't know if I ever dared give this answer, but that was the truth.  Plans are just another word for ideas on the shelf.

投资者和分析师常会追问我们的未来规划。若说实话，我们当时手里压根没有计划。我们确实对改进方向有一些模糊的构想，但凡我们知道路该怎么走，早就动身出发了。至于接下来的半年要做什么？答案是：哪件事最值得做，我们就做哪件。我不确定自己当年是否有胆量这样回答，但事实确实如此。所谓计划，不过是那些被束之高阁的想法罢了。

---

When we thought of good ideas, we implemented them. At Viaweb, as at many software companies, most code had one definite owner.  But when you owned something you really owned it: no one except the owner of a piece of software had to approve (or even know about) a release.  There was no protection against breakage except the fear of looking like an idiot to one's peers, and that was more than enough.  I may have given the impression that we just blithely plowed forward writing code.  We did go fast, but we thought very carefully before we released software onto those servers.  And paying attention is more important to reliability than moving slowly.  Because he pays close attention, a Navy pilot can land a 40,000 lb. aircraft at 140 miles per hour on a pitching carrier deck, at night, more safely than the average teenager can cut a bagel.

有了好点子，我们便着手实现。在 Viaweb，代码和许多公司一样实行“责任制”，但这里的“所有权”是实打实的：代码上线无需任何人审批，甚至不必支会旁人。除了不想在同僚面前丢脸的自尊心，没有任何制度约束你别把事情搞砸，但这已经绰绰有余了。或许这听起来像是在盲目冒进，我们确实跑得飞快，但在把代码部署到服务器前，实则慎之又慎。比起磨洋工，高度专注才是可靠性的核心。正如海军飞行员能在漆黑的夜晚，驾驶 4 万磅重的战机以 140 英里的时速精准降落在颠簸的航母甲板上，这全靠注意力的高度集中——这种操作甚至比普通青少年切个百吉饼（Bagel）还要安全。

---

This way of writing software is a double-edged sword of course. It works a lot better for a small team of good, trusted programmers than it would for a big company of mediocre ones, where bad ideas are caught by committees instead of the people that had them.

这种开发模式自然有利有弊。它在精英云集、彼此托付的小团队里能如鱼得水，可一旦放到平庸之辈扎堆的大公司，便会水土不服——在那种环境下，纠正错误的不再是创作者本身，而是冗长的评审委员会。

---

Brooks in Reverse Fortunately, Web-based software does require fewer programmers. I once worked for a medium-sized desktop software company that had over 100 people working in engineering as a whole.  Only 13 of these were in product development.  All the rest were working on releases, ports, and so on.  With Web-based software, all you need (at most) are the 13 people, because there are no releases, ports, and so on.

反向的‘布鲁克斯法则’（Brooks’ Law）。幸运的是，Web 软件确实不再需要那么多程序员了。我曾供职于一家中型桌面软件公司，整个工程团队超过百人，但真正负责产品开发的只有 13 个。剩下的所有人全在处理版本发布、平台移植之类的琐事。而开发 Web 软件时，你顶多只需要那 13 个人，因为那些所谓的发布和移植工作全都消失了。


---

Viaweb was written by just three people. [7]  I was always under pressure to hire more, because we wanted to get bought, and we knew that buyers would have a hard time paying a high price for a company with only three programmers.  (Solution:  we hired more, but created new projects for them.) When you can write software with fewer programmers, it saves you more than money.  As Fred Brooks pointed out in The Mythical Man-Month, adding people to a project tends to slow it down.  The number of possible connections between developers grows exponentially with the size of the group.  The larger the group, the more time they'll spend in meetings negotiating how their software will work together, and the more bugs they'll get from unforeseen interactions.

Viaweb 最初其实只有三个人。[7] 那会儿我总被催着多招点人，毕竟我们奔着被收购去，也深知买家很难接受花大价钱买下一家只有三个程序员的公司。（折中方案是：人照招，但让他们去负责新项目。）其实，能用精简的团队搞定软件开发，省下的远不止是钱。正如 Fred Brooks 在《人月神话》(The Mythical Man-Month) 中所言，往项目里塞人往往只会拖后腿。开发者之间的沟通路径会随团队规模呈指数级增长。人越多，开会协调系统对接的时间就越多，那些因缺乏默契而产生的 Bug 也就越层出不穷。

---

Fortunately, this process also works in reverse: as groups get smaller, software development gets exponentially more efficient. I can't remember the programmers at Viaweb ever having an actual meeting.  We never had more to say at any one time than we could say as we were walking to lunch.

好在这一规律反过来也成立：团队规模越精简，软件开发的效率反而会呈指数级飙升。在我的记忆里，Viaweb 的程序员们从没正儿八经开过会。哪怕有什么要紧事，在结伴去吃午饭的路上也就顺口聊完了。

---

If there is a downside here, it is that all the programmers have to be to some degree system administrators as well.  When you're hosting software, someone has to be watching the servers, and in practice the only people who can do this properly are the ones who wrote the software.  At Viaweb our system had so many components and changed so frequently that there was no definite border between software and infrastructure.  Arbitrarily declaring such a border would have constrained our design choices.  And so although we were constantly hoping that one day ("in a couple months") everything would be stable enough that we could hire someone whose job was just to worry about the servers, it never happened.

若要说这种模式有什么美中不足，那就是每位程序员都得兼职系统管理员（system administrators）。托管软件意味着必须有人时刻盯着服务器，而现实中，唯有开发者本人才能真正胜任。在 Viaweb，系统组件之复杂、迭代之频繁，使得软件与基础设施（infrastructure）之间根本不存在所谓的边界。强行划清界限只会束缚我们的设计思路。所以，尽管我们总幻想着过几个月等系统稳定了，就能招个专人来照看服务器，但那一天从未真正到来。

---

I don't think it could be any other way, as long as you're still actively developing the product.  Web-based software is never going to be something you write, check in, and go home.  It's a live thing, running on your servers right now.  A bad bug might not just crash one user's process; it could crash them all.  If a bug in your code corrupts some data on disk, you have to fix it.  And so on.  We found that you don't have to watch the servers every minute (after the first year or so), but you definitely want to keep an eye on things you've changed recently.  You don't release code late at night and then go home.

只要你还在打磨产品，这种状态就无法避免。Web 软件绝非那种写完、提交（check in）就能撒手不管的活儿。它是一个鲜活的生命体，此时此刻就在你的服务器上跳动。一个致命漏洞（bug）影响的可不止是单个用户，它可能让全线崩溃。如果代码里的问题搞坏了磁盘数据，你必须立刻顶上。诸如此类。我们发现，虽然熬过第一年左右就不必时刻盯着服务器，但对于刚改动的地方，你必须保持警惕。你绝不会在深夜发布完代码后，就心安理得地回家睡觉。

---

Watching Users With server-based software, you're in closer touch with your code. You can also be in closer touch with your users.  Intuit is famous for introducing themselves to customers at retail stores and asking to follow them home.  If you've ever watched someone use your software for the first time, you know what surprises must have awaited them.

近距离观察用户。基于服务器（Server-based）的软件模式，不仅让你能实时掌控代码，也拉近了你与用户的距离。Intuit 公司有个出名的传统：他们在零售店里主动接触顾客，甚至请求“跟回家去”看他们如何操作。如果你曾亲眼目睹过新手第一次上手你的软件，你一定明白，那场面总会有些出人意料的“惊喜”。

---

Software should do what users think it will.  But you can't have any idea what users will be thinking, believe me, until you watch them.  And server-based software gives you unprecedented information about their behavior.  You're not limited to small, artificial focus groups.  You can see every click made by every user.  You have to consider carefully what you're going to look at, because you don't want to violate users' privacy, but even the most general statistical sampling can be very useful.

理想的软件应当顺应用户的直觉。但请相信我，在亲眼观察他们之前，你永远无法预判用户的真实想法。好在基于服务器的软件（server-based software）能让我们以前所未有的维度洞察用户行为。你不再受困于规模有限、且带有表演性质的焦点小组（focus groups），而是能实实在在地看到每一位用户的每一次点击。当然，你必须审慎决定观察的对象，以免触碰隐私红线；但哪怕只是最基础的统计抽样，其价值也往往超乎想象。

---

When you have the users on your server, you don't have to rely on benchmarks, for example.  Benchmarks are simulated users.  With server-based software, you can watch actual users.  To decide what to optimize, just log into a server and see what's consuming all the CPU.  And you know when to stop optimizing too: we eventually got the Viaweb editor to the point where it was memory-bound rather than CPU-bound, and since there was nothing we could do to decrease the size of users' data (well, nothing easy), we knew we might as well stop there.

只要用户就在你的服务器上，你就再也不必迷信基准测试（Benchmarks）了。毕竟基准测试只是在模拟用户，而有了基于服务器的软件，你能观察到实打实的真实行为。想知道该优化哪儿？登录服务器瞧瞧谁在狂吃 CPU 就行。你甚至能明确收手的时机：当年我们把 Viaweb 编辑器优化到了性能瓶颈不再是 CPU 而是内存的程度，既然缩减用户数据规模这事儿没那么容易，我们也就知道该适可而止了。

---

Efficiency matters for server-based software, because you're paying for the hardware.  The number of users you can support per server is the divisor of your capital cost, so if you can make your software very efficient you can undersell competitors and still make a profit.  At Viaweb we got the capital cost per user down to about $5.  It would be less now, probably less than the cost of sending them the first month's bill.  Hardware is free now, if your software is reasonably efficient.

运行服务器端软件时，效率就是生命线，毕竟硬件成本都得由你承担。单台服务器承载的用户数直接决定了分摊到每个人头上的固定成本；因此，只要你的软件效率够高，即便定价远低于同行，你依然有利可图。当年在 Viaweb，我们将单用户硬件成本压到了 5 美元左右。放到今天，这个数字只会更低，没准比给用户寄一张纸质账单的成本还要少。可以说，只要软件效率过关，硬件成本如今几乎可以忽略不计。

---

Watching users can guide you in design as well as optimization. Viaweb had a scripting language called RTML that let advanced users define their own page styles.  We found that RTML became a kind of suggestion box, because users only used it when the predefined page styles couldn't do what they wanted.  Originally the editor put button bars across the page, for example, but after a number of users used RTML to put buttons down the left side , we made that an option (in fact the default) in the predefined page styles.

观察用户不仅能为你的设计指路，还能帮助你优化产品。在 Viaweb，我们提供了一种叫 RTML 的脚本语言，让资深用户能自定义页面样式。后来我们发现，RTML 简直成了某种形式的“意见箱”——只有当预设样式满足不了需求时，用户才会动用它。比如，编辑器最初默认将导航按钮横向排列，但当我们看到大量用户通过 RTML 把按钮改到左侧侧边栏后，我们便在预设样式里加入了这个选项，并最终将其定为了默认设置。

---

Finally, by watching users you can often tell when they're in trouble.  And since the customer is always right, that's a sign of something you need to fix.  At Viaweb the key to getting users was the online test drive.  It was not just a series of slides built by marketing people.  In our test drive, users actually used the software.  It took about five minutes, and at the end of it they had built a real, working store.

最后，只要多观察用户，你就能发现他们什么时候卡壳了。既然“客户永远是对的”，那么他们遇到的麻烦就是你查漏补缺的信号。在 Viaweb，我们吸引用户的杀手锏是“在线试用”（online test drive）。这可不是市场部整出来的几张幻灯片演示，而是实打实的操作。用户只需要花上五分钟左右亲自动手，试用结束时，他们就已经建起了一家真正能开张的网店。

---

The test drive was the way we got nearly all our new users.  I think it will be the same for most Web-based applications.   If users can get through a test drive successfully, they'll like the product.  If they get confused or bored, they won't.  So anything we could do to get more people through the test drive would increase our growth rate.

试用（Test drive）几乎是我们获取所有新用户的杀手锏。我觉得对大多数 Web 应用来说，情况大抵如此。只要用户能顺畅地走完试用流程，他们就会爱上这款产品；反之，如果过程让他们感到困惑或乏味，他们便会掉头就走。所以，我们只要能在引导更多人完成试用上多下功夫，增长率自然就会水涨船高。

---

I studied click trails of people taking the test drive and found that at a certain step they would get confused and click on the browser's Back button.  (If you try writing Web-based applications, you'll find that the Back button becomes one of your most interesting philosophical problems.) So I added a message at that point, telling users that they were nearly finished, and reminding them not to click on the Back button.  Another great thing about Web-based software is that you get instant feedback from changes:  the number of people completing the test drive rose immediately from 60% to 90%.  And since the number of new users was a function of the number of completed test drives, our revenue growth increased by 50%, just from that change.

我研究了用户试用时的点击轨迹，发现他们在某个特定环节总会感到困惑，下意识地去点浏览器的返回（Back）按钮。（如果你开发过 Web 应用，就会明白“返回”按钮简直是个磨人的哲学难题。）于是，我在那儿加了句提示，告诉大家就快大功告成了，千万别点返回。Web 软件最棒的一点就是反馈极快：改动刚上线，试用完成率就从 60% 飙升到了 90%。既然新用户规模直接取决于试用完成度，仅凭这一个小小的改动，我们的营收增长就足足提升了 50%。

---

Money In the early 1990s I read an article in which someone said that software was a subscription business.  At first this seemed a very cynical statement.  But later I realized that it reflects reality: software development is an ongoing process.  I think it's cleaner if you openly charge subscription fees, instead of forcing people to keep buying and installing new versions so that they'll keep paying you.  And fortunately, subscriptions are the natural way to bill for Web-based applications.

聊聊钱。90 年代初，我读到一篇文章，作者管软件叫“订阅制生意”。起初我觉得这说法挺偏激的，但后来我意识到这才是真相：软件开发本质上是个持续迭代的过程。与其为了让用户掏钱，而强迫他们不断购买和安装新版本，倒不如打开天窗说亮话，直接收订阅费来得体面。好在对于 Web 应用（Web-based applications）来说，订阅制本身就是最顺理成章的收费方式。

---

Hosting applications is an area where companies will play a role that is not likely to be filled by freeware.  Hosting applications is a lot of stress, and has real expenses.  No one is going to want to do it for free.

在应用托管（Hosting applications）这件事上，企业扮演的角色是免费软件难以取代的。毕竟，运维托管不仅劳心费神，还得投入真金白银。这种吃力又不讨好的苦差事，没人愿意一直白干。

---

For companies, Web-based applications are an ideal source of revenue. Instead of starting each quarter with a blank slate, you have a recurring revenue stream.  Because your software evolves gradually, you don't have to worry that a new model will flop; there never need be a new model, per se, and if you do something to the software that users hate, you'll know right away.  You have no trouble with uncollectable bills; if someone won't pay you can just turn off the service.  And there is no possibility of piracy.

对企业而言，Web 应用简直是梦寐以求的现金奶牛。你不用在每个季度伊始都为了业绩从零起步，因为账面上总有一笔稳定的续费收入。由于软件是小步快跑、迭代更新的，你无需豪赌一个“全新版本”能否成功——严格来说，根本不存在所谓的新旧版本之分；即便某次改动招人烦，你也能瞬间察觉并调整。你再也不必为坏账发愁，谁不给钱，停掉服务便是。更妙的是，这里完全没有盗版的容身之地。

---

That last "advantage" may turn out to be a problem.  Some amount of piracy is to the advantage of software companies.  If some user really would not have bought your software at any price, you haven't lost anything if he uses a pirated copy.  In fact you gain, because he is one more user helping to make your software the standard-- or who might buy a copy later, when he graduates from high school.

最后提到的这项“优势”，到头来没准儿是个麻烦。其实，适度的盗版对软件公司反倒有好处。如果一个用户横竖都不可能掏钱买你的软件，那他用不用盗版，对你来说都没损失。你甚至还赚了：因为他成了推高软件市场占有率的一分子，帮你把产品喂成了行业标准；又或者，等这孩子高中毕业有了购买力，没准儿哪天就补票买正版了。

---

When they can, companies like to do something called price discrimination, which means charging each customer as much as they can afford. [8] Software is particularly suitable for price discrimination, because the marginal cost is close to zero.  This is why some software costs more to run on Suns than on Intel boxes: a company that uses Suns is not interested in saving money and can safely be charged more.  Piracy is effectively the lowest tier of price discrimination.  I think that software companies understand this and deliberately turn a blind eye to some kinds of piracy. [9] With server-based software they are going to have to come up with some other solution.

只要有机会，公司都热衷于玩一种叫“价格歧视”（price discrimination）的游戏，说白了就是看人下菜碟，尽可能榨取客户能承受的最高价。[8] 软件行业天然适合这一套，毕竟它的边际成本几乎为零。这也能解释为什么同样的软件，在 Sun 工作站上运行就是要比在 Intel 机器上贵：会用 Sun 的公司通常不差钱，多收点费也心安理得。从本质上讲，盗版其实是价格歧视链条中的最底端。我觉得软件公司对此心知肚明，甚至会有意纵容某些盗版行为。[9] 但到了云端服务器软件的时代，他们就得另寻他法来维持这种定价策略了。

---

Web-based software sells well, especially in comparison to desktop software, because it's easy to buy.  You might think that people decide to buy something, and then buy it, as two separate steps. That's what I thought before Viaweb, to the extent I thought about the question at all.  In fact the second step can propagate back into the first: if something is hard to buy, people will change their mind about whether they wanted it.  And vice versa: you'll sell more of something when it's easy to buy.  I buy more books because Amazon exists.  Web-based software is just about the easiest thing in the world to buy, especially if you have just done an online demo.  Users should not have to do much more than enter a credit card number.  (Make them do more at your peril.) Sometimes Web-based software is offered through ISPs acting as resellers.  This is a bad idea.  You have to be administering the servers, because you need to be constantly improving both hardware and software.  If you give up direct control of the servers, you give up most of the advantages of developing Web-based applications.

Web 软件之所以比桌面软件更畅销，关键在于其极低的购买门槛。你或许觉得“决定买”和“动手买”是两码事，在创办 Viaweb 之前，如果我对此有过思考，大概也会这么想。但现实是，购买过程的难易会直接动摇购买意愿：东西一旦难买，人们就会琢磨自己是不是真的需要它；反之，购买越顺畅，销量就越高。正如有了 Amazon，我买书的频率也变高了。Web 软件堪称世上最易获取的商品，尤其是当用户刚看完在线演示（Demo）时，除了输入信用卡号，你不该让他们多费一丁点儿劲（否则后果自负）。有些公司通过 ISP（互联网服务商）转售 Web 软件，这简直是个馊主意。你必须亲自掌控服务器，以便持续迭代软硬件。一旦交出服务器的控制权，开发 Web 应用的核心优势也就丧失殆尽了。

---

Several of our competitors shot themselves in the foot this way-- usually, I think, because they were overrun by suits who were excited about this huge potential channel, and didn't realize that it would ruin the product they hoped to sell through it.  Selling Web-based software through ISPs is like selling sushi through vending machines.

我们的好几个竞争对手都在这上面栽了跟头——依我看，这通常是因为公司被那群西装革履的高管（Suits）给控制了。他们只顾着为这个潜力巨大的新渠道兴奋不已，却没意识到这会毁了他们想卖的产品。说到底，通过 ISP（互联网服务提供商）卖 Web-based 软件，简直就像在自动贩卖机里卖寿司一样不靠谱。

---

Customers Who will the customers be?  At Viaweb they were initially individuals and smaller companies, and I think this will be the rule with Web-based applications.  These are the users who are ready to try new things, partly because they're more flexible, and partly because they want the lower costs of new technology.

关于目标客户：谁会买账？在 Viaweb 早期，我们的客户大多是个人和小公司，我觉得这正是 Web 软件（Web-based applications）发展的普遍规律。这类用户最敢于尝鲜，一方面是因为他们转型灵活，没有条条框框；另一方面，他们也渴望通过新技术来削减成本。

---

Web-based applications will often be the best thing for big companies too (though they'll be slow to realize it).  The best intranet is the Internet.  If a company uses true Web-based applications, the software will work better, the servers will be better administered, and employees will have access to the system from anywhere.

其实对大公司而言，Web 化应用往往也是最优解，只是他们通常后知后觉。最理想的内网 (Intranet) 应当直接架构在互联网之上。一旦公司拥抱了真正的 Web 应用，软件效能会显著提升，服务器运维将更加井然有序，而员工无论身处何地，都能与系统无缝连接。

---

The argument against this approach usually hinges on security: if access is easier for employees, it will be for bad guys too.  Some larger merchants were reluctant to use Viaweb because they thought customers' credit card information would be safer on their own servers.  It was not easy to make this point diplomatically, but in fact the data was almost certainly safer in our hands than theirs.  Who can hire better people to manage security, a technology startup whose whole business is running servers, or a clothing retailer?  Not only did we have better people worrying about security, we worried more about it.  If someone broke into the clothing retailer's servers, it would affect at most one merchant, could probably be hushed up, and in the worst case might get one person fired.  If someone broke into ours, it could affect thousands of merchants, would probably end up as news on CNet, and could put us out of business.

反对这种模式的论调通常绕不开安全问题：如果员工操作变方便了，坏人钻空子也就容易了。当时，一些大商家对 Viaweb 顾虑重重，觉得客户的信用卡信息存在自家服务器才稳妥。虽然这话很难说得体面，但事实是，数据放在我们这儿绝对比在他们那儿安全得多。道理很简单，谁能请到更顶尖的安全专家？是一个整天和服务器打交道的科技初创公司，还是一家卖衣服的零售商？我们不仅团队更专业，责任感也更强。要是零售商的服务器被黑了，顶多影响一家店，消息压一压也就过去了，最惨不过是开除个把员工；可要是我们的服务器被黑，那可是波及数千家商户的大新闻，搞不好会直接出现在 CNet 头条，让我们彻底关门大吉。

---

If you want to keep your money safe, do you keep it under your mattress at home, or put it in a bank? This argument applies to every aspect of server administration:  not just security, but uptime, bandwidth, load management, backups, etc.  Our existence depended on doing these things right.  Server problems were the big no-no for us, like a dangerous toy would be for a toy maker, or a salmonella outbreak for a food processor.

想守住钱财，你会选择塞进家里的床垫，还是存入银行？这个道理贯穿于服务器管理的始终：从安全性到可用性（uptime），再到带宽、负载管理和备份，无一例外。我们的生计全系于此，绝不容许半点差池。对我们而言，服务器故障是不可触碰的高压线，其严重性正如玩具商造出了危险玩具，或食品厂陷入了沙门氏菌感染危机。

---

A big company that uses Web-based applications is to that extent outsourcing IT.  Drastic as it sounds, I think this is generally a good idea.  Companies are likely to get better service this way than they would from in-house system administrators.  System administrators can become cranky and unresponsive because they're not directly exposed to competitive pressure:  a salesman has to deal with customers, and a developer has to deal with competitors' software, but a system administrator, like an old bachelor, has few external forces to keep him in line. [10]  At Viaweb we had external forces in plenty to keep us in line. The people calling us were customers, not just co-workers.  If a server got wedged, we jumped; just thinking about it gives me a jolt of adrenaline, years later.

对于一家使用 Web 应用程序的大公司来说，这在某种程度上其实就是将 IT 业务外包。这话听起来可能有些激进，但我认为这通常是明智之举。比起依赖公司内部的系统管理员（System Administrators），这种方式往往能提供更优质的服务。内部运维人员有时会变得脾气古怪、反应迟钝，究其原因，是因为他们并不直接面对竞争压力：销售员得搞定客户，开发者得死磕竞品，而系统管理员就像个无拘无束的老单身汉，缺乏外部力量的管束。但在 Viaweb，我们时刻面临着紧迫的外部压力。那些催促我们的电话来自真正的客户，而非仅仅是同事。一旦服务器卡死（Wedged），我们得立刻弹起来进入战斗状态；哪怕时隔多年，仅仅回想起那种情景，我依然能感到肾上腺素在体内狂飙。

---

So Web-based applications will ordinarily be the right answer for big companies too.  They will be the last to realize it, however, just as they were with desktop computers.  And partly for the same reason: it will be worth a lot of money to convince big companies that they need something more expensive.

因此，基于 Web 的应用（Web-based applications）通常也是大公司的最优解。只不过，他们总是后知后觉，正如当年面对台式机（desktop computers）时的表现一样。其中的部分逻辑如出一辙：毕竟，诱导大公司相信他们需要更昂贵的方案，本身就蕴含着巨大的商业利益。

---

There is always a tendency for rich customers to buy expensive solutions, even when cheap solutions are better, because the people offering expensive solutions can spend more to sell them.  At Viaweb we were always up against this.  We lost several high-end merchants to Web consulting firms who convinced them they'd be better off if they paid half a million dollars for a custom-made online store on their own server.  They were, as a rule, not better off, as more than one discovered when Christmas shopping season came around and loads rose on their server.  Viaweb was a lot more sophisticated than what most of these merchants got, but we couldn't afford to tell them.  At $300 a month, we couldn't afford to send a team of well-dressed and authoritative-sounding people to make presentations to customers.

豪客们总有个通病：哪怕廉价方案更优，他们也更倾向于买贵的。这背后的逻辑很简单——卖得贵，推销的预算才充足。当年在 Viaweb，我们没少吃这种亏。好几个大客户被网络咨询公司（Web consulting firms）给忽悠走了，对方让他们相信，砸个50万美元在自家服务器上搞定制化开发才是上策。结果呢，这钱基本是白花了。等到了圣诞购物季，服务器负载一上来，这帮人才发现定制货根本不顶用。其实 Viaweb 的技术比他们买到的那些高级得多，可我们没法让他们知道。毕竟一个月才收300美元，我们哪有闲钱雇一群西装革履、谈吐不凡的精英去给客户做精美的 PPT 演讲呢。

---

A large part of what big companies pay extra for is the cost of selling expensive things to them.  (If the Defense Department pays a thousand dollars for toilet seats, it's partly because it costs a lot to sell toilet seats for a thousand dollars.)  And this is one reason intranet software will continue to thrive, even though it is probably a bad idea.  It's simply more expensive.  There is nothing you can do about this conundrum, so the best plan is to go for the smaller customers first.  The rest will come in time.

大公司支付的溢价中，很大一部分其实是昂贵产品背后的‘销售成本’。（就像美国国防部（Defense Department）花一千美元买个马桶圈，部分原因在于要把马桶圈卖到一千美元，本身就得耗费巨资去公关和运作。）这也是为什么内网软件（intranet software）虽然逻辑上站不住脚，却依然大行其道的原因之一——因为它够贵。这种商业困局你无法左右，所以上策是先从中小客户切入，剩下的交给时间，他们迟早会跟进的。

---

Son of Server Running software on the server is nothing new.  In fact it's the old model: mainframe applications are all server-based.  If server-based software is such a good idea, why did it lose last time?  Why did desktop computers eclipse mainframes?

服务器时代的轮回。在服务器端运行软件早已不是新鲜事。事实上，这正是最初的模式：回望大型机（mainframe）时代，应用程序全都是基于服务器运行的。既然这种模式如此优越，那为什么它在上一轮技术浪潮中落败了？又是什么原因，让桌面电脑（desktop computers）最终取代了大型机的统治地位？

---

At first desktop computers didn't look like much of a threat.  The first users were all hackers-- or hobbyists, as they were called then.  They liked microcomputers because they were cheap.  For the first time, you could have your own computer.  The phrase "personal computer" is part of the language now, but when it was first used it had a deliberately audacious sound, like the phrase "personal satellite" would today.

刚开始，台式机看起来并没什么杀伤力。最早的一批用户全是黑客，也就是当时所说的“发烧友”。他们看中微机（microcomputers）纯粹是因为便宜，让人头一回能真正拥有属于自己的电脑。如今“个人电脑”（personal computer）这个词早已司空见惯，但在那个年代，这个说法听起来极具挑衅意味，狂妄程度不亚于现在管某样东西叫“私人卫星”。

---

Why did desktop computers take over? I think it was because they had better software.  And I think the reason microcomputer software was better was that it could be written by small companies. I don't think many people realize how fragile and tentative startups are in the earliest stage.  Many startups begin almost by accident-- as a couple guys, either with day jobs or in school, writing a prototype of something that might, if it looks promising, turn into a company. At this larval stage, any significant obstacle will stop the startup dead in its tracks.  Writing mainframe software required too much commitment up front.  Development machines were expensive, and because the customers would be big companies, you'd need an impressive-looking sales force to sell it to them.  Starting a startup to write mainframe software would be a much more serious undertaking than just hacking something together on your Apple II in the evenings.  And so you didn't get a lot of startups writing mainframe applications.

为什么个人电脑（Desktop computers）最终能统治市场？归根结底，是因为它们的软件更出色。而微机（Microcomputer）软件之所以更胜一筹，是因为小公司也能参与其中。很多人可能没意识到，初创公司在萌芽期是极其脆弱且充满不确定性的。许多伟大的公司诞生于偶然——几个上班族或学生在业余时间随手写个原型，如果瞧着有戏，才可能正儿八经地开个公司。在像“幼虫”一样的起步阶段，任何像样的阻碍都能让创业计划胎死腹中。相比之下，开发大型机（Mainframe）软件的门槛太高了：开发机贵得离谱，客户又是财大气粗的巨头，你还得组建一支像模像样的销售团队去登门拜访。比起晚上猫在家里用 Apple II 随便捣鼓点代码，开发大型机软件那是得破釜沉舟的买卖。正因如此，当年几乎没几个初创公司敢碰大型机软件。

---

The arrival of desktop computers inspired a lot of new software, because writing applications for them seemed an attainable goal to larval startups.  Development was cheap, and the customers would be individual people that you could reach through computer stores or even by mail-order.

桌面电脑的普及掀起了一股软件开发的浪潮。对于尚处在萌芽期的初创公司（larval startups）而言，开发这类应用不再是遥不可及的梦想：不仅研发成本低廉，目标受众也变成了触手可及的个人用户，只需通过电脑零售店甚至邮购便能完成交付。

---

The application that pushed desktop computers out into the mainstream was VisiCalc , the first spreadsheet.  It was written by two guys working in an attic, and yet did things no mainframe software could do. [11]  VisiCalc was such an advance, in its time, that people bought Apple IIs just to run it.  And this was the beginning of a trend: desktop computers won because startups wrote software for them.

真正让台式电脑破圈进入主流视野的应用，是史上第一款电子表格软件 VisiCalc。它出自两个蜗居在阁楼里的年轻人之手，却实现了连大型机软件都望尘莫及的功能。在当时，VisiCalc 的领先地位是颠覆性的，无数人仅仅为了用上它而特意去买一台 Apple II。这开启了一个时代的先河：台式机之所以能反败为胜，正是因为有初创公司在不断为它们开发软件。

---

It looks as if server-based software will be good this time around, because startups will write it.  Computers are so cheap now that you can get started, as we did, using a desktop computer as a server.  Inexpensive processors have eaten the workstation market (you rarely even hear the word now) and are most of the way through the server market; Yahoo's servers, which deal with loads as high as any on the Internet, all have the same inexpensive Intel processors that you have in your desktop machine.  And once you've written the software, all you need to sell it is a Web site.  Nearly all our users came direct to our site through word of mouth and references in the press. [12] Viaweb was a typical larval startup.  We were terrified of starting a company, and for the first few months comforted ourselves by treating the whole thing as an experiment that we might call off at any moment.  Fortunately, there were few obstacles except technical ones.  While we were writing the software, our Web server was the same desktop machine we used for development, connected to the outside world by a dialup line.  Our only expenses in that phase were food and rent.

这一波基于服务器的软件浪潮似乎大有可为，究其原因，是因为初创公司成了创作的主力。如今硬件成本极低，你完全可以像我们当初那样，搬台台式机充当服务器就开张了。廉价处理器不仅彻底颠覆了工作站（workstation）市场（现在这词儿都快成古董了），还在服务器领域势如破竹；即便像 Yahoo 这样承载着全球顶级流量的公司，其服务器里装的也不过是和你桌上那台电脑一样的 Intel 廉价芯片。软件写好后，卖货只需一个网站。我们当年的用户几乎全靠口碑相传和媒体曝光找上门来。[12] 刚起步时的 Viaweb 是典型的“草台班子”。其实我们当时对开公司这事儿怕得要死，头几个月只能靠自我催眠来硬撑——权当是在做一场随时能叫停的实验。万幸，除了技术难题，并无太多身外之累。写代码那会儿，我们的 Web 服务器就是开发用的那台电脑，连着一根拨号线通往世界。那个阶段，我们唯一的开销就是填饱肚子和交房租。

---

There is all the more reason for startups to write Web-based software now, because writing desktop software has become a lot less fun. If you want to write desktop software now you do it on Microsoft's terms, calling their APIs and working around their buggy OS.  And if you manage to write something that takes off, you may find that you were merely doing market research for Microsoft.

对于初创公司来说，现在更有理由投身 Web 软件的开发，因为编写桌面软件早已索然无味。如果你坚持开发桌面软件，就不得不寄人篱下，在 Microsoft 的规则下亦步亦趋：一边调用他们的 API，一边还得替他们漏洞百出的操作系统（OS）打补丁。更糟的是，即便你费尽心力做出了爆款，到头来可能发现，自己不过是在替 Microsoft 免费做市场调研罢了。

---

If a company wants to make a platform that startups will build on, they have to make it something that hackers themselves will want to use.   That means it has to be inexpensive and well-designed. The Mac was popular with hackers when it first came out, and a lot of them wrote software for it. [13] You see this less with Windows, because hackers don't use it.  The kind of people who are good at writing software tend to be running Linux or FreeBSD now.

若想打造一个能吸引创业公司入驻的平台，企业必须先赢得黑客（hackers）青睐，做出让他们爱不释手的产品。
这意味着平台不仅要价格亲民，更要设计精良。当年 Mac 初出茅庐便能风靡黑客圈，吸引大批开发者为其效力，正是由于这种吸引力。相比之下，Windows 阵营就鲜有这种号召力，因为顶尖的编程高手们大多更倾向于使用 Linux 或 FreeBSD，而非 Windows。

---

I don't think we would have started a startup to write desktop software, because desktop software has to run on Windows, and before we could write software for Windows we'd have to use it.  The Web let us do an end-run around Windows, and deliver software running on Unix direct to users through the browser.  That is a liberating prospect, a lot like the arrival of PCs twenty-five years ago.

我想我们绝不会为了开发桌面软件而去创业，毕竟那意味着必须在 Windows 平台上运行，而要给它写程序，我们就得先忍受去使用它。Web 的出现让我们得以绕开 Windows 的封锁，直接通过浏览器将运行在 Unix 上的软件送到用户面前。这种摆脱束缚的自由感，正如二十五年前 PC（个人电脑）问世时那样，令人心潮澎湃。

---

Microsoft Back when desktop computers arrived, IBM was the giant that everyone was afraid of.  It's hard to imagine now, but I remember the feeling very well.  Now the frightening giant is Microsoft, and I don't think they are as blind to the threat facing them as IBM was.

回想起台式机刚普及的年代，IBM 曾是令所有人望而生畏的巨头。虽然现在的人很难想象，但我对那种压迫感记忆犹新。如今，Microsoft (微软) 成了那个令人胆寒的巨人，但我认为他们比当年的 IBM 更有危机感，并没有对眼前的威胁视而不见。

---

After all, Microsoft deliberately built their business in IBM's blind spot. I mentioned earlier that my mother doesn't really need a desktop computer.  Most users probably don't.  That's a problem for Microsoft, and they know it.  If applications run on remote servers, no one needs Windows.  What will Microsoft do?  Will they be able to use their control of the desktop to prevent, or constrain, this new generation of software?

毕竟，Microsoft 当初正是看准了 IBM 的灯下黑才打下了江山。
我之前说过，我母亲其实并不真的需要台式机，恐怕大多数用户亦是如此。这对 Microsoft 来说是个如鲠在喉的麻烦，他们自己也心知肚明：一旦应用程序都迁移到了远程服务器上，Windows 也就失去了存在的意义。
那么 Microsoft 会如何应对？他们是否还能凭借对桌面端的统治力，去围堵甚至扼杀这股软件新势力的崛起？

---

My guess is that Microsoft will develop some kind of server/desktop hybrid, where the operating system works together with servers they control.  At a minimum, files will be centrally available for users who want that.  I don't expect Microsoft to go all the way to the extreme of doing the computations on the server, with only a browser for a client, if they can avoid it. If you only need a browser for a client, you don't need Microsoft on the client, and if Microsoft doesn't control the client, they can't push users towards their server-based applications.

我推测微软会鼓捣出一种“云端+桌面”的混合模式，让操作系统与自家的服务器深度绑定。
起码在文件层面，用户能随时随地调用云端资源。
但我并不觉得微软会激进到把所有计算都扔到云端、只给用户留个浏览器。只要还有回旋余地，他们就不会这么干。
毕竟，如果你只需要一个浏览器就能搞定一切，那客户端还有微软什么事儿？一旦失去了对客户端的掌控权，微软也就没法顺水推舟，把用户引向自家的云端生态了。

---

I think Microsoft will have a hard time keeping the genie in the bottle.  There will be too many different types of clients for them to control them all.  And if Microsoft's applications only work with some clients, competitors will be able to trump them by offering applications that work from any client. [14] In a world of Web-based applications, there is no automatic place for Microsoft.  They may succeed in making themselves a place, but I don't think they'll dominate this new world as they did the world of desktop applications.

我觉得微软这回很难再只手遮天了。未来的客户端形态千变万化，绝非一家公司所能掌控。如果微软的应用还固守门户，竞争对手只需祭出“全平台通用”的大招，就能轻松实现反超。[14] 在 Web 应用时代，微软不再自带主角光环。他们或许能在这片新大陆站稳脚跟，但想要重现当年在桌面端那种只手遮天的霸权，恐怕是难如登天。

---

It's not so much that a competitor will trip them up as that they will trip over themselves.  With the rise of Web-based software, they will be facing not just technical problems but their own wishful thinking.  What they need to do is cannibalize their existing business, and I can't see them facing that.  The same single-mindedness that has brought them this far will now be working against them.

与其说他们会被对手击败，倒不如说他们会被自己绊倒。
随着 Web 软件的崛起，他们不仅要应对技术层面的挑战，更要直面内心的侥幸心理。
他们本该拿出“壮士断腕”的勇气去革自家业务的命，但我看不出他们有这份魄力。
那种曾成就他们辉煌的固执与一往无前，如今正沦为制约发展的负资产。

---

IBM was in exactly the same situation, and they could not master it.  IBM made a late and half-hearted entry into the microcomputer business because they were ambivalent about threatening their cash cow, mainframe computing.  Microsoft will likewise be hampered by wanting to save the desktop.  A cash cow can be a damned heavy monkey on your back.

当年的 IBM 同样身处此境，且最终束手无策。由于担心动摇大型机（Mainframe）这头现金牛的根基，IBM 在进军微机（Microcomputer）市场时不仅起步晚，而且显得心不在焉。如今的 Microsoft 也会重蹈覆辙，因执念于保住桌面端（Desktop）而步履维艰。毕竟，当一头现金牛变成你背上甩不掉的沉重包袱时，那滋味可真不好受。

---

I'm not saying that no one will dominate server-based applications. Someone probably will eventually.  But I think that there will be a good long period of cheerful chaos, just as there was in the early days of microcomputers.  That was a good time for startups.

我并非断言没人能统治云端应用市场，终局或许总会产生一位霸主。但在那之前，我相信我们将经历一段漫长而充满活力的“草莽时代”，正如 microcomputers 兴起之初那样。对于创业公司来说，那将是一段黄金岁月。

---

Lots of small companies flourished, and did it by making cool things. Startups but More So The classic startup is fast and informal, with few people and little money.  Those few people work very hard, and technology magnifies the effect of the decisions they make.  If they win, they win big.

大批小公司凭借着对“造物”的热忱脱颖而出，而初创公司（Startups）则将这种特质发挥到了极致。典型的初创公司节奏极快、不拘小节，虽说人手紧、底子薄，但每个人都拼尽全力。在这里，技术就像杠杆，成倍地放大着决策的影响力。一旦押对方向，他们收获的将是难以想象的巨大成功。

---

In a startup writing Web-based applications, everything you associate with startups is taken to an extreme.  You can write and launch a product with even fewer people and even less money.  You have to be even faster, and you can get away with being more informal.

在开发 Web 应用的初创公司里，那些你对创业公司的固有印象都被放大到了极致。你能以更精简的人手、更紧缺的预算完成产品的开发与上线。这就要求你的节奏必须快上加快，而在流程规范上，你大可以表现得更加随性不羁。

---

You can literally launch your product as three guys sitting in the living room of an apartment, and a server collocated at an ISP. We did. Over time the teams have gotten smaller, faster, and more informal.

哪怕只是挤在公寓客厅里的三个人，守着一台托管在 ISP 的服务器，也足以让产品上线。我们就是这样起家的。而且随着时代演进，现在的团队规模更精简，节奏更快，沟通也愈发随性高效。

---

In 1960, software development meant a roomful of men with horn rimmed glasses and narrow black neckties, industriously writing ten lines of code a day on IBM coding forms.  In 1980, it was a team of eight to ten people wearing jeans to the office and typing into vt100s.  Now it's a couple of guys sitting in a living room with laptops.  (And jeans turn out not to be the last word in informality.) Startups are stressful, and this, unfortunately, is also taken to an extreme with Web-based applications.

回望1960年，软件开发还是一群戴着黑框眼镜、系着窄黑领带的男人们的活计，他们窝在房间里，每天在IBM编码表（coding forms）上勤勤恳恳地写下十行代码。到了1980年，画风变成了八到十人的小团队，大家穿着牛仔裤进出办公室，在vt100终端前敲敲打打。而现在，只要几个人抱着笔记本电脑坐在客厅里就能开工。（显然，在追求着装随性这件事上，牛仔裤还远没到头。）创业从来都压力山大，不幸的是，这种紧绷的状态在Web应用开发领域被推向了极致。

---

Many software companies, especially at the beginning, have periods where the developers slept under their desks and so on.  The alarming thing about Web-based software is that there is nothing to prevent this becoming the default.  The stories about sleeping under desks usually end:  then at last we shipped it and we all went home and slept for a week.  Web-based software never ships.  You can work 16-hour days for as long as you want to.  And because you can, and your competitors can, you tend to be forced to.  You can, so you must.  It's Parkinson's Law running in reverse.

许多软件公司在初创期都有一段暗无天日的日子，程序员们累了就直接睡在办公桌底下。最让人心惊的是，在 Web-based software（基于 Web 的软件）时代，这种极端状态正逐渐演变成一种无法摆脱的常态。过去那些“睡在桌底下”的故事总有个终点：产品终于发布（Ship）了，大家各回各家补一个星期的觉。但 Web-based software 永无发布之日，只要你愿意，每天连轴转 16 个小时的生活可以无限期延续。正因为你能做到，你的对手也能做到，你便不得不卷入其中。这种“因为能，所以必须”的逻辑，简直是帕金森定律（Parkinson's Law）的逆向演变。

---

The worst thing is not the hours but the responsibility.  Programmers and system administrators traditionally each have their own separate worries.  Programmers have to worry about bugs, and system administrators have to worry about infrastructure.  Programmers may spend a long day up to their elbows in source code, but at some point they get to go home and forget about it.  System administrators never quite leave the job behind, but when they do get paged at 4:00 AM, they don't usually have to do anything very complicated.

最折磨人的其实不是加班，而是那份沉重的责任感。按传统分工，程序员和系统管理员（system administrators）各有各的愁：前者整天跟 Bug 较劲，后者则要守着基础设施（infrastructure）。程序员固然会整日埋首于源代码（source code），但好歹下班回家就能彻底断薪；系统管理员却永远无法真正“离岗”，不过换个角度想，即便凌晨四点被叫起来修服务器，他们通常也不用处理太复杂的逻辑。

---

With Web-based applications, these two kinds of stress get combined. The programmers become system administrators, but without the sharply defined limits that ordinarily make the job bearable. At Viaweb we spent the first six months just writing software.  We worked the usual long hours of an early startup.  In a desktop software company, this would have been the part where we were working hard, but it felt like a vacation compared to the next phase, when we took users onto our server.  The second biggest benefit of selling Viaweb to Yahoo (after the money) was to be able to dump ultimate responsibility for the whole thing onto the shoulders of a big company.

而在 Web 应用领域，这两股压力合二为一了。程序员被迫兼任系统管理员，却没法像后者那样拥有明确的职责边界——而正是这些边界，才让运维工作不至于把人逼疯。在 Viaweb 创立的前半年，我们只管埋头敲代码，过着初创公司那种典型的没日没夜的生活。如果是在做桌面软件，这本该是最辛苦的阶段，但跟后来的日子比起来，这简直像在度假。真正的考验是从用户涌入服务器那一刻开始的。后来把 Viaweb 卖给 Yahoo，除了拿到钱，第二大痛快事就是终于能把这副沉重的担子甩给大公司去扛了。

---

Desktop software forces users to become system administrators. Web-based software forces programmers to.  There is less stress in total, but more for the programmers.  That's not necessarily bad news.  If you're a startup competing with a big company, it's good news. [15]  Web-based applications offer a straightforward way to outwork your competitors.  No startup asks for more.

桌面软件让用户不得不充当系统管理员，而基于 Web 的软件则把这份重担甩给了程序员。虽然整体的运维压力减轻了，但程序员肩上的担子却更重了。这倒不一定是坏事，尤其是当你作为一家初创公司去挑战行业巨头时，它反而是个利好。[15] Web 应用提供了一条靠拼命工作就能实现超车的路径。对于初创公司来说，有这样的机会就足够了。

---

Just Good Enough One thing that might deter you from writing Web-based applications is the lameness of Web pages as a UI.  That is a problem, I admit. There were a few things we would have really liked to add to HTML and HTTP.  What matters, though, is that Web pages are just good enough.

差强人意也挺好：阻碍你开发 Web 应用的一大顾虑，恐怕是 Web 页面那简陋到不忍卒读的用户界面（UI）。我承认，这确实是个硬伤。对于 HTML 和 HTTP，我们曾满心希望能再多塞进一些功能。但关键在于，Web 页面已经做到了“刚刚好”，这就足够了。

---

There is a parallel here with the first microcomputers.  The processors in those machines weren't actually intended to be the CPUs of computers.  They were designed to be used in things like traffic lights.  But guys like Ed Roberts, who designed the Altair , realized that they were just good enough.  You could combine one of these chips with some memory (256 bytes in the first Altair), and front panel switches, and you'd have a working computer.  Being able to have your own computer was so exciting that there were plenty of people who wanted to buy them, however limited.

这种情形与早期微型计算机的诞生如出一辙。当时那些机器内置的处理器，原本并非为计算机 CPU 量身打造，而是为了控制交通信号灯这类设备设计的。但 Altair 的设计师 Ed Roberts 敏锐地察觉到，这些芯片的性能已经够用了。只要给芯片配上一点内存（初代 Altair 仅有 256 字节）和一组面板开关，一台活生生的计算机就诞生了。在那个年代，拥有一台私人电脑的诱惑力是如此巨大，哪怕它简陋至极，追捧者依然趋之若鹜。

---

Web pages weren't designed to be a UI for applications, but they're just good enough.  And for a significant number of users, software that you can use from any browser will be enough of a win in itself to outweigh any awkwardness in the UI.  Maybe you can't write the best-looking spreadsheet using HTML, but you can write a spreadsheet that several people can use simultaneously from different locations without special client software, or that can incorporate live data feeds, or that can page you when certain conditions are triggered.

网页起初并不是为了承载应用 UI（用户界面）而生的，但它们表现得倒也差强人意。对相当一部分用户而言，软件只要能在浏览器里随处可用，这种便利性本身就足以盖过交互上的任何别扭。或许你没法用 HTML 做出最漂亮的电子表格（Spreadsheet），但你却能实现让身处各地的多人在无需安装客户端的情况下协同办公，或是让表格集成实时数据流，甚至在特定条件触发时主动向你发出提醒。

---

More importantly, you can write new kinds of applications that don't even have names yet.  VisiCalc was not merely a microcomputer version of a mainframe application, after all-- it was a new type of application.

更关键的是，你能创造出那些尚未被定义的新物种。正如当年的 VisiCalc 并非只是把大型机软件生搬硬套到微机上，它开启的是一个全新的应用时代。

---

Of course, server-based applications don't have to be Web-based. You could have some other kind of client.  But I'm pretty sure that's a bad idea.  It would be very convenient if you could assume that everyone would install your client-- so convenient that you could easily convince yourself that they all would-- but if they don't, you're hosed.  Because Web-based software assumes nothing about the client, it will work anywhere the Web works.  That's a big advantage already, and the advantage will grow as new Web devices proliferate.  Users will like you because your software just works, and your life will be easier because you won't have to tweak it for every new client.

诚然，服务端应用并非只有 Web 这一种形态，你大可以开发一套专属客户端。但我敢打赌，这绝非明智之举。假设所有用户都愿意乖乖安装你的客户端，开发固然省事——这种诱惑甚至大到让你产生“大家都会装”的错觉——可一旦用户不买账，你就彻底抓瞎了。相比之下，Web 软件对客户端几乎“零门槛”，凡是有网络的地方，它都能跑得通。这本就是一项显著优势，且随着各类联网设备的层出不穷，其价值只会愈发凸显。用户会因为你的软件“即开即用”而青睐有加，你也能从无休止的客户端适配中解脱出来，生活变得轻松不少。

---

[16]
I feel like I've watched the evolution of the Web as closely as anyone, and I can't predict what's going to happen with clients. Convergence is probably coming, but where?  I can't pick a winner. One thing I can predict is conflict between AOL and Microsoft.

这些年来，我对 Web 演进的关注程度不亚于任何人，可即便如此，我仍无法预判客户端的未来走向。整合或许是大势所趋，但究竟会在何处发生？我给不出定论。若说有什么是我能断言的，那便是 AOL 与 Microsoft（微软）之间必有一战。

---

Whatever Microsoft's .NET turns out to be, it will probably involve connecting the desktop to servers.  Unless AOL fights back, they will either be pushed aside or turned into a pipe between Microsoft client and server software.  If Microsoft and AOL get into a client war, the only thing sure to work on both will be browsing the Web, meaning Web-based applications will be the only kind that work everywhere.

无论微软（Microsoft）的 .NET 战略最终走向何方，其核心逻辑大概率是让桌面端与服务端深度挂钩。除非 AOL 奋起反击，否则难逃被边缘化的命运，甚至沦为微软客户端与服务端软件之间的一条“传输管道”。而一旦双方爆发客户端大战，唯一能跨越阵营鸿沟的交集就只剩下网页浏览了——这也意味着，基于 Web 的应用将成为唯一通用的软件形态。

---

How will it all play out?  I don't know.  And you don't have to know if you bet on Web-based applications.  No one can break that without breaking browsing.  The Web may not be the only way to deliver software, but it's one that works now and will continue to work for a long time.  Web-based applications are cheap to develop, and easy for even the smallest startup to deliver.  They're a lot of work, and of a particularly stressful kind, but that only makes the odds better for startups.

这一切最终会走向何方？我给不出定论。但只要你押注 Web 应用程序，其实就没必要纠结于答案——因为只要浏览器还能用，这条路就不会断。Web 或许不是交付软件的唯一途径，但它胜在当下稳健，且在未来很长一段时间内依然坚挺。Web 应用的开发成本极低，即便是最袖珍的初创公司（Startup）也能轻松通过它交付产品。诚然，这条路极其耗费心血且压力山大，但这恰恰是属于初创公司的机会，反而增加了他们的胜算。

---

Why Not? E. B. White was amused to learn from a farmer friend that many electrified fences don't have any current running through them. The cows apparently learn to stay away from them, and after that you don't need the current.  "Rise up, cows!" he wrote, "Take your liberty while despots snore!" If you're a hacker who has thought of one day starting a startup, there are probably two things keeping you from doing it.  One is that you don't know anything about business.  The other is that you're afraid of competition.  Neither of these fences have any current in them.

何不放手一搏？E. B. White 曾听一位农场主朋友提起件趣事：许多电网围栏其实根本没通电。牛群在吃过苦头后便学会了敬而远之，此后通电便成了多此一举。他为此写道：“觉醒吧，牛群！趁着暴君鼾声正酣，夺回属于你们的自由！”如果你也是一名梦想创业的黑客（hacker），阻碍你前行的或许正是这两座大山：对商业逻辑的陌生，以及对竞争的畏惧。但请记住，这两道围栏其实都并未通电。


---

There are only two things you have to know about business:  build something users love, and make more than you spend.  If you get these two right, you'll be ahead of most startups.  You can figure out the rest as you go.

经营生意其实只需抓好两点：一是打造出让用户爱不释手的产品，二是确保收入跑赢支出。只要稳住这两个基本盘，你就已经赢过绝大多数初创公司（startups）了。至于其他的细枝末节，大可以在前行的途中见招拆招。

---

You may not at first make more than you spend, but as long as the gap is closing fast enough you'll be ok.  If you start out underfunded, it will at least encourage a habit of frugality.  The less you spend, the easier it is to make more than you spend.  Fortunately, it can be very cheap to launch a Web-based application.  We launched on under $10,000, and it would be even cheaper today.  We had to spend thousands on a server, and thousands more to get SSL.  (The only company selling SSL software at the time was Netscape.)  Now you can rent a much more powerful server, with SSL included, for less than we paid for bandwidth alone.  You could launch a Web-based application now for less than the cost of a fancy office chair.

起初你可能会入不敷出，但只要亏损收窄的速度够快，就不必担心。资金捉襟见肘地起步也有好处，它至少能让你养成节俭的习惯。毕竟开销越小，扭亏为盈就越容易。庆幸的是，如今发布一款 Web 应用（Web-based application）的成本极低。我们当年上线只花了不到 1 万美元，放到现在只会更便宜。那时我们得花几千美元买服务器，再砸几千美元买 SSL 证书（当时 Netscape 是唯一卖这玩意的公司）。而现在，你租一台性能更强且自带 SSL 的服务器，花的钱比我们当年的带宽费还少。说真的，现在发布一个 Web 应用的成本，甚至比买一把像样的办公椅还要低。

---

As for building something users love, here are some general tips. Start by making something clean and simple that you would want to use yourself.  Get a version 1.0 out fast, then continue to improve the software, listening closely to the users as you do.  The customer is always right, but different customers are right about different things; the least sophisticated users show you what you need to simplify and clarify, and the most sophisticated tell you what features you need to add. The best thing software can be is easy, but the way to do this is to get the defaults right, not to limit users' choices.  Don't get complacent if your competitors' software is lame; the standard to compare your software to is what it could be, not what your current competitors happen to have.  Use your software yourself, all the time.  Viaweb was supposed to be an online store builder, but we used it to make our own site too.

想要打造一款让用户爱不释手的产品，不妨参考这些心得。起步时，先做一个连你自己都想用的、简洁利落的东西。快速推出 1.0 版本，然后在持续迭代的过程中，像雷达一样敏锐地捕捉用户的反馈。‘客户永远是对的’，但这句话要分两面看：入门级用户能帮你发现哪里需要简化和去繁就简，而骨灰级用户则会指引你该添加哪些进阶功能。软件的最高境界是简单易用，但这靠的是把‘默认设置’做到极致，而非通过剥夺用户的选择权来强行减负。如果对手的产品很平庸，千万别沾沾自喜；你衡量产品的标尺应当是它本可能达到的完美状态，而非竞争对手当下的平庸现状。最后，一定要时刻亲自使用自家的产品。当年我们开发 Viaweb 时，虽然它定位是网店搭建工具，但我们连自己的官网也是用它一砖一瓦搭出来的。

---

Don't listen to marketing people or designers or product managers just because of their job titles.  If they have good ideas, use them, but it's up to you to decide; software has to be designed by hackers who understand design, not designers who know a little about software.  If you can't design software as well as implement it, don't start a startup.

别被头衔唬住，无论对方是市场、设计还是产品经理，都不要盲从。好点子当然可以采纳，但最终的决策权必须握在你手里。软件应当出自懂设计的黑客（Hackers）之手，而非那些对软件略知一二的设计师。如果你无法在敲代码的同时担起设计的重任，那么创业这件事，还是别碰为妙。

---

Now let's talk about competition.  What you're afraid of is not presumably groups of hackers like you, but actual companies, with offices and business plans and salesmen and so on, right?  Well, they are more afraid of you than you are of them, and they're right.

聊聊竞争吧。你担心的恐怕不是那群和你一样的 Hacker（黑客）小团体，而是那些正儿八经的公司——有写字楼、有商业计划、还有成群的销售人员，对吗？其实，他们对你的恐惧远胜过你对他们的担忧，而且这种恐惧并非空穴来风。

---

It's a lot easier for a couple of hackers to figure out how to rent office space or hire sales people than it is for a company of any size to get software written.  I've been on both sides, and I know.

让几个技术大拿去琢磨怎么租办公室、招销售，远比让任何规模的公司把软件写好要容易得多。这两类日子我都过过，深有体会。

---

When Viaweb was bought by Yahoo, I suddenly found myself working for a big company, and it was like trying to run through waist-deep water. I don't mean to disparage Yahoo.  They had some good hackers, and the top management were real butt-kickers.  For a big company, they were exceptional.  But they were still only about a tenth as productive as a small startup.  No big company can do much better than that.  What's scary about Microsoft is that a company so big can develop software at all.  They're like a mountain that can walk.

当 Yahoo 收购 Viaweb 后，我发现自己置身于大公司的体制内，干起活来就像在齐腰深的水里奔跑，阻力重重。这并非贬低 Yahoo，他们拥有一流的 Hacker（黑客），高层也是实干派，在大公司中已属出类拔萃。可即便如此，他们的效率也只有初创公司的十分之一。事实上，这是大公司的宿命，谁也无法逃脱。Microsoft（微软）最可怕的地方就在于，体量如此庞大竟然还能开发软件，简直像一座会走路的大山。

---

Don't be intimidated.  You can do as much that Microsoft can't as they can do that you can't.  And no one can stop you.  You don't have to ask anyone's permission to develop Web-based applications. You don't have to do licensing deals, or get shelf space in retail stores, or grovel to have your application bundled with the OS.

不必畏手畏脚。微软（Microsoft）虽有其长，但你身上同样拥有他们无法企及的力量，且无人能阻挡你的脚步。开发 Web 应用是你与生俱来的权利，无需向任何人请示。你再也不必深陷授权协议的泥潭，不必在零售货架上争个你死我活，更不必为了求得操作系统（OS）的一个预装席位而卑躬屈膝。

---

You can deliver software right to the browser, and no one can get between you and potential users without preventing them from browsing the Web. You may not believe it, but I promise you, Microsoft is scared of you.  The complacent middle managers may not be, but Bill is, because he was you once, back in 1975, the last time a new way of delivering software appeared.

你可以直接将软件送到浏览器端，只要用户还能上网，就没人能横插一脚，断开你与用户的连接。你可能觉得不可思议，但我向你保证，Microsoft 真的很忌惮你。那些混日子的中层或许察觉不到，但 Bill 懂，因为 1975 年他也曾像你这样——那是上一次软件交付方式发生变革的时候。

---

Notes [1] Realizing that much of the money is in the services, companies building lightweight clients have usually tried to combine the hardware with an online service . This approach has not worked well, partly because you need two different kinds of companies to build consumer electronics and to run an online service, and partly because users hate the idea.  Giving away the razor and making money on the blades may work for Gillette, but a razor is much smaller commitment than a Web terminal.  Cell phone handset makers are satisfied to sell hardware without trying to capture the service revenue as well.  That should probably be the model for Internet clients too.  If someone just sold a nice-looking little box with a Web browser that you could use to connect through any ISP, every technophobe in the country would buy one.

注 [1] 厂商们意识到真正的油水在服务费里，于是那些做轻量化终端的公司总想把硬件和在线服务捆绑在一起。但这种算盘打得并不响：一方面，做消费电子和搞在线运营完全是两码事，很难兼顾；另一方面，用户对此非常反感。吉列（Gillette）那种“送刀架、卖刀片”的模式固然经典，但买个网络终端可比买把剃须刀要慎重得多。看看手机厂商，他们只管卖硬件，并不强求分走服务费的一杯羹，这才是互联网终端该效仿的模式。要是谁能出款样子讨喜的小盒子，只装个浏览器，让用户能随心所欲连上任何 ISP，那全国那些对科技望而生畏的人恐怕都要人手一个了。

---

[2] Security always depends more on not screwing up than any design decision, but the nature of server-based software will make developers pay more attention to not screwing up.  Compromising a server could cause such damage that ASPs (that want to stay in business) are likely to be careful about security.

说到底，安全与其取决于设计决策，倒不如说取决于别出差错。而服务器软件的特性，天然地会让开发者在防范失误上投入更多精力。毕竟，一旦服务器沦陷，后果往往毁灭性到足以让任何想活下去的 ASP（应用服务提供商）都不得不对安全如履薄冰。

---

[3] In 1995, when we started Viaweb, Java applets were supposed to be the technology everyone was going to use to develop server-based applications.  Applets seemed to us an old-fashioned idea.  Download programs to run on the client? Simpler just to go all the way and run the programs on the server.  We wasted little time on applets, but countless other startups must have been lured into this tar pit.  Few can have escaped alive, or Microsoft could not have gotten away with dropping Java in the most recent version of Explorer.

1995年我们创办 Viaweb 那会儿，Java applets 正被捧为开发服务端应用的主流技术。但在我们眼里，这玩意儿显得挺落伍——干嘛非得把程序下载到客户端运行呢？直接全放在服务端跑明显更省事。好在我们没在 applets 上瞎耽误工夫，但当时肯定有无数创业公司掉进了这个“焦油坑”。能活着爬出来的寥寥无几，否则微软也不敢在最新版的 Explorer 浏览器里随随便便就砍掉对 Java 的支持。

---

[4] This point is due to Trevor Blackwell, who adds "the cost of writing software goes up more than linearly with its size.  Perhaps this is mainly due to fixing old bugs, and the cost can be more linear if all bugs are found quickly." [5] The hardest kind of bug to find may be a variant of compound bug where one bug happens to compensate for another.  When you fix one bug, the other becomes visible.  But it will seem as if the fix is at fault, since that was the last thing you changed.

[4] 这一点出自 Trevor Blackwell，他指出：“软件编写成本的增幅往往超过了规模的增长。这或许主要是因为修复旧漏洞（Bug）耗费了太多精力；如果所有问题都能被及时揪出，成本增长可能会平缓得多。” [5] 而最让人头疼的，莫过于那种“相互抵消”的复合型漏洞：两个错误阴差阳错地达成了某种平衡。当你修好其中一个，另一个便会原形毕露。可由于你刚刚动过代码，这新冒出来的麻烦看起来倒像是你亲手修出来的错。

---

[6] Within Viaweb we once had a contest to describe the worst thing about our software.  Two customer support people tied for first prize with entries I still shiver to recall.  We fixed both problems immediately.

在 Viaweb 期间，我们曾组织过一场“找茬大赛”，看谁能说出自家软件最烂的地方。两位客服同事提交的案例并列头奖，那些缺陷至今想来仍让我背脊发凉。当然，我们当时就火速修复了那两个漏洞。

---

[7] Robert Morris wrote the ordering system, which shoppers used to place orders. Trevor Blackwell wrote the image generator and the manager, which merchants used to retrieve orders, view statistics, and configure domain names etc.  I wrote the editor, which merchants used to build their sites.  The ordering system and image generator were written in C and C++, the manager mostly in Perl, and the editor in Lisp .

[7] 整个系统的分工非常明确：Robert Morris 负责编写订购系统（ordering system），搞定了顾客下单的环节；Trevor Blackwell 写了图像生成器（image generator）和管理程序（manager），方便商家处理订单、查看统计并配置域名；我则负责编写编辑器（editor），让商家能亲手搭建自己的站点。在技术栈上，订购系统和图像生成器是用 C 和 C++ 打造的，管理程序大多基于 Perl，而编辑器则是用 Lisp 写就的。

---

[8] Price discrimination is so pervasive (how often have you heard a retailer claim that their buying power meant lower prices for you?) that I was surprised to find it was outlawed in the U.S. by the Robinson-Patman Act of 1936.  This law does not appear to be vigorously enforced.

[8] 价格歧视在生活中简直无处不在——想想看，你是不是经常听零售商标榜自己议价能力强，能给消费者让利？这其实就是一种变相的价格歧视。令我意外的是，美国早在 1936 年就通过了《罗宾逊-帕特曼法案》（Robinson-Patman Act）将其定为非法，只不过这道法令现在看来更像是个摆设，并未被严格执行。

---

[9] In No Logo, Naomi Klein says that clothing brands favored by "urban youth" do not try too hard to prevent shoplifting because in their target market the shoplifters are also the fashion leaders. [10] Companies often wonder what to outsource and what not to.

Naomi Klein 在《No Logo》里指出，那些深受“都市青年”追捧的潮牌，对店内失窃其实并不怎么上心。因为在它们的目标客群里，那些敢于“顺手牵羊”的人，往往正是定义时尚的弄潮儿。
这引出了一个企业常有的困惑：究竟哪些业务该交给别人做，哪些又该攥在自己手里？

---

One possible answer: outsource any job that's not directly exposed to competitive pressure, because outsourcing it will thereby expose it to competitive pressure. [11] The two guys were Dan Bricklin and Bob Frankston.  Dan wrote a prototype in Basic in a couple days, then over the course of the next year they worked together (mostly at night) to make a more powerful version written in 6502 machine language.  Dan was at Harvard Business School at the time and Bob nominally had a day job writing software.  "There was no great risk in doing a business," Bob wrote, "If it failed it failed. No big deal." [12] It's not quite as easy as I make it sound.  It took a painfully long time for word of mouth to get going, and we did not start to get a lot of press coverage until we hired a PR firm (admittedly the best in the business) for $16,000 per month.  However, it was true that the only significant channel was our own Web site.

有一种解法是：把那些不直接面对竞争的工作通通外包出去，因为外包本身就会给这些环节引入竞争压力。[11] 故事的主角是 Dan Bricklin 和 Bob Frankston。Dan 先用 Basic 花几天搭了个原型，随后的一年里，两人利用业余时间（大多在深夜）并肩作战，用 6502 机器语言重写了一个功能更强悍的版本。那时 Dan 还在哈佛商学院（Harvard Business School）深造，Bob 表面上则有一份写软件的正职。“创业其实没多大风险，”Bob 后来回忆道，“失败了就失败了，没什么大不了的。”[12] 不过，事情远没我说的这么轻巧。口碑的积累过程极其漫长且煎熬，直到我们每月豪掷 1.6 万美元请来业内顶尖的公关公司，媒体曝光才真正有了起色。尽管如此，我们唯一的硬核获客渠道始终是自家的网站。

---

[13] If the Mac was so great, why did it lose?  Cost, again. Microsoft concentrated on the software business, and unleashed a swarm of cheap component suppliers on Apple hardware.  It did not help, either, that suits took over during a critical period.

既然 Mac 如此优秀，为何最终败下阵来？归根结底还是成本。Microsoft 专攻软件，并借助一众廉价硬件厂商对 Apple 筑起的护城河发起了“群狼攻势”。更糟的是，在公司发展的节骨眼上，一群不懂产品的官僚（suits）接管了权力。

---

[14] One thing that would help Web-based applications, and help keep the next generation of software from being overshadowed by Microsoft, would be a good open-source browser.  Mozilla is open-source but seems to have suffered from having been corporate software for so long.  A small, fast browser that was actively maintained would be a great thing in itself, and would probably also encourage companies to build little Web appliances.

想要助力 Web 应用的发展，并保护下一代软件不被 Microsoft 的阴影所笼罩，一个优秀的开源浏览器至关重要。Mozilla 虽属开源，却似乎因承袭了太久的企业软件习性而显得沉重。倘若能有一个轻快、敏捷且活跃更新的浏览器出现，其本身便意义非凡，甚至能带动企业去开发各类轻量级的 Web 硬件设备。

---

Among other things, a proper open-source browser would cause HTTP and HTML to continue to evolve (as e.g. Perl has).  It would help Web-based applications greatly to be able to distinguish between selecting a link and following it; all you'd need to do this would be a trivial enhancement of HTTP, to allow multiple urls in a request.  Cascading menus would also be good.

除此之外，一款名副其实的开源浏览器将推动 HTTP 与 HTML 协议的持续演进，正如 Perl 语言所经历的那样。若能让 Web 应用清晰区分“选中链接”与“跳转链接”，开发者将获益匪浅；而实现这一功能，仅仅需要对 HTTP 协议做一点微小的功能增强——即允许在单次请求中携带多个 URL。此外，引入级联菜单（Cascading menus）也是个极佳的主意。

---

If you want to change the world, write a new Mosaic.  Think it's too late?  In 1998 a lot of people thought it was too late to launch a new search engine, but Google proved them wrong.  There is always room for something new if the current options suck enough.  Make sure it works on all the free OSes first-- new things start with their users.

如果你心怀改变世界的志向，那就去写一个新的 Mosaic 浏览器吧。觉得为时已晚？1998 年时，大伙儿也觉得搜索引擎的市场早已尘埃落定，可 Google 的横空出世打响了所有人的脸。只要现有的产品烂得够呛，新力量就永远有破土而出的空间。记得先适配所有的开源操作系统（OSes）——毕竟，任何伟大的变革都是从这群硬核用户开始的。

---

[15] Trevor Blackwell, who probably knows more about this from personal experience than anyone, writes: "I would go farther in saying that because server-based software is so hard on the programmers, it causes a fundamental economic shift away from large companies. It requires the kind of intensity and dedication from programmers that they will only be willing to provide when it's their own company.  Software companies can hire skilled people to work in a not-too-demanding environment, and can hire unskilled people to endure hardships, but they can't hire highly skilled people to bust their asses. Since capital is no longer needed, big companies have little to bring to the table." [16] In the original version of this essay, I advised avoiding Javascript.  That was a good plan in 2001, but Javascript now works.

[15] 特雷弗·布莱克威尔（Trevor Blackwell）对这一点的感悟可能比谁都深，他曾写道：“我甚至认为，基于服务器的软件开发对程序员极其‘折磨’，这引发了一场背离大公司的根本性经济变革。这种开发模式要求程序员投入极高的强度和专注，而这种拼命劲头，通常只有在他们为自己的公司打拼时才会迸发出来。软件公司可以花钱请高手在舒适的环境里干活，也可以花钱请新手去吃苦耐劳，但唯独买不到让顶尖人才为你卖命。既然现在不再需要巨额资本投入，大公司也就没什么拿得出手的优势了。” [16] 在本文的初稿中，我曾建议避开 Javascript。在 2001 年这确实是明智之举，但现在的 Javascript 已经今非昔比，完全可以胜任了。

---

Thanks to Sarah Harlin, Trevor Blackwell, Robert Morris, Eric Raymond, Ken Anderson, and Dan Giffin for reading drafts of this paper; to Dan Bricklin and Bob Frankston for information about VisiCalc; and again to Ken Anderson for inviting me to speak at BBN.

在此特别鸣谢 Sarah Harlin、Trevor Blackwell、Robert Morris、Eric Raymond、Ken Anderson 以及 Dan Giffin，感谢他们细心审阅了本文草稿；同时感谢 Dan Bricklin 与 Bob Frankston 提供了有关 VisiCalc 的珍贵资料；最后，再次向 Ken Anderson 表达谢意，感谢他邀请我前往 BBN 开展讲座。

---

You'll find this essay and 14 others in Hackers & Painters . Some Technical Details Japanese Translation Microsoft finally agrees Gates Email

这本书收录在《黑客与画家》（Hackers & Painters）中，全书共 15 篇随笔。文末附带了一些技术细节、日文译本，以及关于“微软终于妥协”和“盖茨（Gates）往来邮件”的相关记录。

---
