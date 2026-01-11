---
title: "A Plan for Spam"
title_zh: "垃圾邮件处理计划"
slug: spam
date: ""
url: https://www.paulgraham.com/spam.html
---

# A Plan for Spam
## 垃圾邮件处理计划

Like to build things? Try Hacker News .

热衷于亲手创造点什么？去 Hacker News 看看吧。

---

(This article describes the spam-filtering techniques used in the spamproof web-based mail reader we built to exercise Arc . An improved algorithm is described in Better Bayesian Filtering .) I think it's possible to stop spam, and that content-based filters are the way to do it.

(本文介绍了我们在开发 Arc 语言时，为了练手而搭建的网页版防垃圾邮件阅读器所采用的过滤技术。在《Better Bayesian Filtering》一文中，我进一步描述了改进后的算法。) 我坚信垃圾邮件是可以被终结的，而基于内容的过滤技术 (Content-based filters) 正是破局的关键。

---

The Achilles heel of the spammers is their message. They can circumvent any other barrier you set up.  They have so far, at least.  But they have to deliver their message, whatever it is.  If we can write software that recognizes their messages, there is no way they can get around that.

垃圾邮件发送者的死穴（Achilles heel）其实就在于内容本身。无论你设下怎样的重重关卡，他们总能找到漏洞钻过去——至少目前看来确实如此。但无论耍什么花招，他们最终都必须把那段信息送到你面前。只要我们能写出精准识别这些内容的软件，他们就彻底无所遁形了。

---

_ _ _ To the recipient, spam is easily recognizable.  If you hired someone to read your mail and discard the spam, they would have little trouble doing it.  How much do we have to do, short of AI, to automate this process?

站在收件人的角度，识别垃圾邮件简直易如反掌。如果你雇个助手专门负责拆信并剔除垃圾邮件，对方处理起来肯定毫不费力。那么问题来了，如果不动用人工智能（AI），我们要做到什么程度才能让这个筛选过程实现自动化？

---

I think we will be able to solve the problem with fairly simple algorithms.  In fact, I've found that you can filter present-day spam acceptably well using nothing more than a Bayesian combination of the spam probabilities of individual words.  Using a slightly tweaked (as described below) Bayesian filter, we now miss less than 5 per 1000 spams, with 0 false positives.

我觉得解决这个问题其实不需要大费周章，简单的算法就能奏效。事实上我发现，仅仅通过计算单个词汇出现概率的贝叶斯（Bayesian）组合，就能相当出色地拦截当下的垃圾邮件。在对这种过滤器进行微调后（详见下文），我们目前的垃圾邮件漏拦截率已降至千分之五以下，而且从未发生过误判。

---

The statistical approach is not usually the first one people try when they write spam filters.  Most hackers' first instinct is to try to write software that recognizes individual properties of spam.  You look at spams and you think, the gall of these guys to try sending me mail that begins "Dear Friend" or has a subject line that's all uppercase and ends in eight exclamation points.  I can filter out that stuff with about one line of code.

在开发垃圾邮件过滤器（Spam Filter）时，统计学方法往往不是人们的首选。大多数黑客的本能反应是去写一套程序，用来识别垃圾邮件的种种特征。盯着那些邮件，你可能会心生愤慨：这帮家伙居然敢给我发“亲爱的朋友”这种开头的信，或者把主题全写成大写字母，末尾还得缀上八个感叹号。你心想，这种货色我写一行代码就能把它打发掉。

---

And so you do, and in the beginning it works.  A few simple rules will take a big bite out of your incoming spam.  Merely looking for the word "click" will catch 79.7% of the emails in my spam corpus, with only 1.2% false positives.

你上手一试，起初还真挺灵。只需几条简单的规则，就能把汹涌而来的垃圾邮件拦下大半。比如，仅仅盯住“click”（点击）这一个词，就能揪出我样本库里近八成的垃圾邮件，而误报率（false positives）不过 1.2%。

---

I spent about six months writing software that looked for individual spam features before I tried the statistical approach.  What I found was that recognizing that last few percent of spams got very hard, and that as I made the filters stricter I got more false positives.

在转向统计学方法前，我曾埋头写了半年代码，试图通过捕捉单一特征来过滤垃圾邮件。但我发现，想要揪出最后剩下那几个百分点的“漏网之鱼”极其困难；而且一旦我收紧过滤规则，误伤（False Positives）正常邮件的情况也就接踵而至。

---

False positives are innocent emails that get mistakenly identified as spams. For most users, missing legitimate email is an order of magnitude worse than receiving spam, so a filter that yields false positives is like an acne cure that carries a risk of death to the patient.

所谓“误报”（False positives），就是那些被误判为垃圾邮件的正常邮件。对多数人而言，漏掉重要邮件的代价远比收到几封垃圾邮件要惨重得多。因此，一个会产生误报的过滤器，简直就像是为了治愈青春痘却可能让患者丢掉性命的药方，得不偿失。

---

The more spam a user gets, the less likely he'll be to notice one innocent mail sitting in his spam folder.  And strangely enough, the better your spam filters get, the more dangerous false positives become, because when the filters are really good, users will be more likely to ignore everything they catch.

当一个人深陷垃圾邮件的泥潭，就很难再留意到那些被误伤的正常邮件。甚至可以说，垃圾邮件过滤器（Spam Filters）做得越完美，误报（False Positives）带来的隐患反而越大——因为系统表现得太稳健，用户往往会放松警惕，对拦截文件夹里的东西连看都不看一眼。

---

I don't know why I avoided trying the statistical approach for so long.  I think it was because I got addicted to trying to identify spam features myself, as if I were playing some kind of competitive game with the spammers.  (Nonhackers don't often realize this, but most hackers are very competitive.) When I did try statistical analysis, I found immediately that it was much cleverer than I had been.

我不知道自己当初为何迟迟不愿尝试统计学方法。回想起来，大概是我太痴迷于亲手拆解垃圾邮件的特征了，就好像在跟那些发垃圾邮件的人玩一场博弈游戏。（外行往往察觉不到，其实大多数黑客（Hackers）的好胜心都极强。）可当我真正开始运用统计分析时，才瞬间意识到，这种算法远比我那点小聪明要高明得多。

---

It discovered, of course, that terms like "virtumundo" and "teens" were good indicators of spam.  But it also discovered that "per" and "FL" and "ff0000" are good indicators of spam.  In fact, "ff0000" (html for bright red) turns out to be as good an indicator of spam as any pornographic term.

不出所料，系统识别出 'virtumundo' 和 'teens' 这类词汇是典型的垃圾邮件特征。但有趣的是，它发现 'per'、'FL' 乃至代码 'ff0000' 同样是可靠的信号。事实上，代表鲜红色的 HTML 代码 'ff0000'，其作为垃圾邮件判定依据的有效性，竟然丝毫不亚于那些露骨的色情词汇。

---

_ _ _ Here's a sketch of how I do statistical filtering.  I start with one corpus of spam and one of nonspam mail.  At the moment each one has about 4000 messages in it.  I scan the entire text, including headers and embedded html and javascript, of each message in each corpus.

我大致勾勒一下自己做统计学过滤（statistical filtering）的思路。首先，我准备了两份邮件语料库（corpus），一份是垃圾邮件，另一份是正常邮件，目前规模各在 4000 封左右。我会对库中每封邮件的全部文本进行全扫描，连同邮件头（headers）以及内嵌的 HTML 和 JavaScript 也不放过。

---

I currently consider alphanumeric characters, dashes, apostrophes, and dollar signs to be part of tokens, and everything else to be a token separator.  (There is probably room for improvement here.)  I ignore tokens that are all digits, and I also ignore html comments, not even considering them as token separators.

目前，我把字母数字、连字符（dashes）、撇号和美元符号都归为 Token 的组成部分，其余字符则一律视作分隔符（这里大概还有优化空间）。此外，我会过滤掉纯数字的 Token，并直接无视 HTML 注释，甚至不会将其当作分隔符来处理。

---

I count the number of times each token (ignoring case, currently) occurs in each corpus.  At this stage I end up with two large hash tables, one for each corpus, mapping tokens to number of occurrences.

我会统计每个 token 在各自语料库（corpus）中出现的频率（目前先不区分大小写）。进行到这一步时，我手头会有两个巨大的哈希表（hash tables），它们分别记录了两个语料库中每个 token 与其出现次数的映射关系。

---

Next I create a third hash table, this time mapping each token to the probability that an email containing it is a spam, which I calculate as follows [1]: (let ((g (* 2 (or (gethash word good) 0))) (b (or (gethash word bad) 0))) (unless (< (+ g b) 5) (max .01 (min .99 (float (/ (min 1 (/ b nbad)) (+ (min 1 (/ g ngood)) (min 1 (/ b nbad))))))))) where word is the token whose probability we're calculating, good and bad are the hash tables I created in the first step, and ngood and nbad are the number of nonspam and spam messages respectively.

随后，我构建了第三张哈希表（hash table），用来记录每个单词（token）与“垃圾邮件概率”的映射关系。具体的计算逻辑如下：(let ((g (* 2 (or (gethash word good) 0))) (b (or (gethash word bad) 0))) (unless (< (+ g b) 5) (max .01 (min .99 (float (/ (min 1 (/ b nbad)) (+ (min 1 (/ g ngood)) (min 1 (/ b nbad)))))))))。在这段代码中，word 代表当前处理的单词，good 和 bad 是此前统计出的词频哈希表，而 ngood 与 nbad 则分别对应正常邮件与垃圾邮件的总数。

---

I explained this as code to show a couple of important details. I want to bias the probabilities slightly to avoid false positives, and by trial and error I've found that a good way to do it is to double all the numbers in good .

我之所以用代码来演示，是为了带出几个关键细节。为了降低误报率（false positives），我需要对概率分布做一点微调；而在反复试错后我发现，最奏效的办法就是直接把 good 列表里的数值全部翻倍。

---

This helps to distinguish between words that occasionally do occur in legitimate email and words that almost never do. I only consider words that occur more than five times in total (actually, because of the doubling, occurring three times in nonspam mail would be enough).  And then there is the question of what probability to assign to words that occur in one corpus but not the other.  Again by trial and error I chose .01 and .99.  There may be room for tuning here, but as the corpus grows such tuning will happen automatically anyway.

通过这种方式，我们能更有效地甄别词语——哪些是偶尔在正常邮件里露个脸的，哪些则是几乎绝迹的。在筛选时，我设定了一个门槛：总词频必须超过五次（由于计数权重的翻倍，实际上在非垃圾邮件中出现三次就达标了）。此外，还有一个棘手的问题：如果一个词只在其中一个语料库（corpus）中现身，该给它设定多大的概率？经过反复尝试，我将数值定在了 .01 和 .99。虽然这里的参数仍有调优空间，但随着语料库规模的不断扩大，系统自然会完成自我进化。

---

The especially observant will notice that while I consider each corpus to be a single long stream of text for purposes of counting occurrences, I use the number of emails in each, rather than their combined length, as the divisor in calculating spam probabilities.  This adds another slight bias to protect against false positives.

细心的读者可能会发现，尽管在统计词频时我将语料库（corpus）视为一整串文本流，但在计算垃圾邮件概率时，我选择用邮件封数而非总字数作为除数。这种处理方式其实引入了一点微小的偏差，目的是为了进一步降低误报（false positives）的风险。

---

When new mail arrives, it is scanned into tokens, and the most interesting fifteen tokens, where interesting is measured by how far their spam probability is from a neutral .5, are used to calculate the probability that the mail is spam.  If probs is a list of the fifteen individual probabilities, you calculate the combined probability thus: (let ((prod (apply #'* probs))) (/ prod (+ prod (apply #'* (mapcar #'(lambda (x) (- 1 x)) probs))))) One question that arises in practice is what probability to assign to a word you've never seen, i.e. one that doesn't occur in the hash table of word probabilities.  I've found, again by trial and error, that .4 is a good number to use.  If you've never seen a word before, it is probably fairly innocent; spam words tend to be all too familiar.

每当新邮件进站，程序会先将其拆解为一个个词元（tokens）。我们会从中挑出 15 个最“有料”的词元来判定整封邮件的性质——所谓“有料”，是指该词元的垃圾邮件概率与 0.5 的中性值偏差最大。若用 probs 代表这 15 个独立概率构成的列表，综合概率的计算公式如下：(let ((prod (apply #'* probs))) (/ prod (+ prod (apply #'* (mapcar #'(lambda (x) (- 1 x)) probs)))))。在实际操作中，如何处理那些从未在概率哈希表（hash table）中露过面的生僻词？通过反复摸索，我发现给它们设定 0.4 的初始概率效果最好。道理很简单：如果你从没见过某个词，它通常是清白无辜的；反倒是那些垃圾邮件里的词儿，个个都显得贼眉鼠眼，让人眼熟得很。

---

There are examples of this algorithm being applied to actual emails in an appendix at the end. I treat mail as spam if the algorithm above gives it a probability of more than .9 of being spam.  But in practice it would not matter much where I put this threshold, because few probabilities end up in the middle of the range.

文末附录里有一些将该算法用于实战邮件的案例。通常我会以 0.9 为界，概率超过它就判定为垃圾邮件（spam）。不过在实际操作中，这个阈值（threshold）定在多少其实无关紧要，因为计算出的概率极少会落在中间地带，结果往往是非黑即白的。

---

_ _ _ One great advantage of the statistical approach is that you don't have to read so many spams.  Over the past six months, I've read literally thousands of spams, and it is really kind of demoralizing.  Norbert Wiener said if you compete with slaves you become a slave, and there is something similarly degrading about competing with spammers.   To recognize individual spam features you have to try to get into the mind of the spammer, and frankly I want to spend as little time inside the minds of spammers as possible.

采用统计学方法的一大好处，就是能让你免受阅读海量垃圾邮件之苦。过去半年里，我读了不下几千封垃圾邮件，那种感觉确实消磨意志。诺伯特·维纳（Norbert Wiener）曾言，与奴隶竞争，自己也会沦为奴隶；与垃圾邮件发送者周旋同样有种自降身段的挫败感。为了揪出垃圾邮件的特征，你不得不钻进这帮人的脑子里去揣摩其心思，而说实话，我一秒钟都不想在那种地方多待。

---

But the real advantage of the Bayesian approach, of course, is that you know what you're measuring.  Feature-recognizing filters like SpamAssassin assign a spam "score" to email.  The Bayesian approach assigns an actual probability.  The problem with a "score" is that no one knows what it means.  The user doesn't know what it means, but worse still, neither does the developer of the filter.  How many points should an email get for having the word "sex" in it?  A probability can of course be mistaken, but there is little ambiguity about what it means, or how evidence should be combined to calculate it.  Based on my corpus, "sex" indicates a .97 probability of the containing email being a spam, whereas "sexy" indicates .99 probability.

当然，贝叶斯方法（Bayesian approach）真正的杀手锏在于它让测量维度变得清晰透明。像 SpamAssassin 这种特征识别过滤器往往会给邮件打个“分”，但这种“分值”最大的弊端就是意义不明——不仅用户看得一头雾水，甚至连开发者自己也说不清楚。比如，邮件里出现“sex”到底该加几分？相比之下，概率虽然也可能存在偏差，但它的定义是明确的，如何整合证据进行推算也有一套严谨的逻辑。在我的语料库里，数据给出了直观的答案：出现“sex”意味着该邮件有 97% 的概率是垃圾邮件，而“sexy”的嫌疑则高达 99%。

---

And Bayes' Rule, equally unambiguous, says that an email containing both words would, in the (unlikely) absence of any other evidence, have a 99.97% chance of being a spam. Because it is measuring probabilities, the Bayesian approach considers all the evidence in the email, both good and bad.

贝叶斯法则（Bayes' Rule）给出的结论同样毫不含糊：即便在没有任何其他证据的极端情况下，一封同时出现这两个词的邮件，其属于垃圾邮件的概率也高达 99.97%。这种方法的精妙之处在于它对概率的权衡——它会事无巨细地审视邮件中的每一处细节，无论这些证据是增加了嫌疑，还是洗清了清白。

---

Words that occur disproportionately rarely in spam (like "though" or "tonight" or "apparently") contribute as much to decreasing the probability as bad words like "unsubscribe" and "opt-in" do to increasing it.  So an otherwise innocent email that happens to include the word "sex" is not going to get tagged as spam.

那些在垃圾邮件中罕见的正经词（比如“though”、“tonight”或“apparently”），在降低判定概率上的分量，其实丝毫不亚于“unsubscribe”或“opt-in”这类敏感词带来的增幅。所以，一封普通的邮件就算偶尔蹦出个“sex”字眼，也不至于因此就被打入冷宫。

---

Ideally, of course, the probabilities should be calculated individually for each user.  I get a lot of email containing the word "Lisp", and (so far) no spam that does.  So a word like that is effectively a kind of password for sending mail to me.  In my earlier spam-filtering software, the user could set up a list of such words and mail containing them would automatically get past the filters.  On my list I put words like "Lisp" and also my zipcode, so that (otherwise rather spammy-sounding) receipts from online orders would get through.  I thought I was being very clever, but I found that the Bayesian filter did the same thing for me, and moreover discovered of a lot of words I hadn't thought of.

最理想的情况，莫过于为每位用户量身定制概率模型。比如我常收到提及“Lisp”的邮件，而这类邮件目前还没混进过垃圾信息，于是这个词就像是发给我的“通关暗号”。早先写过滤软件时，我让用户手动维护一个白名单，列表里的关键词能让邮件直接放行。我当时把“Lisp”和邮编都加了进去，好让那些语感极像垃圾邮件的订单收据能顺利投递。我本以为这招挺高明，没成想贝叶斯（Bayesian）过滤器不仅自动学会了这套逻辑，甚至还帮我挖出了许多我从未察觉的特征词。

---

When I said at the start that our filters let through less than 5 spams per 1000 with 0 false positives, I'm talking about filtering my mail based on a corpus of my mail.  But these numbers are not misleading, because that is the approach I'm advocating: filter each user's mail based on the spam and nonspam mail he receives.  Essentially, each user should have two delete buttons, ordinary delete and delete-as-spam.

我在开头提到，我们的过滤器能在保持“零误判”的同时，将垃圾邮件的漏网率控制在千分之五以下。这组数据是基于我个人的邮件语料库（corpus）测得的，但这绝非空谈，因为我所倡导的正是这种方案：根据每位用户实际收到的正常邮件和垃圾邮件进行针对性过滤。简单来说，用户的界面上应该有两个删除键：一个是常规删除，另一个则是“判定为垃圾邮件”并删除。

---

Anything deleted as spam goes into the spam corpus, and everything else goes into the nonspam corpus. You could start users with a seed filter, but ultimately each user should have his own per-word probabilities based on the actual mail he receives.  This (a) makes the filters more effective, (b) lets each user decide their own precise definition of spam, and (c) perhaps best of all makes it hard for spammers to tune mails to get through the filters.  If a lot of the brain of the filter is in the individual databases, then merely tuning spams to get through the seed filters won't guarantee anything about how well they'll get through individual users' varying and much more trained filters.

凡是被标记为垃圾邮件而删除的，都会归入垃圾邮件库（spam corpus），其余的则进入正常邮件库。起初，你可以给用户提供一个通用的种子过滤器（seed filter），但归根结底，每位用户都该拥有一套基于个人实收邮件计算出的单词概率。这样做一举多得：首先，过滤效果会更精准；其次，用户能自行定义何为垃圾邮件；最妙的一点在于，这让发信者极难针对性地绕过防御。当过滤器的“大脑”高度依赖于个人数据库时，即便发信者挖空心思钻了通用过滤器的空子，也无法保证能穿透用户那些千差万别、且进化得更聪明的私人过滤器。


---

Content-based spam filtering is often combined with a whitelist, a list of senders whose mail can be accepted with no filtering. One easy way to build such a whitelist is to keep a list of every address the user has ever sent mail to.  If a mail reader has a delete-as-spam button then you could also add the from address of every email the user has deleted as ordinary trash.

在处理垃圾邮件时，基于内容的过滤技术通常会配合白名单（whitelist）使用——只要发件人在名单上，其邮件便能绕过过滤直达收件箱。想要构建这样一份名单，最简单的办法就是记录下你联系过的每一个地址。此外，如果你的邮件客户端区分了“举报垃圾邮件”和“普通删除”，那么那些被你随手删掉的普通邮件发件人，其实也完全可以自动归入这份信任名单中。

---

I'm an advocate of whitelists, but more as a way to save computation than as a way to improve filtering.  I used to think that whitelists would make filtering easier, because you'd only have to filter email from people you'd never heard from, and someone sending you mail for the first time is constrained by convention in what they can say to you.

我一直很推崇白名单（whitelists）机制，不过比起提升过滤精度，我更看重它在节省算力上的价值。过去我总觉得有了白名单，垃圾邮件过滤就省事多了——你只需要盯着陌生面孔发来的邮件就行，毕竟初次联系的人在措辞上总归会表现得体，不敢太出格。

---

Someone you already know might send you an email talking about sex, but someone sending you mail for the first time would not be likely to.  The problem is, people can have more than one email address, so a new from-address doesn't guarantee that the sender is writing to you for the first time.

熟人之间聊起私密话题并不奇怪，但初次联系的陌生人通常不会这么做。然而难点在于，一个人往往拥有多个邮箱地址（Email address），仅仅凭一个陌生的发件地址，并不能断定对方就是初次和你打交道。

---

It is not unusual for an old friend (especially if he is a hacker) to suddenly send you an email with a new from-address, so you can't risk false positives by filtering mail from unknown addresses especially stringently.

老友重逢——尤其是当对方是个黑客时——往往伴随着一个陌生的发件地址，这再平常不过了。因此，你不能为了规避风险就对未知来源的邮件严加封杀，否则极易导致误报（False Positives）。

---

In a sense, though, my filters do themselves embody a kind of whitelist (and blacklist) because they are based on entire messages, including the headers.  So to that extent they "know" the email addresses of trusted senders and even the routes by which mail gets from them to me.

不过从某种角度来看，我的过滤器（Filters）本身就形成了一套天然的白名单和黑名单。由于过滤机制是基于包含邮件头（Headers）在内的完整信息，它们实际上已经“记住了”那些值得信赖的邮箱地址，甚至连邮件投递到我手中的具体路由路径也了然于胸。

---

And they know the same about spam, including the server names, mailer versions, and protocols. _ _ _ If I thought that I could keep up current rates of spam filtering, I would consider this problem solved.  But it doesn't mean much to be able to filter out most present-day spam, because spam evolves.

对于垃圾邮件，他们同样洞若观火，无论是服务器名称、邮件程序（Mailer）版本还是传输协议，全都了然于胸。
假如能一直保持现有的过滤效率，我倒真觉得这事儿算一劳永逸了。可惜，能拦截当下的垃圾邮件并无大用，因为这些手段始终在演变进化。

---

Indeed, most antispam techniques so far have been like pesticides that do nothing more than create a new, resistant strain of bugs. I'm more hopeful about Bayesian filters, because they evolve with the spam.  So as spammers start using "c0ck" instead of "cock" to evade simple-minded spam filters based on individual words, Bayesian filters automatically notice.  Indeed, "c0ck" is far more damning evidence than "cock", and Bayesian filters know precisely how much more.

说真的，以往大多数反垃圾邮件技术就像喷洒杀虫剂，结果只是培养出了更具抗药性的“害虫”。相比之下，我对贝叶斯过滤器（Bayesian filters）更有信心，因为它们能与垃圾邮件同步进化。当发信人为了躲避那些死板的关键词过滤，把“cock”偷换成“c0ck”时，贝叶斯过滤器能立刻察觉。事实上，在判别垃圾邮件时，“c0ck”反而是比原词更铁的罪证，而贝叶斯过滤器心里很清楚这枚筹码的斤两。

---

Still, anyone who proposes a plan for spam filtering has to be able to answer the question: if the spammers knew exactly what you were doing, how well could they get past you?  For example, I think that if checksum-based spam filtering becomes a serious obstacle, the spammers will just switch to mad-lib techniques for generating message bodies.

话说回来，任何想搞垃圾邮件过滤的人，心里都得先过一个坎：要是对方把你的底牌看个透，他们还能有多少空子可钻？打个比方，要是基于 Checksum（校验和）的过滤真成了绊脚石，那些发垃圾邮件的准会立马变招，玩起 Mad-lib（填字游戏）那套路数，让每封邮件的正文都随机得不重样。

---

To beat Bayesian filters, it would not be enough for spammers to make their emails unique or to stop using individual naughty words.  They'd have to make their mails indistinguishable from your ordinary mail.  And this I think would severely constrain them.  Spam is mostly sales pitches, so unless your regular mail is all sales pitches, spams will inevitably have a different character.  And the spammers would also, of course, have to change (and keep changing) their whole infrastructure, because otherwise the headers would look as bad to the Bayesian filters as ever, no matter what they did to the message body.  I don't know enough about the infrastructure that spammers use to know how hard it would be to make the headers look innocent, but my guess is that it would be even harder than making the message look innocent.

想要骗过贝叶斯过滤器（Bayesian filters），垃圾邮件发送者光靠搞点花样让邮件各不相同，或者避开几个敏感词是远远不够的。他们唯一的出路是让垃圾邮件混迹于你的日常往来信件中，达到真假难辨的地步。但在我看来，这无异于给他们戴上了沉重的枷锁。毕竟，垃圾邮件本质上是推销，除非你平时收到的全是推销信，否则它们在特征上注定会露出马脚。此外，发送者还必须彻底翻新——并持续迭代——他们的底层架构，否则无论正文如何伪装，邮件头（headers）在过滤器眼里依然是漏洞百出。虽然我并不完全清楚他们背后的技术架构体系，但我直觉感到，洗白邮件头的难度恐怕比伪装正文还要大。

---

Assuming they could solve the problem of the headers, the spam of the future will probably look something like this: Hey there.  Thought you should check out the following: http://www.27meg.com/foo because that is about as much sales pitch as content-based filtering will leave the spammer room to make.  (Indeed, it will be hard even to get this past filters, because if everything else in the email is neutral, the spam probability will hinge on the url, and it will take some effort to make that look neutral.) Spammers range from businesses running so-called opt-in lists who don't even try to conceal their identities, to guys who hijack mail servers to send out spams promoting porn sites.  If we use filtering to whittle their options down to mails like the one above, that should pretty much put the spammers on the "legitimate" end of the spectrum out of business; they feel obliged by various state laws to include boilerplate about why their spam is not spam, and how to cancel your "subscription,"  and that kind of text is easy to recognize.

退一步说，就算他们搞定了邮件头伪造的问题，未来的垃圾邮件大概也只能缩水成这副德行：“嘿，看下这个：http://www.27meg.com/foo”。毕竟在内容过滤机制（Content-based filtering）的围追堵截下，留给推销话术的腾挪空间也就这么丁点儿了。（说真的，就算简练成这样也未必能混过关。如果正文全是中性词，那判断垃圾邮件的唯一指标就是那个 URL 了，而要把链接伪装得不像广告可绝非易事。）垃圾邮件圈子里什么人都有：一类是经营所谓“合规订阅名单”的正规公司，他们甚至懒得隐瞒身份；另一类则是靠劫持服务器分发色情小广告的黑产。如果我们能用过滤手段把生存空间挤压到只剩上述那种极简短句，那那些自诩“合法”的发送者基本就离倒闭不远了——为了遵守各州的法律，他们不得不加上一堆又臭又长的免责声明，辩解这为什么不是骚扰邮件，再附上取消订阅的方法。而对过滤器来说，识别这种八股文简直是手到擒来。

---

(I used to think it was naive to believe that stricter laws would decrease spam.  Now I think that while stricter laws may not decrease the amount of spam that spammers send, they can certainly help filters to decrease the amount of spam that recipients actually see.) All along the spectrum, if you restrict the sales pitches spammers can make, you will inevitably tend to put them out of business.  That word business is an important one to remember.  The spammers are businessmen.  They send spam because it works.  It works because although the response rate is abominably low (at best 15 per million, vs 3000 per million for a catalog mailing), the cost, to them, is practically nothing.  The cost is enormous for the recipients, about 5 man-weeks for each million recipients who spend a second to delete the spam, but the spammer doesn't have to pay that.

(我过去觉得，指望严刑峻法能扼杀垃圾邮件未免太天真了。但现在我意识到，法律虽未必能让发送总量缩减，却能显著增强过滤器的效能，从而减少干扰用户的‘漏网之鱼’。) 归根结底，只要封死推销的套路，这些人的买卖就迟早会做不下去。请记住‘生意’（business）这个关键词。垃圾邮件发送者本质上是商人，他们之所以乐此不疲，纯粹是因为有利可图。即便其响应率低得惊人——最高不过百万分之十五，远逊于传统邮寄目录的百万分之三千——但由于发送成本几乎为零，这门生意依然稳赚不赔。然而，这种‘零成本’是建立在转嫁代价的基础上的：每百万名用户只需各花一秒钟删除邮件，就会耗掉整整五个‘人周’（man-weeks）的社会劳动力，而这笔巨额账单，垃圾邮件商从不需要买单。

---

Sending spam does cost the spammer something, though. [2] So the lower we can get the response rate-- whether by filtering, or by using filters to force spammers to dilute their pitches-- the fewer businesses will find it worth their while to send spam.

话说回来，发垃圾邮件也不是零成本的。[2] 所以，只要我们能把转化率压下去——不管是直接过滤掉，还是逼得他们为了躲避拦截而把推销话术写得云里雾里——觉得这门生意有利可图的商家自然就会越来越少。

---

The reason the spammers use the kinds of sales pitches that they do is to increase response rates. This is possibly even more disgusting than getting inside the mind of a spammer, but let's take a quick look inside the mind of someone who responds to a spam.  This person is either astonishingly credulous or deeply in denial about their sexual interests.  In either case, repulsive or idiotic as the spam seems to us, it is exciting to them.  The spammers wouldn't say these things if they didn't sound exciting.  And "thought you should check out the following" is just not going to have nearly the pull with the spam recipient as the kinds of things that spammers say now.

垃圾邮件贩子之所以把推销词写成那个德行，纯粹是为了博个回复率。去揣摩这些人的心理已经够反胃了，但更倒胃口的恐怕是去看看那些回信者的脑回路：这些人要么天真得令人咋舌，要么就在性取向或欲望上自欺欺人。无论哪种情况，那些在我们眼中既下流又弱智的垃圾邮件，在他们看来却极具诱惑力。说白了，如果这些话勾不起欲火，垃圾邮件贩子才懒得费这些口舌。毕竟，比起他们现在用的那些露骨套路，“我觉得您或许该看看这个”这种客套话，对目标受众来说根本没什么杀伤力。

---

Result: if it can't contain exciting sales pitches, spam becomes less effective as a marketing vehicle, and fewer businesses want to use it. That is the big win in the end.  I started writing spam filtering software because I didn't want have to look at the stuff anymore.

其结果显而易见：一旦失去了那些煽动性的推销辞令，垃圾邮件（spam）作为营销工具的威力便荡然无存，商家自然也就对其失去了兴趣。这才是我们最终想要的大捷。说实话，我当初动手写垃圾邮件过滤软件，纯粹是因为我实在受够了，一眼都不想再看到那些玩意儿。

---

But if we get good enough at filtering out spam, it will stop working, and the spammers will actually stop sending it. _ _ _ Of all the approaches to fighting spam, from software to laws, I believe Bayesian filtering will be the single most effective.  But I also think that the more different kinds of antispam efforts we undertake, the better, because any measure that constrains spammers will tend to make filtering easier.

如果我们能把过滤技术磨练得炉火纯青，让垃圾邮件彻底失去生存空间，那些发邮件的人自然也就收手了。
在软件防御、法律约束等所有反垃圾邮件的手段中，我始终坚信 Bayesian filtering（贝叶斯过滤）才是最杀人诛心的利器。当然，各类防御措施多多益善，因为任何能让垃圾邮件发送者束手束脚的规制，最终都会让我们的过滤工作变得事半功倍。

---

And even within the world of content-based filtering, I think it will be a good thing if there are many different kinds of software being used simultaneously.  The more different filters there are, the harder it will be for spammers to tune spams to get through them.

即便在基于内容的过滤（content-based filtering）领域，我也认为百花齐放是件好事。当各种过滤软件并行时，垃圾邮件发送者就很难通过微调手段来摸清套路，从而难以在重重包围下溜之大吉。

---

Appendix: Examples of Filtering Here is an example of a spam that arrived while I was writing this article.  The fifteen most interesting words in this spam are: qvp0045 indira mx-05 intimail $7500 freeyankeedom cdo bluefoxmedia jpg unsecured platinum 3d0 qves 7c5 7c266675 The words are a mix of stuff from the headers and from the message body, which is typical of spam.  Also typical of spam is that every one of these words has a spam probability, in my database, of .99.  In fact there are more than fifteen words with probabilities of .99, and these are just the first fifteen seen.

附录：过滤实例
就在我动笔写这篇文章时，正好撞进来一封垃圾邮件。我从中挑出了十五个最有代表性的词：qvp0045、indira、mx-05、intimail、$7500、freeyankeedom、cdo、bluefoxmedia、jpg、unsecured、platinum、3d0、qves、7c5 还有 7c266675。这些词有些藏在邮件头里，有些则混在正文里，这种杂糅正是垃圾邮件的典型伎俩。更具特征的是，在我的数据库里，这每一个词被判定为垃圾邮件的概率都高达 0.99。其实，概率达到 0.99 的词远不止这十五个，我只是顺手拎出了最先撞见的一批。

---

Unfortunately that makes this email a boring example of the use of Bayes' Rule.  To see an interesting variety of probabilities we have to look at this actually quite atypical spam. The fifteen most interesting words in this spam, with their probabilities, are: madam           0.99 promotion       0.99 republic        0.99 shortest        0.047225013 mandatory       0.047225013 standardization 0.07347802 sorry           0.08221981 supported       0.09019077 people's        0.09019077 enter           0.9075001 quality         0.8921298 organization    0.12454646 investment      0.8568143 very            0.14758544 valuable        0.82347786 This time the evidence is a mix of good and bad.  A word like "shortest" is almost as much evidence for innocence as a word like "madam" or "promotion" is for guilt.  But still the case for guilt is stronger.  If you combine these numbers according to Bayes' Rule, the resulting probability is .9027.

可惜，这封邮件在 Bayes' Rule（贝叶斯法则）的应用案例中显得平淡无奇。若想看到更具多样性的概率分布，我们得分析一下这封其实并不典型的垃圾邮件。以下是其中最具代表性的 15 个词及其概率：madam (0.99)、promotion (0.99)、republic (0.99)、shortest (0.047)、mandatory (0.047)、standardization (0.073)、sorry (0.082)、supported (0.090)、people's (0.090)、enter (0.907)、quality (0.892)、organization (0.124)、investment (0.856)、very (0.147) 以及 valuable (0.823)。可以看到，这次的证据可谓正负交织。像“shortest”这样代表“清白”的推力，几乎与“madam”或“promotion”代表“垃圾属性”的拉力旗鼓相当。但即便如此，整体证据链依然倾向于判定其为垃圾邮件。按照贝叶斯法则将这些数值综合计算，最终得出的判定概率为 0.9027。

---

"Madam" is obviously from spams beginning "Dear Sir or Madam."  They're not very common, but the word "madam" never occurs in my legitimate email, and it's all about the ratio. "Republic" scores high because it often shows up in Nigerian scam emails, and also occurs once or twice in spams referring to Korea and South Africa.

“Madam”一词显然出自那些以“亲爱的先生或女士（Dear Sir or Madam）”开头的垃圾邮件。虽然这类邮件不算多，但由于我的正经邮件里从没出现过“madam”这个词，概率分布就变得极端了。至于“Republic（共和国）”得分高，则是因为它常在尼日利亚诈骗信中露脸，偶尔也会在涉及韩国或南非的垃圾邮件里现身。

---

You might say that it's an accident that it thus helps identify this spam.  But I've found when examining spam probabilities that there are a lot of these accidents, and they have an uncanny tendency to push things in the right direction rather than the wrong one.

或许你会觉得，它能顺带识别出这些垃圾邮件纯属巧合。但在深入研究垃圾邮件的概率模型后我发现，这种“巧合”其实屡见不鲜；而且它们似乎有一种神奇的魔力，总是能精准地把判断引向正轨，而非误入歧途。

---

In this case, it is not entirely a coincidence that the word "Republic" occurs in Nigerian scam emails and this spam. There is a whole class of dubious business propositions involving less developed countries, and these in turn are more likely to have names that specify explicitly (because they aren't) that they are republics.[3] On the other hand, "enter" is a genuine miss.  It occurs mostly in unsubscribe instructions, but here is used in a completely innocent way.  Fortunately the statistical approach is fairly robust, and can tolerate quite a lot of misses before the results start to be thrown off.

说来也巧，“Republic（共和国）”这个词同时出现在尼日利亚骗局和此类垃圾邮件中，其实并非偶然。这类疑点重重的商业邀约通常都指向欠发达国家，而讽刺的是，这些国家越是名不副实，就越倾向于在国名里强调自己是“共和国”。相比之下，“enter”一词的出现则属于纯粹的误伤。它通常出现在退订指引中，但在此处的用法完全正当。好在统计学模型足够稳健，即便出现不少这类误判，最终的过滤结果依然能保持精准，不至于被带偏。

---

For comparison, here is an example of that rare bird, a spam that gets through the filters.  Why?  Because by sheer chance it happens to be loaded with words that occur in my actual email: perl       0.01 python     0.01 tcl        0.01 scripting  0.01 morris     0.01 graham     0.01491078 guarantee  0.9762507 cgi        0.9734398 paul       0.027040077 quite      0.030676773 pop3       0.042199217 various    0.06080265 prices     0.9359873 managed    0.06451222 difficult  0.071706355 There are a couple pieces of good news here.  First, this mail probably wouldn't get through the filters of someone who didn't happen to specialize in programming languages and have a good friend called Morris.  For the average user, all the top five words here would be neutral and would not contribute to the spam probability.

为了方便对比，我们来看一个典型的“漏网之鱼”——这封垃圾邮件竟然奇迹般地躲过了过滤器。究其原因，纯粹是因为它瞎猫碰上死耗子，通篇恰好撞上了我平时邮件里的高频词：perl 0.01, python 0.01, tcl 0.01, scripting 0.01, morris 0.01, graham 0.01491078, guarantee 0.9762507, cgi 0.9734398, paul 0.027040077, quite 0.030676773, pop3 0.042199217, various 0.06080265, prices 0.9359873, managed 0.06451222, difficult 0.071706355。
这其中传达了两个好苗头。首先，如果收件人不是像我这样刚好钻研编程语言，又恰巧有个叫 Morris 的挚友，这封邮件根本过不了关。对普通用户而言，这权重最高的前五个词都是中性词，压根不会增加判定为垃圾邮件的概率。

---

Second, I think filtering based on word pairs (see below) might well catch this one:  "cost effective", "setup fee", "money back" -- pretty incriminating stuff.  And of course if they continued to spam me (or a network I was part of), "Hostex" itself would be recognized as  a spam term.

再者，我觉得利用词组过滤（详见后文）应该能精准拦截这类邮件。像“性价比”（cost effective）、“初装费”（setup fee）或“退款保证”（money back）这类词组，几乎就是垃圾邮件的铁证。当然，如果对方还执迷不悟地向我或我所在的网络群发邮件，那么“Hostex”这个品牌名本身就会被系统判定为垃圾词。

---

Finally, here is an innocent email. Its  fifteen most interesting words are as follows: continuation  0.01 describe      0.01 continuations 0.01 example       0.033600237 programming   0.05214485 i'm           0.055427782 examples      0.07972858 color         0.9189189 localhost     0.09883721 hi            0.116539136 california    0.84421706 same          0.15981844 spot          0.1654587 us-ascii      0.16804294 what          0.19212411 Most of the words here indicate the mail is an innocent one.

最后，让我们来看一封正常的普通邮件（innocent email）。从中提取出的 15 个最具代表性的特征词及其权重如下：continuation 0.01、describe 0.01、continuations 0.01、example 0.033600237、programming 0.05214485、i'm 0.055427782、examples 0.07972858、color 0.9189189、localhost 0.09883721、hi 0.116539136、california 0.84421706、same 0.15981844、spot 0.1654587、us-ascii 0.16804294 以及 what 0.19212411。
从这些词不难看出，这封邮件的用词特征完全符合一封非垃圾邮件的特质。

---

There are two bad smelling words,  "color" (spammers love colored fonts) and "California" (which occurs in testimonials and also in menus in forms), but they are not enough to outweigh obviously innocent words like "continuation" and "example".

像 "color"（垃圾邮件商钟爱的彩色字体）和 "California"（常混迹于客户证言或表单选项中）这两个词，虽然透着股“可疑的气味”，但其负面权重还远不足以盖过 "continuation" 或 "example" 这类自带“清白证明”的词汇。

---

It's interesting that "describe" rates as so thoroughly innocent.  It hasn't occurred in a single one of my 4000 spams.  The data turns out to be full of such surprises.  One of the things you learn when you analyze spam texts is how narrow a subset of the language spammers operate in.  It's that fact, together with the equally characteristic vocabulary of any individual user's mail, that makes Bayesian filtering a good bet.

挺有意思的是，“describe”这个词居然清白得如此彻底。在我那四千封垃圾邮件里，它连一次面都没露过。数据里其实藏满了这类惊喜。当你开始拆解垃圾邮件的文本，就会发现这些发件人的用词范围极其狭窄。正是这种局限性，配合上每个用户邮件里同样鲜明的个人词汇偏好，才让贝叶斯过滤（Bayesian filtering）成了一个胜算极大的方案。

---

Appendix: More Ideas One idea that I haven't tried yet is to filter based on word pairs, or even triples, rather than individual words. This should yield a much sharper estimate of the probability. For example, in my current database, the word "offers" has a probability of .96.  If you based the probabilities on word pairs, you'd end up with "special offers" and "valuable offers" having probabilities of .99 and, say, "approach offers" (as in "this approach offers") having a probability of .1 or less.

附录：余思
我还有一个尚未付诸实践的想法：不再拘泥于孤立的单词，而是基于词对（word pairs）甚至三连词（triples）来进行过滤。这理应能带来更敏锐、更精确的概率推算。举个例子，在我现有的数据库里，“offers”一词出现的概率是 0.96。但如果以词对为基准，你就会发现“special offers”（特惠）和“valuable offers”（超值优惠）的概率高达 0.99，而像“approach offers”（如“this approach offers”——这种方法提供了……）这类表达，其概率可能只有 0.1 甚至更低。

---

The reason I haven't done this is that filtering based on individual words already works so well.  But it does mean that there is room to tighten the filters if spam gets harder to detect. (Curiously, a filter based on word pairs would be in effect a Markov-chaining text generator running in reverse.) Specific spam features (e.g. not seeing the recipient's address in the to: field) do of course have value in recognizing spam.  They can be considered in this algorithm by treating them as virtual words.  I'll probably do this in future versions, at least for a handful of the most egregious spam indicators. Feature-recognizing spam filters are right in many details; what they lack is an overall discipline for combining evidence.

我之所以迟迟没有更进一步，是因为目前基于单词的过滤效果已经足够出色。不过这也意味着，即便日后垃圾邮件的伪装手段升级，我们依然有余力去收紧过滤尺度。（说来有趣，基于词组对的过滤器，本质上就像是一个反向运作的马尔可夫链（Markov-chaining）文本生成器。）当然，特定的邮件特征（比如收件人一栏没出现你的地址）对于识别垃圾邮件确实大有裨益。在我的算法里，只要把这些特征视作“虚拟词”，就能轻松将其纳入考量。未来的版本里我大概会实装这一点，至少会针对那几个最臭名昭著的垃圾邮件指标。传统的特征识别过滤器在很多细节处理上并没错，它们真正欠缺的是一套将各种证据有机结合的全局性准则。

---

Recognizing nonspam features may be more important than recognizing spam features.  False positives are such a worry that they demand extraordinary measures.  I will probably in future versions add a second level of testing designed specifically to avoid false positives.  If a mail triggers this second level of filters it will be accepted even if its spam probability is above the threshold.

识别“非垃圾”特征的重要性，或许更甚于识别垃圾特征。误报（False positives）始终是心头大患，必须严阵以待。在未来的版本里，我打算引入第二重检测机制来专门对付误报——只要邮件能通过这道关卡，即便其垃圾评分超标，也会被判定为正常邮件并予以放行。

---

I don't expect this second level of filtering to be Bayesian. It will inevitably be not only ad hoc, but based on guesses, because the number of false positives will not tend to be large enough to notice patterns.

我不觉得这第二道过滤程序会用到 Bayesian 算法。它注定不仅是种权宜之计，甚至还得靠直觉盲猜，因为误报（false positives）的样本量通常太小，根本不足以让我们从中总结出什么规律来。

---

(It is just as well, anyway, if a backup system doesn't rely on the same technology as the primary system.) Another thing I may try in the future is to focus extra attention on specific parts of the email.  For example, about 95% of current spam includes the url of a site they want you to visit.  (The remaining 5% want you to call a phone number, reply by email or to a US mail address, or in a few cases to buy a certain stock.)   The url is in such cases practically enough by itself to determine whether the email is spam.

(顺便说一句，备份系统若能避开与主系统相同的技术路径，总归是件好事。) 往后我可能还会尝试一个方向：对邮件中的特定信息进行“重点关照”。举个例子，如今大约 95% 的垃圾邮件都藏着一个诱导点击的 URL (统一资源定位符)。 (剩下的 5% 无非是让你拨打某个电话、回信到某个电邮或实体地址，偶尔还有些荐股骗局。) 在这种场景下，单凭 URL 这一项特征，其实就足以给邮件定性了。

---

Domain names differ from the rest of the text in a (non-German) email in that they often consist of several words stuck together.  Though computationally expensive in the general case, it might be worth trying to decompose them.  If a filter has never seen the token "xxxporn" before it will have an individual spam probability of .4, whereas "xxx" and "porn" individually have probabilities (in my corpus) of .9889 and .99 respectively, and a combined probability of .9998.

域名在（非德语）邮件中显得有些特殊，因为它们往往是好几个单词硬生生“粘”在一起的。虽说从通用层面来看，拆解这些单词会消耗不少算力，但这样做确实很值。假如过滤器从未遇过 "xxxporn" 这个词块 (Token)，系统给出的默认垃圾邮件概率仅为 0.4；可一旦将其拆解，在我的语料库中，"xxx" 和 "porn" 的独立概率分别高达 0.9889 和 0.99，组合后的判定概率更是能达到 0.9998。

---

I expect decomposing domain names to become more important as spammers are gradually forced to stop using incriminating words in the text of their messages.  (A url with an ip address is of course an extremely incriminating sign, except in the mail of a few sysadmins.) It might be a good idea to have a cooperatively maintained list of urls promoted by spammers.  We'd need a trust metric of the type studied by Raph Levien to prevent malicious or incompetent submissions, but if we had such a thing it would provide a boost to any filtering software.   It would also be a convenient basis for boycotts.

我预感域名解析技术会变得愈发关键，毕竟垃圾邮件推手们正被迫学聪明，开始规避正文里的那些敏感词。当然了，除非是发给系统管理员（sysadmins）的邮件，否则链接里直接蹦出个 IP 地址，简直就是不打自招。或许我们可以搞一个协作维护的黑名单，专门收集那些垃圾邮件里的推销网址。为了防范恶意捣乱或猪队友的错误提交，我们需要引入一套类似 Raph Levien 研究过的信任机制（trust metric）。一旦这套体系跑通了，不仅能让各种过滤软件如虎添翼，还能为大伙儿发起联合抵制提供绝佳的依据。

---

Another way to test dubious urls would be to send out a crawler to look at the site before the user looked at the email mentioning it.  You could use a Bayesian filter to rate the site just as you would an email, and whatever was found on the site could be included in calculating the probability of the email being a spam.  A url that led to a redirect would of course be especially suspicious.

要对付那些来路不明的链接，还有个法子：抢在用户点开邮件前，先派个爬虫去探探路。你可以像审视邮件本身一样，用贝叶斯过滤器（Bayesian filter）给网站打个分，把网页上的蛛丝马迹也算进垃圾邮件的概率权重里。至于那些点进去就乱跳转的 URL，自然要列入重点怀疑名单。

---

One cooperative project that I think really would be a good idea would be to accumulate a giant corpus of spam.  A large, clean corpus is the key to making Bayesian filtering work well.  Bayesian filters could actually use the corpus as input.  But such a corpus would be useful for other kinds of filters too, because it could be used to test them.

我一直觉得，如果大家能合作搞个大工程，去积累一套海量的垃圾邮件语料库（Corpus），那绝对是个好主意。想要让贝叶斯过滤（Bayesian filtering）真正发挥威力，高质量且规模庞大的语料库是核心。贝叶斯过滤器可以直接将其作为输入数据，而对于其他类型的过滤算法来说，这套语料库同样价值连城，是绝佳的测试基准。

---

Creating such a corpus poses some technical problems.  We'd need trust metrics to prevent malicious or incompetent submissions, of course.  We'd also need ways of erasing personal information (not just to-addresses and ccs, but also e.g. the arguments to unsubscribe urls, which often encode the to-address) from mails in the corpus.  If anyone wants to take on this project, it would be a good thing for the world.

想要构建这样一个语料库，技术上的挑战着实不少。首先，我们得有一套信任机制（trust metrics），好把那些恶意捣乱或不专业的提交挡在门外。其次，脱敏工作也得跟上，必须能彻底抹除邮件里的个人隐私——这不仅指收件人和抄送地址，连退订链接（unsubscribe urls）里的参数也不能放过，因为它们往往暗藏着加密的邮箱地址。如果有谁愿意挑起这根大梁，那真是功德无量的一件事。

---

Appendix: Defining Spam I think there is a rough consensus on what spam is, but it would be useful to have an explicit definition.  We'll need to do this if we want to establish a central corpus of spam, or even to compare spam filtering rates meaningfully.

附录：界定垃圾邮件。虽然大家对什么是 Spam（垃圾邮件）早有默契，但给出明确的定义依然大有裨益。无论是为了构建核心的垃圾邮件语料库 (Corpus)，还是为了能严谨地对比各家的过滤效率，这都是我们迈不过去的一步。

---

To start with, spam is not unsolicited commercial email. If someone in my neighborhood heard that I was looking for an old Raleigh three-speed in good condition, and sent me an email offering to sell me one, I'd be delighted, and yet this email would be both commercial and unsolicited.  The defining feature of spam (in fact, its raison d'etre ) is not that it is unsolicited, but that it is automated.

首先我们得搞清楚，垃圾邮件并非等同于“不请自来的商业邮件”。假如邻居听说我正想淘一辆成色不错的 Raleigh（莱礼）老牌三速自行车，特意发邮件说他那儿正好有一辆想出手，我肯定乐坏了——可这封邮件按定义来说，既有商业目的又是主动找上门来的。可见，垃圾邮件最本质的特征（或者说它存在的根本）并不在于“不请自来”，而在于“工业化群发”。

---

It is merely incidental, too, that spam is usually commercial. If someone started sending mass email to support some political cause, for example, it would be just as much spam as email promoting a porn site.

垃圾邮件（Spam）通常带有商业色彩，但这其实并非其本质特征。举个例子，即便有人大规模群发邮件是为了宣扬某种政治主张，其行为性质与推销色情网站并无二致，同样都是垃圾邮件。

---

I propose we define spam as unsolicited automated email . This definition thus includes some email that many legal definitions of spam don't.  Legal definitions of spam, influenced presumably by lobbyists, tend to exclude mail sent by companies that have an "existing relationship" with the recipient.  But buying something from a company, for example, does not imply that you have solicited ongoing email from them.

我主张将垃圾邮件（spam）定义为“未经请求的自动化邮件”。这比许多法律条文的界定要宽泛得多。现行的法律定义或许是受到了利益集团游说的影响，往往会给那些与收件人存在“既有关系”的公司开绿灯。但事实上，仅仅因为你买过某家公司的东西，并不代表你愿意被他们后续的邮件没完没了地轰炸。

---

If I order something from an online store, and they then send me a stream of spam, it's still spam. Companies sending spam often give you a way to "unsubscribe," or ask you to go to their site and change your "account preferences" if you want to stop getting spam.  This is not enough to stop the mail from being spam.  Not opting out is not the same as opting in.  Unless the recipient explicitly checked a clearly labelled box (whose default was no) asking to receive the email, then it is spam.

即便我刚在某家网店下过单，只要他们随后开始狂轰滥炸促销信息，那这些东西本质上还是垃圾邮件（Spam）。很多公司喜欢玩这种套路：给你个“退订”链接，或者让你折腾去官网改什么“账户偏好设置”（Account Preferences）来求个清静。但这根本掩盖不了它们骚扰用户的本质。你要明白，“没拒绝”绝不等于“我想要”。除非用户在注册时，面对一个默认留空、含义明确的复选框，亲手勾选了“我要订阅”，否则这些不请自来的邮件统统都是垃圾。

---

In some business relationships, you do implicitly solicit certain kinds of mail.   When you order online, I think you implicitly solicit a receipt, and notification when the order ships. I don't mind when Verisign sends me mail warning that a domain name is about to expire (at least, if they are the actual registrar for it).  But when Verisign sends me email offering a FREE Guide to Building My E-Commerce Web Site, that's spam.

在某些业务往来中，你确实会默许接收特定邮件。比如在网上购物时，你默认是希望收到收据和发货通知的。我并不反感 Verisign 提醒我域名即将到期（前提是他们确实是该域名的注册商/Registrar）。可如果 Verisign 给我发邮件推销什么“免费电商网站搭建指南”，那毫无疑问就是垃圾邮件了。

---

Notes: [1] The examples in this article are translated into Common Lisp for, believe it or not, greater accessibility. The application described here is one that we wrote in order to test a new Lisp dialect called Arc that is not yet released.

注：[1] 尽管听起来有些不可思议，但为了让更多人读懂，文中的示例代码已转译为 Common Lisp。这里介绍的应用，原本是我们为了测试 Arc 而编写的——那是一种我们正在开发的 Lisp 新方言，目前尚未正式发布。

---

[2] Currently the lowest rate seems to be about $200 to send a million spams. That's very cheap, 1/50th of a cent per spam. But filtering out 95% of spam, for example, would increase the spammers' cost to reach a given audience by a factor of 20.  Few can have margins big enough to absorb that.

眼下，发送百万封垃圾邮件（spam）的行情价最低只要 200 美元左右。这简直是白菜价，算下来单封成本仅有 1/50 美分。然而，一旦我们能过滤掉 95% 的垃圾信息，发送者触达同等规模受众的成本就会暴涨 20 倍。面对如此巨大的成本波动，恐怕没几个人的利润空间能经得起这种折腾。

---

[3] As a rule of thumb, the more qualifiers there are before the name of a country, the more corrupt the rulers.  A country called The Socialist People's Democratic Republic of X is probably the last place in the world you'd want to live.

经验告诉我们，一个国家的头衔越长，其统治者往往就越腐败。如果一个国家自称为“X 社会主义人民民主共和国”（The Socialist People's Democratic Republic of X），那它多半是你这辈子最想避而远之的地方。

---

Thanks to Sarah Harlin for reading drafts of this; Daniel Giffin (who is also writing the production Arc interpreter) for several good ideas about filtering and for creating our mail infrastructure; Robert Morris, Trevor Blackwell and Erann Gat for many discussions about spam; Raph Levien for advice about trust metrics;  and Chip Coldwell and Sam Steingold for advice about statistics.

由衷感谢 Sarah Harlin 为初稿提出的审读意见；感谢 Daniel Giffin，他不仅在编写生产级的 Arc 解释器，还为过滤机制贡献了诸多妙计并搭建了我们的邮件基础设施。还要感谢 Robert Morris、Trevor Blackwell 和 Erann Gat，与他们的多次探讨加深了我们对垃圾邮件的理解；感谢 Raph Levien 在信任度量（trust metrics）方面的专业建议；最后，感谢 Chip Coldwell 和 Sam Steingold 在统计学领域给予的指导。

---

You'll find this essay and 14 others in Hackers & Painters . More Info: Plan for Spam FAQ Better Bayesian Filtering Filters that Fight Back Will Filters Kill Spam? Japanese Translation Spanish Translation Chinese Translation Probability Spam is Different Filters vs. Blacklists Trust Metrics Filtering Research Microsoft Patent Slashdot Article The Wrong Way LWN: Filter Comparison CRM114 gets 99.87%

这篇随笔连同另外 14 篇文章均收录于我的《黑客与画家》（Hackers & Painters）一书。如果你想深入了解，可以参考以下资料：垃圾邮件治理方案常见问题（Plan for Spam FAQ）、更完善的贝叶斯过滤（Bayesian Filtering）、主动反击式过滤器、以及关于“过滤器能否终结垃圾邮件”的讨论。此外，这里还提供了日、西、中三种语言的译本，并涵盖了概率论应用、垃圾邮件的特殊性、过滤器与黑名单（Blacklists）之争、信任度量（Trust Metrics）机制、过滤技术研究、微软相关专利、Slashdot 专题讨论、对错误路径的反思、LWN 过滤器评测对比，以及 CRM114 算法实现 99.87% 识别率的记录。

---
