=== google-business-profile-checklist
title: Google Business Profile Checklist for Local Shops in India
desc: Set up a Google Business Profile properly: the right name, category, address and photos, what Google does not allow, and how local ranking works.
cat: Local business
For a shop, clinic or service that meets customers in person, a Google Business Profile is often more useful than a website at the start. It is free, and it puts you on Google Maps. Many problems come from a few details entered in the wrong way.

## How local ranking works
Google says that local results depend mainly on three things:
- **Relevance:** how well your profile matches the search.
- **Distance:** how far you are from the person searching.
- **Prominence:** how well known you are, including links and reviews.

You cannot change the distance. You can improve the other two. Google also states that there is no way to request or pay for a better local ranking, so treat any such offer as a warning sign.

## The setup checklist
1. **Name.** Use the real name on your signboard. "Sri Murugan Stores" is correct. "Sri Murugan Stores – Best Grocery Madurai 24x7" is not. Google does not allow taglines, phone numbers, opening hours or locations in the name.
2. **Category.** Choose the most exact one, and add as few others as possible.
3. **Address.** Place the pin on your actual door. A post box is not accepted, and Google says a virtual office is not eligible.
4. **Phone and website.** Use a number that somebody answers.
5. **Hours.** Add holiday hours before each festival. A customer who finds a closed shop may not return.
6. **Description.** Say what you do and for whom. Links, prices and offers are not allowed here.
7. **Photos.** Show the front of the shop, the inside, your products and your team. Use real photos.
8. **One profile for each location.** A second profile for the same shop can cause trouble for both.

## Reviews, the honest way
Ask every satisfied customer, not only your friends. The best moment is just after you have helped them. Send a direct link on WhatsApp and keep the message short.

Never buy reviews, and do not offer a gift in exchange for a good one. Reply to every review. For a bad one, stay polite, say what you will do, and continue the conversation by phone. Future customers read your reply more carefully than the complaint.

## A ten-minute monthly routine
| Task | Time |
|---|---|
| Check hours and phone number | 1 minute |
| Add two new photos | 3 minutes |
| Reply to new reviews | 4 minutes |
| Read the search terms people used | 2 minutes |

The last one is valuable. If people find you by searching for "cycle repair", but your profile mentions only cycle sales, you know what to add.

## Profile or website?
Use both when you can. The profile helps people nearby to find you. The website explains more, belongs to you, and does not change when a platform changes its rules.

Sources: [Google on local ranking](https://support.google.com/business/answer/7091), [guidelines for representing your business](https://support.google.com/business/answer/3038177).
=== publish-first-android-app-google-play
title: Publishing Your First Android App on Google Play: What to Expect
desc: The steps, costs and waiting time for a first Google Play release, including the $25 fee, identity checks and the 12 testers for 14 days rule.
cat: Mobile apps
Building the app is only half of the work. New developers are often surprised by the steps between "it works on my phone" and "anyone can install it". Here is the path, in order, so you can plan the dates.

## 1. Open a developer account
Google Play charges a one-time registration fee of US$25. You must be at least 18. Google may ask for a government ID and a card in your legal name. If the information is not valid, the fee is not returned, so use your real details.

There are two account types: **personal** and **organisation**. Decide carefully, because the next step depends on it.

## 2. Plan for the testing rule
If you have a personal account created after 13 November 2023, you cannot publish to everyone straight away. You must first run a closed test with at least **12 testers** who stay opted in for **14 days in a row**. After that you can apply for production access.

The days are the difficult part. If a tester leaves and joins again, that person's 14 days start again. Our advice:
- Invite more than 12 people, because some will drop out.
- Choose people who will really open the app.
- Start the test while you finish the store page, not after it.

Google says that its review of the application usually takes seven days or less, but it can take longer. In total, allow at least a month between a finished app and a public launch.

## 3. Prepare the store page
You will need:
- An app name, a short description and a full description.
- An icon and clear screenshots from the real app.
- A privacy policy on a public web page.
- Answers to the data safety questions. They must match what the app really does.
- A content rating questionnaire.

## 4. Offer account deletion
If people can create an account in your app, they must be able to delete it from inside the app. You also need a web page where they can ask for deletion without installing the app again. The web page is easy to miss.

## 5. Upload an app bundle
New apps on Google Play are published as an Android App Bundle (AAB), not as an APK. We explain the difference in [APK vs AAB](/blog/apk-vs-aab/).

## A realistic timeline
| Stage | Time to allow |
|---|---|
| Account and identity check | A few days |
| Closed test | At least 14 days |
| Production access review | Usually up to 7 days, sometimes more |
| Corrections, if something is rejected | About a week |

The first and last rows are our estimates. The middle two come from Google's rules.

## Before you press publish
Install the test version on an older phone with little free space. Turn off the internet and see what happens. Refuse every permission once. These three small tests can catch problems that lead to one-star reviews.

Rules change, so read the current pages before you plan your launch: [testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465), [registration](https://support.google.com/googleplay/android-developer/answer/6112435), [account deletion](https://support.google.com/googleplay/android-developer/answer/13327111).
=== apk-vs-aab
title: APK vs AAB: What Is the Difference and Which One Do You Need?
desc: APK and AAB explained in plain words: which file installs on a phone, which one Google Play wants, and what to ask your app developer for.
cat: Mobile apps
When your app is ready, your developer may send you two files with nearly the same name. One ends in .apk and the other in .aab. They are not interchangeable, and it helps to know which is which.

## The short answer
- An **APK** is a finished app that can be installed on an Android phone.
- An **AAB** (Android App Bundle) is a package for the store. It cannot be installed directly. Google Play uses it to make the right APK for each phone.

## A simple comparison
Think of a tailor. An APK is a stitched shirt in one size that is meant to fit everyone. An AAB is the cloth and the pattern. Google Play is the tailor that stitches the correct size for each customer.

Because of this, people who install from the Play Store usually download a smaller app. Their phone gets only the languages and screen images that it needs.

| | APK | AAB |
|---|---|---|
| Installs directly on a phone | Yes | No |
| Needed for new apps on Google Play | No | Yes, since August 2021 |
| Good for sharing a test version | Yes | No |
| One file for all phones | Often, so it is larger | Split by the store |

## Which one should you ask for?
Ask for **both**, plus the source code. Use the APK to try the app on your own phone. Use the AAB to publish on Google Play. Keep the source code, because neither file can be turned back into a project that you can easily edit.

## Signing: the part that really matters
Every Android app is signed with a digital key. It proves that an update comes from the same owner. For new apps, Google Play keeps the main signing key, and your developer signs uploads with a separate **upload key**.

If the upload key is lost, you can ask Google to reset it. If an older app never joined this system and its signing key is lost, Google cannot recover it. The app can then never be updated, and users have to install a new one.

So ask your developer three things:
1. Is Play App Signing on?
2. Where is the upload key stored, and who has the password?
3. Is the app in my developer account, or in yours?

The third answer should be "yours", meaning the business owner's.

## Is it safe to install an APK from a website?
It depends on the source. An APK from outside the store has not gone through the store's checks. Install one only from the maker's own website, make sure the address is correct, and stop if the app asks for permissions that do not fit its purpose. Never install an APK that arrives in a message from a stranger. This is a common way to steal banking details.

Sources: [Android App Bundle guide](https://developer.android.com/guide/app-bundle), [app signing guide](https://developer.android.com/studio/publish/app-signing).
=== how-much-does-an-app-cost
title: What Decides the Cost of a Mobile App? A Plain Guide
desc: Why one app costs a few thousand rupees and another costs lakhs: screens, logins, payments, admin panels and upkeep, with ways to spend less.
cat: Mobile apps
"How much for an app?" is like asking "How much for a building?" A shed and a hospital are both buildings. This guide explains what moves the price, so you can control it.

## Six things that raise the cost
1. **Accounts and logins.** Once users sign in, you need a server, a database, password resets and account deletion.
2. **An admin panel.** Somebody must add products, answer users and see reports. This is really a second application.
3. **Payments.** Every failed payment, refund and double tap must be handled correctly.
4. **Live features.** Chat, maps and tracking need constant communication with a server.
5. **Two platforms.** Android and iPhone can share most of their code through tools such as Flutter, but both still need testing.
6. **Custom design.** Original screens and animation take more time than a tidy standard layout.

## What does not cost much
An app that shows fixed information, works without an account and has two or three screens is simple. Our own starter package begins at ₹3,999. It covers a template-based Android app with up to three screens, or a clickable model of your idea. It does not include a server, Play Store fees, an iPhone version or notifications. For anything beyond that we give a separate quote, because an honest price needs a clear list of features.

## The costs after launch
| Cost | How often |
|---|---|
| Google Play registration (US$25) | Once |
| Apple developer membership | Every year |
| Server and database | Every month |
| SMS codes and other services | For each use |
| Updates for new phone versions | Every year |

Ask for the monthly running cost before you approve the build. An app that is cheap to build can be expensive to run.

## How to spend less without regret
**Test the idea first.** A clickable model or a one-page website can show you whether people want the product. It costs far less than a finished app.

**Build one path completely.** Choose the main task, such as booking a visit, and make it excellent. Leave chat, points and referrals for later.

**Use existing services.** Phone login, maps and payments already exist. Building your own is rarely sensible.

**Write the feature list yourself.** Put each feature in one of three groups: the app is useless without it, the app is better with it, and it would be nice one day. Ask for a price for the first group only.

## Comparing two quotes
Suppose one quote is half of another. Before you celebrate, check whether both include the server, the admin panel, testing, store publishing and support after launch. Also ask who owns the code. The cheaper quote may simply be the shorter list.

You can read what each of our packages includes on the [pricing page](/pricing/).
=== google-analytics-for-small-business
title: Google Analytics for Small Businesses: Five Numbers Worth Checking
desc: Skip the confusing reports. Five Google Analytics numbers that help a small business, what each one tells you, and what to do when it changes.
cat: Marketing
Google Analytics can show hundreds of reports. A small business needs about five numbers, checked once a week. Here they are, with the action that each one should lead to.

## 1. Where visitors come from
Look at the traffic acquisition report. It groups visits by source: search, direct, social, referral and so on.

**What to do:** if nearly everything comes from one source, you depend on it. Build a second one slowly, before you need it.

## 2. Which pages people land on
The landing page report shows where visits begin. It is often not the home page.

**What to do:** open your top three landing pages on a phone. Does each one say what you do and how to contact you? A visitor from search may never see your home page.

## 3. Key actions
Views do not pay bills. Calls, WhatsApp taps, form submissions and orders do. Mark these as key events, so that the reports count them.

**What to do:** divide the number of actions by the number of visits. If 200 people visited and 6 contacted you, that is 3%. Improving this number is often easier than finding more visitors.

## 4. Phone or computer
Check the share of visitors on phones.

**What to do:** if most people use phones, approve every design on a phone first. Many owners check their site only on an office computer, which their customers never see.

## 5. Change over time
Compare the last 28 days with the 28 days before. Four full weeks contain the same weekdays, so the comparison is fair.

**What to do:** look for a cause before you act. A festival, exams, or one popular post can explain a change that will not last.

## A weekly note that takes five minutes
| | This week | Last week |
|---|---|---|
| Visits | | |
| From search | | |
| Contacts | | |
| Contact rate | | |
| What we changed | | |

The last row is the most important one. Six months from now, nobody will remember when the phone number was moved to the top.

## Why the numbers never match
Analytics, Search Console and your ad account count different things. One counts visits, another counts clicks in search, and a third counts clicks on ads. Some visitors also refuse tracking, and others block it. Use each tool to see its own trend, and do not try to make the totals equal.

## Respect your visitors
Ask before you load analytics, and make "no" as easy as "yes". On our own website, analytics loads only after a visitor taps Allow. Your numbers will be smaller, but they will come from people who agreed. Never send names, phone numbers or email addresses to an analytics tool.
=== google-ads-or-meta-ads-small-budget
title: Google Ads or Meta Ads: Where Should a Small Budget Go?
desc: How to choose between Google Ads and Meta Ads when money is limited, how to run a fair two-week test, and the mistakes that waste a small budget.
cat: Marketing
With a large budget you can use both. With a small one, splitting the money often means that neither works. The choice becomes easier when you know the difference between **wanting** and **noticing**.

## The main difference
**Google Search ads** reach people who are already looking. Someone types "AC repair near me" because the AC has stopped working.

**Meta ads** (Facebook and Instagram) reach people who are not looking. They are watching videos, and your ad has to make them stop.

| Your business | A sensible first choice |
|---|---|
| Urgent needs: repair, towing, clinics | Google Search |
| People search for it by name: courses, tax filing | Google Search |
| Looks good in photos: food, fashion, gifts | Meta |
| New idea that nobody searches for yet | Meta |
| Local events | Meta |

## Before you spend one rupee
1. **Fix the page.** An ad brings people to a page. If the page is slow or has no clear button, you pay for visitors who leave.
2. **Decide what counts as success.** A call, a booking or an order. Likes do not count.
3. **Know your limit.** Suppose you earn ₹600 profit from a customer, and one in four enquiries buys. Each enquiry is then worth ₹150. If an enquiry costs more than that, you lose money.

## A fair two-week test
- Use one platform, one offer and one town.
- Write two versions of the ad, and change only one thing between them.
- Set a daily limit that you can afford to lose completely.
- Leave it alone for the first few days. Constant changes make the results impossible to read.
- Record every enquiry by hand: the date, the source, and whether the person bought.

After two weeks, divide the money spent by the number of real enquiries. Compare the answer with your limit. If it is lower, increase the budget slowly. If it is far higher, stop and look at the page and the offer before you blame the platform.

## Mistakes that waste small budgets
- **Broad words.** An ad for "shoes" will meet people who want pictures, jobs and repairs. "School shoes in Salem" is cheaper to learn from.
- **Forgetting negative keywords.** If you do not offer free courses, block the word "free".
- **Advertising to the whole of India** when you serve one district.
- **Sending everyone to the home page** instead of the page about the offer.
- **Slow replies.** An enquiry that waits until tomorrow has often bought elsewhere today.

## Keep control of the account
The ad account should belong to you, with your own payment method. Give the agency access as a partner. If you change agencies later, the history stays with you. Ask for a monthly report that shows the money paid to the platform separately from the fee paid to the agency.

## What ads cannot do
Ads bring attention. They cannot fix a weak offer, a poor product or unanswered calls. If referrals already bring you steady work, ask those customers why they recommend you. Their words are often your best advertisement.
=== protect-business-website-and-accounts
title: A Simple Security Checklist for Small Business Websites
desc: Ten practical steps to protect a small business website, domain and email, with no technical background needed, and what to do if something goes wrong.
cat: Security
Small sites are rarely attacked by a person who chose them. Automatic programs try thousands of websites, looking for an easy one. The goal is simple: do not be the easy one.

## Protect these three accounts first
Your **domain**, your **email** and your **hosting** control everything else. Anyone who gets into your email can reset the other passwords.

1. Use a long, different password for each. A password manager will remember them.
2. Turn on two-step login. An authenticator app is safer than SMS, but SMS is still better than nothing.
3. Check the recovery phone number and email. An old employee's number is a common weak point.
4. Register the domain in the owner's name, and turn on automatic renewal. Losing a domain through a missed payment is painful and avoidable.

## Look after the website
5. **Update it.** If your site uses WordPress or a similar system, install updates for the system, the theme and the plugins.
6. **Remove what you do not use.** An old plugin is still a door, even if nobody opens it.
7. **Give each person their own login**, with only the access they need. Remove it on the day they leave.
8. **Keep copies.** Save a backup outside the hosting account, and test one. A backup that has never been restored is only a hope.

## Take care of customer data
9. **Collect less.** If you do not need a date of birth, do not ask for it. Data you never collected cannot leak.
10. **Never ask for card numbers, OTPs or passwords in a form or on WhatsApp.** Use a known payment gateway, which keeps card details away from your website.

## Messages designed to rush you
Be careful with any message that creates panic: "Your domain expires today", "Your page will be deleted", "Pay this invoice now". Do not tap the link. Open the company's website yourself and check there. A genuine company will never ask for your OTP.

## If something goes wrong
1. Change the email password first, from a clean device. Then change the hosting and domain passwords.
2. Take screenshots and note the time.
3. Ask your host to restore a clean backup. Do not delete everything in a hurry, because the files can show how the attacker got in.
4. Tell customers honestly if their information may be affected, and get advice on your legal duties.
5. If money was lost in India, call the cybercrime helpline 1930 as soon as possible, or report it at [cybercrime.gov.in](https://cybercrime.gov.in).

## A quarterly habit
Put a reminder in your calendar every three months. Check the domain renewal date, the list of people with access, the last backup and the pending updates. It takes about twenty minutes, and it can prevent many of the emergencies described above.
