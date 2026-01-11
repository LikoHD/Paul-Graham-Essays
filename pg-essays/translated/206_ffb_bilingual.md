---
title: "Filters that Fight Back"
title_zh: "反击式过滤器"
slug: ffb
date: "August 2003"
url: https://www.paulgraham.com/ffb.html
---

# Filters that Fight Back
## 反击式过滤器

We may be able to improve the accuracy of Bayesian spam filters by having them follow links to see what's waiting at the other end.  Richard Jowsey of death2spam now does this in borderline cases, and reports that it works well.

如果让 Bayesian (贝叶斯) 垃圾邮件过滤器顺着链接爬过去，看看网页后面到底藏了什么，或许能进一步提升过滤的精度。death2spam 的 Richard Jowsey 已经在处理一些模糊地带的邮件时采用了这种策略，据他反馈，实测效果相当出色。

---

Why only do it in borderline cases?  And why only do it once? As I mentioned in Will Filters Kill Spam? , following all the urls in a spam would have an amusing side-effect.  If popular email clients did this in order to filter spam, the spammer's servers would take a serious pounding.  The more I think about this, the better an idea it seems.  This isn't just amusing; it would be hard to imagine a more perfectly targeted counterattack on spammers.

何必只在模棱两可时才出手？又何必浅尝辄止？我在《Filters 能否终结 Spam？》中提过，追踪垃圾邮件里的所有链接会带来一个妙不可言的副作用：如果主流邮件客户端都通过这种方式来过滤垃圾邮件，对方的服务器将面临毁灭性的冲击。这件事我越琢磨越觉得靠谱。这不只是为了寻开心，恐怕再也没有比这更精准、更完美的防守反击了。

---

So I'd like to suggest an additional feature to those working on spam filters: a "punish" mode which, if turned on, would spider every url in a suspected spam n times, where n could be set by the user. [1] As many people have noted, one of the problems with the current email system is that it's too passive.  It does whatever you tell it.  So far all the suggestions for fixing the problem seem to involve new protocols.  This one wouldn't.

因此，我想给开发垃圾邮件过滤器的朋友们提个建议：增加一个“惩罚模式”。一旦开启，系统会对疑似垃圾邮件里的每个链接进行 n 次自动爬取（spider），次数由用户说了算。[1] 很多人都发现了，现有的邮件系统有个通病，就是太“听话”了，完全处于被动。目前大多数解决方案都想在协议层面推倒重来，但我这个法子完全不需要大动干戈。

---

If widely used, auto-retrieving spam filters would make the email system rebound. The huge volume of the spam, which has so far worked in the spammer's favor, would now work against him, like a branch snapping back in his face.   Auto-retrieving spam filters would drive the spammer's costs up, and his sales down:  his bandwidth usage would go through the roof, and his servers would grind to a halt under the load, which would make them unavailable to the people who would have responded to the spam.

若这种具备“自动回取”功能的垃圾邮件过滤器得以普及，整个邮件系统将产生一种奇妙的“回弹”效应。以往那些让发件人无往不利的海量垃圾邮件，此刻反倒成了回旋镖，像被猛然松开的树枝一样抽回到他们自己脸上。这种机制会直接击碎发件人的成本收益比：其带宽消耗将彻底爆表，服务器也会在超负荷运转中陷入瘫痪，甚至连那些潜在的受骗者都无法再访问这些宕机的服务器了。

---

Pump out a million emails an hour, get a million hits an hour on your servers. We would want to ensure that this is only done to suspected spams.  As a rule, any url sent to millions of people is likely to be a spam url, so submitting every http request in every email would work fine nearly all the time.

每小时轰出百万封邮件，服务器就会在瞬间迎来百万级的访问洪峰。我们需要确保这种操作仅针对那些疑似垃圾邮件（Spam）。按常理判断，任何被大规模群发给数百万人的链接，大概率都是垃圾邮件 URL，因此对每封邮件中的每个 HTTP 请求都进行提交审查，在绝大多数场景下都是行之有效的。

---

But there are a few cases where this isn't true: the urls at the bottom of mails sent from free email services like Yahoo Mail and Hotmail, for example. To protect such sites, and to prevent abuse, auto-retrieval should be combined with blacklists of spamvertised sites.

不过凡事总有例外，比如 Yahoo Mail 或 Hotmail 等免费邮服在邮件末尾自动生成的链接。为了守护这些站点的安全并遏制恶意滥用，我们在开启自动抓取的同时，还需配合一份“垃圾广告站点”（spamvertised sites）黑名单来共同把关。

---

Only sites on a blacklist would get crawled, and sites would be blacklisted only after being inspected by humans. The lifetime of a spam must be several hours at least, so it should be easy to update such a list in time to interfere with a spam promoting a new site. [2] High-volume auto-retrieval would only be practical for users on high-bandwidth connections, but there are enough of those to cause spammers serious trouble.   Indeed, this solution neatly mirrors the problem.  The problem with spam is that in order to reach a few gullible people the spammer sends mail to everyone.  The non-gullible recipients are merely collateral damage.  But the non-gullible majority won't stop getting spam until they can stop (or threaten to stop) the gullible from responding to it.  Auto-retrieving spam filters offer them a way to do this.

系统只会抓取黑名单上的网站，且所有网站在入榜前都必须经过人工审核。考虑到垃圾邮件的“寿命”通常在几小时以上，我们完全有时间更新黑名单，从而精准拦截那些推广新站点的邮件。[2] 虽然这种高频的自动检索更适合高带宽用户，但目前这类用户基数庞大，足以让垃圾邮件发送者头疼不已。事实上，这一方案巧妙地利用了问题本身的逻辑。垃圾邮件的症结在于，投信者为了钓到几个“倒霉蛋”，不惜骚扰所有人，而清醒的多数人成了无辜受害者。除非这些占多数的清醒者能切断（或威胁切断）受骗者与投信者之间的反馈链，否则骚扰便不会停止。而具备自动检索功能的过滤器，恰好给了他们反击的武器。

---

Would that kill spam?  Not quite.  The biggest spammers could probably protect their servers against auto-retrieving filters.  However, the easiest and cheapest way for them to do it would be to include working unsubscribe links in their mails.  And this would be a necessity for smaller fry, and for "legitimate" sites that hired spammers to promote them.  So if auto-retrieving filters became widespread, they'd become auto-unsubscribing filters.

这样就能终结垃圾邮件吗？倒也不至于。头部的垃圾邮件巨头或许有办法升级服务器，躲过自动检索过滤器的追踪。但对他们而言，最省钱省力的应对方案其实是在邮件里放一个真实有效的退订链接。至于那些小打小闹的散户，或是雇人推广的所谓“合法”网站，这更是绕不开的刚需。所以，一旦自动检索过滤器普及开来，它们本质上就成了自动退订神器。

---

In this scenario, spam would, like OS crashes, viruses, and popups, become one of those plagues that only afflict people who don't bother to use the right software. Notes [1] Auto-retrieving filters will have to follow redirects, and should in some cases (e.g. a page that just says "click here") follow more than one level of links.

到了那个时候，垃圾邮件就像系统崩溃、电脑病毒或弹窗广告一样，成了一种只会困扰“懒人”的瘟疫——只要你肯花点心思选对软件，这些烦恼便与你无关。注 [1] 具备自动检索功能的过滤器（Auto-retrieving filters）需要具备处理重定向的能力；在某些特定场景下（比如页面上只孤零零写着“点击此处”时），它还应当具备深入追踪多级链接的能力。

---

Make sure too that the http requests are indistinguishable from those of popular Web browsers, including the order and referrer. If the response doesn't come back within x amount of time, default to some fairly high spam probability.

同时要确保 http 请求的特征与主流浏览器高度一致，无论是请求头顺序还是 referrer（来源地址）都要做到真假难辨。此外，一旦响应时长超过预设的 x 秒，系统应默认其具有极高的垃圾邮件（Spam）嫌疑。

---

Instead of making n constant, it might be a good idea to make it a function of the number of spams that have been seen mentioning the site.  This would add a further level of protection against abuse and accidents.

与其把 n 固定死，倒不如让它随站点在垃圾信息中出现的频率动态变化。这样一来，无论是面对恶意滥用还是无心之失，我们都能多上一道保险。

---

[2] The original version of this article used the term "whitelist" instead of "blacklist".  Though they were to work like blacklists, I preferred to call them whitelists because it might make them less vulnerable to legal attack.

[2] 在文章最初的版本中，我用的是“whitelist”而非“blacklist”。虽说这些名单在实际运作中更像黑名单，但我当时特意选择了“白名单”这个说法，主要是觉得这样在法律层面更稳妥，不容易授人以柄。

---

This just seems to have confused readers, though. There should probably be multiple blacklists.  A single point of failure would be vulnerable both to attack and abuse. Thanks to Brian Burton, Bill Yerazunis, Dan Giffin, Eric Raymond, and Richard Jowsey for reading drafts of this.

这一点似乎反而把读者绕晕了。其实，我们或许应该建立多重黑名单机制。毕竟，如果系统存在“单点故障”（single point of failure），就很容易沦为攻击的目标，甚至遭到滥用。最后，特别感谢 Brian Burton、Bill Yerazunis、Dan Giffin、Eric Raymond 以及 Richard Jowsey 对本文初稿的审阅。

---

FFB FAQ Japanese Translation A Perl FFB Lycos DDoS@Home

关于 FFB 常见问题的日文译版：一段围绕 Perl 语言、FFB 引擎以及 Lycos 平台 DDoS@Home 项目的往事

---
