---
title: "Better Bayesian Filtering"
title_zh: "更佳的贝叶斯过滤"
slug: better
date: "January 2003"
url: https://www.paulgraham.com/better.html
---

# Better Bayesian Filtering
## 更佳的贝叶斯过滤

(This article was given as a talk at the 2003 Spam Conference. It describes the work I've done to improve the performance of the algorithm described in A Plan for Spam , and what I plan to do in the future.) The first discovery I'd like to present here is an algorithm for lazy evaluation of research papers.  Just write whatever you want and don't cite any previous work, and indignant readers will send you references to all the papers you should have cited.   I discovered this algorithm after ``A Plan for Spam'' [1] was on Slashdot.

(本文整理自 2003 年垃圾邮件会议的一场演讲。文中记录了我针对《垃圾邮件处理方案》(A Plan for Spam) 算法性能的改良历程，以及后续的研究规划。) 
首先我想分享一个发现：一种针对学术论文的“惰性评估算法”。你只需随性落笔并刻意忽略前人的研究，那些被激怒的读者自然会把所有你该引用的文献统统发给你。这个“算法”是我在《垃圾邮件处理方案》登上 Slashdot 网站后意外领悟到的。

---

Spam filtering is a subset of text classification, which is a well established field, but the first papers about Bayesian spam filtering per se seem to have been two given at the same conference in 1998, one by Pantel and Lin [2], and another by a group from Microsoft Research [3].

垃圾邮件过滤其实属于文本分类（text classification）的一个分支。虽然文本分类早已是一个相当成熟的领域，但专门针对“贝叶斯垃圾邮件过滤”的研究，最早似乎可以追溯到 1998 年同一次会议上发表的两篇论文：一篇出自 Pantel 和 Lin 之手 [2]，另一篇则由微软研究院（Microsoft Research）的一个团队提交 [3]。

---

When I heard about this work I was a bit surprised.  If people had been onto Bayesian filtering four years ago, why wasn't everyone using it? When I read the papers I found out why.  Pantel and Lin's filter was the more effective of the two, but it only caught 92% of spam, with 1.16% false positives.

初闻这项研究时，我颇感意外。既然贝叶斯过滤（Bayesian filtering）早在四年前就已露头，为何没能普及开来？读完论文后我才恍然大悟。即便是在 Pantel 和 Lin 笔下那个更出色的过滤器中，垃圾邮件的拦截率也仅有 92%，而误报率却高达 1.16%。

---

When I tried writing a Bayesian spam filter, it caught 99.5% of spam with less than .03% false positives [4]. It's always alarming when two people trying the same experiment get widely divergent results.

我曾试着写过一个贝叶斯（Bayesian）垃圾邮件过滤器，它能拦下 99.5% 的垃圾邮件，误报率（false positives）还不到 0.03% [4]。说真的，当两个人做同样的实验却得出天差地远的结果时，总不免让人心里犯嘀咕。

---

It's especially alarming here because those two sets of numbers might yield opposite conclusions. Different users have different requirements, but I think for many people a filtering rate of 92% with 1.16% false positives means that filtering is not an acceptable solution, whereas 99.5% with less than .03% false positives means that it is.

这种差异之所以让人警觉，是因为这两组数据指向了截然不同的结论。虽说用户需求各异，但在我看来，对大多数人而言，92% 的过滤率若伴随 1.16% 的误报率（False Positives），那这种过滤方案根本无法过关；可一旦过滤率达到 99.5% 且误报率控制在 0.03% 以下，它就变成了一个真正行之有效的方案。

---

So why did we get such different numbers? I haven't tried to reproduce Pantel and Lin's results, but from reading the paper I see five things that probably account for the difference. One is simply that they trained their filter on very little data: 160 spam and 466 nonspam mails.

那么，为什么我们得出的数据差异如此巨大？虽然我还没动手复现 Pantel 和 Lin 的实验结果，但读过论文后，我发现有五处细节可能解释了这种分歧。首要原因很简单，他们的过滤器训练样本量太小了：只用了 160 封垃圾邮件（spam）和 466 封正常邮件（nonspam）。

---

Filter performance should still be climbing with data sets that small.  So their numbers may not even be an accurate measure of the performance of their algorithm, let alone of Bayesian spam filtering in general.

面对规模如此之小的数据集，过滤器的性能理应还处于爬坡期。所以，他们给出的数据恐怕连自家算法的真实水准都反映不了，遑论代表整个贝叶斯垃圾邮件过滤（Bayesian spam filtering）技术的平均水平了。

---

But I think the most important difference is probably that they ignored message headers.  To anyone who has worked on spam filters, this will seem a perverse decision. And yet in the very first filters I tried writing, I ignored the headers too.  Why?  Because I wanted to keep the problem neat.

但我认为，最核心的差异或许在于他们对邮件头（message headers）的视而不见。在任何开发过垃圾邮件过滤器（spam filters）的人看来，这简直是个不可理喻的决定。可讽刺的是，在我最初动手写过滤器时，也犯了同样的错误。究其原因，不过是我想把问题维持在一个理想化的纯粹状态。

---

I didn't know much about mail headers then, and they seemed to me full of random stuff.  There is a lesson here for filter writers: don't ignore data.  You'd think this lesson would be too obvious to mention, but I've had to learn it several times.

那时我对邮件头（mail headers）知之甚少，它们在我眼中不过是一堆乱码。这件事给过滤器开发者们提了个醒：永远不要忽视数据。你可能觉得这种道理再浅显不过，但我也是栽了几次跟头后才刻骨铭心。

---

Third, Pantel and Lin stemmed the tokens, meaning they reduced e.g. both ``mailing'' and ``mailed'' to the root ``mail''.   They may have felt they were forced to do this by the small size of their corpus, but if so this is a kind of premature optimization.

第三点，Pantel 和 Lin 对词元做了词干提取（stemming）处理，简单说就是把“mailing”和“mailed”这类词统一还原成词根“mail”。他们或许是觉得手头的语料库规模有限，才不得不出此策，但从现在的眼光看，这多少带点“过早优化”的味道。

---

Fourth, they calculated probabilities differently. They used all the tokens, whereas I only use the 15 most significant.  If you use all the tokens you'll tend to miss longer spams, the type where someone tells you their life story up to the point where they got rich from some multilevel marketing scheme.  And such an algorithm would be easy for spammers to spoof: just add a big chunk of random text to counterbalance the spam terms.

第四点在于概率算法的差异。他们会将所有 token 纳入计算，而我只取权重最高的 15 个。如果胡子眉毛一把抓，就很容易漏掉长篇垃圾邮件——比如那种先跟你大谈人生际遇，最后才引出传销（multilevel marketing）发财梦的套路。此外，这种全量计算的算法极易被破解：发件人只需在文中塞进大段随机文本，就能轻易稀释掉那些垃圾特征词的权重。

---

Finally, they didn't bias against false positives. I think any spam filtering algorithm ought to have a convenient knob you can twist to decrease the false positive rate at the expense of the filtering rate.

最后一点，他们没能解决误报（False Positives）的倾向性问题。我觉得任何垃圾邮件过滤算法都该配个好用的“调节旋钮”，让用户能灵活操作——哪怕牺牲一点拦截率，也要把误杀率降下来。

---

I do this by counting the occurrences of tokens in the nonspam corpus double. I don't think it's a good idea to treat spam filtering as a straight text classification problem.  You can use text classification techniques, but solutions can and should reflect the fact that the text is email, and spam in particular.  Email is not just text; it has structure.

我的做法是将非垃圾邮件语料库中的词项（tokens）权重翻倍。我始终觉得，不该把垃圾邮件过滤单纯看作一个文本分类问题。虽然可以借鉴分类技术，但由于处理的对象是邮件、特别是垃圾邮件，方案必须体现出其独特性。毕竟邮件并非散乱的文字，它有着自身的结构逻辑。

---

Spam filtering is not just classification, because false positives are so much worse than false negatives that you should treat them as a different kind of error. And the source of error is not just random variation, but a live human spammer working actively to defeat your filter.

垃圾邮件过滤绝非简单的分类问题。误报带来的后果远比漏报严重，你必须将两者区别对待。更何况，这些错误的源头并非随机的概率波动，而是屏幕另一端处心积虑想要攻破你过滤机制的活生生的人。

---

Tokens Another project I heard about after the Slashdot article was Bill Yerazunis' CRM114 [5]. This is the counterexample to the design principle I just mentioned.  It's a straight text classifier, but such a stunningly effective one that it manages to filter spam almost perfectly without even knowing that's what it's doing.

在 Slashdot 那篇文章引起关注后，我又听说了 Bill Yerazunis 发起的 CRM114 [5] 项目。这个项目恰恰是我刚才所提设计原则的反面典型。它本质上只是个纯粹的文本分类器，但其效能之强令人惊叹——即便它完全不理解‘垃圾邮件’的概念，也能达成近乎完美的过滤效果。

---

Once I understood how CRM114 worked, it seemed inevitable that I would eventually have to move from filtering based on single words to an approach like this.  But first, I thought, I'll see how far I can get with single words.  And the answer is, surprisingly far.

在搞懂 CRM114 的原理后，我意识到从单词过滤转向这种机制几乎是迟早的事。不过当时我想，先看看单词过滤的潜力到底有多大。结果令我惊讶，这条路竟然能走得这么远。

---

Mostly I've been working on smarter tokenization.  On current spam, I've been able to achieve filtering rates that approach CRM114's.  These techniques are mostly orthogonal to Bill's; an optimal solution might incorporate both.

这段时间我把精力主要花在了优化分词（Tokenization）算法上。在应对当下的垃圾邮件时，我实现的过滤效果已经足以媲美 CRM114。由于我的思路与 Bill 的方法基本互不干扰（Orthogonal），各具优势，如果能将两者合二为一，或许才是最理想的方案。

---

``A Plan for Spam'' uses a very simple definition of a token.  Letters, digits, dashes, apostrophes, and dollar signs are constituent characters, and everything else is a token separator.  I also ignored case.

在《垃圾邮件处理方案》（A Plan for Spam）中，我对“特征词”（token）的定义极其简单。只要是字母、数字、横线、撇号或美元符号，都被视作词的一部分，除此之外的所有字符则统统作为分隔符。另外，在处理时我也没去纠结字母的大小写。

---

Now I have a more complicated definition of a token: Case is preserved. Exclamation points are constituent characters. Periods and commas are constituents if they occur between two digits.  This lets me get ip addresses and prices intact.

关于 Token 的定义，我现在的做法稍微复杂了一些：首先要保留大小写；其次，感叹号也被视作有效的组成字符；至于句号和逗号，只要它们出现在数字中间，就会被视为词元的一部分。这样一来，我便能完整地提取出 IP 地址和价格信息了。

---

A price range like $20-25 yields two tokens, $20 and $25. Tokens that occur within the To, From, Subject, and Return-Path lines, or within urls, get marked accordingly.  E.g. ``foo'' in the Subject line becomes ``Subject*foo''.  (The asterisk could be any character you don't allow as a constituent.) Such measures increase the filter's vocabulary, which makes it more discriminating.  For example, in the current filter, ``free'' in the Subject line has a spam probability of 98%, whereas the same token in the body has a spam probability of only 65%.

比如 $20-25 这样的价格区间，会被拆解为 $20 和 $25 两个标记（Token）。如果标记出现在 To、From、Subject、Return-Path 等邮件头或 URL 中，程序会给它们加上特定前缀。好比主题行里的 “foo” 会被改写成 “Subject*foo”（这里的星号可以是任何非常规字符）。这种处理方式有效扩充了过滤器的词汇库，让它分类时更敏锐。以目前的模型为例，出现在主题行里的 “free” 判定为垃圾邮件的概率高达 98%，而同样一个词如果落在正文里，概率就降到了 65%。

---

Here are some of the current probabilities [6]: Subject*FREE      0.9999 free!!            0.9999 To*free           0.9998 Subject*free      0.9782 free!             0.9199 Free              0.9198 Url*free          0.9091 FREE              0.8747 From*free         0.7636 free              0.6546 In the Plan for Spam filter, all these tokens would have had the same probability, .7602.  That filter recognized about 23,000 tokens.  The current one recognizes about 187,000.

来看看目前的一些概率分布 [6]：比如邮件主题包含大写“FREE”的概率高达 0.9999，带两个感叹号的“free!!”也是 0.9999，而普通小写的“free”则只有 0.6546。
回看我最初在《垃圾邮件处理计划》（Plan for Spam）里设计的过滤器，这些不同形式的词例（tokens）都会被一通百通地归为 0.7602 这一个概率值。那时候的过滤器只能识别约 2.3 万个词例，而现在的系统已经能精细辨别出 18.7 万个了。

---

The disadvantage of having a larger universe of tokens is that there is more chance of misses. Spreading your corpus out over more tokens has the same effect as making it smaller. If you consider exclamation points as constituents, for example, then you could end up not having a spam probability for free with seven exclamation points, even though you know that free with just two exclamation points has a probability of 99.99%.

扩大词元（tokens）库规模并非没有代价，最直接的弊端就是会增加“未命中”的概率。将语料库分散到过多词元中，实际上变相削减了数据的密度。举个例子，如果你把感叹号也当作独立的特征，那么当你遇到带有七个感叹号的“free”时，系统可能无法判断它是垃圾邮件，即便你心里清楚，哪怕只有两个感叹号，其垃圾邮件的概率就已经高达 99.99% 了。

---

One solution to this is what I call degeneration.  If you can't find an exact match for a token, treat it as if it were a less specific version.  I consider terminal exclamation points, uppercase letters, and occurring in one of the five marked contexts as making a token more specific.

为了应对这种情况，我提出了一个名为“退化”（degeneration）的方案。简单来说，如果你无法为某个 token 找到精确匹配，不妨将其降级，视作一个更泛化的版本。在我的逻辑里，末尾带有感叹号、首字母大写，或是处于那五个特定语境（marked contexts）中，都会增加一个 token 的特异性，使其变得更加具体。

---

For example, if I don't find a probability for ``Subject*free!'', I look for probabilities for ``Subject*free'', ``free!'', and ``free'', and take whichever one is farthest from .5. Here are the alternatives [7] considered if the filter sees ``FREE!!!'' in the Subject line and doesn't have a probability for it.

举个例子，如果我没能查到“Subject*free!”的概率，就会转而检索“Subject*free”、“free!”以及“free”的概率，并取其中最偏离 0.5 中性值的那个。若是过滤器在邮件主题（Subject）中撞见了“FREE!!!”却查无概率，以下便是它会参考的几种替代方案 [7]。

---

Subject*Free!!! Subject*free!!! Subject*FREE! Subject*Free! Subject*free! Subject*FREE Subject*Free Subject*free FREE!!! Free!!! free!!! FREE! Free! free! FREE Free free If you do this, be sure to consider versions with initial caps as well as all uppercase and all lowercase.  Spams tend to have more sentences in imperative mood, and in those the first word is a verb.  So verbs with initial caps have higher spam probabilities than they would in all lowercase.  In my filter, the spam probability of ``Act'' is 98% and for ``act'' only 62%.

Subject*Free!!! Subject*free!!! Subject*FREE! Subject*Free! Subject*free! Subject*FREE Subject*Free Subject*free FREE!!! Free!!! free!!! FREE! Free! free! FREE Free free 在处理这些词时，你必须兼顾首字母大写、全大写和全小写等多种形态。
垃圾邮件通常偏爱使用祈使语气（Imperative mood），这意味着句首往往是一个动作动词。因此，首字母大写的动词触发垃圾邮件过滤的概率，要远高于它们以全小写形式出现时。
以我的过滤器为例，“Act”被判定为垃圾邮件的概率高达 98%，而换成小写的“act”则降到了 62%。

---

If you increase your filter's vocabulary, you can end up counting the same word multiple times, according to your old definition of ``same''. Logically, they're not the same token anymore.  But if this still bothers you, let me add from experience that the words you seem to be counting multiple times tend to be exactly the ones you'd want to.

当你扩充过滤器的词汇表（Vocabulary）时，按照旧有的定义，你可能会觉得自己在重复统计同一个词。虽然在逻辑层面，它们已经演变成了不同的 Token（标记），但如果你对此仍心存芥蒂，我想以经验之谈宽慰你：那些看似被反复计入的词，往往正是你最需要捕捉的关键信息。

---

Another effect of a larger vocabulary is that when you look at an incoming mail you find more interesting tokens, meaning those with probabilities far from .5.  I use the 15 most interesting to decide if mail is spam.

扩充词库后的另一个变化是，当你在审视新邮件时，会捕捉到更多“有戏”的特征词（tokens）——即那些概率值显著偏离 0.5 的词。我通常挑选其中最具代表性的 15 个词，来最终判定这是否为一封垃圾邮件。

---

But you can run into a problem when you use a fixed number like this.  If you find a lot of maximally interesting tokens, the result can end up being decided by whatever random factor determines the ordering of equally interesting tokens.

不过，设定这样一个固定数值往往会带来隐患。一旦筛选出大量“趣味度”满格的 token，谁能最终胜出，恐怕就全看后台排序时那点随机运气的安排了。

---

One way to deal with this is to treat some as more interesting than others. For example, the token ``dalco'' occurs 3 times in my spam corpus and never in my legitimate corpus.  The token ``Url*optmails'' (meaning ``optmails'' within a url) occurs 1223 times.

应对这一问题的一个思路是，赋予不同特征不同的权重——即认为某些词比其他词更具有研究价值。以我的语料库为例，“dalco”这个词（token）在垃圾邮件中仅出现了 3 次，而在正常邮件中从未露面；相比之下，出现在 URL 中的“optmails”特征（即 Url*optmails）则频繁出现了 1223 次。

---

And yet, as I used to calculate probabilities for tokens, both would have the same spam probability, the threshold of .99. That doesn't feel right.  There are theoretical arguments for giving these two tokens substantially different probabilities (Pantel and Lin do), but I haven't tried that yet.

可话又说回来，按照我以前计算 Token 概率的方式，这两者的垃圾邮件概率都会触顶达到 0.99。这直觉上就不太对劲。虽然从理论上讲，完全有理由给这两个 Token 设定截然不同的概率值（Pantel 和 Lin 确实是这么处理的），但我目前还没往那个方向尝试。

---

It does seem at least that if we find more than 15 tokens that only occur in one corpus or the other, we ought to give priority to the ones that occur a lot.  So now there are two threshold values.  For tokens that occur only in the spam corpus, the probability is .9999 if they occur more than 10 times and .9998 otherwise.  Ditto at the other end of the scale for tokens found only in the legitimate corpus.

直观上看，如果仅在单一语料库中出现的 token 超过 15 个，我们理应更看重那些高频词。为此，我设定了两个阈值：对于只在 spam corpus 中露脸的 token，若出现次数超过 10 次，其概率定为 .9999，反之则为 .9998。至于另一端的 legitimate corpus，逻辑也是一样。

---

I may later scale token probabilities substantially, but this tiny amount of scaling at least ensures that tokens get sorted the right way. Another possibility would be to consider not just 15 tokens, but all the tokens over a certain threshold of interestingness.  Steven Hauser does this in his statistical spam filter [8].

后续我可能会对 Token 概率进行大幅度的权重调整，但目前这点微调起码能保证它们的排序不出错。此外还有一种思路：与其只盯着那 15 个 Token，不如把所有达到“特征阈值”的 Token 全都纳入考量。Steven Hauser 在他那个统计学垃圾邮件过滤器（Statistical Spam Filter）[8] 里采用的就是这种方案。

---

If you use a threshold, make it very high, or spammers could spoof you by packing messages with more innocent words. Finally, what should one do about html?  I've tried the whole spectrum of options, from ignoring it to parsing it all.  Ignoring html is a bad idea, because it's full of useful spam signs.  But if you parse it all, your filter might degenerate into a mere html recognizer.  The most effective approach seems to be the middle course, to notice some tokens but not others.  I look at a, img, and font tags, and ignore the rest.  Links and images you should certainly look at, because they contain urls.

如果你打算设置判定阈值，记得把门槛拉得极高，否则发信者只要在邮件里塞满看似无害的词汇，就能轻松骗过系统。至于 HTML 该怎么处理？我曾试过两个极端，要么完全视而不见，要么逐行解析。事实证明，直接忽略 HTML 并不明智，因为它藏着太多识别垃圾邮件的关键线索；可若是照单全收，过滤器又会沦为一个平庸的 HTML 识别工具。目前看来，折中方案最奏效：只筛选特定的标记（Token）。我会盯着 a、img 和 font 标签，剩下的统统放过。尤其是链接和图片，它们包含的 URL（统一资源定位符）绝对是不容错过的关键情报。

---

I could probably be smarter about dealing with html, but I don't think it's worth putting a lot of time into this. Spams full of html are easy to filter.  The smarter spammers already avoid it.  So performance in the future should not depend much on how you deal with html.

在处理 HTML 方面，我或许能想出更精妙的对策，但我觉得没必要为此大费周章。那些满是 HTML 代码的垃圾邮件其实很好过滤，更老练的垃圾邮件发送者（Spammers）早已不再使用这种手段。因此，未来的过滤效能如何，很大程度上并不取决于你对 HTML 的处理方式。

---

Performance Between December 10 2002 and January 10 2003 I got about 1750 spams. Of these, 4 got through.  That's a filtering rate of about 99.75%. Two of the four spams I missed got through because they happened to use words that occur often in my legitimate email.

聊聊那段时间的表现：从 2002 年 12 月 10 日到次年 1 月 10 日，我总共收到了约 1750 封垃圾邮件（spam），其中仅有 4 封成了漏网之鱼。这意味着过滤率达到了 99.75% 左右。至于那几封没拦住的邮件，其中两封之所以能混过关，纯粹是因为它们巧合地用了一些常出现在我业务往来邮件里的词儿。

---

The third was one of those that exploit an insecure cgi script to send mail to third parties. They're hard to filter based just on the content because the headers are innocent and they're careful about the words they use.  Even so I can usually catch them.  This one squeaked by with a probability of .88, just under the threshold of .9.

第三种垃圾邮件利用了安全性欠佳的 cgi 脚本来向外代发邮件。这类邮件极难通过内容识别，因为它们的邮件头（headers）伪装得很体面，遣词造句也格外谨慎。即便如此，我通常还是能识破它们，但这封邮件却以 0.88 的判定概率侥幸漏网，刚好低于我设定的 0.9 过滤阈值。

---

Of course, looking at multiple token sequences would catch it easily.  ``Below is the result of your feedback form'' is an instant giveaway. The fourth spam was what I call a spam-of-the-future, because this is what I expect spam to evolve into: some completely neutral text followed by a url.  In this case it was was from someone saying they had finally finished their homepage and would I go look at it.  (The page was of course an ad for a porn site.) If the spammers are careful about the headers and use a fresh url, there is nothing in spam-of-the-future for filters to notice.  We can of course counter by sending a crawler to look at the page.  But that might not be necessary.

当然，如果盯着多个词项序列看，很容易就能识破这种伪装。像“以下是您的反馈表单结果”这种话，一露头就会露馅。至于第四封，我称之为“未来式垃圾邮件 (Spam-of-the-future)”，因为我觉得这就是垃圾邮件进化的终极形态：先整一段滴水不漏的中性文字，末尾再缀个 URL。这次的案例是有人发邮件说主页终于做好了，请我去踩踩（结果点开全是色情广告）。只要发信人把信头 (Headers) 伪装好，再换个没被拉黑的新链接，这种“未来式垃圾邮件”几乎能完美避开所有过滤器的雷达。我们当然可以派个爬虫 (Crawler) 顺藤摸瓜去抓取页面内容来反击，但或许还没到非得那样的地步。

---

The response rate for spam-of-the-future must be low, or everyone would be doing it. If it's low enough, it won't pay for spammers to send it, and we won't have to work too hard on filtering it. Now for the really shocking news: during that same one-month period I got three false positives.

这种“面向未来”的垃圾邮件（Spam），其转化率必然极低，否则人人都会趋之若鹜。只要转化率压得足够低，让这门生意入不敷出，我们也就无需在过滤系统上费心劳神了。接下来的消息才真正让人大跌眼镜：就在这短短一个月里，我竟然遇到了三个误报（False Positives）。

---

In a way it's a relief to get some false positives.  When I wrote ``A Plan for Spam'' I hadn't had any, and I didn't know what they'd be like.  Now that I've had a few, I'm relieved to find they're not as bad as I feared.

说实话，出现几例误报（false positives）反倒让我心里踏实了。写《反垃圾邮件计划》那会儿，我还没碰过这种情况，心里一直没底。现在亲身经历了几次，我才如释重负：原来误报并没有想象中那么可怕。

---

False positives yielded by statistical filters turn out to be mails that sound a lot like spam, and these tend to be the ones you would least mind missing [9]. Two of the false positives were newsletters from companies I've bought things from.  I never asked to receive them, so arguably they were spams, but I count them as false positives because I hadn't been deleting them as spams before.  The reason the filters caught them was that both companies in January switched to commercial email senders instead of sending the mails from their own servers, and both the headers and the bodies became much spammier.

统计过滤算法拦截掉的那些“误报”，其实读起来都挺像垃圾邮件的，就算真漏看了，你大概也不会觉得可惜 [9]。在我遇到的误报里，有两封是来自曾消费过的公司的订阅邮件（Newsletters）。虽说我从未主动订阅过，按理讲也算垃圾邮件，但既然以前我没随手删掉，就还是把它们归为误报。至于过滤器这次为何会盯上它们，是因为这两家公司在 1 月份都弃用了自有服务器，转而投奔商业代发服务，结果从邮件头（Headers）到正文内容，那股“垃圾味”都变得重了许多。

---

The third false positive was a bad one, though.  It was from someone in Egypt and written in all uppercase.  This was a direct result of making tokens case sensitive; the Plan for Spam filter wouldn't have caught it.

不过，第三个误报确实让人头疼。那是一封来自埃及的邮件，全篇大写。这正是将词元（tokens）设为区分大小写导致的直接后果；若是换作早先的《垃圾邮件处理方案》（Plan for Spam）过滤器，本不至于误拦这封信。

---

It's hard to say what the overall false positive rate is, because we're up in the noise, statistically. Anyone who has worked on filters (at least, effective filters) will be aware of this problem. With some emails it's hard to say whether they're spam or not, and these are the ones you end up looking at when you get filters really tight.  For example, so far the filter has caught two emails that were sent to my address because of a typo, and one sent to me in the belief that I was someone else.  Arguably, these are neither my spam nor my nonspam mail.

很难给出一个确切的总误报率，因为从统计学角度看，我们已经进入了“噪声区”。任何做过过滤器——我是指真正有效的过滤器——的人都懂这种困境。总有些邮件处于灰色地带，当你不断收紧过滤尺度，最后盯着看的往往就是这些模棱两可的东西。举个例子，目前我的过滤器拦截了三封信：两封是因为地址拼写错误误投的，一封是对方认错了人。说实话，你很难界定这些信到底算垃圾邮件（Spam）还是正常邮件（Nonspam）。

---

Another false positive was from a vice president at Virtumundo. I wrote to them pretending to be a customer, and since the reply came back through Virtumundo's mail servers it had the most incriminating headers imaginable.  Arguably this isn't a real false positive either, but a sort of Heisenberg uncertainty effect: I only got it because I was writing about spam filtering.

还有一次误报发生在 Virtumundo 的一位副总裁身上。当时我假扮成客户去信，结果对方通过自家的邮件服务器回信，那邮件头里的“疑点”简直多到离谱。不过说真的，这其实算不上真正的误报，更像是一种“海森堡不确定性效应”：要不是因为我正钻研垃圾邮件过滤这档子事，压根儿就不会撞上这封信。

---

Not counting these, I've had a total of five false positives so far, out of about 7740 legitimate emails, a rate of .06%. The other two were a notice that something I bought was back-ordered, and a party reminder from Evite.

除去这些个例，目前我在大约 7740 封正常邮件里只碰到了 5 次误报，误报率仅为 0.06%。其中有两封比较典型：一封是我买的东西缺货待补的通知，另一封则是 Evite 发来的派对提醒。

---

I don't think this number can be trusted, partly because the sample is so small, and partly because I think I can fix the filter not to catch some of these. False positives seem to me a different kind of error from false negatives.

我觉得这个数字不可尽信。一方面是样本量实在太小；另一方面，我有把握优化过滤器，减少不必要的拦截。毕竟在我眼里，‘错杀’与‘漏放’完全是两码事。

---

Filtering rate is a measure of performance.  False positives I consider more like bugs.  I approach improving the filtering rate as optimization, and decreasing false positives as debugging. So these five false positives are my bug list.  For example, the mail from Egypt got nailed because the uppercase text made it look to the filter like a Nigerian spam.

过滤率是衡量性能的关键指标，而我更倾向于把误报（False positives）看作是程序漏洞（Bugs）。在我看来，提升过滤率属于系统优化，而减少误报则更像是排错调试（Debugging）。所以，这五个误报案例就是我的待办漏洞清单。举个例子，那封来自埃及的邮件之所以被拦，是因为满篇的大写字母让过滤器把它误判成了典型的尼日利亚骗局。

---

This really is kind of a bug.  As with html, the email being all uppercase is really conceptually one feature, not one for each word.  I need to handle case in a more sophisticated way. So what to make of this .06%?  Not much, I think.  You could treat it as an upper bound, bearing in mind the small sample size.

这说到底确实是个缺陷。就像处理 HTML 一样，邮件地址全大写在逻辑上应当被视作一项整体属性，而非拆解到每个单词。我得找个更考究的办法来处理大小写问题。至于这 0.06% 的占比，该怎么看？我觉得不必过分解读。考虑到样本量有限，你大可以把它当作一个参考上限。

---

But at this stage it is more a measure of the bugs in my implementation than some intrinsic false positive rate of Bayesian filtering. Future What next?  Filtering is an optimization problem, and the key to optimization is profiling.  Don't try to guess where your code is slow, because you'll guess wrong.

不过在现阶段，与其说这是贝叶斯过滤（Bayesian filtering）固有的误报率，倒不如说是我代码实现得还不够完美。接下来的路该怎么走？过滤本质上是个优化问题，而优化的核心在于性能分析（profiling）。千万别凭直觉去瞎猜代码哪里慢，因为直觉往往会误导你。

---

Look at where your code is slow, and fix that.  In filtering, this translates to: look at the spams you miss, and figure out what you could have done to catch them. For example, spammers are now working aggressively to evade filters, and one of the things they're doing is breaking up and misspelling words to prevent filters from recognizing them.  But working on this is not my first priority, because I still have no trouble catching these spams [10].

找出代码中的性能瓶颈并解决它。在垃圾邮件过滤（Filtering）这件事上，这等同于：去盯着那些漏网之鱼，想办法把它们揪出来。比如现在的垃圾邮件发送者正变着法儿地躲避过滤，手段之一就是把单词拆散或故意拼错，好让过滤器认不出来。不过，我并没把这事儿排在最高优先级，因为即便他们耍这些花招，我也能毫不费力地识破这些邮件 [10]。

---

There are two kinds of spams I currently do have trouble with. One is the type that pretends to be an email from a woman inviting you to go chat with her or see her profile on a dating site.  These get through because they're the one type of sales pitch you can make without using sales talk.  They use the same vocabulary as ordinary email.

眼下有两类垃圾邮件（Spams）着实让我头疼。其中一种惯用伎俩是冒充女性发信，邀你私聊或是去交友网站看她的个人主页。这类邮件之所以能躲过过滤系统，是因为它们是极少数无需“卖力推销”就能达成目的的营销手段——字里行间用的全是普通邮件里的家常话。

---

The other kind of spams I have trouble filtering are those from companies in e.g. Bulgaria offering contract programming services.   These get through because I'm a programmer too, and the spams are full of the same words as my real mail.

还有一类垃圾邮件让我头疼不已，那是些来自保加利亚等地的外包开发公司。它们之所以能躲过过滤网，是因为我本人也是程序员，这些推销邮件里的措辞跟我平时的业务往来邮件简直如出一辙。

---

I'll probably focus on the personal ad type first.  I think if I look closer I'll be able to find statistical differences between these and my real mail.  The style of writing is certainly different, though it may take multiword filtering to catch that.

我打算先从交友广告类的邮件入手。直觉告诉我，只要深挖下去，就能从统计学特征上把它们和我的私人邮件区分开来。两者的笔触截然不同，虽然可能得动用多词过滤（multiword filtering）技术才能精准捕捉到这种微妙的风格差异。

---

Also, I notice they tend to repeat the url, and someone including a url in a legitimate mail wouldn't do that [11]. The outsourcing type are going to be hard to catch.  Even if you sent a crawler to the site, you wouldn't find a smoking statistical gun.

另外我发现，这些家伙总喜欢反复贴出 URL，而正常写邮件的人显然不会这么干 [11]。至于那些外包化的作案手段，抓捕难度极大，即便你派出爬虫（Crawler）去扫荡站点，也搜不到什么能一锤定音的统计学实锤。

---

Maybe the only answer is a central list of domains advertised in spams [12].  But there can't be that many of this type of mail.  If the only spams left were unsolicited offers of contract programming services from Bulgaria, we could all probably move on to working on something else.

或许终极方案是建立一个垃圾邮件推广域名的黑名单中央库 [12]。不过，这类邮件的数量终究有限。如果全世界的垃圾邮件最后只剩下保加利亚程序员发来的外包推销，那我们大概就能心安理得地收工，去忙点更有意义的事了。

---

Will statistical filtering actually get us to that point? I don't know.  Right now, for me personally, spam is not a problem.  But spammers haven't yet made a serious effort to spoof statistical filters.  What will happen when they do?

依靠统计过滤（statistical filtering）是否真能一劳永逸？我心里也没底。就现状而言，垃圾邮件对我个人尚未构成困扰，但这只是因为发件者们还没动真格去钻过滤器的空子。一旦双方真正开始博弈，局势又会如何演变？

---

I'm not optimistic about filters that work at the network level [13]. When there is a static obstacle worth getting past, spammers are pretty efficient at getting past it.  There is already a company called Assurance Systems that will run your mail through Spamassassin and tell you whether it will get filtered out.

对于在网络层面上设置过滤器，我并不乐观 [13]。只要存在一个值得攻克的静态障碍，垃圾邮件发送者总能高效地绕过它。市面上甚至已经出现了一家叫 Assurance Systems 的公司，专门帮你用 Spamassassin 测试邮件，提前预判是否会被系统拦截。

---

Network-level filters won't be completely useless. They may be enough to kill all the "opt-in" spam, meaning spam from companies like Virtumundo and Equalamail who claim that they're really running opt-in lists.

网络层级的过滤手段倒也不至于一无是处。它们或许足以挡掉那些所谓的“订阅制”垃圾邮件——也就是像 Virtumundo 和 Equalamail 这种公司发的，他们总标榜自己搞的是名正言顺的许可式邮件列表。

---

You can filter those based just on the headers, no matter what they say in the body.  But anyone willing to falsify headers or use open relays, presumably including most porn spammers, should be able to get some message past network-level filters if they want to.  (By no means the message they'd like to send though, which is something.) The kind of filters I'm optimistic about are ones that calculate probabilities based on each individual user's mail.

你可以完全避开正文内容，仅凭邮件头（headers）进行过滤。但说实话，只要对方肯在邮件头上弄虚作假，或者利用公开中继（open relays）转发——大多数色情垃圾邮件商显然深谙此道——总能钻过网络层过滤器的空子，把消息塞进你的收件箱。（虽然发出来的东西肯定大打折扣，但好歹是发进来了。）真正让我看好的，是那种能结合每个用户的历史邮件数据、动态计算垃圾概率的过滤机制。

---

These can be much more effective, not only in avoiding false positives, but in filtering too: for example, finding the recipient's email address base-64 encoded anywhere in a message is a very good spam indicator.

这些手段往往更加行之有效，在降低误报率的同时也让过滤更精准：举个例子，如果能在邮件任何角落翻出经过 base-64 编码的收件人地址，那这封信几乎可以实锤是垃圾邮件了。

---

But the real advantage of individual filters is that they'll all be different.  If everyone's filters have different probabilities, it will make the spammers' optimization loop, what programmers would call their edit-compile-test cycle, appallingly slow.

但个性化过滤器的真正杀手锏在于其多样性。如果每个人的过滤概率模型都各成一派，垃圾邮件发送者的优化闭环——也就是程序员常说的“编辑-编译-测试”（edit-compile-test）周期——就会陷入极度低效的泥潭，慢得令他们绝望。

---

Instead of just tweaking a spam till it gets through a copy of some filter they have on their desktop, they'll have to do a test mailing for each tweak.  It would be like programming in a language without an interactive toplevel, and I wouldn't wish that on anyone.

以往他们只需在本地反复调试，直到垃圾邮件能骗过桌面上的过滤器，而现在每改动一点都得实打实地群发测试。这种感觉就像是在用一种没有交互式环境（REPL）的语言写代码，那种折磨我可不希望任何人体验到。

---

[1]
Paul Graham.  ``A Plan for Spam.'' August 2002. http://paulgraham.com/spam.html. Probabilities in this algorithm are calculated using a degenerate case of Bayes' Rule.  There are two simplifying assumptions: that the probabilities of features (i.e. words) are independent, and that we know nothing about the prior probability of an email being spam.

保罗·格雷厄姆（Paul Graham）在 2002 年 8 月发表了《垃圾邮件过滤方案》（A Plan for Spam）。该算法利用贝叶斯定理（Bayes' Rule）的一种特例来计算概率，并基于两个简化假设：一是各项特征（即词汇）的出现概率相互独立；二是预先并不了解一封邮件成为垃圾邮件的先验概率（Prior Probability）。

---

The first assumption is widespread in text classification. Algorithms that use it are called ``naive Bayesian.'' The second assumption I made because the proportion of spam in my incoming mail fluctuated so much from day to day (indeed, from hour to hour) that the overall prior ratio seemed worthless as a predictor.  If you assume that P(spam) and P(nonspam) are both .5, they cancel out and you can remove them from the formula.

第一个假设在文本分类领域司空见惯，基于此的算法便是大名鼎鼎的“朴素贝叶斯（naive Bayesian）”。至于第二个假设，则源于我的亲身观察：收件箱里垃圾邮件的占比波动极剧，几乎每小时都在变，导致全局的先验概率（prior ratio）作为预测指标基本失去了参考意义。如果你假定 P(spam) 和 P(nonspam) 概率各占一半，它们在公式里就会相互抵消，处理起来也就简单多了。

---

If you were doing Bayesian filtering in a situation where the ratio of spam to nonspam was consistently very high or (especially) very low, you could probably improve filter performance by incorporating prior probabilities.  To do this right you'd have to track ratios by time of day, because spam and legitimate mail volume both have distinct daily patterns.

在处理贝叶斯过滤（Bayesian filtering）时，如果垃圾邮件与正常邮件的比例长期处于极高或极低的失衡状态，引入先验概率（prior probabilities）往往能让过滤效果更上一层楼。不过，要真正用好这一招，你得按时段来监控比例变化，毕竟垃圾邮件和正经邮件的发送量在一天之中都有着各自鲜明的起伏规律。

---

[2]
Patrick Pantel and Dekang Lin. ``SpamCop-- A Spam Classification & Organization Program.''  Proceedings of AAAI-98 Workshop on Learning for Text Categorization.

Patrick Pantel 与林德康（Dekang Lin）共同发表了《SpamCop：一款邮件过滤与自动化整理程序》，收录于 AAAI-98 文本分类机器学习研讨会论文集。

---

[3]
Mehran Sahami, Susan Dumais, David Heckerman and Eric Horvitz. ``A Bayesian Approach to Filtering Junk E-Mail.'' Proceedings of AAAI-98 Workshop on Learning for Text Categorization. [4] At the time I had zero false positives out of about 4,000 legitimate emails.  If the next legitimate email was a false positive, this would give us .03%.  These false positive rates are untrustworthy, as I explain later. I quote a number here only to emphasize that whatever the false positive rate is, it is less than 1.16%.

[3] Mehran Sahami、Susan Dumais、David Heckerman 以及 Eric Horvitz，“过滤垃圾邮件的贝叶斯方法 (A Bayesian Approach to Filtering Junk E-Mail)”，选自 AAAI-98 文本分类学习研讨会论文集。
[4] 那会儿我处理了约 4,000 封正常邮件，还没出过一次误报（false positive）。就算下一封不巧被误判了，误报率也才 0.03%。当然，就像我后面会聊到的，这些误报率其实并不完全靠谱。我之所以列出这个数字，只是想强调一点：无论实际误报率是多少，它肯定都低过 1.16%。

---

[5] Bill Yerazunis. ``Sparse Binary Polynomial Hash Message Filtering and The CRM114 Discriminator.''  Proceedings of 2003 Spam Conference. [6] In ``A Plan for Spam'' I used thresholds of .99 and .01. It seems justifiable to use thresholds proportionate to the size of the corpora.  Since I now have on the order of 10,000 of each type of mail, I use .9999 and .0001.

[5] Bill Yerazunis，《稀疏二项式哈希消息过滤与 CRM114 判别器》，2003 年垃圾邮件会议论文集。[6] 在《垃圾邮件处理方案》（A Plan for Spam）里，我最初设定的阈值是 0.99 和 0.01。不过，根据样本库的规模来等比例调整阈值显然更合理。既然现在我手头两类邮件的样本量都达到了万级，我便将阈值相应调整到了 0.9999 和 0.0001。

---

[7] There is a flaw here I should probably fix.  Currently, when ``Subject*foo'' degenerates to just ``foo'', what that means is you're getting the stats for occurrences of ``foo'' in the body or header lines other than those I mark.

[7] 这里有个小瑕疵，我晚点得修一下。目前的逻辑是，当“Subject*foo”简化为单一的“foo”时，系统统计的其实是该关键词在正文或（除我标记项之外的）邮件头（Header）中的出现频率。

---

What I should do is keep track of statistics for ``foo'' overall as well as specific versions, and degenerate from ``Subject*foo'' not to ``foo'' but to ``Anywhere*foo''.  Ditto for case: I should degenerate from uppercase to any-case, not lowercase.

我其实该通盘考虑，既记录“foo”的整体统计信息，也兼顾各个特定版本。当匹配规则降级（degenerate）时，不应直接从“Subject*foo”简化为“foo”，而应转为“Anywhere*foo”。处理大小写时也应遵循这一逻辑：从大写退化到“不限大小写（any-case）”，而非简单地转为小写。

---

It would probably be a win to do this with prices too, e.g. to degenerate from ``$129.99'' to ``$--9.99'', ``$--.99'', and ``$--''. You could also degenerate from words to their stems, but this would probably only improve filtering rates early on when you had small corpora.

价格处理上或许也能如法炮制：比如将“$129.99”逐步简化（degenerate）为“$--9.99”、“$--.99”甚至“$--”。同样，你也可以尝试将单词还原为词干（stems），不过这种做法通常只在语料库（corpora）规模较小的初期阶段，对提升过滤效率才有比较明显的作用。

---

[8] Steven Hauser.  ``Statistical Spam Filter Works for Me.'' http://www.sofbot.com. [9] False positives are not all equal, and we should remember this when comparing techniques for stopping spam. Whereas many of the false positives caused by filters will be near-spams that you wouldn't mind missing, false positives caused by blacklists, for example, will be just mail from people who chose the wrong ISP.  In both cases you catch mail that's near spam, but for blacklists nearness is physical, and for filters it's textual.

[8] Steven Hauser，“统计垃圾邮件过滤器对我挺管用”，详见 http://www.sofbot.com。[9] 并非所有的“误报”（False positives）性质都一样，在对比各种反垃圾邮件技术时，我们得记牢这一点。过滤器拦截掉的误报，大多是些就算丢了你也不心疼的准垃圾邮件；相比之下，黑名单（Blacklists）造成的误报就没那么走运了，那可能只是因为对方选错了 ISP（互联网服务提供商）。虽说两者拦截的都是“疑似”垃圾邮件，但黑名单判定的依据是物理路径上的关联，而过滤器则是基于文本内容的相似。

---

[10] If spammers get good enough at obscuring tokens for this to be a problem, we can respond by simply removing whitespace, periods, commas, etc.  and using a dictionary to pick the words out of the resulting sequence.

若垃圾邮件发送者通过混淆特征词（tokens）让过滤变得棘手，我们大可见招拆招：直接抹掉空格和标点符号，再利用词典从连成一片的字符中精准抓取关键词。

---

And of course finding words this way that weren't visible in the original text would in itself be evidence of spam. Picking out the words won't be trivial.  It will require more than just reconstructing word boundaries; spammers both add (``xHot nPorn cSite'') and omit (``P#rn'') letters.

显而易见，如果能顺藤摸瓜揪出这些隐藏在原文背后的“隐形词”，本身就是撞破垃圾邮件（Spam）的铁证。不过，想把这些词剔出来可没那么简单，绝非重新划分词语边界就能搞定；毕竟发垃圾邮件的人精明得很，他们既会画蛇添足（如“xHot nPorn cSite”），也懂偷梁换柱（如“P#rn”）。

---

Vision research may be useful here, since human vision is the limit that such tricks will approach.

视觉研究或许能为我们指点迷津，毕竟这些技术手段无论如何演进，其终极边界终究是人类的视觉极限。

---

[11]
In general, spams are more repetitive than regular email. They want to pound that message home.  I currently don't allow duplicates in the top 15 tokens, because you could get a false positive if the sender happens to use some bad word multiple times. (In my current filter, ``dick'' has a spam probabilty of .9999, but it's also a name.) It seems we should at least notice duplication though, so I may try allowing up to two of each token, as Brian Burton does in SpamProbe.

总的来说，垃圾邮件往往比普通邮件更啰嗦，它们恨不得把信息直接钉进你的脑子里。目前，我在权值最高的 15 个标记（tokens）中剔除了重复项，以防发件人无意间多次使用了某个“敏感词”而导致误判。（比如在我现在的过滤器里，“dick”一词的垃圾邮件概率高达 0.9999，可它偏偏也是个常用人名。）但话又说回来，重复本身确实是个值得留意的特征，所以我打算效仿 Brian Burton 在 SpamProbe 里的做法，尝试允许每个标记最多出现两次。

---

[12]  This is what approaches like Brightmail's will degenerate into once spammers are pushed into using mad-lib techniques to generate everything else in the message.

一旦垃圾邮件发送者被迫采用“填字游戏”式的 mad-lib 技术来伪造邮件的所有细节，像 Brightmail 这类防御手段最终都将沦落到这种地步。

---

[13]
It's sometimes argued that we should be working on filtering at the network level, because it is more efficient.  What people usually mean when they say this is: we currently filter at the network level, and we don't want to start over from scratch.

常有人主张，在网络层面（network level）进行过滤会更高效。但这种说法背后通常隐藏着另一层意思：既然我们现有的过滤机制就是基于网络的，那谁也不想推倒重来，从零开始。

---

But you can't dictate the problem to fit your solution. Historically, scarce-resource arguments have been the losing side in debates about software design. People only tend to use them to justify choices (inaction in particular) made for other reasons.

你不能为了迁就手头的方案而去硬套问题。在软件设计的历史长河中，拿“资源匮乏”说事儿的人通常都输了。这种论调往往只是个幌子，被用来给那些因其他初衷而做的决定——尤其是那些不作为的时刻——找个体面的借口。

---

Thanks to Sarah Harlin, Trevor Blackwell, and Dan Giffin for reading drafts of this paper, and to Dan again for most of the infrastructure that this filter runs on. Related: A Plan for Spam Plan for Spam FAQ 2003 Spam Conference Proceedings Japanese Translation Chinese Translation Test of These Suggestions

由衷感谢 Sarah Harlin、Trevor Blackwell 和 Dan Giffin 对本文草案的悉心审阅。还要特别感谢 Dan，正是他搭建的底层设施支撑起了这套过滤系统的运行。
相关资料：垃圾邮件治理计划 (A Plan for Spam)、该计划的常见问题解答、2003 年垃圾邮件会议论文集、日文译本、中文译本，以及针对上述建议的实测报告。

---
