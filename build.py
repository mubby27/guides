# -*- coding: utf-8 -*-
"""Free guide site (GitHub Pages) that answers real search questions and links to our Gumroad products.
Facts only from checked sources already in the project (GOV.UK checks 28-29 Dec 2026, Etsy fee rates checked 28 Dec 2026).
Run: python build.py"""
import os, json, datetime, html

BASE = "https://mubby27.github.io/guides/"
HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()
G = "https://mubbyola.gumroad.com/l/"
P = {
 "goydet": ("Quarterly Tax Date Planner", "Free", "Type your income, see the year Making Tax Digital starts for you, and add all four deadlines to Google, Apple or Outlook calendar with a two-week reminder."),
 "uvlqb":  ("UK Tax Record Workbook", "$12", "Add one row per income or expense and it works out all four quarterly totals for Making Tax Digital, with two trades and UK property kept apart."),
 "rgxbel": ("Etsy Fee Calculator", "Free", "One offline file: pick your country, enter a price and your costs, see the fees, your profit and the price for your target margin."),
 "phqqbn": ("Shop Profit Kit", "$12", "A workbook that adds up every Etsy fee per item, finds the price for your target margin, and totals each month's profit from your orders."),
 "lvzif":  ("Craft Fair & Market Stall Profit Tracker", "$8", "Log sales, stock, stall fee and travel for each event and get profit, profit per hour and a clear book-again signal."),
 "jzfuhd": ("Invoice & Late Payment Tracker", "$9", "Log each invoice once: it works out the due date, days overdue and the next step, with a total-owed summary."),
 "hdrzfh": ("Creator Sponsorship & Brand Deal Tracker", "$9", "Track each brand deal from pitch to payment: late work and unpaid fees flagged, and what each hour earned."),
 "suvqwf": ("Small Shop Planner 2027", "$7", "A linked PDF with a year view, twelve months, every week, and pages for launches, stock and money. Tablet or print."),
 "npcqzu": ("Streetwear Brand Launch Blueprint", "$19", "A 25-page guide from brand DNA and suppliers to pricing, your first drop and launch week."),
}

# ---- Etsy worked examples, computed with the same formula as the calculator ----
TRX, LIST = 0.065, 0.20
C = {"United States": ("USD", 0.03, 0.25, 0.0, 1.0, "$"), "United Kingdom": ("GBP", 0.04, 0.20, 0.0048, 0.80, "£"),
     "Germany": ("EUR", 0.04, 0.30, 0.0, 0.92, "€"), "Türkiye": ("TRY", 0.065, 14.0, 0.0167, 40.0, "TRY ")}
def etsy(country, price, cost):
    cur, pp, fixed, extra, usd, sym = C[country]
    pct = TRX + pp + extra
    fees = price * pct + fixed + LIST * usd
    return fees, price - fees - cost, sym
def etsy_row(country, price, cost):
    f, pr, s = etsy(country, price, cost)
    return f"<tr><td>{country}</td><td>{s}{price:,.2f}</td><td>{s}{f:,.2f} ({f/price:.0%})</td><td>{s}{cost:,.2f}</td><td><b>{s}{pr:,.2f}</b></td></tr>"
ETSY_TABLE = ("<table><tr><th>Shop country</th><th>Price</th><th>Etsy fees</th><th>Your costs</th><th>Profit</th></tr>" +
  etsy_row("United States", 25, 8) + etsy_row("United Kingdom", 20, 6) + etsy_row("Germany", 22, 7) + etsy_row("Türkiye", 800, 250) + "</table>"
  "<p class='note'>Assumptions: no shipping charged, no Offsite Ads, no VAT on fees; listing fee $0.20 converted at 1 USD = 0.80 GBP, 0.92 EUR, 40 TRY. Rates checked 28 December 2026 and they change, so compare with your own shop's fee page.</p>")
f100, p100, _ = etsy("Türkiye", 100, 0)

A = []  # (slug, title, description, products[], body_html)
def art(slug, title, desc, prods, body): A.append((slug, title, desc, prods, body))

TAXNOTE = "<p class='note'>Checked on GOV.UK on 28–29 December 2026. General information, not tax advice. Rules can change: confirm on GOV.UK or with an accountant.</p>"

art("making-tax-digital-deadlines-2027-28", "Making Tax Digital deadlines for 2027 to 2028: the four quarterly dates",
 "The four Making Tax Digital for Income Tax quarterly update deadlines for the 2027 to 2028 tax year, what each covers, and how they fit with your tax return.",
 ["goydet", "uvlqb"], f"""
<p>If Making Tax Digital for Income Tax applies to you from 6 April 2027, you send HMRC four quarterly updates during the 2027 to 2028 tax year. None of them is on 31 January. That date stays for your yearly tax return and payment.</p>
<h2>The four deadlines</h2>
<table><tr><th>Update</th><th>Covers up to</th><th>Deadline</th></tr>
<tr><td>1</td><td>5 July 2027</td><td><b>7 August 2027</b></td></tr>
<tr><td>2</td><td>5 October 2027</td><td><b>7 November 2027</b></td></tr>
<tr><td>3</td><td>5 January 2028</td><td><b>7 February 2028</b></td></tr>
<tr><td>4</td><td>5 April 2028</td><td><b>7 May 2028</b></td></tr></table>
<h2>Does it apply to you?</h2>
<p>It depends on your <b>qualifying income</b>: self-employment and UK property income <i>before expenses</i>, added together. If it was over £30,000 in the 2025 to 2026 tax year, you start on 6 April 2027. Over £50,000 in 2024 to 2025 meant you started on 6 April 2026. Over £20,000 in 2026 to 2027 means you start on 6 April 2028.</p>
<h2>Calendar quarters move the period, not the deadline</h2>
<p>You can choose calendar update periods (for example 1 April to 30 June) instead of the standard ones (6 April to 5 July). The deadlines stay the same: 7 August, 7 November, 7 February and 7 May. You choose in your software before your first update, and then it is locked for that tax year.</p>
<h2>What is still yearly</h2>
<p>The quarterly updates are summaries, not tax returns. You still file a tax return by 31 January after the tax year ends and pay what you owe by the same date.</p>
{TAXNOTE}""")

art("making-tax-digital-30000-qualifying-income", "The £30,000 Making Tax Digital threshold is not your profit",
 "How qualifying income works for Making Tax Digital for Income Tax: income before expenses, self-employment plus property, and what does not count.",
 ["uvlqb", "goydet"], f"""
<p>The most common mistake with the Making Tax Digital thresholds is reading them as profit. They are not.</p>
<h2>Qualifying income is income before expenses</h2>
<p>Example: sales of £34,000 and costs of £12,000. Profit is £22,000, but qualifying income is <b>£34,000</b>, so this person is over the £30,000 line.</p>
<h2>Self-employment and property are added together</h2>
<p>A sole trader earning £16,000 who also receives £15,000 of rent has £31,000 of qualifying income. Neither figure alone is over £30,000, but together they are.</p>
<h2>What does not count</h2>
<ul><li>PAYE wages from a job</li><li>Dividends</li><li>Pensions</li></ul>
<h2>Which year is checked?</h2>
<p>HMRC uses the figures from the tax return you already sent. For a 6 April 2027 start, that is the 2025 to 2026 tax year, with a line of £30,000.</p>
<h2>Keeping the figures ready</h2>
<p>Once you are in, each quarterly update needs running totals of income and expenses for each business and for property, kept separately.</p>
{TAXNOTE}""")

art("making-tax-digital-exemptions", "Who is exempt from Making Tax Digital for Income Tax?",
 "The main exemptions from Making Tax Digital for Income Tax, including the £20,000 line and the digital exclusion route.",
 ["goydet"], f"""
<h2>Automatic exemption at £20,000 or less</h2>
<p>If your qualifying income (self-employment plus property, before expenses) is £20,000 or less, you are automatically exempt.</p>
<h2>No National Insurance number</h2>
<p>If you did not have a National Insurance number before the tax year starts, you are exempt for that year.</p>
<h2>You cannot reasonably go digital</h2>
<p>If age, health, disability, where you live (for example no internet) or another reason means you cannot reasonably use software, you can apply to HMRC for an exemption. This one is not automatic.</p>
<h2>Exempt still means a tax return</h2>
<p>Being exempt from Making Tax Digital does not remove Self Assessment. You keep filing your tax return as normal.</p>
{TAXNOTE}""")

art("making-tax-digital-penalty-points", "Making Tax Digital penalty points explained",
 "How late submission penalty points work under Making Tax Digital for Income Tax: the 4-point limit, the £200 penalty and when points expire.",
 ["goydet"], f"""
<h2>One missed deadline, one point</h2>
<p>Making Tax Digital for Income Tax uses a points system for late submissions instead of an instant fine.</p>
<h2>Four points means a £200 penalty</h2>
<p>With quarterly updates, reaching 4 points triggers a £200 penalty, and another £200 for each further missed deadline while you stay at the limit.</p>
<h2>Points expire</h2>
<p>Points expire after 24 months if you stay under the limit. Reaching the limit means meeting all deadlines for a period before the points are reset.</p>
<h2>A gentler first year</h2>
<p>HMRC has said it will not give points for late quarterly updates in the first year. Late tax returns still count.</p>
<h2>The easy fix: put the dates in your calendar</h2>
<p>The four deadlines are 7 August, 7 November, 7 February and 7 May. A reminder two weeks before each one is enough for most people.</p>
{TAXNOTE}""")

art("making-tax-digital-spreadsheet-bridging-software", "Can you keep your spreadsheet for Making Tax Digital?",
 "Yes, with bridging software. How spreadsheets work with Making Tax Digital for Income Tax and what to check before picking a tool.",
 ["uvlqb"], f"""
<h2>Yes, but the spreadsheet cannot send anything itself</h2>
<p>HMRC accepts records kept in a spreadsheet, but the quarterly update must be sent by compatible software. <b>Bridging software</b> connects to your spreadsheet and sends the figures.</p>
<h2>What to check in a bridging tool</h2>
<ul><li>Is it on HMRC's list of compatible software? Search GOV.UK for it.</li><li>Does it handle the tax return too, or only the quarterly updates?</li><li>Does it cover all your income types (several trades, UK property)?</li></ul>
<h2>One product per submission</h2>
<p>You cannot split a single update across two tools.</p>
<h2>Make the spreadsheet do the adding up</h2>
<p>The bridging tool only sends totals. Your spreadsheet still needs to produce correct quarterly totals for each business and for property, kept apart.</p>
{TAXNOTE}""")

art("mtd-quarterly-update-vs-tax-return", "A Making Tax Digital quarterly update is not a tax return",
 "What a Making Tax Digital quarterly update contains, what happens after you send it, and what stays yearly.",
 ["uvlqb", "goydet"], f"""
<h2>HMRC calls it a summary</h2>
<p>A quarterly update is a summary of your income and expenses so far. You do not make final adjustments or claim reliefs in it.</p>
<h2>Four a year</h2>
<p>Deadlines: 7 August, 7 November, 7 February and 7 May.</p>
<h2>After each one you see an estimate</h2>
<p>HMRC shows an estimate of your tax bill so far. This can help you plan, but it is not a bill.</p>
<h2>The tax return is still yearly</h2>
<p>You still file a tax return by 31 January after the tax year ends, and pay what you owe by the same date.</p>
{TAXNOTE}""")

art("mtd-calendar-vs-standard-quarters", "Making Tax Digital calendar quarters vs standard quarters",
 "Standard update periods end on the 5th; calendar ones end on the last day of the month. What changes, what does not, and when the choice is locked.",
 ["goydet"], f"""
<table><tr><th>Quarter</th><th>Standard period</th><th>Calendar period</th><th>Deadline</th></tr>
<tr><td>1</td><td>6 Apr – 5 Jul</td><td>1 Apr – 30 Jun</td><td>7 Aug</td></tr>
<tr><td>2</td><td>6 Jul – 5 Oct</td><td>1 Jul – 30 Sep</td><td>7 Nov</td></tr>
<tr><td>3</td><td>6 Oct – 5 Jan</td><td>1 Oct – 31 Dec</td><td>7 Feb</td></tr>
<tr><td>4</td><td>6 Jan – 5 Apr</td><td>1 Jan – 31 Mar</td><td>7 May</td></tr></table>
<h2>Who should choose calendar periods?</h2>
<p>People whose books already run 1 April to 31 March, or who simply find month-end easier. The deadlines do not move either way.</p>
<h2>Choose before your first update</h2>
<p>You choose in your software. Once your first update for the year is sent, you cannot change it for the rest of that tax year.</p>
{TAXNOTE}""")

art("etsy-fees-by-country", "Etsy fees by country: what you keep from a sale (US, UK, Germany, Türkiye)",
 "Worked examples of Etsy's transaction, payment processing and listing fees in four shop countries, and how to see your real profit.",
 ["rgxbel", "phqqbn"], f"""
<p>Every Etsy sale has a transaction fee of 6.5%, a listing fee of $0.20, and a payment processing fee that depends on your shop's country. Some countries add an extra percentage fee on top.</p>
<h2>Processing fees we used</h2>
<ul><li><b>United States:</b> 3% + $0.25</li><li><b>United Kingdom:</b> 4% + £0.20, plus 0.48%</li><li><b>Germany:</b> 4% + €0.30</li><li><b>Türkiye:</b> 6.5% + 14 TRY, plus 1.67%</li></ul>
<h2>Worked examples</h2>
{ETSY_TABLE}
<h2>What this means</h2>
<p>Fees take a bigger share of cheap items because the fixed parts (listing fee and fixed processing fee) do not shrink with the price. Offsite Ads, shipping and VAT on fees all change the figure further.</p>
<p class='note'>Independent guide. Not made, endorsed or sponsored by Etsy, Inc. Etsy is a trademark of its owner.</p>""")

art("etsy-small-order-fees", "Why small orders barely pay on Etsy (and what to do)",
 "Fixed fees hit low-priced Etsy items hardest. A worked example with a 100 TRY item and three fixes.",
 ["rgxbel", "phqqbn"], f"""
<h2>The worked example</h2>
<p>A shop in Türkiye sells an item for 100 TRY. Etsy's percentage fees, the 14 TRY fixed processing fee and the $0.20 listing fee (at 40 TRY per USD) add up to about <b>{f100:.2f} TRY</b>, which is <b>{f100/100:.0%}</b> of the sale, before a single material is paid for.</p>
<h2>Three fixes</h2>
<ol><li><b>Bundle small items.</b> One order pays the fixed processing fee once.</li><li><b>Set a minimum price</b> that covers fees, materials and your time, and work back from your target margin.</li><li><b>Check before you list.</b> A quick calculation stops you listing items that lose money.</li></ol>
<p class='note'>Rates checked 28 December 2026. Independent guide, not affiliated with Etsy, Inc.</p>""")

art("price-handmade-items-target-margin", "How to price handmade items for a target margin (with the formula)",
 "A simple formula to find the price that leaves your target profit margin after marketplace fees and costs.",
 ["phqqbn", "rgxbel"], """
<h2>Start with the margin you want</h2>
<p>Margin is profit divided by revenue. A 30% margin on a 20 sale means 6 of profit.</p>
<h2>The formula</h2>
<p>If the marketplace takes a percentage <i>p</i> of the price plus fixed fees <i>F</i>, and your costs are <i>C</i>, then for a target margin <i>m</i>:</p>
<p style="font-size:1.1rem"><b>Price = (C + F) ÷ (1 − p − m)</b></p>
<h2>Example</h2>
<p>Costs 8, fixed fees 0.45, percentage fees 9.5% and a target margin of 30%: (8 + 0.45) ÷ (1 − 0.095 − 0.30) = 8.45 ÷ 0.605 ≈ <b>13.97</b>.</p>
<h2>When it is impossible</h2>
<p>If percentage fees plus your target margin reach 100%, no price works. Lower the target or cut costs.</p>
<h2>Include everything in costs</h2>
<ul><li>Materials and packaging</li><li>Shipping you pay but do not charge</li><li>Your time, at an hourly rate you would accept</li></ul>""")

art("is-a-craft-fair-worth-it", "Is a craft fair worth it? How to work out profit per hour",
 "A busy day at a craft fair can still lose money. How to work out real profit and profit per hour for each event, and decide what to book again.",
 ["lvzif", "suvqwf"], """
<h2>Revenue is not the answer</h2>
<p>Takings of 600 look great until you subtract the stall fee, travel, parking, stock cost and card fees.</p>
<h2>The calculation</h2>
<ol><li><b>Profit</b> = sales − cost of stock sold − stall fee − travel and parking − card fees.</li><li><b>Hours</b> = setup + selling time + pack down + travel.</li><li><b>Profit per hour</b> = profit ÷ hours.</li></ol>
<h2>Example</h2>
<p>Sales 600, stock cost 210, stall fee 80, travel 35, card fees 12: profit is 263. With 11 hours in total, that is about 23.90 per hour.</p>
<h2>Decide what to book again</h2>
<p>Compare each event's profit per hour with what you would accept for your time. Keep the events above your line, and drop or renegotiate the rest.</p>
<h2>Track it every time</h2>
<p>One event tells you little. After a season, the numbers show which fairs actually pay.</p>""")

art("uk-late-payment-interest-freelancers", "Late payment interest for UK freelancers: what you can claim",
 "Under the Late Payment of Commercial Debts Act, UK businesses can claim statutory interest and fixed compensation on late B2B invoices. How it works.",
 ["jzfuhd"], """
<h2>Who it covers</h2>
<p>The rules apply to business-to-business invoices. If a business client pays late and you have not agreed different terms, you can claim statutory interest and fixed compensation.</p>
<h2>Statutory interest</h2>
<p>8% a year plus the Bank of England base rate, charged on the amount owed from the day the payment is late.</p>
<h2>Fixed compensation</h2>
<table><tr><th>Debt</th><th>Fixed sum</th></tr><tr><td>Up to £999.99</td><td>£40</td></tr><tr><td>£1,000 to £9,999.99</td><td>£70</td></tr><tr><td>£10,000 or more</td><td>£100</td></tr></table>
<h2>When is a payment late?</h2>
<p>After the agreed payment date. If none was agreed, 30 days after the client received the invoice or the work, whichever is later.</p>
<h2>In practice</h2>
<p>Most freelancers use it as leverage: mention it politely in the second or third reminder. Keep a dated record of each invoice and reminder.</p>
<p class='note'>General information based on GOV.UK guidance on late commercial payments; check GOV.UK for current rules. Not legal advice.</p>""")

art("how-to-chase-an-unpaid-invoice", "How to chase an unpaid invoice: a three-step plan",
 "A calm, three-step way to chase late payments as a freelancer, with what to send and when.",
 ["jzfuhd", "hdrzfh"], """
<h2>Step 1: a friendly reminder (day 1–3 overdue)</h2>
<p>Assume it was missed. Send the invoice again with the amount, the due date and how to pay.</p>
<h2>Step 2: a firm follow-up (about 7–14 days overdue)</h2>
<p>Ask for a payment date. Copy in the person who handles accounts if you have not already.</p>
<h2>Step 3: a final notice (about 30 days overdue)</h2>
<p>State the amount, the days overdue, and what happens next, for example pausing work or, in the UK, claiming statutory interest and compensation on business invoices.</p>
<h2>Know what is overdue at a glance</h2>
<p>The hard part is usually noticing. A simple list of invoices with due dates and days overdue stops late payments from sliding for months.</p>""")

art("track-brand-deals-as-a-creator", "How to track brand deals as a creator (from pitch to payment)",
 "What to record for every sponsorship so deadlines are met, invoices get paid, and you know which deals are worth your time.",
 ["hdrzfh", "jzfuhd"], """
<h2>Track the stage</h2>
<p>Pitched → negotiating → agreed → content due → delivered → invoiced → paid. Each deal sits in exactly one stage.</p>
<h2>Track the dates</h2>
<ul><li>Content deadline and posting date</li><li>Invoice date and payment terms</li></ul>
<h2>Track the money and the time</h2>
<p>Record the fee and the hours you spent (filming, editing, revisions, emails). Fee ÷ hours shows what the deal really paid per hour, which helps with your next rate.</p>
<h2>Check weekly</h2>
<p>Look for late content and unpaid invoices every week. Brand payments often run on 30 to 60 day terms, so they are easy to forget.</p>""")

art("plan-your-small-shop-year-2027", "How to plan your small shop year for 2027",
 "A simple yearly plan for makers and small shops: key dates, launches, stock and money, month by month.",
 ["suvqwf", "lvzif"], """
<h2>1. Mark the selling peaks</h2>
<p>Write down the busy seasons for your products (gift seasons, local events, festivals) and work back: stock and photos should be ready weeks before.</p>
<h2>2. Plan launches</h2>
<p>Pick a few launches across the year instead of constant small ones. Each gets a date, a product list and a promotion plan.</p>
<h2>3. Plan stock</h2>
<p>For each launch or peak, note what you need to make or order and by when.</p>
<h2>4. Plan money</h2>
<p>Set a monthly sales target and record actual sales. Note big costs like fair fees and material bulk buys.</p>
<h2>5. Review every week</h2>
<p>A short weekly page keeps the plan alive: what sold, what to make, what is next.</p>""")

art("how-to-launch-a-streetwear-brand", "How to launch a streetwear brand: the first-drop checklist",
 "The steps from brand idea to a first sold-out drop: identity, suppliers, pricing, the drop model and launch week.",
 ["npcqzu"], """
<h2>1. Brand identity</h2>
<p>Decide who it is for, what it stands for and how it looks before you design anything. A clear point of view is what makes people follow a small brand.</p>
<h2>2. Suppliers</h2>
<p>Compare blank suppliers, print-on-demand and local printers. Order samples, check fit, fabric weight and print quality, and ask about minimum order quantities.</p>
<h2>3. Pricing</h2>
<p>Add the blank, printing, labels, packaging, shipping and platform fees, then set a price that leaves a healthy margin and fits your audience.</p>
<h2>4. The drop model</h2>
<p>Small, limited drops reduce the risk of unsold stock and create urgency. Start small and restock what sells.</p>
<h2>5. Launch week</h2>
<p>Tease the drop, show the making, open a waitlist, and set a clear launch time. After launch, share real customer photos.</p>""")

TAXNOTE_JAN27 = "<p class='note'>Checked on GOV.UK on 1 January 2027. General information, not tax advice. Rules can change: confirm on GOV.UK or with an accountant.</p>"

art("making-tax-digital-landlord-records", "What records do landlords need for Making Tax Digital?",
 "The digital records a landlord must keep for Making Tax Digital for Income Tax: what goes in each entry, several properties, joint ownership, mortgage payments and how long to keep them.",
 ["uvlqb", "goydet"], f"""
<p>If Making Tax Digital for Income Tax applies to you, your rent and your property costs have to be recorded in software that works with it, or in a spreadsheet that is digitally linked to software that does. Here is what goes in the records.</p>
<h2>Three things in every record</h2>
<p>Each income or expense entry needs:</p>
<ul><li>the <b>amount</b></li><li>the <b>date</b> you received the income or had the expense</li><li>the <b>category</b>, using the same categories as Self Assessment</li></ul>
<p>For a landlord that means rent and other property income on one side, and costs such as repairs, maintenance and services on the other.</p>
<h2>Several UK properties count as one business</h2>
<p>You do not need separate records for each UK property. HMRC treats all your UK properties, including your share of jointly let ones, as one UK property business, and they go into one quarterly update. You may still want a property column for your own use, so you can see how each one is doing.</p>
<p>Foreign property is different: you need separate records for each foreign property.</p>
<h2>If you own a property jointly</h2>
<p>You only record <b>your share</b> of the income and expenses. You can also choose to simplify:</p>
<ul><li>Make one entry per income category for each quarter. Three monthly rents of £1,000 can become one entry of £3,000.</li><li>Make one entry per expense category for the whole tax year.</li><li>Leave the joint property's expenses out of your quarterly updates, and add them before you submit your tax return.</li></ul>
<p>Expenses on a property you own entirely still go into every quarterly update.</p>
<h2>If your UK property turnover is under £90,000</h2>
<p>You can use simpler categories and mark each entry as just income or expense. There is one extra step for residential property: you must also mark whether an expense is a <b>restricted finance cost</b>. If your turnover reaches £90,000, you have to go back and categorise the records in full.</p>
<h2>Mortgage payments</h2>
<p>A mortgage payment can be part interest and part repayment of the loan. You can record only the interest, or record the full payment and make an adjustment before you finalise your tax position.</p>
<h2>If a letting agent pays you after costs</h2>
<p>If you only know the net amount, ask for the full rent before anything was taken off. Record the full rent as income and the costs as expenses.</p>
<h2>When to record, and how long to keep it</h2>
<p>Records for a quarter must exist before you send that quarter's update, and no later than its deadline. Keep your digital records for at least <b>5 years after the 31 January submission deadline</b> for the tax year. You also still need the originals or copies of supporting documents, such as bank statements and invoices.</p>
<h2>A simple checklist</h2>
<ol><li>Record each rent payment with its date and amount.</li><li>Record each cost with its date, amount and category.</li><li>Mark finance costs separately.</li><li>Use only your share for joint properties.</li><li>Save the invoice or statement behind each entry.</li><li>Check the totals before each quarterly deadline.</li></ol>
<p>Not sure you are included yet? Read <a href="making-tax-digital-30000-qualifying-income.html">how qualifying income works</a>.</p>
<p class='note'>Source: <a href="https://www.gov.uk/guidance/use-making-tax-digital-for-income-tax/create-digital-records">GOV.UK, Create digital records</a>.</p>
{TAXNOTE_JAN27}""")

_f25, _p25, _ = etsy("United States", 25, 8)
art("etsy-offsite-ads-fee", "Etsy Offsite Ads fee explained: 15%, 12% and who can opt out",
 "When Etsy charges the Offsite Ads fee, what it is charged on, the $10,000 rule, the $100 cap, and a worked example of what is left from a $25 sale.",
 ["rgxbel", "phqqbn"], f"""
<p>Etsy advertises sellers' listings on other sites, such as Google, Facebook, Instagram and Pinterest. You pay nothing for the advert itself. You pay a fee when someone clicks one of those adverts and then buys from your shop within 30 days.</p>
<h2>How much is it?</h2>
<table><tr><th>Your shop's sales</th><th>Fee on an attributed order</th><th>Can you opt out?</th></tr>
<tr><td>Never reached $10,000 in any 365-day period</td><td><b>15%</b></td><td>Yes</td></tr>
<tr><td>Reached $10,000 or more in a 365-day period</td><td><b>12%</b></td><td>No, for the lifetime of the shop</td></tr></table>
<p>The 12% rate stays even if your sales later fall below $10,000. So does the requirement to take part.</p>
<h2>What is the percentage charged on?</h2>
<p>On the order total: the item price plus what you charge for shipping, gift wrapping and personalisation. For US sellers it does not apply to sales tax. For sellers elsewhere it does apply to taxes included in the listing price.</p>
<h2>The $100 cap</h2>
<p>The fee on a single order never goes above $100. At 15% you reach the cap on an order of about $667, and at 12% on an order of about $833.</p>
<h2>Worked example: a $25 sale</h2>
<p>A US shop sells an item for $25 with no shipping charge. Materials and packaging cost $8.</p>
<table><tr><th></th><th>No Offsite Ad</th><th>15% fee</th><th>12% fee</th></tr>
<tr><td>Transaction, processing and listing fees</td><td>${_f25:.2f}</td><td>${_f25:.2f}</td><td>${_f25:.2f}</td></tr>
<tr><td>Offsite Ads fee</td><td>$0.00</td><td>${25*.15:.2f}</td><td>${25*.12:.2f}</td></tr>
<tr><td><b>Left after costs</b></td><td><b>${_p25:.2f}</b></td><td><b>${_p25-25*.15:.2f}</b></td><td><b>${_p25-25*.12:.2f}</b></td></tr></table>
<p class='note'>Uses the 6.5% transaction fee, $0.20 listing fee and US processing fee of 3% + $0.25. Figures are rounded and leave out tax.</p>
<h2>Why one click can cost you more than once</h2>
<p>If the same buyer places several separate orders within 30 days of the click, each order can carry the fee. If the buyer's last click before ordering was on an Etsy Ad instead, only the Etsy Ads fee applies.</p>
<h2>How to opt out</h2>
<p>If your shop has never reached the $10,000 line, go to your shop settings in Shop Manager, open <b>Offsite Ads</b> and choose to opt out. You can turn it back on later from the same page. You cannot pick which listings are advertised.</p>
<h2>Should you opt out?</h2>
<p>Work it out from your margin. If an item still leaves a profit you are happy with after 15%, an advertised sale is a sale you may not have had otherwise. If 15% wipes out the profit, either raise the price or opt out while you still can. If you are close to $10,000, set your prices so that they still work with the 12% fee, because opting out will stop being possible.</p>
<p class='note'>Checked on 1 January 2027: <a href="https://help.etsy.com/hc/en-us/articles/360000338367-How-Etsy-s-Offsite-Ads-Work">Etsy Help, How Etsy's Offsite Ads Work</a> and <a href="https://www.etsy.com/legal/fees/">Etsy Fees &amp; Payments Policy</a>. Processing fee checked 28 December 2026. Fees change, so confirm on Etsy. Independent, not affiliated with Etsy, Inc.</p>""")

# ---------------- render ----------------
CSS = """:root{--ink:#17202a;--muted:#5d6670;--brand:#0f6b5c;--bg:#f7f8f6;--line:#e2e6e2}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65}
a{color:var(--brand)}.wrap{max-width:760px;margin:0 auto;padding:0 18px}
header{background:#fff;border-bottom:1px solid var(--line)}header .wrap{display:flex;justify-content:space-between;align-items:center;height:56px}
.logo{font-weight:800;text-decoration:none;color:var(--ink)}main{padding:28px 0 40px}
h1{font-size:clamp(1.5rem,4vw,2.1rem);line-height:1.25}h2{font-size:1.25rem;margin-top:1.8em}
table{border-collapse:collapse;width:100%;background:#fff;margin:10px 0;font-size:.95rem}td,th{border:1px solid var(--line);padding:8px;text-align:left}th{background:#eef3f1}
.note{font-size:.88rem;color:var(--muted)}.box{background:#fff;border:2px solid var(--brand);border-radius:12px;padding:16px 18px;margin:18px 0}
.box h3{margin:0 0 6px}.btn{display:inline-block;background:var(--brand);color:#fff;text-decoration:none;padding:10px 16px;border-radius:8px;font-weight:700;margin-top:6px}
.list a{display:block;padding:12px 0;border-bottom:1px solid var(--line);text-decoration:none}.list span{display:block;color:var(--muted);font-size:.92rem}
footer{border-top:1px solid var(--line);padding:22px 0;font-size:.88rem;color:var(--muted)}"""

def box(k):
    n, price, d = P[k]
    return f"<div class='box'><h3>{html.escape(n)} · {price}</h3><p>{html.escape(d)}</p><a class='btn' href='{G}{k}' rel='noopener'>See the {html.escape(n)} →</a></div>"

def shell(path, title, desc, body, ld):
    up = "../" * path.count("/")
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{BASE}{'' if path=='index.html' else path}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style></head><body>
<header><div class="wrap"><a class="logo" href="{up}index.html">Small Business Tool Guides</a><a href="{up}index.html">All guides</a></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap"><p>Plain guides for sole traders, landlords, makers and creators. Some guides link to our own templates and tools on Gumroad; that is how this site is funded. No ads, no tracking.</p><p>Updated {TODAY}.</p></div></footer></body></html>"""

os.makedirs(os.path.join(HERE, "guide"), exist_ok=True)
urls = ["index.html"]
for slug, title, desc, prods, body in A:
    path = f"guide/{slug}.html"
    related = [x for x in A if x[0] != slug and set(x[3]) & set(prods)][:4]
    rel = "<h2>Related guides</h2><div class='list'>" + "".join(f"<a href='{x[0]}.html'>{html.escape(x[1])}</a>" for x in related) + "</div>" if related else ""
    content = f"<h1>{html.escape(title)}</h1><p class='note'>Updated {TODAY}</p>{body}{box(prods[0])}{''.join(box(k) for k in prods[1:])}{rel}"
    ld = {"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"dateModified":TODAY,"inLanguage":"en"}
    open(os.path.join(HERE, path), "w", encoding="utf-8").write(shell(path, title, desc, content, ld))
    urls.append(path)

groups = [("UK tax: Making Tax Digital", [a for a in A if "tax" in a[0] or "mtd" in a[0]]),
          ("Etsy and handmade pricing", [a for a in A if "etsy" in a[0] or "price" in a[0]]),
          ("Freelancers and creators", [a for a in A if a[0] in ("uk-late-payment-interest-freelancers","how-to-chase-an-unpaid-invoice","track-brand-deals-as-a-creator")]),
          ("Makers and small shops", [a for a in A if a[0] in ("is-a-craft-fair-worth-it","plan-your-small-shop-year-2027","how-to-launch-a-streetwear-brand")])]
idx = "<h1>Small Business Tool Guides</h1><p>Short, checked answers for UK sole traders and landlords, Etsy sellers, makers, freelancers and creators.</p>"
for g, items in groups:
    idx += f"<h2>{g}</h2><div class='list'>" + "".join(f"<a href='guide/{a[0]}.html'>{html.escape(a[1])}<span>{html.escape(a[2])}</span></a>" for a in items) + "</div>"
idx += "<h2>Tools and templates</h2><div class='list'>" + "".join(f"<a href='{G}{k}'>{html.escape(v[0])} · {v[1]}<span>{html.escape(v[2])}</span></a>" for k, v in P.items()) + "</div>"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(shell("index.html", "Small Business Tool Guides: UK tax, Etsy fees, freelancing", "Short, checked guides for UK sole traders, Etsy sellers, makers, freelancers and creators.", idx, {"@context":"https://schema.org","@type":"WebSite","name":"Small Business Tool Guides","url":BASE}))
with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{'' if u=='index.html' else u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print(len(urls), "pages")
