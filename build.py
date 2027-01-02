"""Builds the Unveiled FC legal site (English and Arabic) into the folder given as the first argument."""
import json
import os
import sys

OUT = sys.argv[1]
BASE = "https://unveiled-fc-app.github.io/"
DATE_EN = "31 December 2026"
DATE_AR = "31 ديسمبر 2026"
TERMS_DATE_EN = "2 January 2027"
TERMS_DATE_AR = "2 يناير 2027"

EMAIL = "unveiledfc@gmail.com"
CONTACT_EN = f'<p>For any issue or question, email us at <a href="mailto:{EMAIL}">{EMAIL}</a>. If you write to us, we use your email address and message only to answer you, and we delete them once your request is settled.</p>'
CONTACT_AR = f'<p>لأي مشكلة أو سؤال، راسلنا على <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>. إذا راسلتنا، نستخدم بريدك ورسالتك للرد عليك فقط، ونحذفهما بعد إنهاء طلبك.</p>'

NAV = {
    "en": [("", "Home"), ("privacy/", "Privacy Policy"), ("terms/", "Terms of Use"), ("support/", "Support")],
    "ar": [("", "الرئيسية"), ("privacy/", "سياسة الخصوصية"), ("terms/", "شروط الاستخدام"), ("support/", "الدعم")],
}

PAGES = {}

# ---------------------------------------------------------------- Home
PAGES[""] = {
    "en": ("Unveiled FC", "Legal and support pages for Unveiled FC, the football guessing game.", f"""
<section class="hero">
<h1>Unveiled FC</h1>
<p class="lead">A football guessing game for iPhone and iPad, in English and Arabic. Name the footballer from their clubs in <strong>Footsteps</strong>, or from three clues in <strong>Who am I?</strong></p>
</section>
<ul class="links">
<li><a href="privacy/">Privacy Policy</a>: what the app keeps, why, and how to delete it.</li>
<li><a href="terms/">Terms of Use</a>: the rules for using the app.</li>
<li><a href="support/">Support</a>: help and common questions.</li>
<li><a href="delete-account/">Delete your account</a>: how to remove your account and games.</li>
</ul>
"""),
    "ar": ("لاعب الظل", "صفحات الخصوصية والشروط والدعم للعبة لاعب الظل.", f"""
<section class="hero">
<h1>لاعب الظل</h1>
<p class="lead">لعبة تخمين كروية للآيفون والآيباد، بالعربية والإنجليزية. اعرف اللاعب من أنديته في <strong>مشوار نجم</strong>، أو من ثلاثة تلميحات في <strong>اكتشف النجم</strong>.</p>
</section>
<ul class="links">
<li><a href="privacy/">سياسة الخصوصية</a>: ما يحفظه التطبيق ولماذا، وكيف تحذفه.</li>
<li><a href="terms/">شروط الاستخدام</a>: قواعد استخدام التطبيق.</li>
<li><a href="support/">الدعم</a>: المساعدة والأسئلة الشائعة.</li>
<li><a href="delete-account/">حذف حسابك</a>: كيف تحذف حسابك ومبارياتك.</li>
</ul>
"""),
}

# ---------------------------------------------------------------- Privacy
PAGES["privacy/"] = {
    "en": ("Privacy Policy", "What Unveiled FC keeps, why, who handles it, how long it is kept and how to delete it.", f"""
<h1>Privacy Policy</h1>
<p class="meta">Effective date: {DATE_EN}</p>
<p class="lead">This policy explains what the Unveiled FC app for iPhone and iPad (Arabic name: لاعب الظل; “the app”) keeps, why, who else handles it, how long it is kept and the rights you have. Unveiled FC (“we”, “us”) is responsible for your data. <a href="#contact">Section 11</a> says who publishes it.</p>

<div class="note">
<h2>The short version</h2>
<ul>
<li>You play as a <strong>guest</strong>. The app makes a random username and password for you. If you like, you can connect Apple or Google, so you can open your games on another phone. We never keep your name, email, phone number or birth date.</li>
<li>We keep whether you are 18 or over, your app language, and your games with the scores, ratings and progress that come from them.</li>
<li>In friend rooms and ranked, other players see your scores but <strong>never a name</strong>. There is no chat.</li>
<li>Your nickname, kit and settings stay <strong>on your device</strong>.</li>
<li>Ads are <strong>never personalised</strong>. We do not track you across apps and the app never asks for permission to track.</li>
<li>If you buy something, Apple takes the payment. We keep only what you own, <strong>never your card</strong>.</li>
<li>We use no outside analytics tools. We never sell your data.</li>
<li>Delete your account any time in the app: <strong>Settings › Account › Delete account</strong>.</li>
</ul>
</div>

<h2 id="collect">1. What we keep and why</h2>
<div class="table-wrap"><table>
<thead><tr><th scope="col">Data</th><th scope="col">Why</th><th scope="col">Where</th></tr></thead>
<tbody>
<tr><th scope="row">Guest sign-in</th><td>A random username and password the app creates, so the server knows which games are yours. We store the password only in scrambled (hashed) form.</td><td>Your device (Keychain) and our server</td></tr>
<tr><th scope="row">Apple or Google sign-in (only if you connect it)</th><td>The ID that Apple or Google gives us for you, so you can open your games on another phone. The app asks Apple for no name and no email. Google sends your name, email and picture along with its ID; our server does not read or keep them. Once you connect, the random guest username and password are deleted.</td><td>Our server. Your device (Keychain) keeps only which one you connected</td></tr>
<tr><th scope="row">Age group</th><td>Whether you are 18 or over, so the app can treat players under 18 appropriately. We never keep your birth date or exact age.</td><td>Our server</td></tr>
<tr><th scope="row">App language</th><td>English or Arabic, so clues and names arrive in your language.</td><td>Our server</td></tr>
<tr><th scope="row">Your games</th><td>Matches (solo, daily, friend room and ranked), rounds, guesses, points, daily puzzle results, statistics, how many free and ranked games you started today, and when each happened. The server uses them to run each game fairly, show your history and statistics, and apply the daily limits.</td><td>Our server</td></tr>
<tr><th scope="row">Progress</th><td>Experience points, level, badges, the footballers you have named, daily streaks and weekly missions, worked out from your games. The server keeps them even while the app does not show them yet, so your progress is there when it does.</td><td>Our server</td></tr>
<tr><th scope="row">Friend rooms</th><td>The room’s code and settings, who is in it, each player’s seat number and who the host is, so friends can play the same match. The room is deleted when everyone leaves or nothing happens for a while. Its matches stay with your games.</td><td>Our server</td></tr>
<tr><th scope="row">Ranked</th><td>For each game and monthly season: your rating, placement matches, wins and matches played, used to find you a fair rival and to build the leaderboard. While you search for a rival, we also keep your place in the queue.</td><td>Our server</td></tr>
<tr><th scope="row">Connection status</th><td>In a room or ranked, when the app last contacted us and whether you are away, so a match does not wait for someone who has left. The time of last contact is deleted shortly after you leave.</td><td>Our server</td></tr>
<tr><th scope="row">App check and sign-in limits</th><td>To stop floods of fake accounts, the server may use Apple’s App Attest to check that a sign-in comes from a genuine copy of the app. It checks a one-time key and certificate and does not store them. A random code for the check is deleted within minutes, and we keep only daily totals of the results. The server also limits sign-ins from the same internet address: our database keeps a group number shared by very many addresses, not the address itself.</td><td>Our server</td></tr>
<tr><th scope="row">Extra-game codes</th><td>If the app offers an extra game for watching an ad, it uses a single-use code. Google confirms to our server that the ad finished. The code names no one.</td><td>Our server</td></tr>
<tr><th scope="row">Purchases</th><td>What you own: Pro and which plan, when a subscription ends, and Remove ads, so the app can turn them on. We also count how many people own each, as a number only. We never receive your card or your name, or which Apple Account paid.</td><td>Our server and RevenueCat (section 4)</td></tr>
<tr><th scope="row">Feedback and reports</th><td>If you send feedback, a problem or a mistake: its type, what you write (up to 500 characters), the date, your app version and language, your account’s random ID in the app and, for a mistake, the reason you chose and the game and puzzle. We use it to fix and improve the app. Please don’t write personal details in it. We cannot reply, because we have no contact details for you.</td><td>Our server, for 90 days</td></tr>
<tr><th scope="row">Totals</th><td>From the data above we count totals: how many players there are and which language they use, how many joined each day, how many played each day and in the last 7 and 30 days, how many new players came back the next day and a week later, how many play as a guest or have connected Apple or Google, how many matches were played in each game and mode and by how many people, how many people used up their free games or ranked matches or got an extra game for an ad, how many matches a lower daily limit would have stopped, how searches for a ranked rival ended and how long they took, and how often a puzzle was solved. We also estimate how much of our server the games use. The totals hold no ID. Three of them may be shown exactly, however small: how many players there are, how many joined today and how many played today. We never show any of the others listed here with fewer than 10 people. We use them to choose puzzles, set the free limits, plan our costs and improve the app.</td><td>Our server</td></tr>
<tr><th scope="row">Nickname, kit and settings</th><td>Your nickname, kit colours, game settings, appearance and reminder time.</td><td>Your device only, never sent to us</td></tr>
</tbody>
</table></div>

<h3 id="others">What other players see</h3>
<ul>
<li><strong>In a friend room:</strong> your seat number (such as “Player 3”), whether you are the host, your score, rounds won, guesses left, and whether you are away.</li>
<li><strong>In a ranked match:</strong> you appear as “Rival”, with your division, score, guesses left, and whether you are away or left the match.</li>
<li><strong>On the leaderboard:</strong> your position, division and rating. You appear as “Player”, without a name.</li>
</ul>
<p>Other players never see your nickname or what you guessed, though in a live match they see who won each round. Players cannot send each other messages in the app. A room invite contains only the room’s code, and you choose who gets it.</p>

<h2 id="not">2. What we do not collect</h2>
<p>No real name, email, phone number, birth date, payment card, contacts, photos or precise location. No advertising identifier (IDFA): the app never asks for permission to track. We use no outside analytics tools and no tracking tools. We do not sell your data or use it for advertising profiles. Apart from us, only the companies in section 4 handle it, and other players see only what section 1 lists.</p>

<h2 id="ads">3. Ads</h2>
<p>The free version shows ads from <strong>Google AdMob</strong>. Every ad request asks for <strong>non-personalised ads</strong>, so ads are not based on your past behaviour. To show and count ads, limit how often you see the same one and prevent fraud, Google may use an identifier that is not the advertising ID and a rough location worked out from your internet connection. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>.</p>
<p>In the European Economic Area, the United Kingdom and Switzerland, Google’s consent form appears before any ad. You can change your choice any time in <strong>Settings › Privacy and ads › Ad privacy choices</strong>.</p>

<h2 id="providers">4. Who else handles your data</h2>
<ul>
<li><strong>Convex</strong> (Convex, Inc., United States) runs our server and database. Your data is stored in the European Union (Ireland).</li>
<li><strong>Google</strong> (Google LLC and Google Ireland Ltd) shows ads, as described in section 3. If you choose Continue with Google, it also signs you in, and it learns that you use this app and sees your internet address. Google says its sign-in software can also collect your phone number, approximate location, a device ID and how you use it, for signing you in and for its own analytics. We do not receive any of that.</li>
<li><strong>RevenueCat</strong> (RevenueCat, Inc., United States) checks purchases with Apple and tells our server what you own. The app contacts it only when you open a store screen, or at launch while a purchase is still waiting to be confirmed. It receives a random ID, basic details such as your device model, iOS version, app version and languages, your App Store country, and what you bought. As with any internet service, it also receives your internet address, which can show your country. It never receives your name or card.</li>
<li><strong>Apple</strong> takes payments for purchases, distributes the app and provides App Attest, the check described in section 1. If the check is not available on your device, you can still play. If you choose Continue with Apple, it also signs you in. It then tells us if you stop using your Apple Account with the app or delete it, and we delete your account in the app. If you also connected Google, we delete only the ID from Apple. If you chose to share analytics with app developers in your iPhone or iPad settings, Apple sends us anonymous crash reports. You can turn this off in Settings › Privacy &amp; Security › Analytics &amp; Improvements.</li>
<li><strong>GitHub</strong> (GitHub, Inc., United States) hosts this website, including the page a shared link or room invite opens when the app is not installed. GitHub logs visitors’ internet addresses for security. We do not see those logs.</li>
</ul>
<p>Daily reminders are scheduled on your device. No push notification token is sent to us.</p>
<p>Convex and RevenueCat handle data for us, under their data processing terms. Google, Apple and GitHub also decide for themselves how they use what they receive, under their own privacy policies.</p>
<p><strong>Your data leaves your country.</strong> Our server is in Ireland wherever you play, and some of these companies are in the United States. For data that leaves the European Economic Area or the United Kingdom, their terms include safeguards such as the European Commission’s standard contractual clauses. Email us if you want to know more about them.</p>

<h2 id="bases">5. Legal bases</h2>
<p>Where laws such as the EU and UK GDPR or Saudi Arabia’s Personal Data Protection Law ask for a legal basis, we rely on:</p>
<ul>
<li><strong>providing the service you asked for</strong>: your sign-in, language, games, progress, friend rooms, ranked and purchases;</li>
<li><strong>legitimate interests</strong>: keeping the game fair and secure (including the app check, sign-in limits and connection status), preventing abuse, fixing crashes, using the feedback and reports you choose to send, and counting totals without IDs to choose puzzles, set the free limits, plan our costs and improve the app;</li>
<li><strong>consent</strong> for ads where the law requires it, which you can withdraw any time (section 3).</li>
</ul>

<h2 id="keep">6. How long we keep it and how to delete it</h2>
<p>We keep your data until you delete your account, except feedback and reports, which we delete after 90 days. To delete your account, open the app and go to <strong>Settings › Account › Delete account</strong> (see <a href="../delete-account/">Delete your account</a>).</p>
<ul>
<li>Your sign-in and profile are deleted immediately, including the ID from Apple or Google. If you connected Apple, it asks you to confirm, and we cancel the app’s permission with Apple. If that does not work, the app tells you how to remove it in your iPhone settings.</li>
<li>Your games, results, statistics, ratings and progress are deleted within 30 days, and you leave the leaderboard.</li>
<li>Our record of what you own, and any feedback and reports you sent, are also deleted within 30 days, and we ask RevenueCat to delete its record. Apple keeps its own record of your purchases.</li>
<li><strong>Deleting your account does not cancel a subscription.</strong> Cancel it in your App Store settings, or Apple keeps charging for it.</li>
<li>Two things may remain: the scrambled copy of the random guest password, and your final score in the result of a rival you played in ranked. Neither can be linked to you.</li>
<li>Totals we have already counted (section 1) stay. They hold no ID.</li>
</ul>
<p>If you delete the app without deleting your account first, your games stay on our server, linked to a random guest account that names no one or, if you connected Apple or Google, to the ID it gave us. Then you can sign in again on any phone and delete them.</p>

<h2 id="children">7. Children</h2>
<p>You must be 13 or older to play, and the app asks your age group before it makes any account. If you say you are under 13, the app does not let you continue and makes no guest account. A mark stays on the device, and is never sent to us, so that the app does not ask again. We do not knowingly keep data about children under 13. If you say you are 13 to 17, the app asks for a parent or guardian to agree before you play. We do not keep a record of that agreement. Every player gets non-personalised ads, and we ask Google to apply its protections for teens to every player, so it does not learn your age group from us. In friend rooms and ranked, no names are shown and players cannot message each other.</p>
<p>In some countries you must be older than 13 to agree to the use of your data yourself: up to 16 in parts of the European Union, and up to 18 in Egypt and Saudi Arabia. If you are younger than that, ask a parent or guardian to agree before you play, and to make the ad choice for you if Google’s consent form appears. If you believe a child under 13 is playing, email us.</p>
<p><strong>Apple’s age range.</strong> Where Apple tells the app that the law requires it, for example in some US states, the app also asks Apple for your age range: under 13, 13 to 17, or 18 and over. We never receive your birth date. If Apple’s range is younger than your answer, the app asks you to choose your age group again or to correct your age in your Apple Account. If the range is under 13, it stops and leaves only the mark described above. The app uses the range only while you set up the game, on your device. We do not save it, send it to our server or share it with Google. What we keep is your own answer: 18 or over, or not.</p>

<h2 id="rights">8. Your rights</h2>
<p>You can use these rights wherever you live:</p>
<ul>
<li><strong>See</strong> the data we keep about you and get a copy of it, in a common machine-readable format if you ask.</li>
<li><strong>Correct</strong> data that is wrong.</li>
<li><strong>Delete</strong> your account and its data. You can do this yourself in the app (section 6).</li>
<li><strong>Object</strong> to uses based on our legitimate interests, or ask us to <strong>restrict</strong> how we use your data.</li>
<li><strong>Withdraw consent</strong> for ads at any time (section 3). This does not affect what was done before.</li>
</ul>
<p>To use them, email us (section 11). We answer within one month, or within 45 days in the United States, and we tell you if the law allows us more time and we need it. It is free, and we will not treat you differently for asking. Your account does not carry your name or email, so we may ask for details of your games to find yours. If we still cannot tell which account is yours, we may not be able to act on an email request, but you can delete the account yourself in the app.</p>
<p>We do not make decisions based only on automated processing that have legal or similarly significant effects on you.</p>
<p><strong>Complaints.</strong> If you think we have handled your data wrongly, email us and say it is a complaint. We confirm within 30 days that we have it, look into it without undue delay and tell you the outcome.</p>
<p>You can also complain to your data protection authority, for example the Personal Data Protection Center in Egypt, SDAIA in Saudi Arabia, <a href="https://www.edpb.europa.eu/about-edpb/about-edpb/members_en">the authority in your EU country</a> or the ICO in the United Kingdom.</p>
<p><strong>United States:</strong> we do not sell your personal data, share it for targeted advertising or use it for profiling. We do not track you across other apps or websites, so a “Do Not Track” signal changes nothing. If we refuse a request, you can ask us to look at it again.</p>

<h2 id="security">9. Security</h2>
<p>All traffic between the app and our server is encrypted. Your guest sign-in is kept in your device’s Keychain, and the server stores only a hashed password. The server, not the app, decides game results and scores. Only the developer can reach the production server, and that access is protected by multi-factor authentication.</p>
<p>If a data breach is likely to put you at risk, we will tell the authorities and the affected players as the law requires, including the authority within 72 hours where the GDPR or the UK GDPR applies. Because we have no contact details for players, we would tell you on this website and, where we can, in the app. To report a security problem, email us (section 11).</p>

<h2 id="changes">10. Changes to this policy</h2>
<p>If we change this policy, we will update the date at the top. If a change affects what we collect or how we use it, we will tell you in the app first.</p>

<h2 id="contact">11. Contact</h2>
<p>Unveiled FC is published by Noor El-Din Walid, an independent developer, who is the data controller.</p>
{CONTACT_EN}
<h3 id="eu">If you are in the EU or the UK</h3>
<p>If you are in the European Economic Area or the United Kingdom, or you are a data protection authority there, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> about anything to do with personal data. We have no office in the EU or the UK.</p>
"""),
    "ar": ("سياسة الخصوصية", "ما يحفظه لاعب الظل ولماذا، ومن يتعامل معه، ومدة حفظه، وكيف تحذفه.", f"""
<h1>سياسة الخصوصية</h1>
<p class="meta">تاريخ السريان: {DATE_AR}</p>
<p class="lead">توضح هذه السياسة ما يحفظه تطبيق لاعب الظل للآيفون والآيباد (الاسم الإنجليزي: Unveiled FC؛ «التطبيق») ولماذا، ومن يتعامل معه أيضًا، ومدة حفظه، وحقوقك. لاعب الظل («نحن») هو المسؤول عن بياناتك. ويوضح <a href="#contact">القسم 11</a> من ينشره.</p>

<div class="note">
<h2>باختصار</h2>
<ul>
<li>تلعب <strong>كضيف</strong>. ينشئ التطبيق لك اسم مستخدم وكلمة مرور عشوائيين. ويمكنك إن أردت ربط Apple أو Google لتفتح مبارياتك على هاتف آخر. لا نحتفظ أبدًا باسمك أو بريدك أو رقم هاتفك أو تاريخ ميلادك.</li>
<li>نحفظ هل عمرك 18 سنة أو أكثر، ولغة التطبيق، ومبارياتك وما ينتج عنها من نقاط وتصنيف وتقدّم.</li>
<li>في غرف الأصدقاء ومباريات التصنيف، يرى اللاعبون الآخرون نقاطك، <strong>ولا يرون أي اسم أبدًا</strong>. ولا توجد محادثة.</li>
<li>لقبك وقميصك وإعداداتك تبقى <strong>على جهازك</strong>.</li>
<li>الإعلانات <strong>غير مخصّصة أبدًا</strong>. لا نتتبعك عبر التطبيقات، ولا يطلب التطبيق إذن التتبع.</li>
<li>إذا اشتريت شيئًا، تتولى Apple الدفع. ولا نحفظ إلا ما تملكه، <strong>ولا نحفظ بطاقتك أبدًا</strong>.</li>
<li>لا نستخدم أدوات تحليلات خارجية. لا نبيع بياناتك أبدًا.</li>
<li>احذف حسابك متى شئت من التطبيق: <strong>الإعدادات › الحساب › حذف الحساب</strong>.</li>
</ul>
</div>

<h2 id="collect">1. ما نحفظه ولماذا</h2>
<div class="table-wrap"><table>
<thead><tr><th scope="col">البيانات</th><th scope="col">السبب</th><th scope="col">المكان</th></tr></thead>
<tbody>
<tr><th scope="row">دخول الضيف</th><td>اسم مستخدم وكلمة مرور عشوائيان ينشئهما التطبيق، ليعرف الخادم أي المباريات لك. نحفظ كلمة المرور مشفّرة تشفيرًا أحادي الاتجاه فقط.</td><td>جهازك (سلسلة المفاتيح) وخادمنا</td></tr>
<tr><th scope="row">الدخول عبر Apple أو Google (فقط إذا ربطته)</th><td>المعرّف الذي تمنحنا إياه Apple أو Google لك، لتفتح مبارياتك على هاتف آخر. لا يطلب التطبيق من Apple اسمًا ولا بريدًا. وترسل Google اسمك وبريدك وصورتك مع المعرّف، ولا يقرؤها خادمنا ولا يحتفظ بها. وبعد الربط يُحذف اسم مستخدم الضيف وكلمة مروره العشوائيان.</td><td>خادمنا. ويحفظ جهازك (سلسلة المفاتيح) فقط أيهما ربطت</td></tr>
<tr><th scope="row">الفئة العمرية</th><td>هل عمرك 18 سنة أو أكثر، ليتعامل التطبيق مع اللاعبين دون 18 بما يناسبهم. لا نحفظ تاريخ ميلادك ولا عمرك بالضبط.</td><td>خادمنا</td></tr>
<tr><th scope="row">لغة التطبيق</th><td>العربية أو الإنجليزية، لتصلك التلميحات والأسماء بلغتك.</td><td>خادمنا</td></tr>
<tr><th scope="row">مبارياتك</th><td>المباريات (الفردية واليومية وغرف الأصدقاء والتصنيف) والجولات والتخمينات والنقاط ونتائج اللغز اليومي والإحصاءات، وعدد المباريات المجانية ومباريات التصنيف التي بدأتها اليوم، ووقت كل منها. يستخدمها الخادم ليدير كل مباراة بعدل، ويعرض سجلك وإحصاءاتك، ويطبّق الحدود اليومية.</td><td>خادمنا</td></tr>
<tr><th scope="row">التقدّم</th><td>نقاط الخبرة والمستوى والشارات واللاعبون الذين عرفتهم وسلسلة الأيام المتتالية والمهام الأسبوعية، وكلها محسوبة من مبارياتك. يحفظها الخادم حتى إن لم يعرضها التطبيق بعد، لتجد تقدّمك حين يعرضها.</td><td>خادمنا</td></tr>
<tr><th scope="row">غرف الأصدقاء</th><td>رمز الغرفة وإعداداتها، ومن فيها، ورقم مقعد كل لاعب، ومن المضيف، ليلعب الأصدقاء المباراة نفسها. تُحذف الغرفة عندما يغادرها الجميع أو يطول توقفها. وتبقى مبارياتها ضمن مبارياتك.</td><td>خادمنا</td></tr>
<tr><th scope="row">مباريات التصنيف</th><td>لكل لعبة وكل موسم شهري: نقاط تصنيفك والمباريات التمهيدية وانتصاراتك وعدد مبارياتك، لنجد لك منافسًا مناسبًا ونبني لوحة الترتيب. وأثناء البحث عن منافس، نحفظ أيضًا مكانك في قائمة الانتظار.</td><td>خادمنا</td></tr>
<tr><th scope="row">حالة الاتصال</th><td>في الغرف ومباريات التصنيف: آخر وقت اتصل فيه التطبيق بنا، وهل أنت غائب، كي لا تنتظر المباراة من غادرها. يُحذف وقت آخر اتصال بعد مغادرتك بقليل.</td><td>خادمنا</td></tr>
<tr><th scope="row">فحص التطبيق وحدود الدخول</th><td>لمنع سيل الحسابات الوهمية، قد يستخدم الخادم خدمة App Attest من Apple للتأكد من أن الدخول يأتي من نسخة أصلية من التطبيق. يفحص الخادم مفتاحًا وشهادة يُستخدمان مرة واحدة ولا يحفظهما. ويُحذف الرمز العشوائي الخاص بالفحص خلال دقائق، ولا نحفظ إلا أعدادًا يومية إجمالية للنتائج. ويحدّ الخادم أيضًا من مرات الدخول من عنوان الإنترنت نفسه: تحفظ قاعدة بياناتنا رقم مجموعة تشترك فيها عناوين كثيرة جدًا، لا العنوان نفسه.</td><td>خادمنا</td></tr>
<tr><th scope="row">رموز المباراة الإضافية</th><td>إذا عرض التطبيق مباراة إضافية مقابل مشاهدة إعلان، فإنه يستخدم رمزًا صالحًا لمرة واحدة. تؤكد Google لخادمنا أن الإعلان انتهى. الرمز لا يحدد هوية أحد.</td><td>خادمنا</td></tr>
<tr><th scope="row">المشتريات</th><td>ما تملكه: برو وخطته، وموعد انتهاء الاشتراك، وإزالة الإعلانات، ليفعّلها التطبيق لك. ونحسب أيضًا عدد من يملك كلًّا منها، كرقم فقط. لا تصلنا بطاقتك ولا اسمك أبدًا، ولا نعرف أي حساب Apple دفع.</td><td>خادمنا وRevenueCat (القسم 4)</td></tr>
<tr><th scope="row">الآراء والبلاغات</th><td>إذا أرسلت رأيًا أو مشكلة أو خطأ، نحفظ نوعه، وما تكتبه (حتى 500 حرف)، والتاريخ، وإصدار التطبيق ولغته، والمعرّف العشوائي لحسابك في التطبيق، ونحفظ مع بلاغ الخطأ السبب الذي اخترته واللعبة واللغز. نستخدمها لإصلاح التطبيق وتحسينه. من فضلك لا تكتب فيها بيانات شخصية. ولا يمكننا الرد لأننا لا نملك وسيلة تواصل معك.</td><td>خادمنا، لمدة 90 يومًا</td></tr>
<tr><th scope="row">الأرقام الإجمالية</th><td>من البيانات أعلاه نحسب أرقامًا إجمالية: عدد اللاعبين ولغاتهم، وعدد من انضموا كل يوم، وعدد من لعبوا كل يوم وفي آخر 7 أيام وآخر 30 يومًا، وعدد اللاعبين الجدد الذين عادوا في اليوم التالي وبعد أسبوع، وعدد من يلعبون كضيوف ومن ربطوا Apple أو Google، وعدد المباريات في كل لعبة وكل طور وعدد من لعبوها، وعدد من استنفدوا مبارياتهم المجانية أو مباريات التصنيف أو حصلوا على مباراة إضافية مقابل إعلان، وعدد المباريات التي كان سيمنعها حدّ يومي أقل، ونتائج البحث عن منافس في التصنيف ومدته، ونسبة حل كل لغز. ونقدّر أيضًا مقدار ما تستهلكه الألعاب من خادمنا. لا تحمل هذه الأرقام أي معرّف. وقد نعرض ثلاثة منها بدقة مهما كانت صغيرة: عدد اللاعبين، وعدد من انضموا اليوم، وعدد من لعبوا اليوم. ولا نُظهر أبدًا أي رقم آخر من هذه الأرقام يخص أقل من 10 أشخاص. نستخدمها لاختيار الألغاز وتحديد الحدود المجانية وتخطيط تكاليفنا وتحسين التطبيق.</td><td>خادمنا</td></tr>
<tr><th scope="row">اللقب والقميص والإعدادات</th><td>لقبك وألوان قميصك وإعدادات اللعب والمظهر ووقت التذكير.</td><td>جهازك فقط، ولا تُرسل إلينا</td></tr>
</tbody>
</table></div>

<h3 id="others">ما يراه اللاعبون الآخرون</h3>
<ul>
<li><strong>في غرفة الأصدقاء:</strong> رقم مقعدك (مثل «اللاعب 3»)، وهل أنت المضيف، ونقاطك، والجولات التي فزت بها، والتخمينات المتبقية لك، وهل أنت غائب.</li>
<li><strong>في مباراة التصنيف:</strong> تظهر باسم «المنافس»، مع درجتك ونقاطك والتخمينات المتبقية لك، وهل أنت غائب أو غادرت المباراة.</li>
<li><strong>في لوحة الترتيب:</strong> مركزك ودرجتك ونقاط تصنيفك. وتظهر باسم «لاعب» دون أي اسم.</li>
</ul>
<p>لا يرى اللاعبون الآخرون لقبك ولا تخميناتك أبدًا، لكنهم يرون في المباراة المباشرة من فاز بكل جولة. ولا يمكن للاعبين تبادل الرسائل داخل التطبيق. لا تحتوي دعوة الغرفة إلا على رمزها، وأنت من يختار من تصله.</p>

<h2 id="not">2. ما لا نجمعه</h2>
<p>لا اسم حقيقي ولا بريد إلكتروني ولا رقم هاتف ولا تاريخ ميلاد ولا بطاقة دفع ولا جهات اتصال ولا صور ولا موقع دقيق. لا معرّف إعلانات (IDFA): لا يطلب التطبيق إذن التتبع أبدًا. لا نستخدم أدوات تحليلات خارجية ولا أدوات تتبع. لا نبيع بياناتك ولا نستخدمها لبناء ملفات إعلانية. لا يتعامل معها غيرنا إلا الشركات المذكورة في القسم 4، ولا يرى اللاعبون الآخرون إلا ما يذكره القسم 1.</p>

<h2 id="ads">3. الإعلانات</h2>
<p>تعرض النسخة المجانية إعلانات من <strong>Google AdMob</strong>. كل طلب إعلان يطلب <strong>إعلانات غير مخصّصة</strong>، فلا تعتمد الإعلانات على سلوكك السابق. لعرض الإعلانات وعدّها، والحد من تكرار الإعلان نفسه، ومنع الاحتيال، قد تستخدم Google معرّفًا غير معرّف الإعلانات وموقعًا تقريبيًا يُستنتج من اتصالك بالإنترنت. اطّلع على <a href="https://policies.google.com/technologies/partner-sites?hl=ar">كيف تستخدم Google المعلومات من التطبيقات التي تستخدم خدماتها</a>.</p>
<p>في المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا، يظهر نموذج موافقة Google قبل أي إعلان. يمكنك تغيير اختيارك متى شئت من <strong>الإعدادات › الخصوصية والإعلانات › خيارات خصوصية الإعلانات</strong>.</p>

<h2 id="providers">4. من يتعامل مع بياناتك أيضًا</h2>
<ul>
<li><strong>Convex</strong> (شركة Convex, Inc. في الولايات المتحدة) تشغّل خادمنا وقاعدة بياناتنا. تُحفظ بياناتك في الاتحاد الأوروبي (أيرلندا).</li>
<li><strong>Google</strong> (Google LLC وGoogle Ireland Ltd) تعرض الإعلانات كما في القسم 3. وإذا اخترت المتابعة باستخدام Google، فهي تسجّل دخولك أيضًا، وتعرف أنك تستخدم هذا التطبيق، ويصلها عنوانك على الإنترنت. وتقول Google إن برنامج تسجيل الدخول الخاص بها قد يجمع أيضًا رقم هاتفك وموقعك التقريبي ومعرّف جهازك وطريقة استخدامك له، لتسجيل دخولك ولتحليلاتها الخاصة. لا يصلنا شيء من ذلك.</li>
<li><strong>RevenueCat</strong> (شركة RevenueCat, Inc. في الولايات المتحدة) تتحقق من المشتريات مع Apple وتخبر خادمنا بما تملكه. لا يتصل بها التطبيق إلا عندما تفتح إحدى شاشات المتجر، أو عند تشغيله ما دامت هناك عملية شراء تنتظر التأكيد. يصلها معرّف عشوائي، وتفاصيل أساسية مثل طراز جهازك وإصدار iOS وإصدار التطبيق ولغاتك، وبلد حسابك في App Store، وما اشتريته. وكأي خدمة على الإنترنت، يصلها أيضًا عنوانك على الإنترنت، وقد يدل على بلدك. ولا يصلها اسمك ولا بطاقتك أبدًا.</li>
<li><strong>Apple</strong> تتولى الدفع عند الشراء وتوزّع التطبيق وتقدّم خدمة App Attest، وهي الفحص الموضّح في القسم 1. إذا لم يتوفر الفحص على جهازك، يمكنك اللعب رغم ذلك. وإذا اخترت المتابعة باستخدام Apple، فهي تسجّل دخولك أيضًا، ثم تخبرنا إذا أوقفت استخدام حساب Apple مع التطبيق أو حذفته، فنحذف حسابك في التطبيق. وإذا كنت قد ربطت Google أيضًا، نحذف المعرّف من Apple فقط. وإذا اخترت مشاركة التحليلات مع مطوري التطبيقات في إعدادات جهازك، ترسل Apple إلينا تقارير أعطال مجهولة الهوية. يمكنك إيقاف ذلك من الإعدادات › الخصوصية والأمن › التحليلات والتحسينات.</li>
<li><strong>GitHub</strong> (شركة GitHub, Inc. في الولايات المتحدة) تستضيف هذا الموقع، ومنه الصفحة التي يفتحها رابط مشارَك أو دعوة غرفة حين لا يكون التطبيق مثبتًا. تسجّل GitHub عناوين الإنترنت للزوار لأغراض الأمان، ولا نطّلع على هذه السجلات.</li>
</ul>
<p>التذكيرات اليومية تُجدول على جهازك، ولا يُرسل إلينا أي رمز للإشعارات.</p>
<p>تتعامل Convex وRevenueCat مع البيانات نيابة عنا، وفق شروط معالجة البيانات الخاصة بهما. أما Google وApple وGitHub فتقرر أيضًا بنفسها كيف تستخدم ما يصلها، وفق سياسات الخصوصية الخاصة بها.</p>
<p><strong>تنتقل بياناتك إلى خارج بلدك.</strong> خادمنا في أيرلندا أينما كنت تلعب، وبعض هذه الشركات في الولايات المتحدة. وحين تنتقل البيانات من المنطقة الاقتصادية الأوروبية أو المملكة المتحدة، تتضمن شروط هذه الشركات ضمانات مثل البنود التعاقدية القياسية للمفوضية الأوروبية. راسلنا إذا أردت معرفة المزيد عنها.</p>

<h2 id="bases">5. الأسس النظامية</h2>
<p>حين تطلب قوانين مثل اللائحة العامة لحماية البيانات في الاتحاد الأوروبي والمملكة المتحدة، أو نظام حماية البيانات الشخصية في المملكة العربية السعودية، أساسًا نظاميًا، فإننا نعتمد على:</p>
<ul>
<li><strong>تقديم الخدمة التي طلبتها</strong>: تسجيل الدخول واللغة والمباريات والتقدّم وغرف الأصدقاء ومباريات التصنيف والمشتريات؛</li>
<li><strong>المصلحة المشروعة</strong>: إبقاء اللعبة عادلة وآمنة (بما في ذلك فحص التطبيق وحدود الدخول وحالة الاتصال)، ومنع إساءة الاستخدام، وإصلاح الأعطال، والاستفادة من الآراء والبلاغات التي تختار إرسالها، وحساب أرقام إجمالية بلا معرّفات لاختيار الألغاز وتحديد الحدود المجانية وتخطيط تكاليفنا وتحسين التطبيق؛</li>
<li><strong>الموافقة</strong> على الإعلانات حيث يشترطها القانون، ويمكنك سحبها متى شئت (القسم 3).</li>
</ul>

<h2 id="keep">6. مدة الحفظ وكيفية الحذف</h2>
<p>نحفظ بياناتك حتى تحذف حسابك، ما عدا الآراء والبلاغات التي نحذفها بعد 90 يومًا. لحذف حسابك، افتح التطبيق واذهب إلى <strong>الإعدادات › الحساب › حذف الحساب</strong> (انظر <a href="../delete-account/">حذف حسابك</a>).</p>
<ul>
<li>يُحذف دخولك وملفك فورًا، ومعهما المعرّف من Apple أو Google. وإذا كنت قد ربطت Apple، فستطلب منك التأكيد، ونلغي إذن التطبيق لديها. وإذا تعذر ذلك، يوضح لك التطبيق كيف تزيله من إعدادات جهازك.</li>
<li>تُحذف مبارياتك ونتائجك وإحصاءاتك ونقاط تصنيفك وتقدّمك خلال 30 يومًا، وتخرج من لوحة الترتيب.</li>
<li>يُحذف أيضًا خلال 30 يومًا سجلنا لما تملكه وما أرسلته من آراء وبلاغات، ونطلب من RevenueCat حذف سجلها. وتحتفظ Apple بسجلها الخاص بمشترياتك.</li>
<li><strong>حذف حسابك لا يلغي الاشتراك.</strong> ألغِه من إعدادات App Store، وإلا فستستمر Apple في تحصيل رسومه.</li>
<li>قد يبقى أمران: النسخة المشفّرة من كلمة مرور الضيف العشوائية، ونقاطك النهائية في نتيجة منافس لعبت ضده في التصنيف. ولا يمكن ربط أي منهما بك.</li>
<li>تبقى الأرقام الإجمالية التي حسبناها من قبل (القسم 1)، وهي لا تحمل أي معرّف.</li>
</ul>
<p>إذا حذفت التطبيق دون حذف حسابك أولًا، تبقى مبارياتك على خادمنا مرتبطة بحساب ضيف عشوائي لا يحدد هوية أحد، أو، إذا كنت قد ربطت Apple أو Google، بالمعرّف الذي منحتنا إياه. ويمكنك عندها تسجيل الدخول من جديد على أي هاتف وحذفها.</p>

<h2 id="children">7. الأطفال</h2>
<p>يجب أن يكون عمرك 13 سنة أو أكثر لتلعب، ويسألك التطبيق عن فئتك العمرية قبل أن ينشئ أي حساب. إذا ذكرت أن عمرك أقل من 13، لا يسمح لك التطبيق بالمتابعة، ولا ينشئ لك حساب ضيف. وتبقى على الجهاز علامة لا تُرسل إلينا أبدًا، كي لا يسألك التطبيق مرة أخرى. ولا نحتفظ عن علم ببيانات أطفال دون 13 سنة. وإذا ذكرت أن عمرك بين 13 و17 سنة، يطلب التطبيق موافقة أحد والديك أو وليّك قبل أن تلعب، ولا نحتفظ بسجل لهذه الموافقة. كل اللاعبين يرون إعلانات غير مخصّصة، ونطلب من Google تطبيق حمايتها للمراهقين على جميع اللاعبين، فلا تعرف منّا فئتك العمرية. وفي غرف الأصدقاء ومباريات التصنيف، لا تظهر أي أسماء ولا يمكن للاعبين تبادل الرسائل.</p>
<p>في بعض البلدان يجب أن يكون عمرك أكثر من 13 سنة لتوافق بنفسك على استخدام بياناتك: حتى 16 سنة في بعض دول الاتحاد الأوروبي، وحتى 18 سنة في مصر والمملكة العربية السعودية. إذا كنت أصغر من ذلك، فاطلب من أحد والديك أو وليّك أن يوافق قبل أن تلعب، وأن يختار عنك إذا ظهر نموذج موافقة Google على الإعلانات. وإذا كنت تعتقد أن طفلًا دون 13 سنة يلعب، فراسلنا.</p>
<p><strong>الفئة العمرية من Apple.</strong> حين تُبلغ Apple التطبيق بأن القانون يتطلب ذلك، كما في بعض الولايات الأمريكية، يطلب التطبيق من Apple أيضًا فئتك العمرية: أقل من 13، أو من 13 إلى 17، أو 18 فأكثر. ولا يصلنا تاريخ ميلادك أبدًا. إذا كانت الفئة التي تذكرها Apple أصغر من إجابتك، يطلب منك التطبيق أن تختار فئتك العمرية مرة أخرى أو تصحّح عمرك في حساب Apple. وإذا كانت الفئة أقل من 13، يتوقف التطبيق ولا تبقى إلا العلامة المذكورة أعلاه. يستخدم التطبيق هذه الفئة أثناء إعداد اللعبة فقط، على جهازك. ولا نحفظها ولا نرسلها إلى خادمنا ولا نشاركها مع Google. ما نحفظه هو إجابتك أنت: هل عمرك 18 سنة أو أكثر أم لا.</p>

<h2 id="rights">8. حقوقك</h2>
<p>يمكنك استخدام هذه الحقوق أينما كنت تعيش:</p>
<ul>
<li><strong>الاطلاع</strong> على البيانات التي نحفظها عنك والحصول على نسخة منها، وبصيغة شائعة تقرؤها الأجهزة إذا طلبت ذلك.</li>
<li><strong>تصحيح</strong> البيانات غير الصحيحة.</li>
<li><strong>حذف</strong> حسابك وبياناته. يمكنك فعل ذلك بنفسك من التطبيق (القسم 6).</li>
<li><strong>الاعتراض</strong> على ما نستخدمه بناءً على مصلحتنا المشروعة، أو طلب <strong>تقييد</strong> استخدامنا لبياناتك.</li>
<li><strong>سحب الموافقة</strong> على الإعلانات متى شئت (القسم 3). ولا يؤثر ذلك في ما تم قبله.</li>
</ul>
<p>لاستخدام هذه الحقوق، راسلنا (القسم 11). نرد خلال شهر واحد، أو خلال 45 يومًا في الولايات المتحدة، ونخبرك إذا سمح لنا القانون بوقت أطول واحتجنا إليه. الطلب مجاني، ولن نعاملك بشكل مختلف بسببه. حسابك لا يحمل اسمك ولا بريدك، لذلك قد نطلب تفاصيل عن مبارياتك لنعثر على حسابك. وإذا لم نتمكن من معرفته، فقد لا نستطيع تنفيذ الطلب المرسل بالبريد، لكن يمكنك حذف الحساب بنفسك من التطبيق.</p>
<p>لا نتخذ قرارات تعتمد على المعالجة الآلية وحدها وتترتب عليها آثار قانونية أو آثار كبيرة مشابهة عليك.</p>
<p><strong>الشكاوى.</strong> إذا رأيت أننا أخطأنا في التعامل مع بياناتك، فراسلنا واذكر أنها شكوى. نؤكد لك استلامها خلال 30 يومًا، وننظر فيها دون تأخير غير مبرر، ونخبرك بالنتيجة.</p>
<p>ويمكنك أيضًا تقديم شكوى إلى جهة حماية البيانات في بلدك، مثل مركز حماية البيانات الشخصية في مصر، أو الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا) في المملكة العربية السعودية، أو <a href="https://www.edpb.europa.eu/about-edpb/about-edpb/members_en">الجهة المختصة في بلدك بالاتحاد الأوروبي</a>، أو مكتب مفوض المعلومات (ICO) في المملكة المتحدة.</p>
<p><strong>الولايات المتحدة:</strong> لا نبيع بياناتك الشخصية، ولا نشاركها للإعلانات الموجّهة، ولا نستخدمها لبناء ملفات عنك. ولا نتتبعك عبر التطبيقات أو المواقع الأخرى، لذلك لا تغيّر إشارة «عدم التتبع» (Do Not Track) شيئًا. وإذا رفضنا طلبًا، يمكنك أن تطلب منا مراجعته مرة أخرى.</p>

<h2 id="security">9. الأمان</h2>
<p>كل الاتصالات بين التطبيق وخادمنا مشفّرة. يُحفظ دخول الضيف في سلسلة المفاتيح على جهازك، ولا يحفظ الخادم إلا كلمة مرور مشفّرة. الخادم، لا التطبيق، هو من يحدد نتائج المباريات والنقاط. لا يصل إلى خادم الإنتاج إلا المطوّر، وهذا الوصول محمي بالتحقق متعدد العوامل.</p>
<p>إذا حدث اختراق للبيانات قد يعرّضك للخطر، فسنبلغ الجهات المختصة واللاعبين المتأثرين كما يطلب القانون، بما في ذلك إبلاغ الجهة المختصة خلال 72 ساعة حيث تسري اللائحة العامة لحماية البيانات في الاتحاد الأوروبي أو المملكة المتحدة. ولأننا لا نملك وسيلة تواصل مع اللاعبين، سنخبرك على هذا الموقع، وداخل التطبيق حيث أمكن. وللإبلاغ عن مشكلة أمنية، راسلنا (القسم 11).</p>

<h2 id="changes">10. التغييرات على هذه السياسة</h2>
<p>إذا غيّرنا هذه السياسة، سنحدّث التاريخ في أعلاها. وإذا أثّر التغيير على ما نجمعه أو طريقة استخدامه، سنخبرك داخل التطبيق أولًا.</p>

<h2 id="contact">11. التواصل</h2>
<p>ناشر لاعب الظل هو نور الدين وليد، مطوّر مستقل، وهو المتحكم في البيانات.</p>
{CONTACT_AR}
<h3 id="eu">إذا كنت في الاتحاد الأوروبي أو المملكة المتحدة</h3>
<p>إذا كنت في المنطقة الاقتصادية الأوروبية أو المملكة المتحدة، أو كنت جهة لحماية البيانات هناك، فتواصل معنا على <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a> في كل ما يخص البيانات الشخصية. ليس لدينا مكتب في الاتحاد الأوروبي أو المملكة المتحدة.</p>
"""),
}

# ---------------------------------------------------------------- Terms
PAGES["terms/"] = {
    "en": ("Terms of Use", "The rules for using Unveiled FC.", f"""
<h1>Terms of Use</h1>
<p class="meta">Effective date: {TERMS_DATE_EN}</p>
<p class="lead">These terms are an agreement between you and Unveiled FC (Arabic name: لاعب الظل; “we”, “us”). <a href="#contact">Section 12</a> says who publishes it. By using the app you agree to them. Our <a href="../privacy/">Privacy Policy</a> explains how we handle your data.</p>

<h2 id="who">1. Who can play</h2>
<p>You must be 13 or older. If you are under the age of majority where you live, a parent or guardian must agree to these terms for you.</p>

<h2 id="account">2. Your account</h2>
<p>The app signs you in as a guest with a random username and password kept on your device. Your games belong to that guest. If you lose or reset your device, or sign out as a guest, you lose access to your games, ratings and progress, and we cannot recover them because we do not know who you are.</p>
<p>To avoid that, you can connect Apple or Google in <strong>Settings › Account</strong>. You can then open the same games on another phone by signing in. Keep that account safe: whoever can sign in with it can open your games. Games of two players are never joined: opening the games of an account on a phone deletes the guest that was there, after the app asks you.</p>

<h2 id="play">3. The game</h2>
<p>Unveiled FC has two games, Footsteps and “Who am I?”, with solo matches, a daily puzzle, friend rooms and ranked matches for each. Our server decides every result, score, rating and limit. Free players can start a limited number of solo and ranked games each day and see ads.</p>
<ul>
<li><strong>Friend rooms:</strong> anyone who has a room’s code can join while there is space, so share it only with people you want to play with.</li>
<li><strong>Ranked:</strong> you play one rival, and the result changes your rating for that monthly season. Leaving a match, or losing your connection for too long, can count as a loss. Repeat matches against the same rival may not change your rating.</li>
<li>Friend rooms or ranked may be closed at times.</li>
</ul>

<h2 id="no-gambling">4. No gambling, no money prizes</h2>
<p>Unveiled FC has no betting, no wagers and no prizes of money or anything of monetary value. No reward in the app is random: there are no loot boxes, spins or mystery rewards. Points, results, ratings, divisions and rewards have no cash value and cannot be sold, traded or exchanged.</p>

<h2 id="fair">5. Fair play</h2>
<p>Do not cheat, use bots, scripts or automated tools, interfere with the app or our server, exploit bugs, use a modified copy of the app, lose on purpose or arrange results in ranked, reverse engineer the app except where the law allows it, or use the app to break the law. We may suspend or end access for anyone who does.</p>

<h2 id="content">6. Content and trademarks</h2>
<p>Footballer and club names, and facts about careers, are used only to identify them in the game. Unveiled FC is not affiliated with, sponsored by or endorsed by any player, club, league or federation, and their names and marks belong to their owners. The puzzles, clues, design and software of the app belong to us. You may share your daily results using the app’s share feature.</p>
<p>If you send us feedback or a report, we may use it to fix and improve the app without owing you anything for it.</p>

<h2 id="purchases">7. Purchases</h2>
<p>The app is free to play, with ads and daily limits. You can also buy the following, where the App Store offers them:</p>
<ul>
<li><strong>Pro, monthly or yearly:</strong> a subscription with unlimited solo and ranked matches, no ads, 10-round matches and larger friend rooms. It renews automatically until you cancel it.</li>
<li><strong>Pro lifetime:</strong> the same features for one payment that never renews, for as long as we offer the app.</li>
<li><strong>Remove ads:</strong> one payment that removes the ads shown after matches, daily puzzles and friend rooms. The daily limits stay, and you can still choose to watch an ad for an extra game where the app offers it.</li>
</ul>
<p><strong>Price and payment.</strong> The app shows the price, and the length of a subscription, before you buy. Apple takes the payment from your Apple Account when you confirm, and Apple’s terms apply to the payment.</p>
<p><strong>Renewal and cancelling.</strong> A subscription renews for the same period unless you cancel it at least 24 hours before the current period ends. Manage or cancel it in your App Store settings. After you cancel, Pro stays on until the end of the period you paid for. Deleting the app, signing out, deleting your account or buying Pro lifetime does not cancel a subscription: you need to cancel it yourself.</p>
<p><strong>Restoring.</strong> Purchases belong to the Apple Account that made them. On a new device or account in the app, open <strong>Settings › Subscription</strong> and tap <strong>Restore purchase</strong>. A purchase works for one player at a time.</p>
<p><strong>Refunds.</strong> Apple handles refunds at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>. This does not limit any right to cancel or be refunded that the law where you live gives you. In the EU and the UK, that can include cancelling a purchase or a subscription within 14 days. Apple handles that too, in the purchase history of your Apple Account. If Apple does not solve it, email us and we will help you with your request.</p>
<p>What you buy has no cash value and cannot be sold or passed to someone else.</p>

<h2 id="changes">8. Changes and availability</h2>
<p>We may change, pause or stop the app or any part of it. We will try to keep it running, but we cannot promise it will always be available or free of errors. We may update these terms; if a change is significant, we will tell you in the app first.</p>

<h2 id="liability">9. Our responsibility</h2>
<p>The app is provided “as is”. To the extent the law allows, we are not liable for indirect or consequential losses, or for loss of game data. Nothing in these terms limits liability that the law does not let us limit, such as for fraud or for death or injury caused by negligence.</p>
<p>You keep every right that the consumer protection law of the country where you live gives you and that cannot be waived. If you are a consumer in the European Union or the United Kingdom, you can also bring a claim in the courts where you live.</p>

<h2 id="ending">10. Ending</h2>
<p>You can stop using the app and delete your account any time (<a href="../delete-account/">how</a>). These terms then end, except the sections that by their nature continue.</p>

<h2 id="apple">11. Apple</h2>
<p>We give you a personal, non-transferable licence to use the app on any Apple device that you own or control, as Apple’s App Store usage rules allow. Accounts linked to yours through Family Sharing, volume purchasing or Legacy Contacts may use it too, where those rules allow. These terms are between you and us, not Apple. We, not Apple, are responsible for the app and its content, and for any maintenance or support. Apple has no duty to provide either.</p>
<p>If the app does not meet a warranty that applies to it, you can tell Apple, and Apple will refund the price you paid for the app, if any. As far as the law allows, Apple has no other warranty duty for the app, and any other claim, loss or cost from that failure is our responsibility. We, not Apple, are also responsible for any other claim from you or someone else about the app or your use of it, including claims about product liability, legal requirements, consumer protection or privacy, and for dealing with any claim that the app infringes someone’s intellectual property.</p>
<p>Follow any other agreement that applies while you use the app, such as your mobile data plan. Apple and its subsidiaries are third-party beneficiaries of these terms and may enforce them against you. You confirm that you are not in a country that is under a U.S. Government embargo or that the U.S. Government has named a “terrorist supporting” country, and that you are not on any U.S. Government list of prohibited or restricted parties.</p>

<h2 id="contact">12. Contact</h2>
<p>Unveiled FC is published by Noor El-Din Walid, an independent developer. “We” and “us” in these terms mean this publisher.</p>
{CONTACT_EN}
"""),
    "ar": ("شروط الاستخدام", "قواعد استخدام لاعب الظل.", f"""
<h1>شروط الاستخدام</h1>
<p class="meta">تاريخ السريان: {TERMS_DATE_AR}</p>
<p class="lead">هذه الشروط اتفاق بينك وبين لاعب الظل (الاسم الإنجليزي: Unveiled FC؛ «نحن»). ويوضح <a href="#contact">القسم 12</a> من ينشره. باستخدامك التطبيق فإنك توافق عليها. وتوضح <a href="../privacy/">سياسة الخصوصية</a> كيف نتعامل مع بياناتك.</p>

<h2 id="who">1. من يمكنه اللعب</h2>
<p>يجب أن يكون عمرك 13 سنة أو أكثر. وإذا كنت دون سن الرشد في بلدك، فيجب أن يوافق أحد والديك أو وليّك على هذه الشروط نيابة عنك.</p>

<h2 id="account">2. حسابك</h2>
<p>يسجّل التطبيق دخولك كضيف باسم مستخدم وكلمة مرور عشوائيين محفوظين على جهازك، ومبارياتك تتبع هذا الضيف. إذا فقدت جهازك أو أعدت ضبطه أو سجّلت الخروج كضيف، فستفقد الوصول إلى مبارياتك ونقاط تصنيفك وتقدّمك، ولا يمكننا استعادتها لأننا لا نعرف هويتك.</p>
<p>لتجنب ذلك، يمكنك ربط Apple أو Google من <strong>الإعدادات › الحساب</strong>، ثم فتح المباريات نفسها على هاتف آخر بتسجيل الدخول. حافظ على أمان ذلك الحساب: من يستطيع تسجيل الدخول به يستطيع فتح مبارياتك. لا تُدمج مباريات لاعبَين أبدًا: فتح مباريات حساب على هاتف يحذف الضيف الموجود عليه، بعد أن يسألك التطبيق.</p>

<h2 id="play">3. اللعبة</h2>
<p>في لاعب الظل لعبتان، مشوار نجم واكتشف النجم، ولكل منهما مباريات فردية ولغز يومي وغرف أصدقاء ومباريات تصنيف. خادمنا هو من يحدد كل نتيجة ونقطة وتصنيف وحد. يبدأ اللاعب المجاني عددًا محدودًا من المباريات الفردية ومباريات التصنيف كل يوم ويرى إعلانات.</p>
<ul>
<li><strong>غرف الأصدقاء:</strong> يمكن لأي شخص لديه رمز الغرفة أن ينضم إليها ما دام فيها مكان، فلا تشاركه إلا مع من تريد اللعب معهم.</li>
<li><strong>مباريات التصنيف:</strong> تلعب ضد منافس واحد، وتغيّر النتيجة نقاط تصنيفك في ذلك الموسم الشهري. قد تُحتسب مغادرة المباراة أو انقطاع اتصالك مدة طويلة خسارة. وقد لا تغيّر المباريات المتكررة ضد المنافس نفسه نقاط تصنيفك.</li>
<li>قد تُغلق غرف الأصدقاء أو مباريات التصنيف في بعض الأوقات.</li>
</ul>

<h2 id="no-gambling">4. لا مقامرة ولا جوائز مالية</h2>
<p>لا يوجد في لاعب الظل رهان ولا مراهنة ولا جوائز نقدية أو ذات قيمة مالية. لا مكافأة عشوائية في التطبيق: لا صناديق غنائم ولا عجلات حظ ولا مكافآت غامضة. النقاط والنتائج والتصنيفات والدرجات والمكافآت لا قيمة نقدية لها، ولا يجوز بيعها أو تداولها أو استبدالها.</p>

<h2 id="fair">5. اللعب النظيف</h2>
<p>لا تغش، ولا تستخدم برامج آلية أو نصوصًا برمجية أو أدوات تلقائية، ولا تعبث بالتطبيق أو بخادمنا، ولا تستغل الأخطاء، ولا تستخدم نسخة معدّلة من التطبيق، ولا تتعمّد الخسارة أو تتفق على النتائج في مباريات التصنيف، ولا تفكك التطبيق إلا حيث يسمح القانون، ولا تستخدمه لمخالفة القانون. قد نوقف أو ننهي وصول من يفعل ذلك.</p>

<h2 id="content">6. المحتوى والعلامات التجارية</h2>
<p>تُستخدم أسماء اللاعبين والأندية وحقائق مسيرتهم فقط للتعريف بهم في اللعبة. لاعب الظل غير تابع لأي لاعب أو نادٍ أو دوري أو اتحاد، ولا يرعاه أو يعتمده أي منهم، وأسماؤهم وعلاماتهم ملك لأصحابها. الألغاز والتلميحات والتصميم والبرمجيات في التطبيق ملك لنا. يمكنك مشاركة نتائجك اليومية بميزة المشاركة في التطبيق.</p>
<p>إذا أرسلت إلينا رأيًا أو بلاغًا، يجوز لنا استخدامه لإصلاح التطبيق وتحسينه دون أي مقابل.</p>

<h2 id="purchases">7. المشتريات</h2>
<p>اللعب مجاني، مع إعلانات وحدود يومية. ويمكنك أيضًا شراء ما يلي حيث يتيحه App Store:</p>
<ul>
<li><strong>برو الشهري أو السنوي:</strong> اشتراك يمنحك مباريات فردية ومباريات تصنيف بلا حدود، ودون إعلانات، ومباريات من 10 جولات، وغرف أصدقاء أكبر. يتجدد تلقائيًا حتى تلغيه.</li>
<li><strong>برو مدى الحياة:</strong> المزايا نفسها بدفعة واحدة لا تتجدد، ما دمنا نقدّم التطبيق.</li>
<li><strong>إزالة الإعلانات:</strong> دفعة واحدة تزيل الإعلانات التي تظهر بعد المباريات والجولات اليومية وغرف الأصدقاء. تبقى الحدود اليومية، ويمكنك أن تختار مشاهدة إعلان مقابل مباراة إضافية حين يعرض التطبيق ذلك.</li>
</ul>
<p><strong>السعر والدفع.</strong> يعرض التطبيق السعر، ومدة الاشتراك، قبل الشراء. تخصم Apple المبلغ من حسابك لديها عند تأكيد الشراء، وتسري شروط Apple على الدفع.</p>
<p><strong>التجديد والإلغاء.</strong> يتجدد الاشتراك لمدة مماثلة ما لم تلغه قبل انتهاء الفترة الحالية بـ 24 ساعة على الأقل. يمكنك إدارته أو إلغاؤه من إعدادات App Store. بعد الإلغاء، يبقى برو مفعّلًا حتى نهاية الفترة التي دفعت ثمنها. حذف التطبيق أو تسجيل الخروج أو حذف حسابك أو شراء برو مدى الحياة لا يلغي الاشتراك: عليك أن تلغيه بنفسك.</p>
<p><strong>الاستعادة.</strong> المشتريات تخص حساب Apple الذي اشتراها. على جهاز جديد أو حساب جديد في التطبيق، افتح <strong>الإعدادات › الاشتراك</strong> واضغط <strong>استعادة الشراء</strong>. يعمل الشراء مع لاعب واحد في كل مرة.</p>
<p><strong>استرداد المبلغ.</strong> تتولى Apple طلبات الاسترداد على <a href="https://reportaproblem.apple.com/" dir="ltr">reportaproblem.apple.com</a>. ولا يحدّ ذلك من أي حق في الإلغاء أو الاسترداد يمنحك إياه القانون حيث تعيش. وقد يشمل ذلك في الاتحاد الأوروبي والمملكة المتحدة إلغاء الشراء أو الاشتراك خلال 14 يومًا. وتتولى Apple ذلك أيضًا، من سجل المشتريات في حسابك لدى Apple. وإذا لم تحل Apple المشكلة، فراسلنا وسنساعدك في طلبك.</p>
<p>ما تشتريه لا قيمة نقدية له، ولا يجوز بيعه أو نقله إلى شخص آخر.</p>

<h2 id="changes">8. التغييرات والتوفر</h2>
<p>قد نغيّر التطبيق أو أي جزء منه، أو نوقفه مؤقتًا أو نهائيًا. سنحاول إبقاءه متاحًا، لكن لا نضمن أن يكون متاحًا دائمًا أو خاليًا من الأخطاء. قد نحدّث هذه الشروط، وإذا كان التغيير جوهريًا فسنخبرك داخل التطبيق أولًا.</p>

<h2 id="liability">9. مسؤوليتنا</h2>
<p>يُقدَّم التطبيق «كما هو». وبالقدر الذي يسمح به القانون، لسنا مسؤولين عن الخسائر غير المباشرة أو التبعية، ولا عن فقدان بيانات اللعب. ولا شيء في هذه الشروط يحدّ من مسؤولية لا يسمح القانون بالحد منها، مثل المسؤولية عن الاحتيال أو عن الوفاة أو الإصابة بسبب الإهمال.</p>
<p>تحتفظ بكل حق يمنحك إياه قانون حماية المستهلك في البلد الذي تعيش فيه ولا يجوز التنازل عنه. وإذا كنت مستهلكًا في الاتحاد الأوروبي أو المملكة المتحدة، يمكنك أيضًا رفع دعوى أمام محاكم المكان الذي تعيش فيه.</p>

<h2 id="ending">10. الإنهاء</h2>
<p>يمكنك التوقف عن استخدام التطبيق وحذف حسابك متى شئت (<a href="../delete-account/">الطريقة</a>). وتنتهي هذه الشروط حينها، إلا الأقسام التي تستمر بطبيعتها.</p>

<h2 id="apple">11. Apple</h2>
<p>نمنحك ترخيصًا شخصيًا غير قابل للتحويل لاستخدام التطبيق على أي جهاز Apple تملكه أو تتحكم فيه، وفق ما تسمح به قواعد استخدام App Store. ويمكن أن تستخدمه أيضًا الحسابات المرتبطة بحسابك عبر المشاركة العائلية أو الشراء بالجملة أو جهات الإرث، حيث تسمح هذه القواعد. هذه الشروط بينك وبيننا، لا بينك وبين Apple. ونحن، لا Apple، المسؤولون عن التطبيق ومحتواه وعن أي صيانة أو دعم له، ولا يلزم Apple تقديم أي منهما.</p>
<p>إذا لم يستوفِ التطبيق ضمانًا يسري عليه، يمكنك إبلاغ Apple، وستعيد إليك Apple ثمن التطبيق إن كنت قد دفعت ثمنًا له. وبالقدر الذي يسمح به القانون، لا يقع على Apple أي التزام آخر بالضمان، ونتحمل نحن أي مطالبة أو خسارة أو تكلفة أخرى تنتج عن ذلك. ونحن أيضًا، لا Apple، المسؤولون عن أي مطالبة أخرى منك أو من غيرك تتعلق بالتطبيق أو باستخدامك له، بما فيها مطالبات مسؤولية المنتج والمتطلبات القانونية وحماية المستهلك والخصوصية، وعن التعامل مع أي مطالبة بأن التطبيق ينتهك ملكية فكرية لغيرنا.</p>
<p>التزم بأي اتفاق آخر يسري أثناء استخدامك التطبيق، مثل باقة بيانات هاتفك. Apple وشركاتها التابعة مستفيدون من هذه الشروط بصفتهم طرفًا ثالثًا، ويحق لهم إنفاذها تجاهك. وتؤكد أنك لست في بلد خاضع لحظر من حكومة الولايات المتحدة أو تصنّفه حكومتها بلدًا «داعمًا للإرهاب»، ولست مدرجًا في أي قائمة لدى حكومة الولايات المتحدة للأطراف المحظورة أو المقيّدة.</p>

<h2 id="contact">12. التواصل</h2>
<p>ناشر لاعب الظل هو نور الدين وليد، مطوّر مستقل. وكلمة «نحن» في هذه الشروط تعني هذا الناشر.</p>
{CONTACT_AR}
"""),
}

# ---------------------------------------------------------------- Support
PAGES["support/"] = {
    "en": ("Support", "Help with Unveiled FC: how to play and common questions.", f"""
<h1>Support</h1>
<h2 id="play">How to play</h2>
<ul>
<li><strong>Footsteps:</strong> a footballer’s clubs appear one at a time, first to last. You have two guesses. Name them before the last club for 2 points, or after it for 1.</li>
<li><strong>Who am I?</strong> Three clues appear, from hard to easy. You have two guesses. Name the player on clue 1, 2 or 3 for 3, 2 or 1 points.</li>
<li>Each game has a <strong>daily puzzle</strong>, the same for everyone, with a result you can share without spoilers.</li>
<li><strong>Friend rooms:</strong> create a room and share its code or invite link, or join a friend’s room with their code. The host starts the match, and the first correct guess ends each round for everyone.</li>
<li><strong>Ranked:</strong> play one rival at a time. The first correct guess ends each round for both of you, and the result changes your rating for the monthly season. Leaving a match counts as a loss.</li>
</ul>
<h2 id="faq">Common questions</h2>
<h3>I changed or reset my phone and my games are gone.</h3>
<p>If you connected Apple or Google, start the app and choose <strong>I already have an account</strong> after the age question. Your games open on the new phone.</p>
<p>If you played only as a guest, the guest lived on your old device. Without it, we cannot find your games, because we do not know who you are. To keep your games next time, connect an account in <strong>Settings › Account</strong>.</p>
<h3>How do I delete my account?</h3>
<p>In the app, go to <strong>Settings › Account › Delete account</strong>. <a href="../delete-account/">More about deleting your account</a>.</p>
<h3>How do I change my ad choices?</h3>
<p>Go to <strong>Settings › Privacy and ads</strong>. Ads are never personalised.</p>
<h3>How do I turn off the daily reminder?</h3>
<p>Go to <strong>Settings › Notifications</strong>, or turn off notifications for Unveiled FC in your device’s Settings.</p>
<h3>A clue or an answer looks wrong.</h3>
<p>On the result of a solo match or a daily puzzle, tap <strong>Report a mistake</strong>. For anything else, go to <strong>Settings › Help us improve</strong>.</p>
<h3>How do I cancel my subscription?</h3>
<p>On your iPhone or iPad, open <strong>Settings</strong>, tap your name, then <strong>Subscriptions</strong>. Deleting the app or your account does not cancel it.</p>
<h3>I paid, but Pro or Remove ads is not on.</h3>
<p>Go to <strong>Settings › Subscription</strong> and tap <strong>Restore purchase</strong>, using the Apple Account you paid with. Do not buy it again. If it is still not on, email us.</p>
<h3>How do I get a refund?</h3>
<p>Apple handles refunds at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h2 id="contact">Contact</h2>
{CONTACT_EN}
"""),
    "ar": ("الدعم", "المساعدة في لاعب الظل: طريقة اللعب والأسئلة الشائعة.", f"""
<h1>الدعم</h1>
<h2 id="play">طريقة اللعب</h2>
<ul>
<li><strong>مشوار نجم:</strong> تظهر أندية اللاعب واحدًا تلو الآخر، من الأول إلى الأخير. لديك تخمينان. اعرفه قبل آخر نادٍ لتحصل على نقطتين، أو بعده لتحصل على نقطة.</li>
<li><strong>اكتشف النجم:</strong> تظهر ثلاثة تلميحات من الأصعب إلى الأسهل. لديك تخمينان. اعرف اللاعب عند التلميح 1 أو 2 أو 3 لتحصل على 3 أو 2 أو 1 نقطة.</li>
<li>لكل لعبة <strong>لغز يومي</strong> واحد للجميع، ونتيجة يمكنك مشاركتها دون كشف الإجابة.</li>
<li><strong>غرف الأصدقاء:</strong> أنشئ غرفة وشارك رمزها أو رابط الدعوة، أو انضم إلى غرفة صديقك برمزها. يبدأ المضيف المباراة، وأول تخمين صحيح ينهي الجولة للجميع.</li>
<li><strong>مباريات التصنيف:</strong> العب ضد منافس واحد في كل مباراة. أول تخمين صحيح ينهي الجولة لكليكما، وتغيّر النتيجة نقاط تصنيفك في الموسم الشهري. مغادرة المباراة تُحتسب خسارة.</li>
</ul>
<h2 id="faq">أسئلة شائعة</h2>
<h3>غيّرت هاتفي أو أعدت ضبطه واختفت مبارياتي.</h3>
<p>إذا كنت قد ربطت Apple أو Google، فشغّل التطبيق واختر <strong>لديّ حساب بالفعل</strong> بعد سؤال العمر، وستفتح مبارياتك على الهاتف الجديد.</p>
<p>وإذا كنت تلعب كضيف فقط، فالضيف كان محفوظًا على جهازك القديم، وبدونه لا يمكننا العثور على مبارياتك لأننا لا نعرف هويتك. لتحتفظ بمبارياتك في المرة القادمة، اربط حسابًا من <strong>الإعدادات › الحساب</strong>.</p>
<h3>كيف أحذف حسابي؟</h3>
<p>في التطبيق، اذهب إلى <strong>الإعدادات › الحساب › حذف الحساب</strong>. <a href="../delete-account/">المزيد عن حذف الحساب</a>.</p>
<h3>كيف أغيّر خيارات الإعلانات؟</h3>
<p>اذهب إلى <strong>الإعدادات › الخصوصية والإعلانات</strong>. الإعلانات غير مخصّصة أبدًا.</p>
<h3>كيف أوقف التذكير اليومي؟</h3>
<p>اذهب إلى <strong>الإعدادات › الإشعارات</strong>، أو أوقف إشعارات لاعب الظل من إعدادات جهازك.</p>
<h3>يبدو أن تلميحًا أو إجابة غير صحيحة.</h3>
<p>في نتيجة المباراة الفردية أو لغز اليوم، اضغط <strong>أبلغ عن خطأ</strong>. ولأي شيء آخر، اذهب إلى <strong>الإعدادات › ساعدنا على التحسين</strong>.</p>
<h3>كيف ألغي اشتراكي؟</h3>
<p>على جهازك، افتح تطبيق <strong>الإعدادات</strong>، واضغط اسمك، ثم <strong>الاشتراكات</strong>. حذف التطبيق أو حسابك لا يلغي الاشتراك.</p>
<h3>دفعت، لكن برو أو إزالة الإعلانات لم تعمل.</h3>
<p>اذهب إلى <strong>الإعدادات › الاشتراك</strong> واضغط <strong>استعادة الشراء</strong>، بحساب Apple الذي دفعت به. لا تشترِ مرة أخرى. وإذا لم ينجح ذلك، فراسلنا.</p>
<h3>كيف أسترد المبلغ؟</h3>
<p>تتولى Apple طلبات الاسترداد على <a href="https://reportaproblem.apple.com/" dir="ltr">reportaproblem.apple.com</a>.</p>
<h2 id="contact">التواصل</h2>
{CONTACT_AR}
"""),
}

# ---------------------------------------------------------------- Delete account
PAGES["delete-account/"] = {
    "en": ("Delete your account", "How to delete your Unveiled FC account and what is deleted.", f"""
<h1>Delete your account</h1>
<h2 id="how">In the app</h2>
<ol>
<li>Open Unveiled FC.</li>
<li>Go to <strong>Settings › Account</strong>.</li>
<li>Tap <strong>Delete account</strong>, then confirm. If you connected Apple, it asks you to confirm too.</li>
</ol>
<h2 id="what">What is deleted</h2>
<ul>
<li>Your sign-in, including any ID from Apple or Google, and profile (age group and language): immediately.</li>
<li>Your games, daily results, statistics, ratings and progress: within 30 days.</li>
<li>Our record of what you bought, and any feedback and reports you sent: within 30 days. We also ask RevenueCat, which checks purchases for us, to delete its record.</li>
<li>Your nickname, kit and settings on the device: when you delete the app.</li>
</ul>
<p>Two things may remain on our server: the scrambled copy of the random guest password, and your final score in the result of a rival you played in ranked. Neither can be linked to you. Totals we have already counted, such as how many people joined on a day, also stay. They hold no ID. Deleting cannot be undone.</p>
<p><strong>Have a subscription?</strong> Deleting your account does not cancel it. Cancel it in your App Store settings, or Apple keeps charging for it. Apple keeps its own record of your purchases.</p>
<h2 id="no-app">If you no longer have the app</h2>
<p>If you connected Apple or Google, install the app on any phone, choose <strong>I already have an account</strong>, sign in, and delete your account.</p>
<p>If you played only as a guest, your games are linked to a random account that names no one. Because we do not know who you are, we cannot find it without the device it was made on. Reinstall the app on the same device to delete it, or contact us.</p>
{CONTACT_EN}
"""),
    "ar": ("حذف حسابك", "كيف تحذف حسابك في لاعب الظل وما الذي يُحذف.", f"""
<h1>حذف حسابك</h1>
<h2 id="how">من التطبيق</h2>
<ol>
<li>افتح لاعب الظل.</li>
<li>اذهب إلى <strong>الإعدادات › الحساب</strong>.</li>
<li>اضغط <strong>حذف الحساب</strong>، ثم أكّد. وإذا كنت قد ربطت Apple، فستطلب منك التأكيد أيضًا.</li>
</ol>
<h2 id="what">ما الذي يُحذف</h2>
<ul>
<li>دخولك، ومعه أي معرّف من Apple أو Google، وملفك (الفئة العمرية واللغة): فورًا.</li>
<li>مبارياتك ونتائجك اليومية وإحصاءاتك ونقاط تصنيفك وتقدّمك: خلال 30 يومًا.</li>
<li>سجلنا لما اشتريته، وما أرسلته من آراء وبلاغات: خلال 30 يومًا. ونطلب أيضًا من RevenueCat، التي تتحقق من المشتريات لنا، حذف سجلها.</li>
<li>لقبك وقميصك وإعداداتك على الجهاز: عند حذف التطبيق.</li>
</ul>
<p>قد يبقى على خادمنا أمران: النسخة المشفّرة من كلمة مرور الضيف العشوائية، ونقاطك النهائية في نتيجة منافس لعبت ضده في التصنيف. ولا يمكن ربط أي منهما بك. وتبقى أيضًا الأرقام الإجمالية التي حسبناها من قبل، مثل عدد من انضموا في يوم ما، وهي لا تحمل أي معرّف. لا يمكن التراجع عن الحذف.</p>
<p><strong>لديك اشتراك؟</strong> حذف حسابك لا يلغيه. ألغِه من إعدادات App Store، وإلا فستستمر Apple في تحصيل رسومه. وتحتفظ Apple بسجلها الخاص بمشترياتك.</p>
<h2 id="no-app">إذا لم يعد التطبيق لديك</h2>
<p>إذا كنت قد ربطت Apple أو Google، فثبّت التطبيق على أي هاتف، واختر <strong>لديّ حساب بالفعل</strong>، وسجّل الدخول، ثم احذف حسابك.</p>
<p>وإذا كنت تلعب كضيف فقط، فمبارياتك مرتبطة بحساب عشوائي لا يحدد هوية أحد. ولأننا لا نعرف هويتك، لا يمكننا العثور عليه دون الجهاز الذي أُنشئ عليه. أعد تثبيت التطبيق على الجهاز نفسه لحذفه، أو تواصل معنا.</p>
{CONTACT_AR}
"""),
}


def page(slug, lang, title, desc, body):
    root = "../" * (slug.count("/") + (1 if lang == "ar" else 0))
    here = root + ("ar/" if lang == "ar" else "")
    other = root + ("" if lang == "ar" else "ar/") + slug
    brand = "لاعب الظل" if lang == "ar" else "Unveiled FC"
    full_title = title if slug == "" else f"{title} · {brand}"
    nav = "\n".join(
        f'<a href="{here}{s}"' + (' aria-current="page"' if s == slug else "") + f">{label}</a>"
        for s, label in NAV[lang]
    )
    switch = ('<a class="lang" href="%s" hreflang="en" lang="en">English</a>' % other) if lang == "ar" \
        else ('<a class="lang" href="%s" hreflang="ar" lang="ar">العربية</a>' % other)
    skip = "تخطَّ إلى المحتوى" if lang == "ar" else "Skip to content"
    footer = (f'<p>© 2026 لاعب الظل · <a href="{here}delete-account/">حذف الحساب</a></p>' if lang == "ar"
              else f'<p>© 2026 Unveiled FC · <a href="{here}delete-account/">Delete your account</a></p>')
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests; script-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{'ar/' if lang == 'ar' else ''}{slug}">
<link rel="alternate" hreflang="en" href="{BASE}{slug}">
<link rel="alternate" hreflang="ar" href="{BASE}ar/{slug}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<a class="skip" href="#main">{skip}</a>
<header class="site-header">
<div class="wrap bar">
<a class="brand" href="{here}">{brand}</a>
<nav aria-label="{'الموقع' if lang == 'ar' else 'Site'}">
{nav}
</nav>
{switch}
</div>
</header>
<main id="main" class="wrap">
{body.strip()}
</main>
<footer class="site-footer">
<div class="wrap">
{footer}
</div>
</footer>
</body>
</html>
"""


for slug, langs in PAGES.items():
    for lang, (title, desc, body) in langs.items():
        path = os.path.join(OUT, "ar" if lang == "ar" else "", slug, "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(slug, lang, title, desc, body))

STATIC = {
    ".nojekyll": "",
    "robots.txt": f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n",
    "sitemap.xml": '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{BASE}{p}{s}</loc></url>\n" for s in PAGES for p in ("", "ar/"))
    + "</urlset>\n",
    "favicon.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#0E1311"/>'
    '<circle cx="16" cy="16" r="9" fill="none" stroke="#C6F432" stroke-width="3"/><circle cx="16" cy="16" r="3" fill="#C6F432"/></svg>\n',
    # Pages serves this for any unknown path, so shared game links (/daily/1, /unmask/1, /room/CODE) land here
    # without the app. Every link starts at the root; chat apps use its title in link previews.
    "404.html": """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests; script-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>Unveiled FC · لاعب الظل</title>
<meta name="description" content="A football guessing game for iPhone and iPad, in English and Arabic. On the App Store.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<main id="main" class="wrap">
<section class="hero">
<h1>Unveiled FC</h1>
<p class="lead">A football guessing game for iPhone and iPad, in English and Arabic. Name the footballer from their clubs in <strong>Footsteps</strong>, or from three clues in <strong>Who am I?</strong></p>
<p><a href="https://apps.apple.com/app/id6851640323">Get Unveiled FC on the App Store</a>. Once it is installed, links like this one open in the app.</p>
<p><a href="/">About Unveiled FC</a></p>
</section>
<section class="hero" lang="ar" dir="rtl">
<h1>لاعب الظل</h1>
<p class="lead">لعبة تخمين كروية للآيفون والآيباد، بالعربية والإنجليزية. اعرف اللاعب من أنديته في <strong>مشوار نجم</strong>، أو من ثلاثة تلميحات في <strong>اكتشف النجم</strong>.</p>
<p><a href="https://apps.apple.com/app/id6851640323">حمّل لاعب الظل من App Store</a>. بعد تثبيته، تُفتح روابط مثل هذا الرابط في التطبيق.</p>
<p><a href="/ar/">عن لاعب الظل</a></p>
</section>
</main>
</body>
</html>
""",
    # AdMob authorized sellers (owner, 2026-12-25): the publisher ID is public by design.
    "app-ads.txt": "google.com, pub-9636542952647268, DIRECT, f08c47fec0942fa0\n",
    # Universal links: only the shared game links open the app; every other page stays on the web.
    ".well-known/apple-app-site-association": json.dumps({"applinks": {"details": [{
        "appIDs": ["5KD3Y8GZ77.com.iNoor.Unveiled-FC"],
        "components": [{"/": "/daily/*"}, {"/": "/unmask/*"}, {"/": "/room/*"}],
    }]}}, indent=2) + "\n",
}
for name, text in STATIC.items():
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
