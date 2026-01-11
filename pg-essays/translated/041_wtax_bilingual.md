---
title: "Modeling a Wealth Tax"
title_zh: "财富税建模"
slug: wtax
date: "August 2020"
url: https://www.paulgraham.com/wtax.html
---

# Modeling a Wealth Tax
## 财富税建模

Some politicians are proposing to introduce wealth taxes in addition to income and capital gains taxes. Let's try modeling the effects of various levels of wealth tax to see what they would mean in practice for a startup founder.

眼下，不少政客提议在征收所得税和资本利得税（Capital Gains Tax）之余，再额外加征一项“财富税”。为了弄清这在现实中对初创公司创始人（Startup Founder）究竟意味着什么，我们不妨动笔算算，模拟一下不同征收力度下所产生的实际影响。

---

Suppose you start a successful startup in your twenties, and then live for another 60 years. How much of your stock will a wealth tax consume? If the wealth tax applies to all your assets, it's easy to calculate its effect. A wealth tax of 1% means you get to keep 99% of your stock each year. After 60 years the proportion of stock you'll have left will be .99^60, or .547. So a straight 1% wealth tax means the government will over the course of your life take 45% of your stock.

假设你在二十出头时开启了一段成功的创业（Startup）生涯，并在此后的六十年岁月中安稳度日。你是否算过，财富税（Wealth Tax）最终会蚕食掉你多少股份？如果这项税收覆盖了你的全部资产，其复利效应其实不难计算：1%的税率意味着你每年能守住99%的股权。可一旦拉长到六十年的跨度，你手里的股份就只剩下0.99的60次方，也就是54.7%。换句话说，哪怕只是每年1%的微小征收，政府也会在你漫长的一生中，悄无声息地抽走你近乎一半的资产。

---

(Losing shares does not, obviously, mean becoming net poorer unless the value per share is increasing by less than the wealth tax rate.) Here's how much stock the government would take over 60 years at various levels of wealth tax: wealth tax government takes 0.1% 6% 0.5% 26% 1.0% 45% 2.0% 70% 3.0% 84% 4.0% 91% 5.0% 95% A wealth tax will usually have a threshold at which it starts.

（显而易见，持股比例的下降并不等同于个人财富的缩水，除非股价的年涨幅跑输了财富税率。）我们可以算一笔账，看看在不同的税率水平下，政府在 60 年的时间跨度里最终会抽走多少股份：
若税率为 0.1%，政府拿走 6%；
0.5% 对应 26%；
1.0% 对应 45%；
2.0% 对应 70%；
3.0% 对应 84%；
4.0% 对应 91%；
5.0% 则高达 95%。
当然，财富税通常都会设置一个起征点（Threshold）。

---

How much difference would a high threshold make? To model that, we need to make some assumptions about the initial value of your stock and the growth rate. Suppose your stock is initially worth $2 million, and the company's trajectory is as follows: the value of your stock grows 3x for 2 years, then 2x for 2 years, then 50% for 2 years, after which you just get a typical public company growth rate, which we'll call 8%.

设定一个高门槛（High threshold）究竟能改变什么？为了建立模型，我们先得对你手中股票的初始价值和增长率做个假设。比方说，你起步时持有价值 200 万美元的股票，而公司的成长路径是这样的：前两年每年翻三番，接下来的两年翻一倍，随后两年增长 50%，此后便步入常态，维持上市公司典型约 8% 的年增长率。

---

[ 1 ] Suppose the wealth tax threshold is $50 million. How much stock does the government take now? wealth tax government takes 0.1% 5% 0.5% 23% 1.0% 41% 2.0% 65% 3.0% 79% 4.0% 88% 5.0% 93% It may at first seem surprising that such apparently small tax rates produce such dramatic effects. A 2% wealth tax with a $50 million threshold takes about two thirds of a successful founder's stock.

假设财富税（wealth tax）的门槛设在 5000 万美元，政府最终会分走多少股份？看看这组数据：0.1% 的税率对应 5% 的抽成，0.5% 对应 23%，1% 对应 41%，2% 对应 65%，3% 对应 79%，4% 对应 88%，而 5% 则高达 93%。乍一看，这些微不足道的税率竟然能产生如此惊人的连锁反应，实在令人咋舌。在 5000 万美元的起征线下，仅仅 2% 的财富税，就能卷走一位成功创始人手中近三分之二的股权。

---

The reason wealth taxes have such dramatic effects is that they're applied over and over to the same money. Income tax happens every year, but only to that year's income. Whereas if you live for 60 years after acquiring some asset, a wealth tax will tax that same asset 60 times. A wealth tax compounds.

财富税（Wealth Tax）之所以威力巨大，是因为它在反复收割同一笔财富。相比之下，所得税（Income Tax）虽然年年都有，但只针对当年的新增收入。可如果你在拥有一项资产后又生活了 60 年，财富税就会在同一处伤口上撒 60 次盐。财富税，本质上是一种负向的复利。

---

Note [ 1 ] In practice, eventually some of this 8% would come in the form of dividends, which are taxed as income at issue, so this model actually represents the most optimistic case for the founder.

注 [ 1 ] 实际上，这 8% 的收益最终会有一部分以股息（dividends）形式体现。由于股息在发放时需按个人所得税纳税，所以本模型所展示的，其实是创始人能遇到的最理想化的情况了。

---
