# Quick Answers library for extracheddar.com
# Each entry: id, pillar, question, answer, catch ("The Rind"), (link url, link label), keywords, check
# "check" = a fact with a figure or a rule that changes; re-verify it before it goes stale.
A = []
def add(id, pillar, q, a, catch, link, kw, check="Verified 2026-12-22. "):
    A.append(dict(id=id, pillar=pillar, q=q, a=a, catch=catch, link=link, kw=kw, check=check))

# ---------------- EARN: taxes ----------------
add("no-1099-still-owe", "earn", "Do I owe tax if I never got a 1099?",
    "Yes. Income counts whether or not a form shows up. Cash, Venmo, a gig app, a neighbor paying you: it all goes on your return.",
    "No form does not mean no tax. The IRS can still see the money if the payer reported it.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "1099 form never got no form cash venmo paypal cashapp owe report income unreported side hustle gig")

add("w2-vs-1099", "earn", "What is the difference between W-2 and 1099?",
    "A W-2 means you are an employee: your employer takes tax out of every paycheck. A 1099 means you are a contractor: you get the full amount and you set the tax aside yourself.",
    "A side hustle on top of a W-2 job still counts as 1099-style income, even though your job withholds tax on your wages.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "w2 w-2 1099 employee contractor independent difference withholding self-employed")

add("quarterly-taxes", "earn", "Do I have to pay taxes every quarter?",
    "Maybe. The IRS expects estimated payments if you expect to owe at least $1,000 for the year after withholding and credits. The usual due dates are April 15, June 15, September 15 and January 15.",
    "If you also have a W-2 job, you can often skip quarterly payments by raising the withholding on your W-4 instead.",
    ("/tools/side-hustle-tax-slice/", "Side Hustle Tax Slice"),
    "quarterly estimated taxes payments 1040-es pay quarter penalty underpayment owe due date",
    check="Verified 2026-12-22. IRS $1,000 estimated-tax threshold and quarterly dates (irs.gov/payments/estimated-taxes)")

add("what-can-i-deduct", "earn", "What can I write off from my side hustle?",
    "Costs that are ordinary and necessary for the hustle: supplies, fees the platform takes, the business share of your phone bill, and the miles you drive for work. Keep receipts and a mileage log.",
    "Only the business part counts. Your personal commute and your personal phone use do not.",
    ("/tools/mileage-log/", "Mileage Log"),
    "deduct deduction write off writeoff expenses business expense receipts supplies phone gas deductible")

add("standard-deduction", "earn", "What is the standard deduction?",
    "A set amount of income the IRS does not tax, so you do not have to list your expenses. For tax year 2026 it is $16,100 for a single filer. Most people take it.",
    "It applies to your income tax only. Self-employment tax is figured separately, and the standard deduction does not reduce it.",
    ("/tools/first-return/", "First Return Check"),
    "standard deduction itemize itemized single filer amount untaxed 16100",
    check="Verified 2026-12-22. 2026 standard deduction $16,100 single (irs.gov newsroom, tax year 2026 inflation adjustments)")

add("must-i-file", "earn", "Do I have to file a tax return?",
    "It depends on your income and type of income. If you had $400 or more of net self-employment earnings, you generally have to file even when your total income is low.",
    "Even if you do not have to file, you may want to. If tax was taken out of your paychecks, filing is how you get it back.",
    ("/tools/first-return/", "First Return Check"),
    "file filing required have to return threshold minimum income w-2 refund 400 self-employment",
    check="Verified 2026-12-22. $400 net self-employment filing rule (irs.gov/businesses/small-businesses-self-employed/self-employed-individuals-tax-center)")

add("tax-deadline", "earn", "When are taxes due?",
    "For income earned in 2026, the filing deadline is usually April 15, 2027. If you owe, the payment is due the same day.",
    "Filing an extension gives you more time to file, not more time to pay.",
    ("/articles/first-tax-return/", "Your first tax return"),
    "deadline due date april 15 when file extension late penalty tax day",
    check="Verified 2026-12-22. April 15 deadline; the date shifts if it lands on a weekend or holiday")

add("tips-taxable", "earn", "Are tips taxable?",
    "Yes. Tips are income, whether they come in cash or on a card. A new federal deduction lets people in qualifying tipped jobs deduct up to $25,000 of qualified tips from their income tax, for tax years 2025 through 2028.",
    "The deduction covers income tax only, you still owe Social Security and Medicare tax on tips, and it shrinks at higher incomes. Check that your job is on the IRS's qualifying list.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "tips tip cash tipped server bartender delivery doordash taxable no tax on tips deduction",
    check="Verified 2026-12-22. $25,000 max, 2025-2028, qualifying occupations, Social Security and Medicare still apply (irs.gov 'What the No Tax on Tips deduction means for you'). Phase-out above $150,000 single income.")

add("payment-app-income", "earn", "Does money I get on Venmo or Cash App count as income?",
    "It depends on why you got it. Pay from selling things or doing work is income. A friend paying you back for dinner is not.",
    "Apps send a Form 1099-K only above $20,000 and 200 transactions for 2026, but the income counts either way. No form does not mean no tax.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "venmo cash app cashapp paypal zelle 1099-k payment app friends reimbursement income sell",
    check="Verified 2026-12-22. 1099-K threshold $20,000 and 200 transactions for 2026 (irs.gov 1099-K FAQs). Card payments have no threshold; some states are lower.")

add("llc-needed", "earn", "Do I need an LLC to start a side hustle?",
    "No. You can start as a sole proprietor, which is the default when you earn on your own. Many people never form anything for a small side hustle.",
    "An LLC costs money in most states and does not change how your income is taxed on its own. Ask a pro if you have real liability risk.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "llc business entity sole proprietor register form company incorporate license")

add("business-license", "earn", "Do I need a business license for a side hustle?",
    "Sometimes. It depends on your city, county, state and what you do. Many gig jobs and small online sales need nothing, while food, childcare and some trades do.",
    "There is no single national answer. Search your city or state's name plus \"business license\" and look for the .gov site.",
    ("/tools/ten-side-hustles/", "Ten Side Hustles picker"),
    "license permit business registration city state local legal food cottage")

add("hustle-and-day-job", "earn", "Can I have a side hustle and a full-time job?",
    "Usually, yes. Check your employment agreement and handbook first. Some employers limit outside work that competes with them or uses their time and equipment.",
    "Never do hustle work on your employer's time or devices. That is where people get in trouble.",
    ("/tools/ten-side-hustles/", "Ten Side Hustles picker"),
    "side hustle full-time job employer allowed conflict moonlighting second job policy")

add("gig-gas", "earn", "Do delivery and rideshare apps pay for my gas?",
    "Not usually. You are a contractor, so the car, the gas, the insurance and the wear are on you. The app's number is what you get before those costs.",
    "A job that looks like $20 an hour can be much less after gas and wear. Run your own numbers.",
    ("/tools/gig-take-home/", "Gig Take-Home"),
    "gas fuel delivery doordash uber lyft instacart grubhub rideshare car costs expenses pay per hour wear")

add("first-customers", "earn", "How do I get my first customers?",
    "Start with people who already know you. Tell friends, family and neighbors exactly what you do, post in local groups, and ask your first happy customer for a referral.",
    "Do not price yourself so low that the first job loses money. Work out your number before you say it.",
    ("/tools/what-to-charge/", "What to Charge"),
    "customers clients first find get marketing referral word of mouth freelance start")

add("job-scams", "earn", "How do I spot a fake job or gig scam?",
    "Real employers do not charge you to start, do not ask for gift cards, and do not send you a check and ask you to wire back part of it. If the pay sounds too good for the work, it is a scam.",
    "Fake check scams are common. The check bounces days later and you owe the bank the money you sent.",
    ("/articles/ten-side-hustles/", "Ten side hustles"),
    "scam fake job fraud check gift card wire western union too good to be true remote job offer red flag")

# ---------------- KEEP ----------------
add("paycheck-smaller", "keep", "Why is my paycheck smaller than I expected?",
    "Your gross pay is what you earn. Your net pay is what lands in your account after taxes and deductions: federal income tax, Social Security (6.2%), Medicare (1.45%), often state tax, and anything like health insurance.",
    "A rate of $15 an hour is not $15 an hour in your pocket. Plan around net pay.",
    ("/tools/first-return/", "First Return Check"),
    "paycheck pay stub smaller less net gross withholding deductions fica social security medicare taking out")

add("w4-form", "keep", "What is a W-4, and should I change it?",
    "The W-4 is the form that tells your employer how much tax to withhold. You can update it any time, for example if you started a side hustle and want more taken out.",
    "Too little withheld means a bill in April. Too much is an interest-free loan to the government.",
    ("/tools/side-hustle-tax-slice/", "Side Hustle Tax Slice"),
    "w-4 w4 withholding employer form change paycheck extra withheld refund owe")

add("tax-refund", "keep", "Is a tax refund free money?",
    "No. A refund is your own money coming back because too much was taken out of your paychecks during the year.",
    "A big refund means you lent the IRS cash for free. A big bill means you did not set enough aside.",
    ("/articles/first-tax-return/", "Your first tax return"),
    "refund tax refund free money return back overpaid big refund when")

add("emergency-fund-size", "keep", "How big should my emergency fund be?",
    "A common starting goal is $500 to $1,000, then work toward three to six months of basic costs. Pick the first slice and start there.",
    "Those are rules of thumb. If your income swings a lot, aim higher. Nothing here is personal advice.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "emergency fund how much size months expenses rainy day cushion wheel savings goal")

add("save-per-month", "keep", "How much should I save each month?",
    "Start with an amount you will not miss, set it to move automatically the day you get paid, and raise it when you get a raise. The habit matters more than the first number.",
    "The 50/30/20 split (needs, wants, savings) is a rule of thumb, not a rule. Real life is messier.",
    ("/tools/uneven-income-budget/", "Uneven Income Budget"),
    "save how much monthly percent 50 30 20 budget rule automatic pay yourself first")

add("save-or-pay-debt", "keep", "Should I save or pay off debt first?",
    "Many people build a small cushion first so one surprise does not go back on a card, then attack the debt with the highest interest rate while paying the minimum on the rest.",
    "A credit card rate is usually far higher than a savings rate. A low or 0% loan is a different story. It depends on your rates.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "debt pay off save first credit card avalanche snowball interest loan which first")

add("high-yield-savings", "keep", "What is a high-yield savings account?",
    "A savings account that pays much more interest than a standard one, usually at an online bank. Check that it is FDIC insured, which protects up to $250,000 per depositor, per bank, per ownership category.",
    "The rate is variable. The bank can lower it any time, so a top rate today may not be one next year.",
    ("/tools/where-to-keep-cash/", "Where to Keep Cash"),
    "high yield savings account hysa interest rate apy online bank fdic insured where keep cash",
    check="Verified 2026-12-22. FDIC $250,000 coverage (fdic.gov); rates change constantly, so we do not quote one")

add("checking-vs-savings", "keep", "What is the difference between checking and savings?",
    "Checking is for money you spend: debit card, bills, paychecks. Savings is for money you leave alone, and it usually pays interest. Keeping them separate makes it harder to spend your cushion.",
    "Some savings accounts limit withdrawals or charge fees. Read the account terms before you open one.",
    ("/tools/where-to-keep-cash/", "Where to Keep Cash"),
    "checking savings difference account bank debit separate which account open")

add("overdraft-fees", "keep", "How do I stop paying overdraft fees?",
    "Turn on low-balance alerts, keep a small buffer in checking, and ask your bank about opting out of overdraft coverage on debit cards. Some banks offer accounts with no overdraft fees at all.",
    "If you opt out, a debit purchase can be declined at the register instead of going through with a fee.",
    ("/tools/where-to-keep-cash/", "Where to Keep Cash"),
    "overdraft fee bank charge negative balance nsf declined debit card opt out low balance alert")

add("cancel-subscription", "keep", "How do I cancel a subscription I forgot about?",
    "List every recurring charge from your last two bank or card statements, then cancel in the app or on the site's account page. If you cannot cancel, ask your card issuer to stop the payments.",
    "Free trials often turn into paid plans. Put a reminder in your phone the day you sign up.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "cancel subscription recurring charge forgot free trial membership gym streaming stop paying")

add("rent-affordable", "keep", "How much rent can I afford?",
    "A common rule of thumb is to keep rent at or below about 30% of your gross income. Add up utilities, internet and your commute too, since those change the real number.",
    "It is only a guide. In expensive cities many people pay more, and that leaves less for saving.",
    ("/tools/move-in-costs/", "Move-In Costs"),
    "rent afford how much 30 percent income apartment budget housing roommates utilities")

add("security-deposit", "keep", "What is a security deposit, and will I get it back?",
    "It is money the landlord holds in case of damage or unpaid rent, often about one month's rent. You get back what is left after legitimate deductions, within the time your state sets.",
    "Take dated photos of every room when you move in, and get the deposit terms in writing. Rules differ by state.",
    ("/tools/move-in-costs/", "Move-In Costs"),
    "security deposit landlord move out get back refund damage lease first month last month")

add("renters-insurance", "keep", "Is renters insurance worth it?",
    "Often yes. It usually costs little and covers your stuff if there is a fire or theft, and it covers some liability. Your landlord's insurance covers the building, not your belongings.",
    "Check the coverage limit and the deductible. Some leases require it anyway.",
    ("/tools/move-in-costs/", "Move-In Costs"),
    "renters insurance renter policy coverage belongings theft fire landlord lease required")

# ---------------- GROW ----------------
add("build-credit-no-history", "grow", "How do I build credit if I have none?",
    "The usual starting points are a secured credit card, a credit-builder loan, or becoming an authorized user on a trusted person's card. Pay on time and keep your balance low.",
    "Only the version where you pay on time works. Check that the lender reports to all three credit bureaus.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "build credit no history first card secured credit builder loan authorized user thin file start")

add("good-credit-score", "grow", "What counts as a good credit score?",
    "On the common FICO scale, 670 to 739 is considered good, 740 to 799 very good, and 800 and up exceptional. Higher scores generally get lower interest rates.",
    "There are many score versions. Your number can differ between apps and lenders.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "good credit score number 670 700 750 800 fico range what score need loan apartment",
    check="Verified 2026-12-22. FICO score bands (myfico.com); lenders use their own cutoffs")

add("check-credit-hurt", "grow", "Does checking my own credit score hurt it?",
    "No. Looking at your own score or report is a soft inquiry and does not affect your score. You can get your reports free at annualcreditreport.com.",
    "Apply for a new card or loan and the lender runs a hard inquiry, which can dip your score a little.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "check credit score hurt soft hard inquiry free report annualcreditreport look up",
    check="Verified 2026-12-22. Free weekly reports at annualcreditreport.com (confirm still offered)")

add("credit-card-yes-no", "grow", "Should I get a credit card?",
    "A card can build credit and is useful if you pay the full balance every month. If you tend to carry a balance, the interest can cost more than any rewards earn.",
    "Never put a purchase on a card that you could not pay off this month.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "credit card should i get first card student rewards balance interest pay in full")

add("what-is-apr", "grow", "What does APR mean?",
    "APR is the yearly cost of borrowing, shown as a percent. On a credit card, if you pay your full statement balance by the due date, you generally pay no interest on new purchases.",
    "Carry a balance and the APR starts charging you every month. That is the cost of not paying it off.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "apr annual percentage rate interest credit card loan what is cost borrowing")

add("what-is-roth", "grow", "What is a Roth IRA?",
    "A retirement account you fund with money you have already paid tax on. Growth and qualified withdrawals in retirement are tax-free. You need earned income to contribute, and the 2026 limit is $7,500.",
    "You can pull out what you put in, but taking out earnings early may mean tax and a 10% penalty. High earners face income limits.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "roth ira retirement account what is contribute limit tax-free 7500 start invest early withdraw",
    check="Verified 2026-12-22. 2026 IRA limit $7,500 (irs.gov); Roth income phase-outs")

add("start-investing", "grow", "Should I start investing?",
    "Many people build a small emergency cushion and clear high-interest debt first. After that, low-cost funds are a common way to start. Only invest money you will not need for several years.",
    "Investments can lose money. We are not telling you what to buy.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "invest investing stocks index fund etf start beginner brokerage market risk")

add("401k-match", "grow", "What is a 401(k) match?",
    "If your employer offers a match, they add money when you contribute, up to a limit. It is part of your pay you leave on the table if you skip it.",
    "Matches can come with a vesting schedule, meaning you may have to stay a set time to keep the employer's part.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "401k 401(k) match employer retirement free money vest vesting contribute work plan",
    check="Verified 2026-12-22. 2026 employee 401(k) limit $24,500 (irs.gov) if you ever quote it")

add("crypto-yes-no", "grow", "Should I buy crypto?",
    "We will not tell you what to buy. Crypto prices swing hard, and many people lose money. If you do, use only money you can afford to lose and not your emergency fund.",
    "Selling or swapping crypto can be taxable, and so can getting paid in it.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "crypto bitcoin ethereum coin buy invest nft speculation worth it risk")

# ---------------- SAVE ----------------
add("unclaimed-money", "save", "How do I find unclaimed money with my name on it?",
    "Every state holds unclaimed property such as old paychecks, deposits and refunds. Search your state's official site, which you can reach through unclaimed.org.",
    "Never pay a company to find it for you. The real search is free.",
    ("/tools/free-money-list/", "Free Money List"),
    "unclaimed money property missing lost forgotten refund state treasury find name free search",
    check="Verified 2026-12-22. unclaimed.org is run by NAUPA; confirm it still points to state sites")

add("student-discounts", "save", "Where can students get discounts?",
    "Many software, streaming, transit and retail brands give student pricing if you verify with a school email or ID. Check the brand's own student page first.",
    "Verification services sometimes sell your data. Read what you agree to.",
    ("/tools/free-money-list/", "Free Money List"),
    "student discount deals cheaper school id college verify unidays amazon spotify software")

add("cashback-worth-it", "save", "Is cashback worth it?",
    "Sometimes. A cashback card or app pays you a small percent back, which is a real gain only if you were going to buy the thing anyway.",
    "Spending more to earn rewards, or carrying a balance, wipes out the gain.",
    ("/tools/cashback-reality-check/", "Cashback Reality Check"),
    "cashback cash back rewards points app card worth it miles ibotta rakuten")

# ---------------- Added Dec 22: more Grow, Save, Keep ----------------
add("pay-stub", "keep", "How do I read my pay stub?",
    "Start with gross pay (what you earned) and end with net pay (what you got). In between are pre-tax deductions like a 401(k) or health insurance, then taxes: federal income tax, Social Security (6.2%), Medicare (1.45%) and often state tax.",
    "Check the hours and rate against what you worked. Payroll errors happen, and the sooner you report one the easier it is to fix.",
    ("/tools/first-return/", "First Return Check"),
    "pay stub paystub payslip read gross net deductions ytd year to date check breakdown fica withholding what is taken out")

add("compound-interest", "grow", "What is compound interest?",
    "Interest that earns interest. $1,000 at an example 5% a year becomes about $1,050 after one year and about $1,629 after ten, because each year's interest is added to what earns the next year's.",
    "5% is an example, not a promise. Real rates change, and prices rise over time too.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "compound interest compounding grow growth interest on interest savings example how money grows time")

add("start-early", "grow", "Does starting early really matter?",
    "Yes, because time does most of the work. At an example 6% a year, $100 a month for 10 years grows to about $16,400. The same $100 a month for 30 years grows to about $100,500, even though you only put in three times as much.",
    "Those are example numbers with steady returns. Real investments go up and down and can lose money.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "start early young time invest 100 a month 30 years 10 years compound retirement how long late begin now")

add("rule-of-72", "grow", "What is the rule of 72?",
    "A quick way to estimate how long money takes to double: divide 72 by the yearly rate. At an example 6%, it takes about 12 years. At 3%, about 24.",
    "It is a rough shortcut, not exact, and the same math works against you on debt.",
    ("/tools/roth-vs-saving/", "Roth IRA vs Saving"),
    "rule of 72 double doubling how long money grow rate years estimate shortcut")

add("minimum-payment-trap", "grow", "Why does paying only the minimum take so long?",
    "Most of a small payment goes to interest. On a $2,000 balance at an example 24% APR, paying $50 a month takes about 81 months and costs about $2,060 in interest, so you pay back more than double.",
    "A fixed payment is used here. Real minimum payments are often a percent of the balance and shrink, which stretches it out even more.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "minimum payment credit card balance interest pay off how long years apr trap debt only minimum")

add("avalanche-snowball", "grow", "What is the debt avalanche vs the snowball?",
    "Avalanche means paying extra on the highest-interest debt first, which costs the least overall. Snowball means paying off the smallest balance first, which gives you quick wins. In both, you pay at least the minimum on everything else.",
    "The best method is the one you will stick with. Avalanche saves more, but only if you keep going.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "avalanche snowball debt payoff order which first highest interest smallest balance multiple cards loans strategy")

add("negotiate-bill", "save", "Can I really negotiate my phone or internet bill?",
    "Often, yes. Call the provider, say you are reviewing your budget, and ask what promotions or cheaper plans you qualify for. Mention a competitor's price if you have one, and ask politely for the retention department.",
    "Promotions expire and some come with a new contract. Get the new price and the end date in writing before you hang up.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "negotiate bill lower phone internet cable cell wireless provider cheaper call retention promotion cancel threaten")

add("bill-call-script", "save", "What do I say when I call to lower a bill?",
    "Keep it short: \"I have been a customer for a while and I am reviewing my budget. What promotions or lower plans can you offer me?\" Then stop talking and listen. If the first person cannot help, ask for a supervisor or the retention team.",
    "Stay calm and polite. Write down the agent's name and what they promised so you can point to it later.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "script what to say call lower bill negotiate phone supervisor retention ask discount promotion words")

add("medical-bill-negotiate", "save", "Can I negotiate a medical bill?",
    "Often you can. Ask for an itemized bill, check it for errors, and ask the billing office about financial assistance, discounts and payment plans before you pay or let it go to collections.",
    "Rules and help programs vary by provider. Ask what is available before you assume you owe the full amount.",
    ("/tools/free-money-list/", "Free Money List"),
    "medical bill hospital doctor negotiate itemized financial assistance payment plan collections lower er surprise")

add("groceries-cheaper", "save", "How do I spend less on groceries?",
    "Plan a few meals around what you already have, shop with a list, compare unit prices, and try store brands. Do not shop hungry.",
    "Buying in bulk only saves money if you actually use it. Food you throw away costs full price.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "groceries grocery food cheaper spend less budget meal plan store brand cook save money on food shopping list")

add("unit-price", "save", "What is a unit price, and why does it matter?",
    "It is the price per ounce, per count or per pound, shown on the shelf tag. It lets you compare two sizes or brands fairly, because the bigger package is not always the better deal.",
    "Check that both prices use the same unit, such as ounces for both. Sales and coupons can flip the answer.",
    ("/tools/cashback-reality-check/", "Cashback Reality Check"),
    "unit price per ounce per pound bulk compare size shelf tag deal cheaper brand store")

add("eating-out-cost", "save", "How much does eating out really cost?",
    "More than it feels like. A $15 lunch three days a week is $45 a week, or about $2,340 a year.",
    "Those are example numbers. Add up your own last month before you decide what to change.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "eating out restaurants lunch takeout delivery food cost coffee yearly add up spending fast food doordash")

# ================= BATCH 3 (2026-12-22): evergreen how-it-works answers =================
EV = "Evergreen how-it-works answer, no figures to go stale. Added 2026-12-22."

# ---------------- EARN ----------------
add("hobby-or-business", "earn", "Is my side hustle a hobby or a business?",
    "The IRS looks at whether you run it to make a profit: you track the money, you charge real prices, you put in regular time and you try to improve it. Either way, the money you earn is income you report.",
    "The label changes which costs you can write off. Hobby costs are generally not deductible, so keep records that show you're actually running a business.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "hobby business side hustle profit motive irs deduct expenses count as business sell crafts",
    "Check the IRS hobby-vs-business rules each filing season; deduction rules for hobby expenses have changed before.")

add("self-employment-tax", "earn", "What is self-employment tax?",
    "It's the Social Security and Medicare tax you pay yourself when you work for yourself. It's 15.3% of your net earnings (the 12.4% + 2.9% an employer would normally split with you), figured on 92.35% of net earnings, and half of it is deductible.",
    "It's on top of income tax, and it's the slice most first-timers don't see coming. Federal only; your state may add its own.",
    ("/tools/side-hustle-tax-slice/", "Side Hustle Tax Slice"),
    "self-employment tax se tax 15.3 social security medicare schedule se freelancer contractor surprise",
    "Verified earlier in the Rind-of-the-week post (15.3%, 92.35%). Re-check the Social Security wage cap yearly if we ever quote it.")

add("track-side-income", "earn", "How do I keep track of side hustle money?",
    "Open a separate account just for the hustle. Run all the income and expenses through it, and note the date, who paid and what for. At tax time, your records are already done.",
    "Mixing it with your regular spending is the easy way to lose track of deductions and lose track of what you owe.",
    ("/tools/mileage-log/", "Mileage Log"),
    "track income bookkeeping separate account records receipts spreadsheet organize expenses side hustle taxes",
    EV)

add("sell-old-stuff-tax", "earn", "Do I pay tax when I sell my old stuff?",
    "Usually not, if you sell personal items for less than you paid. That's a loss, not a gain. If you sell something for more than you paid, the profit can be taxable. Buying things to resell on a regular basis is a business.",
    "Payment apps and marketplaces may send you a form for large amounts. A form doesn't mean you owe tax, but keep what you paid so you can show a loss.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "sell old stuff used items ebay facebook marketplace poshmark depop resell flipping garage sale taxable profit loss",
    "Rules for resale and reporting thresholds change; re-check the 1099-K threshold wording if we add a figure.")

add("deduct-phone", "earn", "Can I deduct my phone for my side hustle?",
    "You can generally deduct the share you use for the hustle. If 40% of your phone use is for work, 40% of the bill is the number to look at.",
    "You need a reasonable way to show the split, and personal use doesn't count. Keep it simple and honest.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "deduct phone cell bill internet laptop equipment business use percentage write off expenses",
    "Business-use-percentage rule; confirm in IRS Pub 535 if we add detail.")

add("first-day-forms", "earn", "What forms do I fill out when I start a new job?",
    "Usually two. A W-4 tells your employer how much tax to take out of each paycheck. An I-9 proves you're allowed to work in the U.S. You'll also set up direct deposit.",
    "If you get the W-4 wrong, you either owe tax in April or lend the government money all year. You can change it later.",
    ("/tools/seasonal-jobs/", "Seasonal Jobs"),
    "new job first day forms w-4 i-9 paperwork onboarding direct deposit hired start work",
    EV)

add("ask-for-raise", "earn", "How do I ask for a raise?",
    "Pick a calm moment, not a crisis. Bring what you've done and what the work is worth, name a number, and ask for a time to talk. Short and specific works better than a speech.",
    "The answer might be no or not yet. Ask what it would take to get a yes, and write down the date to ask again.",
    ("/tools/what-to-charge/", "What To Charge"),
    "raise ask boss pay salary negotiate promotion more money job worth underpaid",
    EV)

add("get-paid-clients", "earn", "How do I make sure clients actually pay me?",
    "Agree on the price and the date in writing before you start. Ask for part up front on bigger jobs. Send an invoice the day you finish, with the due date on it.",
    "Even careful people get paid late sometimes. Send a friendly reminder the day after the due date, and don't start more work for someone who owes you for the last job.",
    ("/tools/what-to-charge/", "What To Charge"),
    "client pay invoice late payment freelance deposit contract agreement get paid chasing unpaid",
    EV)

add("work-check-boss", "earn", "Can my main job stop me from having a side hustle?",
    "Sometimes. Read your contract and employee handbook for words like outside work, conflict of interest or moonlighting. Many employers don't mind if it doesn't compete and doesn't touch your hours.",
    "Don't use work time, equipment or clients for your hustle. When in doubt, ask your manager in a calm, plain way.",
    ("/articles/ten-side-hustles/", "10 side hustles with no money"),
    "boss employer allowed side hustle moonlighting contract handbook conflict of interest second job permission",
    "Rules vary by employer and state; this is general information.")

# ---------------- KEEP ----------------
add("how-to-budget", "keep", "How do I make a budget when I've never had one?",
    "Start with last month. List what came in, then what went out, then put each item into needs, wants or savings. A budget is a plan for the next month, based on what really happened.",
    "Don't build it from a guess. The first month will feel off; adjust and keep going.",
    ("/tools/uneven-income-budget/", "Uneven Income Budget"),
    "budget how to start make a budget plan beginner monthly spending tracking needs wants",
    EV)

add("fifty-thirty-twenty", "keep", "What is the 50/30/20 rule?",
    "A starting point: about 50% of your take-home pay for needs, 30% for wants and 20% for saving and paying off debt. It's a rough guide, not a law.",
    "In an expensive city or on a low income, needs can take more than half. Start with what's real and nudge it.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "50 30 20 rule budget percent needs wants savings split rule of thumb",
    "A common rule of thumb; it's labeled as a guide in the answer.")

add("gross-vs-net", "keep", "What is the difference between gross and net pay?",
    "Gross is what you earn before anything comes out. Net, or take-home pay, is what lands in your account after taxes and deductions like health insurance or a retirement plan.",
    "Budget with net, not gross. Planning on the bigger number is how a month ends up short.",
    ("/answers/pay-stub/", "How to read a pay stub"),
    "gross net pay take-home paycheck difference salary after tax deductions what i actually get",
    EV)

add("automate-savings", "keep", "What does 'pay yourself first' mean?",
    "Move money to savings the day you're paid, before you spend. Set up an automatic transfer so you don't have to decide each time.",
    "Start small enough that you won't pull it back out. A small amount that stays beats a big one that doesn't.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "pay yourself first automatic transfer savings automate auto save habit payday",
    EV)

add("sinking-fund", "keep", "What is a sinking fund?",
    "A small pot of money for a cost you know is coming, like car registration, a trip or holiday gifts. You divide the total by the months left and set that amount aside each month.",
    "It's different from an emergency fund. An emergency fund is for surprises; a sinking fund is for things you saw coming.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "sinking fund save for planned expense irregular bills annual car registration holiday gifts trip",
    EV)

add("bank-or-credit-union", "keep", "Bank or credit union: which is better?",
    "Both can be fine. Credit unions are member-owned and often have lower fees and better rates. Big banks usually have more branches and apps. Compare fees, rates and what you need.",
    "Check that it's insured: FDIC for banks, NCUA for credit unions. Both protect up to $250,000 per depositor in the standard case.",
    ("/tools/where-to-keep-cash/", "Where To Keep Cash"),
    "bank credit union which better fees checking account open choose local online insured ncua",
    "$250,000 FDIC/NCUA standard amount verified on fdic.gov 2026-12-22 (NCUA figure not separately re-checked).")

add("is-my-money-insured", "keep", "Is my money safe in the bank?",
    "If it's an FDIC-insured bank, deposits are protected up to $250,000 per depositor, per bank, per ownership category. That covers checking, savings and CDs.",
    "Insurance covers the bank failing, not you getting scammed. It also doesn't cover stocks, crypto or most apps unless the money sits at an insured bank.",
    ("/tools/where-to-keep-cash/", "Where To Keep Cash"),
    "fdic insured safe bank failure deposit insurance 250000 protected apps chime venmo cash app crypto",
    "Verified 2026-12-22 against fdic.gov: $250,000 per depositor, per insured bank, per ownership category.")

add("stolen-card", "keep", "What do I do if my debit or credit card is stolen?",
    "Call the number on the back of your card or use the bank's app to lock it and report it right away. Then check your recent charges and ask for a new card.",
    "Speed matters. Rules protect you more the sooner you report, and a debit card pulls money straight from your account, so watch it closely.",
    ("/answers/overdraft-fees/", "Overdraft fees"),
    "stolen card lost fraud unauthorized charge debit credit report lock freeze bank scam",
    "General guidance; we don't quote liability limits. If we add them, verify against the CFPB.")

add("split-with-roommates", "keep", "How do I split bills with roommates without drama?",
    "Decide it before the first bill. Put recurring bills in one shared way, like a shared account or an app, and split by something fair. Write it down and put it where everyone can see.",
    "Name one person to be on the lease and the account if possible, and agree what happens if someone moves out or pays late.",
    ("/tools/move-in-costs/", "Move-In Costs"),
    "roommates split bills rent utilities wifi venmo shared expenses fair housemate chores money",
    EV)

# ---------------- GROW ----------------
add("credit-utilization", "grow", "What is credit utilization?",
    "It's how much of your credit limit you're using. A $600 balance on a $1,500 limit is 40%. A common guideline is to stay under 30%, and lower is usually better.",
    "The 30% line is a rule of thumb, not an official cutoff. Paying your card down before the statement date can help the number that gets reported.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "credit utilization ratio limit balance 30 percent score debt to limit paying down card",
    "30% is a widely used guideline, not an official cutoff; keep that wording.")

add("authorized-user", "grow", "What is an authorized user on a credit card?",
    "It's someone added to another person's card account. The account's history can show on their credit report, which can help someone with no history start building one.",
    "If the main cardholder pays late or maxes the card, it can hurt you. Only do it with someone who uses credit well and who you trust.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "authorized user parent credit card added build credit history piggyback thin file",
    EV)

add("pay-card-in-full", "grow", "Should I pay my credit card in full every month?",
    "If you can, yes. Paying the full statement balance by the due date generally means no interest on your purchases.",
    "Paying only the minimum keeps you in debt and the interest adds up fast. If you can't pay it all, pay as much as you can and never miss the due date.",
    ("/answers/minimum-payment-trap/", "The minimum payment trap"),
    "pay credit card in full statement balance interest grace period due date minimum carry balance",
    EV)

add("secured-card", "grow", "What is a secured credit card?",
    "You put down a refundable deposit, and that becomes your credit limit. You use it like a normal card, and the issuer reports your payments to the credit bureaus, which builds your history.",
    "Check that it reports to all three bureaus, watch for annual fees, and pay it off every month.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "secured credit card deposit build credit no history starter card limit refundable",
    EV)

add("what-is-index-fund", "grow", "What is an index fund?",
    "It's a fund that holds a little of many companies and follows a market index, like the S&P 500. You buy one share of the fund and own a slice of all of them.",
    "It can go down as well as up, and it's meant for money you won't need for years. Check the fund's fee, called the expense ratio.",
    ("/tools/roth-vs-saving/", "Roth vs. Saving"),
    "index fund etf s&p 500 diversified expense ratio low cost beginner investing broker",
    "Educational only; no returns quoted.")

add("what-is-inflation", "grow", "What is inflation, and why should I care?",
    "Inflation means prices go up over time, so the same dollar buys less. It's why money sitting in an account that pays less than inflation slowly loses buying power.",
    "Don't panic-spend or take big risks because of it. Do pick an account whose rate keeps up, and put long-term money where it can grow.",
    ("/tools/where-to-keep-cash/", "Where To Keep Cash"),
    "inflation prices rising cost of living buying power purchasing power savings interest rate",
    EV)

add("roth-income-limit", "grow", "Is there an income limit for a Roth IRA?",
    "Yes. For 2026, a single filer can put in the full $7,500 with income under $153,000. The amount shrinks between $153,000 and $168,000 and is zero above that. Married filing jointly: $242,000 to $252,000.",
    "The limit is based on modified adjusted gross income, and the numbers change most years. Check the current year before you contribute.",
    ("/tools/roth-vs-saving/", "Roth vs. Saving"),
    "roth ira income limit phase out contribution limit 7500 magi single married eligible too much money",
    "Verified 2026-12-22: $7,500 limit; single phase-out $153,000-$168,000; joint $242,000-$252,000 (Vanguard, Fidelity). Update yearly (2027: $158,000 single, $250,000 joint per Fidelity).")

add("fix-credit-report-error", "grow", "What if there's a mistake on my credit report?",
    "Get your free reports at AnnualCreditReport.com, then dispute the error with the credit bureau that shows it, and with the company that reported it. Include proof and keep copies.",
    "Disputes take time. Only dispute real errors; a true late payment generally stays on your report.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "credit report error mistake dispute wrong account fix bureau equifax experian transunion annualcreditreport",
    "Verified 2026-12-22 that AnnualCreditReport.com offers free reports; dispute process is general.")

add("cosign-loan", "grow", "Should I cosign a loan for someone?",
    "Think of it as taking the loan yourself. If the other person misses a payment, the lender can come to you, and it can hurt your credit.",
    "Only cosign if you could afford to pay the whole thing and you'd be okay if the relationship got awkward.",
    ("/tools/credit-score-basics/", "Credit Score Basics"),
    "cosign co-sign loan friend family parent responsible credit risk apartment car student",
    EV)

# ---------------- SAVE ----------------
add("cheaper-phone-plan", "save", "How do I get a cheaper phone plan?",
    "Look at what you really use, then compare. Prepaid plans and plans from smaller carriers that use the big networks are often cheaper. Check that coverage works where you live.",
    "Watch for the price after the promo ends, and for charges to unlock or pay off a phone you owe on.",
    ("/answers/negotiate-bill/", "How to negotiate a bill"),
    "cheaper phone plan cell bill prepaid mvno carrier switch data lower wireless unlimited",
    EV)

add("free-trial-trap", "save", "How do I avoid the free trial trap?",
    "Put the cancel date in your calendar the day you sign up, and use a reminder a day or two before. Read what it costs after the trial ends.",
    "Many trials charge the full price on the first day after. Cancel as soon as you remember, since most let you keep it until the end.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "free trial cancel subscription auto renew charge forgot calendar reminder streaming app",
    EV)

add("buy-now-pay-later", "save", "Is buy now, pay later a good idea?",
    "It can be fine if you'd buy the item anyway and you know you can pay every installment on time. It's still debt.",
    "It makes spending feel smaller than it is, and late fees or stacked plans can sneak up. Ask yourself if you'd buy it if you had to pay in full today.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "buy now pay later bnpl afterpay klarna affirm installments split payments debt",
    "Terms vary by provider; no figures quoted.")

add("wait-24-hours", "save", "How do I stop impulse buying?",
    "Use a waiting rule. Put the item in the cart, wait 24 hours, and then decide. For bigger things, wait a week.",
    "If you still want it later and it fits your budget, buy it. That's not saving; it's spending on purpose.",
    ("/tools/cashback-reality-check/", "Cashback Reality Check"),
    "impulse buying stop spending wait 24 hours rule shopping cart online shopping self control",
    "This is our own suggestion, not a rule; keep it labeled that way.")

add("shop-car-insurance", "save", "How do I get cheaper car insurance?",
    "Get quotes from a few companies for the same coverage, ask about discounts, and re-shop every year or two. Raising your deductible lowers the price if you could cover it.",
    "Don't cut coverage below what your state requires, or what you'd need after a crash. The cheapest policy isn't a deal if it doesn't pay.",
    ("/answers/negotiate-bill/", "How to negotiate a bill"),
    "car insurance cheaper auto quotes shop around deductible discount lower premium compare",
    EV)

add("lower-utility-bill", "save", "How can I lower my utility bills?",
    "Check your last few bills to see what's high. Common fixes: adjust the thermostat a few degrees, unplug things that use power when they're off, and wash full loads. Ask your utility about assistance programs.",
    "Small changes add up slowly. Big savings usually come from heating and cooling.",
    ("/tools/move-in-costs/", "Move-In Costs"),
    "utility bills electric gas water lower reduce energy thermostat save heating cooling assistance",
    EV)

add("used-or-new-car", "save", "Should I buy a used or a new car?",
    "A used car is usually cheaper to buy, and new cars lose value fastest in the first years. A new car may cost less to fix early on.",
    "Count the full cost, not just the payment: insurance, gas, repairs and interest. Have a mechanic check any used car before you buy.",
    ("/tools/gig-take-home/", "Gig App Take-Home"),
    "used car new car buy vehicle first car loan payment depreciation insurance mechanic inspection",
    "General guidance; no figures quoted.")

add("free-fun-things", "save", "How do I have fun without spending much?",
    "Libraries lend books, movies and often tools and passes. Parks, free community events and cooking with friends cost little. Many cities list free days at museums.",
    "Fun is part of the plan. A small fun line in your budget means you won't blow it later.",
    ("/tools/build-your-wheel/", "Build Your Wheel"),
    "free fun cheap things to do library entertainment social friends budget date ideas events",
    EV)

add("no-spend-challenge", "save", "What is a no-spend challenge?",
    "You pick a stretch, like a weekend or a month, and spend only on needs: rent, bills, food, transport. It shows you where the money was going.",
    "Make it reasonable. A challenge you can finish teaches more than one you quit on day three.",
    ("/tools/subscription-cleanout/", "Subscription Cleanout"),
    "no spend challenge month cut spending reset budget frugal save money challenge",
    EV)

add("pet-on-taxes", "earn", "Can I claim my pet on my taxes?",
    "Not as a dependent. Pets don't meet the IRS rules for one. A few costs can be deductible in special cases: a trained service animal (as a medical expense if you itemize), a working animal in your business, or out-of-pocket costs of fostering for a qualified nonprofit rescue (as a charitable gift if you itemize).",
    "Everyday pet costs like food, vet bills for a regular pet and pet insurance are generally not deductible. Medical expenses only help once they pass 7.5% of your income, and you need records that show why the animal qualifies.",
    ("/articles/taxes-for-side-hustlers/", "Taxes for side hustlers"),
    "pet dog cat claim dependent taxes deduct vet service animal foster dog guide animal write off pets",
    "Verified 2026-12-22: no dependent; service animal under IRS Pub 502 (itemize, 7.5% of AGI floor); foster costs under Pub 526 via qualified 501(c)(3); business working animals. Emotional-support-only animals generally don't qualify (sources vary; wording kept cautious).")
