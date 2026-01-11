---
title: "The Equity Equation"
title_zh: "公平方程式"
slug: equity
date: "July 2007"
url: https://www.paulgraham.com/equity.html
---

# The Equity Equation
## 公平方程式

An investor wants to give you money for a certain percentage of your startup.  Should you take it?  You're about to hire your first employee.  How much stock should you give him? These are some of the hardest questions founders face.  And yet both have the same answer: 1/(1 - n) Whenever you're trading stock in your company for anything, whether it's money or an employee or a deal with another company, the test for whether to do it is the same.  You should give up n% of your company if what you trade it for improves your average outcome enough that the (100 - n)% you have left is worth more than the whole company was before.

有投资人想出钱换取你初创公司（Startup）的一定股份，接还是不接？你打算招第一个员工，给多少股权才合适？这些往往是创始人最头疼的难题。但其实，它们的答案都可以简化为一个公式：1/(1 - n)。无论你是用股份换取资金、人才还是合作伙伴，判断准则始终如一：如果这笔交易对公司前景的提升，足以让你手中剩下的 (100 - n)% 股份比成交前的整个公司更值钱，那么这 n% 的出让就是值得的。


---

For example, if an investor wants to buy half your company, how much does that investment have to improve your average outcome for you to break even?  Obviously it has to double: if you trade half your company for something that more than doubles the company's average outcome, you're net ahead.  You have half as big a share of something worth more than twice as much.

举个例子，如果有投资者想买走你公司一半的股份，这笔钱得让公司的平均估值提升多少，你才不算亏？答案显而易见：必须翻倍。如果你交出一半股权换回的资源能让公司的平均前景提升一倍以上，那你就是赢家——毕竟，虽然你手里只剩下一半股份，但公司的整体价值却涨了两倍不止，这笔账怎么算都划得来。

---

In the general case, if n is the fraction of the company you're giving up, the deal is a good one if it makes the company worth more than 1/(1 - n). For example, suppose Y Combinator offers to fund you in return for 7% of your company.  In this case, n is .07 and 1/(1 - n) is 1.075.

通常来说，如果你打算出让比例为 n 的公司股份，只要这笔交易能让公司估值提升至原来的 1/(1 - n) 倍以上，那就是一笔划算的买卖。拿 Y Combinator 的投资协议为例，他们出资占股 7%，此时 n 取 0.07，计算得出 1/(1 - n) 为 1.075。这意味着只要他们的加入能让公司价值提升超过 7.5%，你就不亏。

---

So you should take the deal if you believe we can improve your average outcome by more than 7.5%.  If we improve your outcome by 10%, you're net ahead, because the remaining .93 you hold is worth .93 x 1.1 = 1.023.

因此，只要你确信我们能为你的预期收益带来超过 7.5% 的增幅，这笔交易就值得做。假设我们能让收益提升 10%，即便你只剩下 93% 的股份，其价值也会变为 0.93 x 1.1 = 1.023，你最终还是赚了。

---

[ 1 ] One of the things the equity equation shows us is that, financially at least, taking money from a top VC firm can be a really good deal. Greg Mcadoo from Sequoia recently said at a YC dinner that when Sequoia invests alone they like to take about 30% of a company.

通过股权算式我们可以发现，至少从财务角度来看，接受顶级 VC 的投资是非常划算的。Sequoia 的 Greg Mcadoo 最近在 YC 晚宴上提到，当 Sequoia 领投且不跟投时，他们通常希望获得公司 30% 左右的股权。

---

1/.7 = 1.43, meaning that deal is worth taking if they can improve your outcome by more than 43%.  For the average startup, that would be an extraordinary bargain.  It would improve the average startup's prospects by more than 43% just to be able to say they were funded by Sequoia, even if they never actually got the money.

1 除以 0.7 等于 1.43，这代表只要对方能为你带来超过 43% 的增长，这买卖就值。对绝大多数初创公司而言，这简直是捡了大便宜。哪怕钱没到账，单凭能顶着‘Sequoia（红杉资本）投过’的名头，就足以让一家平庸公司的胜算暴涨四成有余。

---

The reason Sequoia is such a good deal is that the percentage of the company they take is artificially low.  They don't even try to get market price for their investment; they limit their holdings to leave the founders enough stock to feel the company is still theirs.

红杉资本（Sequoia）之所以极具性价比，关键在于他们拿走的股权比例低得甚至有些“不合常理”。他们并不追求按市场价去压榨每一分投资收益，而是克制地限制持股，刻意为创始人保留足够的股份，好让后者觉得公司依然掌握在自己手里。

---

The catch is that Sequoia gets about 6000 business plans a year and funds about 20 of them, so the odds of getting this great deal are 1 in 300. The companies that make it through are not average startups.

但天下没有免费的午餐，红杉资本（Sequoia）每年会收到约 6000 份商业计划书，最终能拿走支票的却只有 20 家左右。想拿下这笔诱人的投资，概率仅为三百分之一，能从中杀出重围的显然都不是泛泛之辈。

---

Of course, there are other factors to consider in a VC deal.  It's never just a straight trade of money for stock.  But if it were, taking money from a top firm would generally be a bargain. You can use the same formula when giving stock to employees, but it works in the other direction.  If i is the average outcome for the company with the addition of some new person, then they're worth n such that i = 1/(1 - n).  Which means n = (i - 1)/i.

当然，一桩 VC（风险投资）交易绝非单纯的拿钱换股份，背后还有诸多权衡。但如果只论账面，能拿到顶级机构的投资通常是极划算的。给员工分股权时也能套用同样的公式，只不过逻辑得反过来推：如果引入某位新人后，公司成长的预期倍率是 i，那么此人的价值 n 就应当满足 i = 1/(1 - n)，换算下来，即 n = (i - 1)/i。

---

For example, suppose you're just two founders and you want to hire an additional hacker who's so good you feel he'll increase the average outcome of the whole company by 20%.  n = (1.2 - 1)/1.2 = .167.  So you'll break even if you trade 16.7% of the company for him.

举个例子，假设你和合伙人正打算招募第三位核心开发者（Hacker）。如果这家伙牛到能让公司的成功概率整整提升 20%，那么根据公式 n = (1.2 - 1)/1.2 = .167，即便分给他 16.7% 的股份，对你们来说也是不亏的。

---

That doesn't mean 16.7% is the right amount of stock to give him. Stock is not the only cost of hiring someone: there's usually salary and overhead as well.  And if the company merely breaks even on the deal, there's no reason to do it.

但这并不代表 16.7% 就是他应得的股权份额。毕竟，雇人的成本不只有股权，还有薪资和日常开支（Overhead）。如果公司在这笔买卖中只是勉强保本，那折腾这一出又图什么呢？

---

I think to translate salary and overhead into stock you should multiply the annual rate by about 1.5.  Most startups grow fast or die; if you die you don't have to pay the guy, and if you grow fast you'll be paying next year's salary out of next year's valuation, which should be 3x this year's.  If your valuation grows 3x a year, the total cost in stock of a new hire's salary and overhead is 1.5 years' cost at the present valuation.

在折算薪水与管理成本（Overhead）为股权时，我认为合理的换算倍数是年薪率的 1.5 倍。初创公司的宿命通常是快速爆发或折戟沉沙：如果公司倒闭，你自然不必支付后续费用；如果公司飞速成长，你明年支付的薪水其实是源自明年的估值，而那时的估值理应是当下的 3 倍。在这种每年估值翻三番的预期下，一名新员工的薪资及各项开支折合成股权，其总成本大约相当于按当前估值计算的 1.5 年成本。

---

[ 2 ] How much of an additional margin should the company need as the "activation energy" for the deal?  Since this is in effect the company's profit on a hire, the market will determine that: if you're a hot opportunity, you can charge more.

公司在促成这笔交易时，究竟需要预留多少额外利润作为“启动成本”（Activation Energy）？既然这本质上是公司通过雇佣行为所获的利，其数额自然由市场说了算：如果你提供的机会炙手可热，溢价空间自然也就水涨船高。

---

Let's run through an example.  Suppose the company wants to make a "profit" of 50% on the new hire mentioned above.  So subtract a third from 16.7% and we have 11.1% as his "retail" price.  Suppose further that he's going to cost $60k a year in salary and overhead, x 1.5 = $90k total.  If the company's valuation is $2 million, $90k is 4.5%.  11.1% - 4.5% = an offer of 6.6%.

我们来举个例子。假设公司希望从新员工身上获得 50% 的“利润”。那么，我们将之前提到的 16.7% 扣除三分之一，得出 11.1% 的“零售价”。再假设这名员工每年的薪资加管理成本（overhead）是 6 万美元，乘以 1.5 倍后总支出为 9 万美元。若公司估值（valuation）为 200 万美元，这 9 万美元占比就是 4.5%。用 11.1% 减去 4.5%，最终给出的股权报价便是 6.6%。

---

Incidentally, notice how important it is for early employees to take little salary.  It comes right out of stock that could otherwise be given to them. Obviously there is a great deal of play in these numbers.  I'm not claiming that stock grants can now be reduced to a formula.  Ultimately you always have to guess.  But at least know what you're guessing.

顺便提一句，你应该能看出早期员工拿低薪有多么关键——这省下的每一分钱，其实都变成了原本就能分配给他们的股权（Stock Grants）。显然，这些数字背后有很大的博弈空间，我并不指望能把股权分配简化成某种万能公式。归根结底，这事儿总得靠直觉去估算，但你起码得清楚，自己到底在估算些什么。

---

If you choose a number based on your gut feel, or a table of typical grant sizes supplied by a VC firm, understand what those are estimates of. And more generally, when you make any decision involving equity, run it through 1/(1 - n) to see if it makes sense.  You should always feel richer after trading equity.  If the trade didn't increase the value of your remaining shares enough to put you net ahead, you wouldn't have (or shouldn't have) done it.

无论你是凭直觉拍脑袋定个数字，还是参考 VC 提供的标准期权池额度表，都要清楚这些只是毛估估的参考。更进一步说，每当你处理涉及股权（equity）的决策时，记得带入 1/(1 - n) 这个公式验算一下。股权交易的本质应该是让你变得更富有。如果一笔交易不能让手中的余股大幅增值，甚至无法覆盖你稀释掉的成本，那你压根就不该做这笔买卖。

---

Notes [ 1 ] This is why we can't believe anyone would think Y Combinator was a bad deal.  Does anyone really think we're so useless that in three months we can't improve a startup's prospects by 7.5%? [ 2 ] The obvious choice for your present valuation is the post-money valuation of your last funding round.  This probably undervalues the company, though, because (a) unless your last round just happened, the company is presumably worth more, and (b) the valuation of an early funding round usually reflects some other contribution by the investors.

注 [ 1 ] 正因如此，我们实在无法理解怎么会有人觉得加入 Y Combinator 是件吃亏的事。难道真有人觉得我们如此平庸，以至于在三个月的特训里，连 7.5% 的胜算都没法帮创业公司多增加吗？ [ 2 ] 设定当前估值时，最直观的参考系就是上一轮融资的投后估值（Post-money valuation）。但这个数字往往低估了公司的实际价值，原因有二：一是除非融资刚落锤，否则公司这段时间总该有所增值；二是早期融资的定价通常已经折算了投资者在资金以外提供的各种资源。

---

Thanks to Sam Altman, Trevor Blackwell, Paul Buchheit, Hutch Fishman, David Hornik, Paul Kedrosky, Jessica Livingston, Gary Sabot, and Joshua Schachter for reading drafts of this.

特别感谢 Sam Altman、Trevor Blackwell、Paul Buchheit、Hutch Fishman、David Hornik、Paul Kedrosky、Jessica Livingston、Gary Sabot 和 Joshua Schachter，感谢他们百忙之中抽空审阅本文草稿并提出建议。

---
