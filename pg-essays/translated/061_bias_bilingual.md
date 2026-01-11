---
title: "A Way to Detect Bias"
title_zh: "一种检测偏见的方法"
slug: bias
date: "October 2015"
url: https://www.paulgraham.com/bias.html
---

# A Way to Detect Bias
## 一种检测偏见的方法

This will come as a surprise to a lot of people, but in some cases it's possible to detect bias in a selection process without knowing anything about the applicant pool.  Which is exciting because among other things it means third parties can use this technique to detect bias whether those doing the selecting want them to or not.

说出来可能很多人不信，但即便你对候选人背景一无所知，有时也能揪出选拔过程中的偏见。这太让人振奋了——这意味着无论选拔方是否配合，第三方都能凭此技术让偏见无所遁形。

---

You can use this technique whenever (a) you have at least a random sample of the applicants that were selected, (b) their subsequent performance is measured, and (c) the groups of applicants you're comparing have roughly equal distribution of ability.

这种方法的使用场景非常灵活，只要满足这三个前提即可：首先，你手中至少有一份入选者的随机抽样样本；其次，你对这些人的后续表现（Performance）进行了追踪记录；最后，确保你所对比的各组申请人在能力分布上处于大致相当的水平。

---

How does it work?  Think about what it means to be biased.  What it means for a selection process to be biased against applicants of type x is that it's harder for them to make it through.  Which means applicants of type x have to be better to get selected than applicants not of type x.

这背后的逻辑是怎样的？不妨想想偏见的本质。所谓选拔过程对 X 类群体存在偏见（Biased），本质上是为他们设置了更高的准入门槛。这意味着，X 类人必须展现出比其他人更卓越的实力，才能获得同样的入选机会。

---

[ 1 ] Which means applicants of type x who do make it through the selection process will outperform other successful applicants.  And if the performance of all the successful applicants is measured, you'll know if they do.

换句话说，那些在选拔中脱颖而出的 x 类申请者，其实力会盖过其他入围者。只要对比一下所有录用者的实际表现，你就能验证这个结论了。

---

Of course, the test you use to measure performance must be a valid one.  And in particular it must not be invalidated by the bias you're trying to measure. But there are some domains where performance can be measured, and in those detecting bias is straightforward. Want to know if the selection process was biased against some type of applicant?  Check whether they outperform the others.  This is not just a heuristic for detecting bias.  It's what bias means.

诚然，衡量表现的测试必须具备效度，尤其不能被你正试图监测的偏见本身所干扰。但在那些表现可被量化的领域，识别偏见其实非常直观。想知道选拔过程是否亏待了某类申请者？看看他们的实际表现是否优于旁人即可。这不只是检测偏见的一种经验法则（Heuristic），它揭示了偏见的本质定义。

---

For example, many suspect that venture capital firms are biased against female founders. This would be easy to detect: among their portfolio companies, do startups with female founders outperform those without?  A couple months ago, one VC firm (almost certainly unintentionally) published a study showing bias of this type. First Round Capital found that among its portfolio companies, startups with female founders outperformed those without by 63%.

比如，不少人觉得风投圈对女性创业者有成见。想验证这点其实不难：看看投资机构的项目库里，女性领衔的公司是不是比纯男性团队表现更好？前阵子，First Round Capital 就不经意间捅破了这层窗户纸。他们发布的一项研究显示，在其投过的项目中，有女性创始人坐镇的公司，业绩竟然比其他公司高出了 63%。

---

[ 2 ] The reason I began by saying that this technique would come as a surprise to many people is that we so rarely see analyses of this type.  I'm sure it will come as a surprise to First Round that they performed one. I doubt anyone there realized that by limiting their sample to their own portfolio, they were producing a study not of startup trends but of their own biases when selecting companies.

我开头提到这种方法会让不少人跌破眼镜，是因为这类分析确实罕见。我敢说，连 First Round 自己都会大吃一惊，没想到他们竟然倒腾出了这么个东西。恐怕内部没人意识到，当他们把样本框定在自家的投资组合（Portfolio）里时，这就不再是一份关于初创公司趋势的行业报告，而是一面折射出他们自身筛选偏好的镜子。

---

I predict we'll see this technique used more in the future.  The information needed to conduct such studies is increasingly available. Data about who applies for things is usually closely guarded by the organizations selecting them, but nowadays data about who gets selected is often publicly available to anyone who takes the trouble to aggregate it.

我预感这种研究方法往后会大行其道。毕竟，开展此类研究所需的数据门槛正在降低。虽然“申请者名单”通常被选拔机构视为核心机密，但现如今，“入选者名单”往往是公开的——只要你愿意花点笨功夫去汇总，这些数据便唾手可得。

---

Notes [ 1 ] This technique wouldn't work if the selection process looked for different things from different types of applicants—for example, if an employer hired men based on their ability but women based on their appearance.

注 [ 1 ] 倘若筛选标准因人而异，这项技术便会失效。比如雇主在招人时，对男性看重能力，对女性却只看颜值，这种双标会让模型失去意义。

---

[ 2 ] As Paul Buchheit points out, First Round excluded their most successful investment, Uber, from the study.  And while it makes sense to exclude outliers from some types of studies, studies of returns from startup investing, which is all about hitting outliers, are not one of them.

正如 Paul Buchheit 提醒我们的，First Round 在这项研究中剔除了他们最成功的投资案例 Uber。虽然在常规研究中排除“离群值”（outliers）合情合理，但初创投资领域的研究却不能这么做——毕竟，风险投资的全部意义，就在于能否投中那些万中无一的成功案例。

---

Thanks to Sam Altman, Jessica Livingston, and Geoff Ralston for reading drafts of this. Arabic Translation Swedish Translation

由衷感谢 Sam Altman、Jessica Livingston 以及 Geoff Ralston 对本文初稿的细致审阅。此外，本文另有阿拉伯语（Arabic Translation）及瑞典语（Swedish Translation）译本可供参考。

---
