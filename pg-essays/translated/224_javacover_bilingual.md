---
title: "Java's Cover"
title_zh: "Java 的封面"
slug: javacover
date: "April 2001"
url: https://www.paulgraham.com/javacover.html
---

# Java's Cover
## Java 的封面

This essay developed out of conversations I've had with several other programmers about why Java smelled suspicious.  It's not a critique of Java!  It is a case study of hacker's radar. Over time, hackers develop a nose for good (and bad) technology.

这篇文章的灵感，源自我与几位程序员老友关于“Java 为什么总让人感觉不太对劲”的闲谈。这并非是对 Java 的口诛笔伐，而是一次关于“黑客雷达”的深度复盘。毕竟在技术圈摸爬滚打久了，黑客们总能练就一种敏锐的直觉，一眼看穿技术的优劣。

---

I thought it might be interesting to try and write down what made Java seem suspect to me. Some people who've read this think it's an interesting attempt to write about something that hasn't been written about before.  Others say I will get in trouble for appearing to be writing about things I don't understand.  So, just in case it does any good, let me clarify that I'm not writing here about Java (which I have never used) but about hacker's radar (which I have thought about a lot).

我一直在想，把 Java 为什么让我感到“不靠谱”的原因写下来，或许是件挺有意思的事。读过此文的人评价不一：有人觉得这是一种新鲜的尝试，触及了前人未曾谈及的领域；也有人警告我，妄议自己并不精通的事物迟早会惹麻烦。因此，为了避免误解，我必须声明：这篇文章的核心并非 Java 本身（我从未用过它），而是关于黑客的“直觉雷达”（hacker's radar）——这才是我深入思考过的话题。

---

The aphorism "you can't tell a book by its cover" originated in the times when books were sold in plain cardboard covers, to be bound by each purchaser according to his own taste.  In those days, you couldn't tell a book by its cover.  But publishing has advanced since then: present-day publishers work hard to make the cover something you can tell a book by.

“人不可貌相”这句格言，最早其实源于书商只卖素面纸板书的年代，那时读者买回家后会按个人品味自行装订。在那个岁月中，封面的确无法透传书的灵魂。但如今出版业早已今非昔比：出版商们挖空心思设计封面，就是为了让你能一眼看透书的底蕴。

---

I spend a lot of time in bookshops and I feel as if I have by now learned to understand everything publishers mean to tell me about a book, and perhaps a bit more.  The time I haven't spent in bookshops I've spent mostly in front of computers, and I feel as if I've learned, to some degree, to judge technology by its cover as well.  It may be just luck, but I've saved myself from a few technologies that turned out to be real stinkers.

我常年流连于书店，久而久之，我自认已能洞察出版商在书里藏下的每一点心思，甚至能读出些言外之意。而那些没泡在书店的日子，我大多与电脑为伍，这让我多少练就了一套“以貌取物”的本事，去审视那些科技产品。或许是运气使然，这套直觉帮我躲过了不少后来被证明是烂摊子的坑人技术。

---

So far, Java seems like a stinker to me.  I've never written a Java program, never more than glanced over reference books about it, but I have a hunch that it won't be a very successful language. I may turn out to be mistaken; making predictions about technology is a dangerous business.  But for what it's worth, as a sort of time capsule, here's why I don't like the look of Java: 1. It has been so energetically hyped.  Real standards don't have to be promoted.  No one had to promote C, or Unix, or HTML.  A real standard tends to be already established by the time most people hear about it.  On the hacker radar screen, Perl is as big as Java, or bigger, just on the strength of its own merits.

就目前而言，Java 在我眼中并不怎么样。虽然我从未写过一行 Java 代码，对参考资料也仅是惊鸿一瞥，但我有种直觉，它不会成为那种真正大红大紫的语言。当然，我也可能看走眼，毕竟预测技术走向向来是个险招。但权当留个“时间胶囊”作见证，且听我说说为什么不看好 Java：首先，它的商业炒作实在太过火了。真正的标准（standard）从不需要靠推销上位。回想 C、Unix 或是 HTML，谁曾为它们摇旗呐喊？通常当大众听闻某个标准时，它早已凭实力站稳了脚跟。在黑客（hacker）的圈子里，Perl 哪怕只靠自身硬实力，其影响力也足以与 Java 平起平坐，甚至更胜一筹。

---

2. It's aimed low.  In the original Java white paper, Gosling explicitly says Java was designed not to be too difficult for programmers used to C.  It was designed to be another C++: C plus a few ideas taken from more advanced languages.  Like the creators of sitcoms or junk food or package tours, Java's designers were consciously designing a product for people not as smart as them.

2. 它的定位其实并不高。Gosling 在最初的 Java 白皮书中直言不讳：Java 的目标就是别让习惯了 C 语言的程序员觉得太难上手。它本质上是另一个版本的 C++，即在 C 的基础上拼凑了一些高级语言的特性。就像那些炮制情景喜剧、垃圾食品或廉价跟团游的商人一样，Java 的设计者们很清楚，他们是在降维打击，为那些智力水平不如自己的人打磨一款平庸的产品。

---

Historically, languages designed for other people to use have been bad:  Cobol, PL/I, Pascal, Ada, C++.  The good languages have been those that were designed for their own creators:  C, Perl, Smalltalk, Lisp.

回看历史，那些为了“别人”而设计的编程语言往往不尽如人意，比如 Cobol、PL/I、Pascal、Ada 和 C++。真正出类拔萃的语言，如 C、Perl、Smalltalk 和 Lisp，最初都是开发者为了解决自己的问题而悉心打磨的作品。

---

3. It has ulterior motives.  Someone once said that the world would be a better place if people only wrote books because they had something to say, rather than because they wanted to write a book. Likewise, the reason we hear about Java all the time is not because it has something to say about programming languages.  We hear about Java as part of a plan by Sun to undermine Microsoft.

3. 它的动机并不单纯。曾有人言，若写书者皆因言之有物而非求成书之名，世界定会美好许多。同理，Java 频繁出现在大众视野，并非因为它在编程语言领域有什么真知灼见，而仅仅是 Sun 公司为了瓦解 Microsoft（微软）霸权而布下的一枚棋子。

---

4. No one loves it.  C, Perl, Python, Smalltalk, and Lisp programmers love their languages.  I've never heard anyone say that they loved Java. 5. People are forced to use it.  A lot of the people I know using Java are using it because they feel they have to.  Either it's something they felt they had to do to get funded, or something they thought customers would want, or something they were told to do by management.  These are smart people; if the technology was good, they'd have used it voluntarily.

4. 它赢不来程序员的真心。无论是 C、Perl、Python，还是 Smalltalk 和 Lisp 的拥趸，对自己的语言都爱得深沉，但我从未听谁表白过自己有多爱 Java。
5. 大家用它，多半是出于身不由己。我认识的不少 Java 开发者其实都是在“负重前行”：要么觉得不用它就拿不到融资，要么觉得客户点名要这个，再不然就是迫于管理层的压力。这些开发者可都是聪明人；如果这技术本身足够出色，哪还需要别人拿鞭子赶呢？

---

6. It has too many cooks.  The best programming languages have been developed by small groups.  Java seems to be run by a committee. If it turns out to be a good language, it will be the first time in history that a committee has designed a good language.

6. 参与决策的人员过于冗杂。纵观历史，最出色的编程语言往往诞生于精干的小团队，而 Java 却像是在由一个庞大的委员会掌舵。如果它最终能证明自己是一门优秀的语言，那将打破历史定律——毕竟，还从未有过委员会能设计出真正顶尖语言的先例。

---

7. It's bureaucratic.  From what little I know about Java, there seem to be a lot of protocols for doing things.  Really good languages aren't like that.  They let you do what you want and get out of the way.

7. 它显得太“官僚主义”了。就我对手头这点 Java 知识的了解，它在处理问题时总有层出不穷的繁琐规矩。真正优秀的编程语言不该是这种风格，它们应当赋予你随心所欲的自由，而非成为你的绊脚石。

---

8. It's pseudo-hip.  Sun now pretends that Java is a grassroots, open-source language effort like Perl or Python.  This one just happens to be controlled by a giant company.  So the language is likely to have the same drab clunkiness as anything else that comes out of a big company.

8. 这种“弄潮儿”姿态纯属伪装。Sun 公司如今极力将 Java 包装成 Perl 或 Python 那样源于草根的开源语言，可它偏偏由一家商业巨头牢牢掌控。因此，这种语言难免沾染上大公司出品的那种通病：既沉闷乏味，又显得笨重不堪。

---

9. It's designed for large organizations.  Large organizations have different aims from hackers. They want languages that are (believed to be) suitable for use by large teams of mediocre programmers-- languages with features that, like the speed limiters in U-Haul trucks, prevent fools from doing too much damage.  Hackers don't like a language that talks down to them.  Hackers just want power.

9. 它是为大型组织量身定制的。而这类组织与黑客（Hackers）的追求截然不同：他们青睐那些（自认为）适合平庸团队大规模协作的语言。这些语言的特性就像 U-Haul 货车里的限速装置，唯一的初衷就是防止笨蛋捅出大娄子。但黑客绝不容忍一种居高临下的语言，他们想要的只有力量。

---

Historically, languages designed for large organizations (PL/I, Ada) have lost, while hacker languages (C, Perl) have won.  The reason: today's teenage hacker is tomorrow's CTO. 10. The wrong people like it.  The programmers I admire most are not, on the whole, captivated by Java.  Who does like Java?  Suits, who don't know one language from another, but know that they keep hearing about Java in the press; programmers at big companies, who are amazed to find that there is something even better than C++; and plug-and-chug undergrads, who are ready to like anything that might get them a job (will this be on the test?).  These people's opinions change with every wind.

纵观历史，那些为大厂量身打造的语言（如 PL/I、Ada）最终都败下阵来，反而是 C 和 Perl 这种“黑客语言”赢得了天下。道理很简单：今天的少年黑客，就是明天的 CTO。10. 喜欢它的人不对路。我最钦佩的那批程序员，大多对 Java 提不起兴趣。那到底谁在捧 Java？是那些对技术一窍不通、只因听媒体吹风就跟风的“西装管理层”；是大公司里那些发现居然有比 C++ 更好用的工具便大惊小怪的码农；还有那群为了混口饭吃、只要能找着工作就照单全收的“刷题党”大学生（他们还会问：这题考吗？）。这帮人的立场，从来都是随风倒的。

---

11. Its daddy is in a pinch.  Sun's business model is being undermined on two fronts.  Cheap Intel processors, of the same type used in desktop machines, are now more than fast enough for servers.  And FreeBSD seems to be at least as good an OS for servers as Solaris.

11. 它的老东家日子也不好过。Sun 的商业模式正面临腹背受敌的窘境：一方面，台式机标配的廉价 Intel 处理器在性能上已足以胜任服务器工作；另一方面，FreeBSD 作为服务器操作系统的表现，似乎已完全不逊色于 Solaris。

---

Sun's advertising implies that you need Sun servers for industrial strength applications.  If this were true, Yahoo would be first in line to buy Suns;  but when I worked there, the servers were all Intel boxes running FreeBSD.  This bodes ill for Sun's future.  If Sun runs into trouble, they could drag Java down with them.

Sun 在广告里宣扬，只有自家的服务器才撑得起工业级应用。可要是这话真站得住脚，Yahoo 早该带头抢购了；但我当年在 Yahoo 工作时，机房里全是跑着 FreeBSD 系统的 Intel 机器。这对 Sun 的前景可不是什么好兆头，一旦 Sun 难以为继，Java 恐怕也会被他们拉入泥潭。

---

12. The DoD likes it.  The Defense Department is encouraging developers to use Java. This seems to me the most damning sign of all.  The Defense Department does a fine (though expensive) job of defending the country, but they love plans and procedures and protocols.  Their culture is the opposite of hacker culture; on questions of software they will tend to bet wrong.  The last time the DoD really liked a programming language, it was Ada.

12. 美国国防部（DoD）的青睐。国防部正大力推广 Java，这在我眼中反而是最不祥的预兆。不可否认，国防部在卫国事业上卓有成效（尽管代价昂贵），但他们骨子里痴迷于繁文缛节、规章流程和严苛协议。这种文化底色与追求灵活创新的黑客文化（hacker culture）格格不入。在软件决策上，他们几乎总是站错队——想想看，上一个让他们如此钟情的编程语言还是 Ada。

---

Bear in mind, this is not a critique of Java, but a critique of its cover.  I don't know Java well enough to like it or dislike it.  This is just an explanation of why I don't find that I'm eager to learn it.

先声明一点，我并非在针对 Java 这门语言，而是在吐槽它的“第一印象”。我对 Java 的了解尚浅，还不足以对其评头论足；我只是想聊聊，为什么它至今都没能激起我想去深入学习的欲望。

---

It may seem cavalier to dismiss a language before you've even tried writing programs in it.  But this is something all programmers have to do.  There are too many technologies out there to learn them all.  You have to learn to judge by outward signs which will be worth your time.  I have likewise cavalierly dismissed Cobol, Ada, Visual Basic, the IBM AS400, VRML, ISO 9000, the SET protocol, VMS, Novell Netware, and CORBA, among others.  They just smelled wrong.

还没动笔写过一行代码就对一门语言嗤之以鼻，这听起来或许有些傲慢，但却是每个程序员的必修课。面对浩如烟海的技术，谁也没法面面俱到，你必须练就一种本事：仅凭表象就能嗅出哪些才值得挥霍光阴。就像我也曾“傲慢地”枪毙掉 Cobol、Ada、Visual Basic、IBM AS400、VRML、ISO 9000、SET 协议、VMS、Novell Netware 以及 CORBA 等一众技术。没别的原因，纯粹是它们散发出的气息不对味。

---

It could be that in Java's case I'm mistaken.  It could be that a language promoted by one big company to undermine another, designed by a committee for a "mainstream" audience, hyped to the skies, and beloved of the DoD, happens nonetheless to be a clean, beautiful, powerful language that I would love programming in.  It could be, but it seems very unlikely.

或许我对 Java 的看法有误。按理说，一种由巨头公司为了打压对手而催生、由委员会针对“主流”大众口味定制、被炒作到无以复加，甚至深受美国国防部（DoD）青睐的语言，竟然能同时保持简洁、优美与强大，甚至让我爱不释手？这种可能性固然存在，但怎么看都极其微乎其微。

---

Trevor Re: Java's Cover Berners-Lee Re: Java Being Popular Sun Internal Memo 2005: BusinessWeek Agrees Japanese Translation

Trevor 对 Java 封面报道的回应：Berners-Lee 谈 Java 的盛行。2005 年 Sun 公司内部备忘录：连《商业周刊》(BusinessWeek) 也深表认同（附日文译文）

---
