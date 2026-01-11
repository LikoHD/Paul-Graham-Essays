---
title: "Startup Investing Trends"
title_zh: "初创企业投资趋势"
slug: invtrend
date: "June 2013"
url: https://www.paulgraham.com/invtrend.html
---

# Startup Investing Trends
## 初创企业投资趋势

(This talk was written for an audience of investors.) Y Combinator has now funded 564 startups including the current batch, which has 53.  The total valuation of the 287 that have valuations (either by raising an equity round, getting acquired, or dying) is about $11.7 billion, and the 511 prior to the current batch have collectively raised about $1.7 billion.

（这场谈话的听众主要是投资者。）算上正在孵化的这 53 家，Y Combinator (YC) 至今已投资了 564 家初创公司。在往届项目中，有 287 家公司通过股权融资、被收购或倒闭清算等方式确定了身价，它们的总估值约为 117 亿美元；而本批次之前的 511 家公司，累计融资额已达到 17 亿美元左右。

---

[ 1 ] As usual those numbers are dominated by a few big winners.  The top 10 startups account for 8.6 of that 11.7 billion.  But there is a peloton of younger startups behind them.  There are about 40 more that have a shot at being really big.

一如既往，这些数据背后依然是少数巨头的天下。在 117 亿美元的总额中，仅排名前十的初创公司（startups）就揽走了 86 亿。不过，紧随其后的是一群充满活力的后起之秀，形成了一支庞大的“追逐方阵”（peloton）。其中，大约有 40 家公司具备跻身顶尖行列的潜力。

---

Things got a little out of hand last summer when we had 84 companies in the batch, so we tightened up our filter to decrease the batch size. [ 2 ] Several journalists have tried to interpret that as evidence for some macro story they were telling, but the reason had nothing to do with any external trend.  The reason was that we discovered we were using an n² algorithm, and we needed to buy time to fix it.  Fortunately we've come up with several techniques for sharding YC, and the problem now seems to be fixed.  With a new more scaleable model and only 53 companies, the current batch feels like a walk in the park.  I'd guess we can grow another 2 or 3x before hitting the next bottleneck.

去年夏天场面一度有点失控，那一期（batch）塞进了 84 家公司，于是我们不得不收紧筛选标准来压减规模。[ 2 ] 不少记者试图借此大做文章，想把它归结为某种宏观趋势的佐证，但其实这和外界环境毫无关系。真实原因在于我们发现自己陷入了“n² 算法”的效率陷阱，必须争取时间进行修复。好在目前我们已经开发出几项针对 YC 的“分片”（sharding）技术，问题似乎迎刃而解了。靠着这套更具扩展性的新模型，加上这期只有 53 家公司，带起来简直游刃有余。我估摸着在撞上个瓶颈之前，我们还能再扩张个两三倍。

---

[ 3 ] One consequence of funding such a large number of startups is that we see trends early.  And since fundraising is one of the main things we help startups with, we're in a good position to notice trends in investing.

投了这么多初创公司，一个直接的好处就是能敏锐地察觉风向。再加上融资（fundraising）是我们扶持创业者的重头戏，这让我们在捕捉投资趋势时占据了极佳的视野。

---

I'm going to take a shot at describing where these trends are leading.  Let's start with the most basic question: will the future be better or worse than the past?  Will investors, in the aggregate, make more money or less?

我想试着聊聊这些趋势究竟会将我们引向何方。咱们先从那个最根本的问题说起：未来究竟是会超越过去，还是会走下坡路？而对于投资者这个整体（In the aggregate）而言，往后挣钱是会变得更容易，还是更难了？

---

I think more.  There are multiple forces at work, some of which will decrease returns, and some of which will increase them.  I can't predict for sure which forces will prevail, but I'll describe them and you can decide for yourself.

我的思考更深了一层。眼下有多种力量在交织博弈，有些会削弱收益，有些则会推高回报。我无法断言哪股力量最终能胜出，但我会将它们一一拆解，交由你来评判。

---

There are two big forces driving change in startup funding: it's becoming cheaper to start a startup, and startups are becoming a more normal thing to do. When I graduated from college in 1986, there were essentially two options: get a job or go to grad school.  Now there's a third: start your own company.

初创公司（Startup）融资环境的巨变，主要源于两大推力：一是创业门槛大幅降低，成本愈发低廉；二是创业已逐渐成为一种主流的生活方式。回想 1986 年我大学毕业那会儿，人生路径基本只有两条：要么找个班上，要么继续深造。但现在，第三条路已经清晰地摆在年轻人面前，那就是经营一家属于自己的公司。

---

That's a big change.  In principle it was possible to start your own company in 1986 too, but it didn't seem like a real possibility. It seemed possible to start a consulting company, or a niche product company, but it didn't seem possible to start a company that would become big.

今非昔比。道理上讲，1986年时你也能白手起家，但在当时这并不像条正经出路。你可以开家咨询公司或者做点小众产品混口饭吃，但想要创办一家日后能成就气候的大公司，在当时看来简直是天方夜谭。

---

[ 4 ] That kind of change, from 2 paths to 3, is the sort of big social shift that only happens once every few generations.  I think we're still at the beginning of this one.  It's hard to predict how big a deal it will be.  As big a deal as the Industrial Revolution?

这种从双轨向三轨的演变，是那种几代人才一遇的社会巨变。我觉得我们正身处这场变革的起点，很难预估它最终会掀起多大的波澜。它会像工业革命（Industrial Revolution）那样重塑世界吗？

---

Maybe.  Probably not.  But it will be a big enough deal that it takes almost everyone by surprise, because those big social shifts always do. One thing we can say for sure is that there will be a lot more startups.  The monolithic, hierarchical companies of the mid 20th century are being replaced by networks of smaller companies.  This process is not just something happening now in Silicon Valley.  It started decades ago, and it's happening as far afield as the car industry.  It has a long way to run.

或许吧，但也可能不会。但它掀起的波澜足以让每个人始料未及——重大的社会变革向来如此。唯一可以确定的是，初创公司将如雨后春笋般涌现。20世纪中期那种大一统、等级森严的企业形态，正逐渐被更灵活的小型企业协作网络所取代。这并非硅谷当下的独有现象，而是一场始于数十年前、甚至已波及汽车行业的深远变革。且这场浪潮，还远未结束。

---

[ 5 ] The other big driver of change is that startups are becoming cheaper to start.  And in fact the two forces are related: the decreasing cost of starting a startup is one of the reasons startups are becoming a more normal thing to do.

推动变革的另一大诱因，是创立一家 Startups（初创公司）的门槛正变得越来越低。实质上，这两股力量相辅相成：正是因为创业成本的持续下行，才让“开公司”逐渐成了一种主流的职业选择。

---

The fact that startups need less money means founders will increasingly have the upper hand over investors.  You still need just as much of their energy and imagination, but they don't need as much of your money.  Because founders have the upper hand, they'll retain an increasingly large share of the stock in, and control of , their companies.  Which means investors will get less stock and less control.

如今初创公司对资金的渴求正在降低，这让创始人在面对投资者时握有了更多筹码。作为投资者，你依然渴望他们的才华与构想，可他们对你口袋里的钱却不再那么依赖了。正因为话语权发生了反转，创始人将牢牢守住更多的股权与公司控制权，而留给投资者的份额与权力自然也就缩水了。

---

Does that mean investors will make less money?  Not necessarily, because there will be more good startups.  The total amount of desirable startup stock available to investors will probably increase, because the number of desirable startups will probably grow faster than the percentage they sell to investors shrinks.

那么，投资者的收益会因此缩水吗？倒也未必。随着优秀初创企业（startups）的大量涌现，市场上优质股权的总盘子反而可能越做越大。毕竟，好苗子增加的速度，很可能会超过单笔融资中股权稀释比例下降的速度。

---

There's a rule of thumb in the VC business that there are about 15 companies a year that will be really successful.  Although a lot of investors unconsciously treat this number as if it were some sort of cosmological constant, I'm certain it isn't.   There are probably limits on the rate at which technology can develop, but that's not the limiting factor now.  If it were, each successful startup would be founded the month it became possible, and that is not the case. Right now the limiting factor on the number of big hits is the number of sufficiently good founders starting companies, and that number can and will increase.  There are still a lot of people who'd make great founders who never end up starting a company.

风险投资界流传着一条金律：每年大约只有15家公司能真正脱颖而出。虽然不少投资人下意识地把这个数字当成某种不可逾越的“宇宙常数”，但我敢肯定事实并非如此。技术进步或许有其天花板，但那绝非当下的瓶颈。否则，每家成功的初创公司（Startup）理应在技术条件成熟的那一刻便应运而生，可现实并非如此。眼下，制约顶级独角兽数量的真正短板，是那些足够优秀的创始人还没能全情投入，而这个群体规模完全有潜力、也必然会壮大。毕竟，还有太多具备伟大潜质的人，至今仍徘徊在创业的大门之外。

---

You can see that from how randomly some of the most successful startups got started.  So many of the biggest startups almost didn't happen that there must be a lot of equally good startups that actually didn't happen.

看看那些最成功的初创公司（startups）起步时有多随机，你就会明白我的意思。既然有这么多巨头都曾命悬一线、差点夭折，那么一定存在大量同样优秀的公司，在现实中真的没能挺过来。

---

There might be 10x or even 50x more good founders out there.  As more of them go ahead and start startups, those 15 big hits a year could easily become 50 or even 100. [ 6 ] What about returns, though?  Are we heading for a world in which returns will be pinched by increasingly high valuations?  I think the top firms will actually make more money than they have in the past.  High returns don't come from investing at low valuations.

优秀的创业者（founder）或许比我们想象的要多出 10 倍甚至 50 倍。随着更多人迈出创业的第一步，每年诞生 15 个“超级独角兽”的局面，很可能会演变成 50 个甚至 100 个。[ 6 ] 但这是否意味着回报率会缩水？我们是否正步入一个估值虚高、利润受挤压的时代？恰恰相反，我认为顶级风投机构未来的收益会远超以往。毕竟，真正的高回报从来不是靠压低估值投出来的。

---

They come from investing in the companies that do really well.  So if there are more of those to be had each year, the best pickers should have more hits. This means there should be more variability in the VC business.

超额回报往往源自那些出类拔萃的公司。如果这类优质标的逐年增多，顶尖的捕手自然会有更多斩获。这也意味着 VC（风险投资）行业的离散度将会进一步拉大，胜负手之间的差距会更加明显。

---

The firms that can recognize and attract the best startups will do even better, because there will be more of them to recognize and attract.  Whereas the bad firms will get the leftovers, as they do now, and yet pay a higher price for them.

那些慧眼识珠且自带吸引力的头部机构将愈发如鱼得水，因为优秀的初创公司（startups）正成批量涌现。相比之下，平庸的机构仍像往常一样只能在残羹冷炙中搜寻，甚至还要为此支付更昂贵的溢价。

---

Nor do I think it will be a problem that founders keep control of their companies for longer.  The empirical evidence on that is already clear: investors make more money as founders' bitches than their bosses.  Though somewhat humiliating, this is actually good news for investors, because it takes less time to serve founders than to micromanage them.

我并不觉得创始人长期把持公司大权是什么坏事。实证数据早已说明了一切：对于投资者而言，与其对创始人颐指气使，倒不如死心塌地追随他们来得更有利可图。尽管这种“唯命是从”听起来有些伤自尊，但对投资人其实是大有裨益的——毕竟，做好投后服务远比事无巨细的微观管理（Micromanage）要省时省力得多。

---

What about angels?  I think there is a lot of opportunity there. It used to suck to be an angel investor.  You couldn't get access to the best deals, unless you got lucky like Andy Bechtolsheim, and when you did invest in a startup, VCs might try to strip you of your stock when they arrived later.  Now an angel can go to something like Demo Day or AngelList and have access to the same deals VCs do.  And the days when VCs could wash angels out of the cap table are long gone.

聊聊天使投资吧，我觉得这里面大有机遇。以前做天使投资挺憋屈的，如果你不像 Andy Bechtolsheim 那么走运，根本拿不到顶尖的项目。就算投进去了，后来的 VC 进场时还总想剥夺你的股份。但现在不一样了，有了 Demo Day 或 AngelList 这种平台，天使投资人也能和 VC 平起平坐抢项目。至于 VC 随手就能把天使投资人从股权架构表（cap table）里踢出局的日子，也早已成为了历史。

---

I think one of the biggest unexploited opportunities in startup investing right now is angel-sized investments made quickly.  Few investors understand the cost that raising money from them imposes on startups.  When the company consists only of the founders, everything grinds to a halt during fundraising, which can easily take 6 weeks.  The current high cost of fundraising means there is room for low-cost investors to undercut the rest.  And in this context, low-cost means deciding quickly.  If there were a reputable investor who invested $100k on good terms and promised to decide yes or no within 24 hours, they'd get access to almost all the best deals, because every good startup would approach them first.  It would be up to them to pick, because every bad startup would approach them first too, but at least they'd see everything.  Whereas if an investor is notorious for taking a long time to make up their mind or negotiating a lot about valuation, founders will save them for last.  And in the case of the most promising startups, which tend to have an easy time raising money, last can easily become never.

我觉得眼下创投圈最容易被忽视的红利，其实是那些出手极快的“天使级”投资。没几个投资人能真正体会，初创公司为了拿他们那点钱得蜕掉几层皮。当公司还只是几个创始人的草台班子时，一旦开启融资，所有业务都会陷入停滞，而这个过程动辄就要折腾六个礼拜。正是因为现在的融资“隐形成本”太高，才给那些低成本的投资人留下了降维打击的空间——在这里，低成本指的就是决策快。试想，如果有一位口碑极佳的投资人，愿意以合理的条款投出 10 万美元，并承诺 24 小时内给出准话，那他简直能横扫市面上所有的优质项目，因为每个靠谱的创始人都会先去敲他的门。虽然那些不靠谱的公司也会蜂拥而至，筛选压力不小，但起码他能把所有好苗子尽收眼底。相反，如果一个投资人出了名的爱磨叽，或者总在估值（Valuation）上斤斤计较，创始人只会把他当成备胎。而对于那些最抢手、融资如探囊取物般的顶尖项目来说，排在最后，往往就意味着再也不见。

---

Will the number of big hits grow linearly with the total number of new startups?  Probably not, for two reasons.  One is that the scariness of starting a startup in the old days was a pretty effective filter.  Now that the cost of failing is becoming lower, we should expect founders to do it more.  That's not a bad thing.  It's common in technology for an innovation that decreases the cost of failure to increase the number of failures and yet leave you net ahead.

爆款项目的产出，会随着创业公司基数的增加而同步线性增长吗？大概率不会，原因有二。首先，在那个“拓荒”的旧时代，创业自带的畏难情绪本身就是一道极高的准入门槛。如今，失败的成本正不断下探，投身其中的创始人自然会越来越多。这并非坏事。在科技界，降低失败成本的创新往往会导致失败案例激增，但从长远来看，这种“试错”带来的净收益反而会让你走得更远。


---

The other reason the number of big hits won't grow proportionately to the number of startups is that there will start to be an increasing number of idea clashes.  Although the finiteness of the number of good ideas is not the reason there are only 15 big hits a year, the number has to be finite, and the more startups there are, the more we'll see multiple companies doing the same thing at the same time.

此外，大获成功的初创公司之所以没能随大流成比例增长，另一个原因在于“创意撞车”现象正愈演愈烈。虽然好点子的匮乏并非每年仅产生 15 家巨头的根本原因，但其总量终究有限。随着入场者越来越多，我们会频繁看到多支团队在同一赛道上撞车，在同一时间做着如出一辙的事情。

---

It will be interesting, in a bad way, if idea clashes become a lot more common. [ 7 ] Mostly because of the increasing number of early failures, the startup business of the future won't simply be the same shape, scaled up.

如果思想碰撞引发的冲突变得愈发频繁，那局势恐怕会变得相当棘手，却也值得玩味。[ 7 ] 很大程度上，由于早期夭折的项目激增，未来的创业（Startup）版图绝非仅仅是原有模式的等比例放大，其内核与形态都将发生剧变。

---

What used to be an obelisk will become a pyramid.  It will be a little wider at the top, but a lot wider at the bottom. What does that mean for investors?  One thing it means is that there will be more opportunities for investors at the earliest stage, because that's where the volume of our imaginary solid is growing fastest.  Imagine the obelisk of investors that corresponds to the obelisk of startups.  As it widens out into a pyramid to match the startup pyramid, all the contents are adhering to the top, leaving a vacuum at the bottom.

过去的‘方尖碑’模式正向‘金字塔’演变：顶端稍有拓宽，基座则变得极厚。这对投资者意味着什么？最直接的影响是，早期投资的机会将大量涌现，因为在这个想象的几何体中，底层的增速是最惊人的。想象一下，原本与初创公司（Startups）规模相对应的投资者群体也是一座方尖碑，而当它为了匹配现状而向金字塔转型时，资源往往会惯性地向顶端聚拢，从而在底部留下了巨大的市场真空。

---

That opportunity for investors mostly means an opportunity for new investors, because the degree of risk an existing investor or firm is comfortable taking is one of the hardest things for them to change.  Different types of investors are adapted to different degrees of risk, but each has its specific degree of risk deeply imprinted on it, not just in the procedures they follow but in the personalities of the people who work there.

这种机会往往更青睐新入场的投资者。对于老牌投资者或机构来说，想要改变早已习惯的风险承受度，几乎是天方夜谭。
不同类型的投资者各有其适应的‘风险生态位’，那种特定的风险偏好早已深深刻入骨髓——它不仅固化在繁杂的业务流程里，更流淌在每一位从业者的性格基因中。

---

I think the biggest danger for VCs, and also the biggest opportunity, is at the series A stage.  Or rather, what used to be the series A stage before series As turned into de facto series B rounds. Right now, VCs often knowingly invest too much money at the series A stage.  They do it because they feel they need to get a big chunk of each series A company to compensate for the opportunity cost of the board seat it consumes.  Which means when there is a lot of competition for a deal, the number that moves is the valuation (and thus amount invested) rather than the percentage of the company being sold.  Which means, especially in the case of more promising startups, that series A investors often make companies take more money than they want.

在我看来，对 VC 而言，最大的危机与机遇并存于 A 轮阶段。或者更准确地说，是存在于那个“名存实亡”的 A 轮——即在它实质上膨胀为 B 轮之前的那个位置。如今的 VC 往往心知肚明地在 A 轮豪掷过量资金，其动机在于：他们认为必须换取足够比例的股权，才能抵消掉那个董事会席位所消耗的机会成本。这导致了一个现象：当项目遭到哄抢时，博弈的结果往往是推高估值（以及投资总额），而非调整股权比例。结果就是，那些最有潜力的初创公司，往往在投资人的压力下，被迫接受了远超其实际需求的资金。

---

Some VCs lie and claim the company really needs that much.  Others are more candid, and admit their financial models require them to own a certain percentage of each company.  But we all know the amounts being raised in series A rounds are not determined by asking what would be best for the companies.  They're determined by VCs starting from the amount of the company they want to own, and the market setting the valuation and thus the amount invested.

圈子里有些 VC 喜欢打幌子，硬说公司非得融那么多钱不可；坦率点的则会直言，根据财务模型，他们必须占到一定的股份比例。其实大家都心知肚明，Series A（A轮融资）的金额高低，从来不是按‘公司发展怎么最好’来算的。这背后有一套固定的逻辑：VC 先定好想要的占股比例，再参考市场给出的 Valuation（估值），两相一乘，融资金额也就这么被倒推出来了。

---

Like a lot of bad things, this didn't happen intentionally.  The VC business backed into it as their initial assumptions gradually became obsolete.  The traditions and financial models of the VC business were established when founders needed investors more.  In those days it was natural for founders to sell VCs a big chunk of their company in the series A round.  Now founders would prefer to sell less, and VCs are digging in their heels because they're not sure if they can make money buying less than 20% of each series A company.

和许多坏事的演变一样，这一切并非刻意为之，而是风险投资（VC）行业在旧有假设失效后，被动陷入的僵局。VC 行业的传统和财务模型成型于那个创始人求着投资人的年代。彼时，在 A 轮融资（Series A）中让出大笔股权是顺理成章的事。可如今，创始人想少卖点股份，VC 却开始寸步不让——因为他们心里也没底，如果每家 A 轮公司的占股拿不到 20%，这门生意到底还能不能做下去。

---

The reason I describe this as a danger is that series A investors are increasingly at odds with the startups they supposedly serve, and that tends to come back to bite you eventually.  The reason I describe it as an opportunity is that there is now a lot of potential energy built up, as the market has moved away from VCs' traditional business model.  Which means the first VC to break ranks and start to do series A rounds for as much equity as founders want to sell (and with no "option pool" that comes only from the founders' shares) stands to reap huge benefits.

我之所以称之为危险，是因为 A 轮投资者正与他们本该扶持的初创公司渐行渐远，这种错位终究会自食其果。而之所以说这是个机会，是因为当市场逐渐脱离风险投资（VC）的传统模式时，其间已积聚了巨大的爆发力。这意味着，谁能率先打破僵局，完全按照创始人意愿的比例去投 A 轮（且不再要求“期权池”/option pool 份额全部由创始人单方面稀释），谁就能在这场变革中抢占先机，收割巨大的红利。

---

What will happen to the VC business when that happens?  Hell if I know.  But I bet that particular firm will end up ahead.  If one top-tier VC firm started to do series A rounds that started from the amount the company needed to raise and let the percentage acquired vary with the market, instead of the other way around, they'd instantly get almost all the best startups.  And that's where the money is.

真到了那个时候，风投行业（VC）会变成什么样？天晓得。但我敢说，率先求变的机构定能脱颖而出。如果哪家顶级 VC 敢打破常规，在 A 轮融资（series A rounds）时不再卡死股权比例，而是先看初创公司实际缺多少钱，再让持股比例随市场估值浮动，那全天下最顶尖的项目准会立马挤破他们的门槛。毕竟，好项目才是真金白银的源头。

---

You can't fight market forces forever.  Over the last decade we've seen the percentage of the company sold in series A rounds creep inexorably downward.  40% used to be common.  Now VCs are fighting to hold the line at 20%.  But I am daily waiting for the line to collapse.  It's going to happen.  You may as well anticipate it, and look bold.

大势不可违。过去十年，A 轮融资（Series A）的稀释比例一直在阴跌。40% 的出让比例曾是常态，如今风投机构（VCs）虽在死守 20% 的红线，但我看这道防线崩盘也是指日可待。既然大局已定，你不如顺势而为，反倒显得更有远见和魄力。

---

Who knows, maybe VCs will make more money by doing the right thing. It wouldn't be the first time that happened.  Venture capital is a business where occasional big successes generate hundredfold returns.

说不定，VC（风险投资人）反而能通过坚守正道赚得盆满钵满。这种事在历史上并非没有先例。毕竟风投这行就是如此：只要捕捉到那几次偶尔的巨大成功，就能赢回百倍的收益。

---

How much confidence can you really have in financial models for something like that anyway?  The big successes only have to get a tiny bit less occasional to compensate for a 2x decrease in the stock sold in series A rounds.

话说回来，面对这种充满变数的事，财务模型究竟能给你多少底气？其实只要那些“超级成功”的概率稍微提高那么一点点，就足以抹平 A 轮融资（Series A）中因出让股权减半而产生的所谓损失了。

---

If you want to find new opportunities for investing, look for things founders complain about.  Founders are your customers, and the things they complain about are unsatisfied demand.  I've given two examples of things founders complain about most—investors who take too long to make up their minds, and excessive dilution in series A rounds—so those are good places to look now.  But the more general recipe is: do something founders want.

想挖掘新的投资机会？留意那些创始人的“吐槽”就够了。创始人本质上是你的客户，他们的怨言背后，往往藏着未被满足的市场需求。我之前提过两个最典型的痛点：一是投资人决策拖泥带水，二是 Series A（A 轮融资）股权稀释过快。这些都是当下的切入点，但归根结底，万变不离其宗的秘诀只有一条：做创始人真正想要的东西。

---

Notes [ 1 ] I realize revenue and not fundraising is the proper test of success for a startup.  The reason we quote statistics about fundraising is because those are the numbers we have.  We couldn't talk meaningfully about revenues without including the numbers from the most successful startups, and we don't have those.  We often discuss revenue growth with the earlier stage startups, because that's how we gauge their progress, but when companies reach a certain size it gets presumptuous for a seed investor to do that.

注 [ 1 ] 我深知衡量一家初创公司（startup）是否成功，真正的试金石是收入而非融资。之所以在这里引用融资数据，单纯是因为我们手头只有这些。如果缺失了那些顶尖公司的财务数据，讨论收入便毫无意义，而这些核心数字我们无从得知。在公司早期，我们常把收入增长挂在嘴边，并以此评估进展；可一旦公司壮大到某种规模，作为种子轮投资人（seed investor）若再对此指手画脚，就显得有些越俎代庖了。

---

In any case, companies' market caps do eventually become a function of revenues, and post-money valuations of funding rounds are at least guesses by pros about where those market caps will end up. The reason only 287 have valuations is that the rest have mostly raised money on convertible notes, and although convertible notes often have valuation caps, a valuation cap is merely an upper bound on a valuation.

归根结底，公司的市值终究要看营收水平，而融资时的投后估值（post-money valuations），说白了就是专业投资人对公司未来身价的一种预判。之所以只有 287 家公司有明确估值，是因为剩下的公司大多是靠可转换票据（convertible notes）融的资。虽然这类票据通常会设定一个估值上限（valuation cap），但那终究只是个天花板，并不代表公司当下的实际估值。

---

[ 2 ] We didn't try to accept a particular number.  We have no way of doing that even if we wanted to.  We just tried to be significantly pickier. [ 3 ] Though you never know with bottlenecks, I'm guessing the next one will be coordinating efforts among partners.

[ 2 ] 我们从未设定过具体的录取名额，况且即便有心设定，现实中也无从操作。我们唯一做的，就是大幅提升筛选标准。[ 3 ] 尽管瓶颈（bottlenecks）的出现总是难以预料，但我推测，接下来的挑战将在于如何协调各方伙伴的合力。

---

[ 4 ] I realize starting a company doesn't have to mean starting a startup .  There will be lots of people starting normal companies too.  But that's not relevant to an audience of investors. Geoff Ralston reports that in Silicon Valley it seemed thinkable to start a startup in the mid 1980s.  It would have started there.

我明白，开公司不一定非得是搞初创公司（startup），很多人做的其实是普通生意。但对投资人来说，普通公司并不在他们的视野里。据 Geoff Ralston 回忆，在 80 年代中期的 Silicon Valley（硅谷），创办一家初创公司才刚变得像那么回事，而一切也理应是从那里萌芽的。

---

But I know it didn't to undergraduates on the East Coast. [ 5 ] This trend is one of the main causes of the increase in economic inequality in the US since the mid twentieth century.  The person who would in 1950 have been the general manager of the x division of Megacorp is now the founder of the x company, and owns significant equity in it.

但我很清楚，东海岸的大学生们并不这么想。[ 5 ] 这种趋势正是导致二十世纪中叶以来美国贫富差距拉大的主因之一。那些在1950年本会出任 Megacorp（大型企业）某部门总经理的人，如今摇身一变成为了 x 公司的创始人，并握有大量公司股权。

---

[ 6 ] If Congress passes the founder visa in a non-broken form, that alone could in principle get us up to 20x, since 95% of the world's population lives outside the US. [ 7 ] If idea clashes got bad enough, it could change what it means to be a startup.  We currently advise startups mostly to ignore competitors.  We tell them startups are competitive like running, not like soccer; you don't have to go and steal the ball away from the other team.  But if idea clashes became common enough, maybe you'd start to have to.  That would be unfortunate.

[ 6 ] 如果国会能通过一项机制健全的“创始人签证”（founder visa），光凭这一举措，理论上就能为我们带来 20 倍的增长空间，毕竟全球 95% 的人口都还在美国境外。[ 7 ] 一旦“创意撞车”变得愈发激烈，恐怕连“创业”的本质都会被重塑。目前，我们对创业者的建议大多是无视对手。我们常说，创业竞争更像是田径赛而非足球赛——你只管跑好自己的路，没必要去抢对方脚下的球。可要是创意冲突成了家常便饭，或许抢球就成了不得不为之的事。若真走到了那一步，实在令人遗憾。


---

Thanks to Sam Altman, Paul Buchheit, Dalton Caldwell, Patrick Collison, Jessica Livingston, Andrew Mason, Geoff Ralston, and Garry Tan for reading drafts of this.

由衷感谢 Sam Altman、Paul Buchheit、Dalton Caldwell、Patrick Collison、Jessica Livingston、Andrew Mason、Geoff Ralston 以及 Garry Tan，感谢他们为本文草稿提出的宝贵建议。

---
