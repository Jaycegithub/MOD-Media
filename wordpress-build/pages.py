"""Real pages built on the campaign/city templates: Campaigns hub, Daily, Weekly, Monthly, Dallas."""
import json
import templates as T
from templates import (hero, crumbs, fresh, STRIP, BRANDWALL, REVIEWS, QUOTE, two_col, glance, text_block, info_card, grid,
                       chips, faq, photo_row, link_chips, link_card, bullets, CITY_LINKS, COMPARE, BENEFITS, DESIGN_TIPS, TRACKING)
from build2 import vid, H, Wd, con, row, section, sec_head, eyebrow, h2, button, custom_type, px, CU, box, gap, img, LINE, svc, step, mark

CAMPS = {"daily": ("Launches &amp; events", "Daily Campaigns", "One high-impact day for a launch, opening, event or game day.", "/campaigns/daily/", "See daily campaigns →"),
         "weekly": ("Promotions &amp; sales", "Weekly Campaigns", "Repeat exposure across the week so your message sticks.", "/campaigns/weekly/", "See weekly campaigns →"),
         "monthly": ("Brand awareness", "Monthly Campaigns", "Own the streets for a month or longer.", "/campaigns/monthly/", "See monthly campaigns →"),
         "multi": ("Texas &amp; nationwide", "Multi-City &amp; Agency", "Coordinated campaigns in more than one city, and support for agencies.", "/campaigns/multi-city-agency/", "See multi-city campaigns →"),
         "dallas": ("Home market", "Dallas", "Campaigns in Downtown, Uptown, Deep Ellum, Victory Park and Fair Park.", "/mobile-billboards-dallas/", "See Dallas campaigns →")}
STEPS = [("01", "Tell us your goal", "Share your audience, cities and dates. We recommend a daily, weekly or monthly campaign."),
         ("02", "Send your ad", "Send us your artwork, or tell us your message and we'll help format it for the LED screen."),
         ("03", "We plan &amp; drive", "We plan where and when your truck drives, then put your dedicated truck on the road."),
         ("04", "See the results", "Get campaign photos of your ad on the road, and a full impressions report on request.")]
SCREENS = "1920 × 1080 on each side, 1200 × 1080 on the rear"


def campaign(c):
    hr = hero(c["eb"], c["h1"], c["intro"], c["hero_img"])
    hr["elements"][0]["elements"].insert(0, crumbs())
    return [
        hr, fresh(STRIP),
        section("overview", [two_col(
            con([eyebrow("Overview"), h2(c["ov_h2"], 18, 620), text_block(c["ov"])]),
            glance("At a glance", [("Length:", c["length"]), ("Activation time:", "8 hours per campaign day"), ("LED screens:", SCREENS),
                                   ("Where:", "Dallas–Fort Worth, Texas and nationwide"), ("Your ad:", "static, animated or video, changeable during the campaign"),
                                   ("Reporting:", "campaign photos, plus impressions and a GPS map on request")]))], title="Overview"),
        *([section("on-the-road", [*sec_head("See it on the road", c["video"][1], c["video"][2]), vid(c["video"][0], c["video"][3], c["video"][1])],
                   bg='bg_alt', title="Video")] if c.get("video") else []),
        section("included", [*sec_head("What's included", c["inc_h2"], "Every MOD Media campaign comes with the same essentials, whatever the length."),
            grid([svc("Included", "Dedicated LED truck", "Your truck shows only your ads, so you get 100% share of voice for the whole campaign.", "every campaign", "Get pricing →"),
                  svc("Included", "A plan for where it drives", "We plan where and when the truck drives around your audience: districts, events and busy corridors.", "every campaign", "Get pricing →"),
                  svc("Included", "Ad set-up for the screen", "Send your artwork or your message. We format it for the LED screen before day one.", "every campaign", "Get pricing →"),
                  svc("Included", "Campaign photos", "Photos of your ad on the road. A full impressions report is available on request.", "every campaign", "Get pricing →")], 4, 2, 1, 18),
        ], bg='bg_alt', title="What's included"),
        section("planning", [two_col(
            con([eyebrow(c["ex_eb"]), h2(c["ex_h2"], 18, 620), text_block(c["ex"])]),
            Wd("image", image=img(c["ex_img"]), image_size="large", css_classes="mm-gfig", height=px(420), height_mobile=px(240),
               _border_border="solid", _border_width=box(1), _border_color=LINE, _border_radius=box(20)), "1.15fr .85fr")], title=c["ex_eb"]),
        section("benefits", [*sec_head("Why it works", c["ben_h2"], c["ben_lede"]), grid([info_card(t, b) for t, b in BENEFITS], 3, 2, 1, 18)],
                bg='bg_alt', title="Benefits"),
        section("use-cases", [*sec_head("Best for", c["use_h2"], c["use_lede"]), grid([info_card(t, b) for t, b in c["uses"]], 2, 2, 1, 18)],
                title="Use cases"),
        section("compare", [*sec_head("Daily, weekly or monthly?", "Which campaign length is right for you?",
                                      "All three use a dedicated truck that shows only your ads. The difference is how long your message stays on the road."),
            Wd("text-editor", editor=COMPARE, css_classes="mm-prose mm-table", text_color="#C8D1E6", **custom_type('Inter', 400, 15, 1.6))],
            bg='bg_alt', title="Compare lengths"),
        section("how", [*sec_head("How it works", "On the road in four simple steps"), grid([step(*s) for s in STEPS], 4, 2, 1, 18)], title="How it works"),
        section("design", [*sec_head("Ad design tips", "Make your ad work on a moving screen", "We format every ad for the LED screen. These four rules get the most from it."),
            grid([info_card(t, b, f"Tip {i + 1}") for i, (t, b) in enumerate(DESIGN_TIPS)], 4, 2, 1, 18)], pt=0, title="Design tips"),
        section("results", [two_col(
            con([eyebrow("Measuring results"), h2("See exactly what your campaign delivered", 18, 560),
                 text_block(["Want hard numbers? Ask for a campaign report and you get real data, not guesses: how many people had the chance to see your ad, where and when.",
                             "Results vary with the area, the time of day and the events your truck drives past, so every report is specific to your campaign.",
                             c["results"]]),
                 bullets(TRACKING),
                 H("Add a QR code, short web address or promo code to your ad to count responses too.", 'p', 'card_p', 'muted', mt=6)]),
            Wd("image", image=img('mod-media-led-truck-night-campaign-texas'), image_size="large", css_classes="mm-gfig", height=px(380),
               height_mobile=px(240), _border_border="solid", _border_width=box(1), _border_color=LINE, _border_radius=box(20)), "1fr 1fr")],
            bg='bg_alt', title="Results"),
        section("photos", [*sec_head("Real campaigns", c["ph_h2"], c["ph_lede"]), photo_row(c["photos"])], title="Photos"),
        fresh(BRANDWALL), fresh(REVIEWS),
        section("cities", [*sec_head("Where we run campaigns", c["city_h2"], "Based in Dallas–Fort Worth, with campaigns across Texas and nationwide."),
                           link_chips(CITY_LINKS)], pt=0, title="Cities"),
        section("faq", [*sec_head("Questions", c["faq_h2"]), faq(c["faqs"])], bg='bg_alt', title="FAQ"),
        section("related", [*sec_head("Keep exploring", "Other ways to run your campaign"),
            grid([link_card(*CAMPS[k]) for k in c["related"]], len(c["related"]), 2, 1, 18)], title="Related"),
        fresh(QUOTE),
    ]


def city(c):
    hr = hero(c["eb"], c["h1"], c["intro"], c["hero_img"], style="blur")
    hr["elements"][1]["elements"].insert(0, crumbs())
    n = c["name"]
    return [
        hr, fresh(STRIP),
        section("why", [two_col(
            con([eyebrow(f"Why {n}"), h2(c["why_h2"], 18, 600), text_block(c["why"])]),
            con([Wd("image", image=img(c["why_img"]), image_size="large", css_classes="mm-gfig", height=px(300), height_mobile=px(240),
                    _border_border="solid", _border_width=box(1), _border_color=LINE, _border_radius=box(20)),
                 glance(f"{n} at a glance", c["glance"])], flex_gap=gap(18)))], title="Why this city"),
        *([section("on-the-road", [*sec_head("See it on the road", c["video"][1], c["video"][2]), vid(c["video"][0], c["video"][3], c["video"][1])],
                   title="Video")] if c.get("video") else []),
        section("areas", [*sec_head("Where your brand is seen", c["areas_h2"], c["areas_lede"]),
            grid([info_card(t, b, tag) for t, tag, b in c["areas"]], 3, 2, 1, 18)], bg='bg_alt', title="Areas and venues"),
        section("events", [*sec_head("Event calendar", c["events_h2"], c["events_lede"]),
            grid([info_card(t, b, tag) for t, tag, b in c["events"]], 4, 2, 1, 18)], pt=0, title="Events"),
        section("industries", [two_col(
            con([eyebrow("Who advertises here"), h2(c["ind_h2"], 18, 600), text_block(c["ind"])]), chips(c["ind_chips"]), "1fr 1fr")],
            bg='bg_alt', title="Industries"),
        section("campaigns", [*sec_head(f"Campaigns in {n}", "Book by the day, week or month", "Every campaign uses a dedicated truck that shows only your ads."),
            grid([link_card(*CAMPS[k]) for k in ("daily", "weekly", "monthly", "multi")], 4, 2, 1, 18)], title="Campaign types"),
        section("how", [*sec_head("How it works", f"How a {n} campaign works"),
            grid([step("01", "Tell us your goal", f"Share your audience, dates and the {n} areas you want to reach."),
                  step("02", "Send your ad", "Send your artwork, or tell us your message and we'll format it for the LED screen."),
                  step("03", "We plan &amp; drive", f"We plan where and when the truck drives in {n}, then put it on the road."),
                  step("04", "See the results", "Get campaign photos of your ad on the road, and a full impressions report on request.")], 4, 2, 1, 18)],
            pt=0, title="How it works"),
        section("photos", [*sec_head("Real campaigns", c["ph_h2"], c["ph_lede"]), photo_row(c["photos"])], bg='bg_alt', title="Photos"),
        fresh(BRANDWALL), fresh(REVIEWS),
        section("nearby", [*sec_head("Nearby", "Other cities we serve", "Running a campaign in more than one city? We coordinate them for you."),
                           link_chips([x for x in CITY_LINKS if x[0] != n])], pt=0, title="Nearby cities"),
        section("faq", [*sec_head("Questions", c["faq_h2"]), faq(c["faqs"])], bg='bg_alt', title="FAQ"),
        fresh(QUOTE),
    ]


QUOTE_LINK = "<a href='#quote'>Request a quote</a>"

DAILY = dict(
    video=('mod-media-led-truck-game-night-crowd', 'A game-night crowd, one dedicated truck', 'Fans walk right past the screen on their way in: exactly the moment a one-day campaign is built for.', 'Game night: fans walking past a MOD Media LED truck'),
    eb="Daily campaigns · Mobile LED billboard trucks", h1="LED Billboard Truck Rental for a Day", hero_img='mod-media-led-truck-game-night-arlington',
    intro="Rent a dedicated LED billboard truck for one high-impact day in Dallas–Fort Worth. You get 8 hours of activation, a plan built around your launch, event or game day, and a truck that shows only your ads.",
    ov_h2="What a one-day LED billboard truck campaign is", length="one day (8 hours of activation)",
    ov=["A daily campaign puts your brand on a MOD Media digital billboard truck for one day. It's the simplest way to rent an LED billboard truck: you pick the date, we plan where and when the truck drives, and your ad runs on high-resolution screens on both sides and the rear. Because the truck carries only your ads, everyone who sees it sees your message, not a rotation of other advertisers.",
        "Each campaign day includes 8 hours of activation. Before the day, you tell us your goal and your audience, and send your artwork, or just your message and we format it for the screen. We then build the plan around your timing: the morning before a launch, the hours around a grand opening, or the build-up to kick-off outside a stadium. On the day, the truck drives the areas you've chosen or parks where your crowd gathers.",
        "Businesses choose a single day when the moment matters more than the length: an opening, a product drop, a conference or a game. If you need your message to repeat until it sticks, a <a href='/campaigns/weekly/'>weekly campaign</a> adds frequency, and a <a href='/campaigns/monthly/'>monthly campaign</a> builds lasting awareness. More days lower the price per day."],
    inc_h2="What you get with a one-day campaign",
    ex_eb="Planning your day", ex_h2="How to get the most from 8 hours on the road", ex_img='mod-media-grimaldis-led-truck-game-day',
    ex=["Eight hours is enough to cover the moments that matter, as long as they're planned. We start from your goal: where your customers will be, and when. A grand opening might use the morning to build awareness in nearby neighborhoods and the afternoon parked near the front door. A game-day plan usually focuses on the hours before kick-off, when fans are arriving and walking past.",
        "Timing your ad matters as much as timing the truck. Many daily campaigns rotate two or three versions: a teaser in the morning, the main offer at the busiest time, and a final call to action later in the day. Because the screens are digital, switching between them is simple.",
        "If your event runs into the evening, tell us. The LED screens are bright enough for daylight and stand out even more after dark, so we plan your activation hours around when your audience is out."],
    ben_h2="Why one-day LED truck advertising works", ben_lede="A single day concentrates all of these advantages on the moment that matters most.",
    use_h2="Who books daily campaigns", use_lede="A single day works best when you have one date that matters.",
    uses=[("Grand openings", "A new store, restaurant or office gets one chance at opening day. A truck in the surrounding neighborhoods that morning, then parked near the door, tells people you're open and gives them a reason to visit that day."),
          ("Product launches", "Launch day is when attention is highest. A truck driving business districts and busy corridors puts the product in front of thousands of people while the news is fresh, and a QR code takes them straight to the offer."),
          ("Events and conferences", "Conventions, festivals, trade shows and concerts gather your audience in one place. A truck at the entrance or circling the venue reaches people as they arrive, and can point them to your booth, stand or after-party."),
          ("Game days", "Fans spend hours around stadiums before kick-off. A truck near the venue on game day reaches a large, focused crowd, which is why sports and consumer brands use single-day campaigns around big games.")],
    results="On a one-day campaign, the most useful measures are the response to your QR code or promo code and, on request, impressions by hour, which show which part of the day reached the most people.",
    ph_h2="Daily campaigns we've run", ph_lede="Real MOD Media trucks on game days and event days.",
    photos=['mod-media-led-truck-game-night-arlington', 'mod-media-grimaldis-led-truck-game-day', 'mod-media-jackson-hewitt-led-truck-sunset'],
    city_h2="One-day campaigns across Texas", faq_h2="One-day LED billboard truck questions",
    faqs=[("What affects the cost of a one-day campaign?", f"Every campaign is quoted to fit, so we don't list prices. The main factors are the date, the city, how many trucks you need and whether you add more days. Booking more days, or more trucks, lowers the price per day. Outside Dallas–Fort Worth, travel fees can apply depending on distance. {QUOTE_LINK} and we'll send exact pricing."),
          ("How many hours does the truck run on a daily campaign?", "A one-day campaign includes 8 hours of activation. We plan those hours around your goal, for example the morning before a launch or the hours leading up to an event."),
          ("How far ahead should I book?", "As early as you can, especially for big event dates such as game days, holidays and festivals, when trucks are in demand. For short-notice campaigns, call or text (469) 279-2511 and we'll check availability."),
          ("Can the truck park at my event?", "Yes. The truck can drive the surrounding area or park at a set location for part or all of the day. Parking at a venue or on private property needs the permission of the owner or organizer, and we'll plan the day with you around it."),
          ("What kind of ad can I show?", f"Static images, animation or video. The screens are {SCREENS}. Send us your artwork, or send your message and we'll format it for the LED screens."),
          ("Can I show more than one ad in a day?", "Yes. You can rotate several ads or switch versions during the day, for example a teaser in the morning and your main offer at the busiest time."),
          ("Is there a minimum booking?", "No. You can book a single day. If you'd like more exposure, adding days lowers the price per day."),
          ("Can I use the truck at a trade show or convention?", "Yes. A trade show, expo or convention is one of the best uses of a one-day campaign. The truck can drive the streets around the venue as visitors arrive, or park nearby with the organizer's or property owner's permission, and point people to your booth."),
          ("How do I know my campaign ran?", "You'll get campaign photos of your ad on the road. On request, we can also provide a report with impressions, impressions by hour and a GPS map of where the truck drove.")],
    related=["weekly", "monthly", "dallas"])

WEEKLY = dict(
    video=('mod-media-led-truck-dallas-skyline', 'One truck, several ads, all week', 'Digital screens let you rotate several ads or update your offer as the week goes on.', 'A MOD Media truck rotating client ads in front of the Dallas skyline'),
    eb="Weekly campaigns · Mobile LED billboard trucks", h1="Weekly Mobile Billboard Campaigns", hero_img='mod-media-led-truck-dallas-skyline-sunset',
    intro="Keep your message on the road all week. A weekly mobile billboard campaign gives your brand a dedicated LED truck across Dallas–Fort Worth, with the repeat exposure that turns a passing glance into recognition.",
    ov_h2="What a weekly mobile billboard campaign is", length="a full week, 8 hours of activation each day",
    ov=["A weekly campaign runs your ads on a dedicated MOD Media LED billboard truck for a full week. Instead of one big day, your message appears again and again in the areas where your customers live, work and shop. That repetition is what makes mobile billboard advertising work for promotions and sales: people see the truck on Monday, see it again on Thursday, and by the weekend they remember your name and your offer.",
        "We plan the week with you before it starts. You tell us your audience, the areas you want to reach and any dates that matter inside the week, such as a sale weekend or an opening day. We plan where and when the truck drives each day, so it covers your key areas at the times your audience is out. Each campaign day includes 8 hours of activation, and you can update your ad as the week goes on.",
        "A week sits between a <a href='/campaigns/daily/'>daily campaign</a>, built for one big moment, and a <a href='/campaigns/monthly/'>monthly campaign</a>, built for long-term awareness. It's a strong fit when you have a promotion with a start and an end date, and because more days lower the price per day, a week costs less per day than booking single days."],
    inc_h2="What you get with a weekly campaign",
    ex_eb="Why repeat exposure works", ex_h2="Why seeing your ad more than once matters", ex_img='mod-media-buckley-apartments-led-truck',
    ex=["Most people need to see a message more than once before they act on it. A single sighting builds awareness; a second and third sighting builds memory. A weekly campaign is designed for that: the truck returns to the same neighborhoods, business districts and corridors across several days, so the same people see your brand more than once.",
        "Because the truck moves, it also reaches people a fixed billboard never would. A roadside sign reaches only the drivers who pass that one spot. Your truck goes to them: the lunchtime crowd downtown on Tuesday, commuters on Wednesday, weekend shoppers on Saturday.",
        "Repeat exposure works best with a consistent message. Keep the same headline, logo and call to action all week, and change the details as the promotion goes on, for example “Sale starts Friday” early in the week and “Last day Sunday” at the end."],
    ben_h2="Why weekly LED truck advertising works", ben_lede="A week gives every one of these advantages time to build.",
    use_h2="Who books weekly campaigns", use_lede="A week suits any message with a start date, an end date and a reason to act now.",
    uses=[("Promotions and sales", "Retailers, dealerships and restaurants use a week to drive traffic to a limited-time offer. The truck builds awareness early in the week and pushes the deadline at the end, with a promo code that shows how many customers it brought in."),
          ("Openings", "A new location needs more than one day of attention. A week of driving around the neighborhood before and after opening day makes sure locals know you're there and gives them several reminders to visit."),
          ("Recruiting drives", "Hiring for a new site or a busy season? A truck that drives the areas where your future employees live and commute, with a short web address or QR code to apply, reaches people who never look at job boards."),
          ("Seasonal pushes", "Tax season, back-to-school, the holidays and summer sales all run for a set period. A weekly campaign keeps your brand visible during the peak of the season, when customers are deciding where to buy.")],
    results="Over a week, a campaign report can show daily impressions, which areas and times reached the most people, and how long the truck spent in each city, so you can see how the exposure added up.",
    ph_h2="Weekly campaigns on the road", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-buckley-apartments-led-truck', 'mod-media-atlas-led-truck-night', 'mod-media-jackson-hewitt-led-truck-sunset'],
    city_h2="Weekly campaigns across Texas", faq_h2="Weekly mobile billboard questions",
    faqs=[("How many days is a weekly campaign?", "A weekly campaign runs for a full week of campaign days, with 8 hours of activation each day. If you need a different number of days, tell us your dates and we'll build the campaign around them; there's no minimum length."),
          ("Can I change my ad during the week?", "Yes. The screens are digital, so you can update your ad, rotate several versions or change the offer as the week goes on, for example a countdown to the last day of a sale."),
          ("Can the truck cover more than one area?", "Yes. We plan where and when the truck drives each day, so one week can cover several neighborhoods, business districts or cities in Dallas–Fort Worth. Tell us your priority areas and we'll plan around them."),
          ("Is a week cheaper per day than single days?", f"Yes. More days lower the price per day, so a weekly campaign costs less per day than booking the same days one at a time. We don't list prices because every campaign is quoted to fit. {QUOTE_LINK} for exact pricing."),
          ("When should a weekly campaign start?", "A few days before the moment that matters most. For a weekend sale, a Monday start builds awareness during the week and peaks as the sale begins."),
          ("Can I run a weekly campaign outside Dallas–Fort Worth?", "Yes. We run campaigns across Texas, including Houston, Austin and San Antonio, and in other states. There's no minimum campaign length, and travel fees can apply depending on distance."),
          ("Can I track the results of a weekly campaign?", "Yes. You'll get campaign photos, and on request a report with impressions, daily impressions, impressions by city and hour, and a GPS map. A QR code or promo code on your ad shows how many people responded."),
          ("Do I need to supply the artwork?", f"You can send finished artwork, or send your message, logo and offer and we'll format it for the LED screens: {SCREENS}.")],
    related=["daily", "monthly", "dallas"])

MONTHLY = dict(
    video=('mod-media-khaite-led-truck-new-york-city', 'A brand campaign on the streets of New York', 'Luxury fashion house KHAITE put its campaign on our LED trucks in New York City.', 'KHAITE campaign on MOD Media LED trucks in New York City'),
    eb="Monthly campaigns · Mobile LED billboard trucks", h1="Monthly Mobile Billboard Advertising", hero_img='mod-media-khaite-led-billboard-truck-campaign',
    intro="Own the streets for a month or longer. Monthly mobile billboard advertising gives your brand a dedicated LED truck, a plan for where and when it drives, and the steady presence that builds lasting awareness in Dallas–Fort Worth and beyond.",
    ov_h2="What monthly mobile billboard advertising is", length="a month or longer, 8 hours of activation each day",
    ov=["A monthly campaign keeps your brand on a dedicated MOD Media LED billboard truck for a month or longer. It's the format for national brands, political campaigns and companies entering a new market, when the goal isn't one sale but long-term recognition. Over a month, your ad becomes a familiar part of the streets your audience drives every day.",
        "A month gives us room to plan properly. We map your key areas, from business districts and commuter corridors to neighborhoods and event venues, and spread the truck's time across them, so the campaign reaches a wide audience while returning often enough to stay memorable. Each campaign day includes 8 hours of activation, and you can rotate several ads or refresh your creative as the month goes on.",
        "If you're promoting a single date, a <a href='/campaigns/daily/'>daily campaign</a> or a <a href='/campaigns/weekly/'>weekly campaign</a> may fit better. For campaigns in several cities at once, see <a href='/campaigns/multi-city-agency/'>multi-city and agency campaigns</a>. Monthly campaigns have the lowest price per day of any length."],
    inc_h2="What you get with a monthly campaign",
    ex_eb="Planning a month of driving", ex_h2="How we plan a month on the road", ex_img='mod-media-led-truck-dallas-skyline-sunset',
    ex=["A month of driving starts with a map of your audience. Together we decide which areas matter most, which times of day your audience is out, and which dates inside the month need extra attention, such as a launch, an election day or a big local event.",
        "We then plan the truck's time across those areas so the campaign builds reach and frequency together: new people see your brand every day, and your core audience sees it again and again. If something changes during the month, such as a new offer, a new location or an event, we adjust the plan and your ad.",
        "Monthly campaigns are also where reporting is most useful. On request, the report shows daily impressions across the month, impressions by city and hour, time spent in each area and a GPS map, so you can see where your brand was seen and plan the next campaign with real data."],
    ben_h2="Why monthly LED truck advertising works", ben_lede="Over a month, these advantages add up to lasting recognition.",
    use_h2="Who books monthly campaigns", use_lede="A month or longer suits goals measured in recognition, not just one day's sales.",
    uses=[("Brand awareness", "National and regional brands use monthly campaigns to stay visible in a market. Brands such as HP, Intuit, KHAITE and the NFL have put campaigns on MOD Media trucks, and a month on the road builds the familiarity that makes people choose a name they recognize."),
          ("Political campaigns", "Candidates and causes need name recognition before election day. A truck that returns to the same neighborhoods for weeks keeps the name in front of voters. Political ads in Texas need a disclosure of who paid for them, and we'll make sure it's readable on the screen."),
          ("Market launches", "Entering Dallas–Fort Worth or another Texas city? A month of driving through the areas you want to win introduces your brand to new customers and keeps reminding them until they try you."),
          ("Ongoing leasing and recruiting", "Apartment communities, employers and service businesses with a steady need for new customers or staff use a monthly campaign to keep a constant presence in the areas they draw from.")],
    results="On a monthly campaign, the report includes daily impressions, so you can see how exposure built across the month and which days, areas and hours performed best.",
    ph_h2="Brand campaigns on MOD Media trucks", ph_lede="Real campaigns, including luxury fashion house KHAITE in New York City.",
    photos=['mod-media-khaite-led-truck-new-york', 'mod-media-khaite-led-screen-closeup', 'mod-media-atlas-led-truck-night'],
    city_h2="Monthly campaigns across Texas and nationwide", faq_h2="Monthly mobile billboard questions",
    faqs=[("How do monthly campaigns work?", "You tell us your goal, audience and areas. We plan where and when the truck drives across the month, you send your ads, and your dedicated truck runs 8 hours of activation on each campaign day. We adjust the plan and your ads as the month goes on."),
          ("Can I rotate several ads?", "Yes. You can run several ads in rotation, show different ads at different times or in different areas, and refresh your creative during the month."),
          ("Can I get an impressions report?", "Yes, on request. Reports are measured by the Mobilytics platform, which counts every unique phone within 50 yards of your truck, and include daily impressions, impressions by city and hour, time in each area and a GPS map of where the truck drove."),
          ("Can I run political ads?", "Yes. Political ads in Texas need a disclosure of who paid for them. Include it in your artwork, and we'll make sure it's large enough to read on the LED screen."),
          ("Is a monthly campaign cheaper per day?", f"Yes. More days lower the price per day, so monthly campaigns have the lowest daily cost of any length. We don't publish prices because every campaign is quoted to fit. {QUOTE_LINK} for exact pricing."),
          ("Can a monthly campaign run in more than one city?", "Yes. One truck can split its time across several Dallas–Fort Worth cities, or we can run trucks in different cities at the same time, across Texas and nationwide."),
          ("Can I extend a campaign past a month?", "Yes. Goals such as brand awareness and elections often benefit from a longer run. Tell us how long you'd like to stay on the road and we'll plan it."),
          ("Do you work with agencies on monthly campaigns?", "Yes. We regularly support media and advertising agencies adding mobile billboards to their clients' plans, including reports on request.")],
    related=["daily", "weekly", "multi"])

DALLAS = dict(
    video=('mod-media-led-truck-dallas-skyline', 'A MOD Media truck in Dallas', 'Rotating client ads in front of the Downtown Dallas skyline.', 'A MOD Media truck rotating client ads in front of the Dallas skyline'),
    name="Dallas", eb="Billboard truck · Dallas, TX", h1="Mobile Billboard Truck Advertising in Dallas",
    hero_img='mod-media-dallas-skyline-reunion-tower-led-truck', why_img='mod-media-led-truck-dallas-skyline-sunset',
    intro="Put your brand on a dedicated LED billboard truck in Dallas. From Downtown and Uptown to Deep Ellum and game nights at the American Airlines Center, MOD Media plans where and when your truck drives so your ad reaches Dallas at the right moment.",
    why_h2="Why mobile billboards work in Dallas",
    why=["Dallas is a city people drive. Commuters fill the highways in and out of Downtown, the lunch crowd moves between office towers, and evenings bring people to the restaurants of Uptown, the music venues of Deep Ellum and the arenas of Victory Park. A billboard truck in Dallas goes where those audiences are instead of waiting at one roadside spot, and it shows only your ads, so your brand never shares the screen.",
         "The city's calendar gives campaigns natural peaks. The State Fair of Texas fills Fair Park every fall, the Mavericks and Stars bring crowds to the American Airlines Center through their seasons, and conventions, concerts and festivals run all year. We time your campaign around the dates and areas that matter to your audience, whether that's a weekday morning in the business district or the hours before a big game.",
         "Dallas businesses book a <a href='/campaigns/daily/'>daily campaign</a> for an opening, launch or event, a <a href='/campaigns/weekly/'>weekly campaign</a> for a promotion, or a <a href='/campaigns/monthly/'>monthly campaign</a> for long-term awareness. Dallas is our home market: MOD Media is based in Rockwall, just east of the city."],
    glance=[("Served from:", "MOD Media's base in Rockwall, just east of Dallas"), ("Campaigns:", "daily, weekly and monthly"),
            ("Busiest areas:", "Downtown, Uptown, Deep Ellum, Victory Park"), ("Big events:", "State Fair of Texas, Mavericks and Stars games, conventions"),
            ("Booking:", "no minimum length; more days or trucks lower the price")],
    areas_h2="Dallas areas and venues we target", areas_lede="Your truck goes where your customers already are.",
    areas=[("Downtown Dallas", "District", "The city's business core, with office towers, hotels, the Kay Bailey Hutchison Convention Center and Main Street. Weekday mornings and lunchtimes reach professionals and convention visitors, which suits B2B brands, restaurants, recruiters and event sponsors."),
           ("Uptown and McKinney Avenue", "District", "Apartments, offices, restaurants and nightlife in one walkable area. Evenings and weekends reach young professionals, a strong fit for restaurants, bars, fitness studios, apartment leasing and retail."),
           ("Deep Ellum", "Entertainment", "Live music, bars, murals and street life, busiest on evenings and weekends. A bright LED truck stands out after dark and suits concerts, nightlife, food and drink brands and consumer launches."),
           ("Victory Park and American Airlines Center", "Venue", "Home of the Mavericks and Stars and a major concert venue. Game nights and shows bring large crowds before and after each event, ideal for sports, beverage, telecom and consumer brands."),
           ("Fair Park", "Venue", "Home of the State Fair of Texas and the Cotton Bowl, with festivals and events through the year. During the fair, big crowds arrive every day, giving consumer and family brands a large audience in one place."),
           ("Bishop Arts District", "Neighborhood", "A walkable Oak Cliff neighborhood of independent shops, cafés and restaurants. Weekend visitors make it a good fit for local businesses, food brands and grand openings south of Downtown.")],
    events_h2="Dallas events worth a campaign", events_lede="Book early for the busiest dates: trucks fill up first around the biggest events.",
    events=[("State Fair of Texas", "Sept–Oct", "Several weeks of crowds at Fair Park each fall. Brands use daily or weekly campaigns around the fairgrounds to reach families and visitors from across Texas."),
            ("Red River Rivalry", "October", "The Texas–OU football game at the Cotton Bowl, during the State Fair, brings two fan bases to Fair Park. A game-day truck reaches fans as they arrive."),
            ("Mavericks and Stars seasons", "Oct–Apr", "Dozens of home games at the American Airlines Center. A truck in Victory Park before tip-off or puck drop reaches fans on their way in."),
            ("Conventions and trade shows", "Year-round", "The Kay Bailey Hutchison Convention Center hosts events all year. A truck outside the venue puts your booth, product or after-party in front of attendees.")],
    ind_h2="Businesses that advertise with LED trucks in Dallas",
    ind=["Restaurants and bars announce openings and specials in Uptown and Deep Ellum. Apartment communities and real estate teams drive leasing traffic in the neighborhoods they serve. Retailers and auto dealers push sale weekends. Law firms, healthcare providers and tax services build name recognition, and event organizers and national brands use trucks around games, concerts and conventions."],
    ind_chips=["Restaurants &amp; bars", "Apartments &amp; real estate", "Retail &amp; auto", "Legal &amp; healthcare", "Tax &amp; finance", "Events &amp; national brands"],
    ph_h2="LED truck campaigns in Dallas–Fort Worth", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-dallas-skyline-reunion-tower-led-truck', 'mod-media-jackson-hewitt-led-truck-sunset', 'mod-media-atlas-led-truck-night'],
    faq_h2="Mobile billboard questions in Dallas",
    faqs=[("How much does a mobile billboard cost in Dallas?", f"We don't list prices because every Dallas campaign is quoted to fit. The cost depends on the campaign length, the dates and how many trucks you need; more days and more trucks lower the price per day. {QUOTE_LINK} and we'll send exact pricing."),
          ("Do I need a permit for a mobile billboard truck in Dallas?", "You don't need to arrange anything for the truck itself: MOD Media operates the truck and plans where it drives and parks. If you want the truck parked at a venue, an event or on private property, the owner's or organizer's permission is needed, and we'll help you plan for it."),
          ("Can I target specific areas of Dallas?", "Yes. We plan where and when the truck drives around your audience, whether that's Downtown during the workday, Uptown in the evening, the streets around Fair Park during the State Fair or Victory Park before a game. The truck can also park at a set location."),
          ("How effective are mobile billboards in Dallas?", "A truck reaches people where they already are, shows only your ads and is hard to miss. Results vary with the area, the time of day and the events your truck drives past, so we don't promise a fixed number. On request, a Mobilytics report shows the impressions your campaign delivered, and a QR code or promo code shows the response."),
          ("Is MOD Media based in Dallas?", "We're based in Rockwall, just east of Dallas, so Dallas is our home market. We also serve Fort Worth and Arlington, each about 15–20 minutes from Dallas, and the wider Dallas–Fort Worth area."),
          ("Can the truck run at night in Dallas?", "Yes. The LED screens are bright in daylight and stand out even more after dark, which makes evening campaigns in Uptown and Deep Ellum, or around night games, especially visible. Tell us your hours and we'll plan the 8 hours of activation around them."),
          ("What size are the screens?", f"The screens are {SCREENS}, so your ad is visible to traffic beside and behind the truck. You can show static images, animation or video."),
          ("How quickly can a Dallas campaign start?", "It depends on availability and your dates. Big event dates fill up first, so book as early as you can. For short-notice campaigns, call or text (469) 279-2511 and we'll check what's possible.")])

HUB = [
    (lambda h: (h["elements"][0]["elements"].insert(0, crumbs()), h)[1])(hero(
        "Mobile LED billboard trucks · DFW, Texas &amp; nationwide", "Mobile Billboard Truck Campaigns",
        "Rent a dedicated LED billboard truck by the day, week or month. Every campaign shows only your ads, with a plan for where and when the truck drives.",
        'mod-media-led-billboard-truck-fleet')),
    fresh(STRIP),
    section("types", [*sec_head("Campaign types", "Choose how long your brand stays on the road",
                                "The truck, the screens and the planning are the same for every campaign. The difference is how long your message runs."),
        grid([link_card(*CAMPS[k]) for k in ("daily", "weekly", "monthly", "multi")], 4, 2, 1, 18)], title="Campaign types"),
    section("compare", [*sec_head("Daily, weekly or monthly?", "Which campaign length is right for you?",
                                  "More days lower the price per day. Every campaign is quoted to fit."),
        Wd("text-editor", editor=COMPARE, css_classes="mm-prose mm-table", text_color="#C8D1E6", **custom_type('Inter', 400, 15, 1.6))],
        bg='bg_alt', title="Compare lengths"),
    section("how", [*sec_head("How it works", "On the road in four simple steps"), grid([step(*s) for s in STEPS], 4, 2, 1, 18)], title="How it works"),
    fresh(BRANDWALL), fresh(REVIEWS), fresh(QUOTE),
]

MULTI = dict(
    video=('mod-media-khaite-led-truck-new-york-city', 'From Dallas–Fort Worth to New York City', "Our trucks carried KHAITE's campaign through the streets of New York.", 'KHAITE campaign on MOD Media LED trucks in New York City'),
    eb="Multi-city &amp; agency · Mobile LED billboard trucks", h1="Multi-City and Agency Mobile Billboard Campaigns", hero_img='mod-media-led-billboard-truck-fleet',
    intro="Run digital billboard trucks in more than one city, or add mobile billboards to your client's media plan. MOD Media coordinates multi-city campaigns across Texas and nationwide, with one point of contact and reports on request.",
    ov_h2="Mobile billboard campaigns in more than one city", length="any length, in one city or several",
    ov=["A multi-city campaign puts your brand on dedicated LED billboard trucks in more than one market. It's how national and regional brands launch in several cities at once, follow a tour or a season from city to city, or run the same message across Texas. You get one plan, one point of contact and one set of reporting, instead of booking separate vendors in each city.",
        "We're based in Dallas–Fort Worth, and our trucks travel for campaigns across Texas, including Houston, Austin and San Antonio, and to other states. MOD Media has run campaigns as far as New York City, where luxury fashion house KHAITE put its campaign on our LED trucks. A campaign can use one truck that moves between cities over several days, or several trucks running in different cities on the same dates.",
        "Each city gets its own plan for where and when the truck drives, built around the areas, events and times that matter to your audience there. Every campaign day includes 8 hours of activation. There's no minimum campaign length, more days and more trucks lower the price per day, and travel fees can apply depending on distance. For a single market, see <a href='/campaigns/daily/'>daily</a>, <a href='/campaigns/weekly/'>weekly</a> and <a href='/campaigns/monthly/'>monthly</a> campaigns."],
    inc_h2="What you get with a multi-city campaign",
    ex_eb="Working with agencies", ex_h2="Mobile billboards for advertising and media agencies", ex_img='mod-media-khaite-led-screen-closeup',
    ex=["Media and advertising agencies add MOD Media trucks to their clients' plans when they need out-of-home that moves: a launch that needs to be seen in several neighborhoods, an event activation, or a digital out-of-home (DOOH) flight that has to reach people a fixed board can't.",
        "We make it simple to add to a plan. Send the brief, the markets and the flight dates, and we come back with a campaign plan and a quote. We format your client's creative for the LED screens (1920 × 1080 on each side, 1200 × 1080 on the rear), and you can rotate several spots or update them during the flight.",
        "For reporting, agencies can request a Mobilytics report with impressions, impressions by city and hour, time in each area and a GPS map of where the truck drove, plus campaign photos for the client. Reports are available on request, so tell us at the start if your client needs one."],
    ben_h2="Why multi-city LED truck advertising works", ben_lede="The same advantages as a single-city campaign, repeated in every market on your plan.",
    use_h2="Who books multi-city and agency campaigns", use_lede="Any brand or agency that needs to be seen in more than one place.",
    uses=[("National brand launches", "Brands launching a product or store in several markets use trucks to make the launch visible in each city at once. Brands such as HP, Intuit, Cricket Wireless and JD Sports have put campaigns on MOD Media trucks."),
          ("Tours and events", "Concert tours, sports events, conferences and trade shows move from city to city. A truck can follow the schedule, or a truck in each city can promote the date before it arrives."),
          ("Statewide campaigns", "Political campaigns, public-information campaigns and Texas-wide promotions need the same message in Dallas–Fort Worth, Houston, Austin and San Antonio. One coordinated campaign covers all four."),
          ("Agency media plans", "Agencies add mobile billboards as part of a wider out-of-home or digital plan, for a launch, a sponsorship or a market where a fixed billboard isn't available.")],
    results="On a multi-city campaign, reports can be broken down by city, so you can compare markets and see where your brand reached the most people.",
    ph_h2="Campaigns beyond Dallas", ph_lede="Real MOD Media campaigns, including KHAITE in New York City.",
    photos=['mod-media-khaite-led-truck-new-york', 'mod-media-khaite-led-billboard-truck-campaign', 'mod-media-led-truck-night-campaign-texas'],
    city_h2="Cities we cover", faq_h2="Multi-city and agency campaign questions",
    faqs=[("Do you run campaigns outside Texas?", "Yes. We're based in Dallas–Fort Worth and run campaigns across Texas and in other states, including a campaign for KHAITE in New York City. Tell us your markets and dates and we'll plan the campaign."),
          ("Do you work with advertising agencies?", "Yes. We regularly support media and advertising agencies adding mobile billboards to their clients' campaigns. Send us the brief, markets and flight dates, and we'll return a campaign plan and a quote."),
          ("Can trucks run in several cities at once?", "Yes. We can run trucks in different cities on the same dates, or move one truck between cities over several days. Each city gets its own plan for where and when the truck drives."),
          ("Can agencies get impressions reports?", "Yes, on request. Reports are measured by the Mobilytics platform, which counts every unique phone within 50 yards of the truck, and include impressions by city and hour, time in each area and a GPS map. We also provide campaign photos."),
          ("Is there a minimum campaign length outside Dallas–Fort Worth?", "No. There's no minimum campaign length. More days and more trucks lower the price per day, and travel fees can apply depending on distance."),
          ("How is a multi-city campaign priced?", f"Every campaign is quoted to fit, so we don't list prices. The quote depends on the cities, the number of trucks, the number of days and the travel distance. {QUOTE_LINK} with your markets and dates."),
          ("Can each city show a different ad?", "Yes. You can run the same creative everywhere or tailor it by city, for example with local store addresses, event dates or a city-specific offer."),
          ("Who do we deal with during the campaign?", "You have one point of contact at MOD Media for the whole campaign, across every city, from planning to reporting.")],
    related=["monthly", "daily", "dallas"])

FORTWORTH = dict(
    name="Fort Worth", eb="Mobile billboards · Fort Worth, TX", h1="Mobile Billboard Advertising in Fort Worth",
    hero_img='mod-media-led-truck-night-campaign-texas', why_img='mod-media-led-truck-dallas-skyline-sunset',
    intro="Put your brand on a dedicated LED billboard truck in Fort Worth. From Sundance Square and the Stockyards to Dickies Arena and TCU game days, MOD Media plans where and when your truck drives so your ad reaches Fort Worth at the right moment.",
    why_h2="Why mobile billboards work in Fort Worth",
    why=["Fort Worth has several busy centers rather than one. Downtown and Sundance Square draw office workers and evening crowds, the Stockyards pull visitors every day of the week, the Cultural District and Dickies Arena host big events, and West 7th and the TCU area are full of students and young professionals. A mobile billboard truck can reach all of them in a single campaign, where a roadside billboard reaches only the traffic on one road.",
         "The city's biggest events give campaigns clear dates to plan around. The Fort Worth Stock Show &amp; Rodeo fills the Will Rogers Memorial Center and Dickies Arena every winter, TCU home games bring crowds to Amon G. Carter Stadium in the fall, and festivals and concerts run through the year. We time your truck around those dates and the areas your audience uses.",
         "Fort Worth businesses can book a <a href='/campaigns/daily/'>daily campaign</a> for an opening or event, a <a href='/campaigns/weekly/'>weekly campaign</a> for a promotion, or a <a href='/campaigns/monthly/'>monthly campaign</a> for long-term awareness. Fort Worth is part of our home market: MOD Media serves the whole Dallas–Fort Worth area, and Fort Worth is about 15–20 minutes from Dallas."],
    glance=[("Served from:", "MOD Media's base in Rockwall, Dallas–Fort Worth"), ("Campaigns:", "daily, weekly and monthly"),
            ("Busiest areas:", "Sundance Square, the Stockyards, West 7th, the Cultural District"), ("Big events:", "Fort Worth Stock Show &amp; Rodeo, TCU football, concerts at Dickies Arena"),
            ("Booking:", "no minimum length; more days or trucks lower the price")],
    areas_h2="Fort Worth areas and venues we target", areas_lede="Your truck goes where your customers already are.",
    areas=[("Downtown and Sundance Square", "District", "Fort Worth's business center and its main gathering place, with offices, hotels, restaurants and the Bass Performance Hall. Weekdays reach professionals; evenings and weekends reach diners and theater crowds."),
           ("Fort Worth Stockyards", "Entertainment", "The historic district north of Downtown, with western shops, restaurants, live music and Billy Bob's Texas. Visitors arrive every day, which makes it a strong fit for tourism, food, beverage and retail brands."),
           ("Dickies Arena and the Cultural District", "Venue", "Dickies Arena hosts concerts, the rodeo and major events, next to the Will Rogers Memorial Center and the city's museums. Event days bring large crowds before and after each show."),
           ("West 7th", "District", "Apartments, restaurants and nightlife between Downtown and the Cultural District. Evenings and weekends reach young professionals: good for restaurants, fitness, apartment leasing and consumer launches."),
           ("TCU and Amon G. Carter Stadium", "Venue", "Texas Christian University brings students, staff and, on game days, tens of thousands of fans. A good fit for food, retail, housing and sports brands, especially in the fall."),
           ("Alliance and North Fort Worth", "Corridor", "A large and growing area with distribution centers, offices, new neighborhoods and Texas Motor Speedway nearby. Useful for recruiting, home builders and new-store openings.")],
    events_h2="Fort Worth events worth a campaign", events_lede="Book early for the busiest dates: trucks fill up first around the biggest events.",
    events=[("Fort Worth Stock Show &amp; Rodeo", "Jan–Feb", "Several weeks of rodeo, livestock shows and visitors at the Will Rogers Memorial Center and Dickies Arena. Brands use daily or weekly campaigns to reach the crowds."),
            ("TCU football", "Sept–Nov", "Home games at Amon G. Carter Stadium fill the area around campus. A game-day truck reaches fans on their way in."),
            ("Charles Schwab Challenge", "May", "The PGA Tour event at Colonial Country Club draws golf fans from across the region for a week. A good fit for premium, financial and lifestyle brands."),
            ("Concerts and events at Dickies Arena", "Year-round", "Concerts, sports and family shows bring crowds to the Cultural District through the year. A truck outside the arena reaches people before and after each event.")],
    ind_h2="Businesses that advertise with LED trucks in Fort Worth",
    ind=["Restaurants, bars and western retailers reach Stockyards and Sundance Square visitors. Apartment communities and home builders drive leasing and sales in West 7th and North Fort Worth. Employers recruit near Alliance. Auto dealers, law firms and healthcare providers build name recognition across Tarrant County, and brands and event organizers use trucks around the Stock Show, TCU games and concerts."],
    ind_chips=["Restaurants &amp; bars", "Tourism &amp; retail", "Apartments &amp; home builders", "Recruiting", "Legal &amp; healthcare", "Events &amp; sports"],
    ph_h2="LED truck campaigns in Dallas–Fort Worth", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-led-truck-night-campaign-texas', 'mod-media-atlas-led-truck-night', 'mod-media-jackson-hewitt-led-truck-sunset'],
    faq_h2="Mobile billboard questions in Fort Worth",
    faqs=[("How much does a mobile billboard cost in Fort Worth?", f"We don't list prices because every campaign is quoted to fit. The cost depends on the campaign length, the dates and how many trucks you need; more days and more trucks lower the price per day. {QUOTE_LINK} and we'll send exact pricing."),
          ("Do you run campaigns in Fort Worth?", "Yes. Fort Worth is part of our home market. MOD Media serves the whole Dallas–Fort Worth area, and Fort Worth is about 15–20 minutes from Dallas."),
          ("Can the truck run at Stockyards or Dickies Arena events?", "Yes. We can plan your campaign around Stockyards weekends, the Stock Show &amp; Rodeo and events at Dickies Arena, driving the surrounding streets or parking nearby. Parking on a venue's or private property needs the owner's permission."),
          ("Do you cover all of Tarrant County?", "Yes. Campaigns can cover Fort Worth and the surrounding Tarrant County cities, and one campaign can combine Fort Worth with Arlington or Dallas."),
          ("Can I target specific areas of Fort Worth?", "Yes. We plan where and when the truck drives around your audience: Downtown on weekdays, the Stockyards and West 7th on evenings and weekends, or the TCU area on game days. The truck can also park at a set location."),
          ("Can the truck run at night?", "Yes. The LED screens are bright in daylight and stand out even more after dark. Tell us your hours and we'll plan the 8 hours of activation around them."),
          ("What size are the screens?", f"The screens are {SCREENS}. You can show static images, animation or video, and change your ad during the campaign."),
          ("Can I run one campaign across Dallas and Fort Worth?", "Yes. One truck can split its time between Dallas and Fort Worth, or we can run trucks in both cities on the same dates. See <a href='/mobile-billboards-dallas/'>Dallas campaigns</a> and <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")])

ARLINGTON = dict(
    video=('mod-media-led-truck-game-night-crowd', 'Game night, up close', 'Fans walk past the truck on their way into the game.', 'Game night: fans walking past a MOD Media LED truck'),
    name="Arlington", eb="LED truck advertising · Arlington, TX", h1="LED Truck Advertising in Arlington",
    hero_img='mod-media-led-truck-game-night-arlington', why_img='mod-media-grimaldis-led-truck-game-day',
    intro="Reach game-day crowds with a dedicated LED billboard truck in Arlington. Around AT&amp;T Stadium, Globe Life Field and Texas Live!, MOD Media plans where and when your truck drives so your ad is seen by fans as they arrive.",
    why_h2="Why LED truck advertising works in Arlington",
    why=["Arlington has one of the busiest entertainment districts in Texas. AT&amp;T Stadium, Globe Life Field, Choctaw Stadium and Texas Live! sit within walking distance of each other, and Six Flags Over Texas is next door. On game and event days, tens of thousands of people arrive in the same few blocks, park, walk and wait, which gives a moving LED billboard the attention a roadside sign rarely gets.",
         "Timing is everything here. Fans start arriving hours before kick-off or first pitch, fill the parking lots and the bars at Texas Live!, and leave together afterwards. We plan your campaign around the event schedule, so the truck is in the right place in the hours that matter. Between events, the city's neighborhoods, the University of Texas at Arlington and the I-20 and I-30 corridors give campaigns a steady local audience.",
         "So much in Arlington revolves around event dates that a <a href='/campaigns/daily/'>daily campaign</a> the natural fit for a single game or concert. A <a href='/campaigns/weekly/'>weekly campaign</a> covers a homestand or a week of events, and a <a href='/campaigns/monthly/'>monthly campaign</a> keeps your brand visible across a season. Arlington is about 15–20 minutes from Dallas."],
    glance=[("Served from:", "MOD Media's base in Rockwall, Dallas–Fort Worth"), ("Campaigns:", "daily, weekly and monthly"),
            ("Busiest areas:", "the Entertainment District, Texas Live!, UT Arlington"), ("Big events:", "Cowboys and Rangers games, college football, concerts"),
            ("Booking:", "no minimum length; more days or trucks lower the price")],
    areas_h2="Arlington areas and venues we target", areas_lede="The Entertainment District puts several of Texas's biggest venues in one place.",
    areas=[("AT&amp;T Stadium", "Venue", "Home of the Dallas Cowboys, and host to college football, concerts and major events. Game days bring huge crowds into the area hours before kick-off: ideal for sports, beverage, telecom, food and consumer brands."),
           ("Globe Life Field", "Venue", "Home of the Texas Rangers, with dozens of home games each season plus concerts and events. Evening games give an LED truck extra visibility after dark."),
           ("Texas Live!", "Entertainment", "Restaurants, bars and a live-music venue between the two stadiums, busiest before and after every game. A strong spot for food, drink and nightlife brands and event promotions."),
           ("Choctaw Stadium", "Venue", "The former Rangers ballpark, now hosting football, soccer and events. Choctaw Casinos is one of the brands that has put campaigns on MOD Media trucks."),
           ("Six Flags Over Texas", "Attraction", "One of the region's best-known theme parks, next to the stadiums, with families arriving through the spring and summer. Good for family, food and entertainment brands."),
           ("UT Arlington", "Campus", "A large university near Downtown Arlington, with College Park Center hosting games and events. A good fit for housing, food, retail and recruiting campaigns.")],
    events_h2="Arlington events worth a campaign", events_lede="Book early: the biggest game days sell out first.",
    events=[("Dallas Cowboys home games", "Sept–Jan", "Every home game at AT&amp;T Stadium brings a stadium-sized crowd. A game-day truck reaches fans in the lots and around Texas Live! before kick-off."),
            ("Texas Rangers season", "Mar–Sept", "Dozens of home games at Globe Life Field. A weekly campaign covers a full homestand; a daily campaign targets a big series or opening day."),
            ("College football at AT&amp;T Stadium", "Aug–Jan", "Season-opening games, the Big 12 Championship and bowl games draw fans from across the country. The Big 12 Conference is one of the brands that has worked with MOD Media."),
            ("Concerts and major events", "Year-round", "Stadium tours, boxing, rodeo and other events fill the district all year. A truck outside the venue reaches fans before the doors open.")],
    ind_h2="Businesses that advertise with LED trucks in Arlington",
    ind=["Sports, beverage and telecom brands reach fans on game days. Restaurants and bars around the Entertainment District promote pre-game and post-game specials. Retailers, auto dealers, law firms and local services build recognition across the city, and event organizers promote upcoming shows to the crowds already in the district."],
    ind_chips=["Sports &amp; beverage", "Telecom &amp; consumer brands", "Restaurants &amp; bars", "Retail &amp; auto", "Legal services", "Events &amp; concerts"],
    ph_h2="Game-day campaigns in Arlington", ph_lede="Real MOD Media trucks on game nights and game days.",
    photos=['mod-media-led-truck-game-night-arlington', 'mod-media-grimaldis-led-truck-game-day', 'mod-media-led-truck-night-campaign-texas'],
    faq_h2="LED truck advertising questions in Arlington",
    faqs=[("Can I advertise near AT&amp;T Stadium on game day?", "Yes. We plan the truck's time on the public streets around the Entertainment District in the hours before and after the game, when fans are arriving and leaving. Parking inside a stadium lot or on private property needs the owner's permission."),
          ("How early should I book for a Cowboys game?", "As early as you can. Big game days, especially rivalry games, holidays and playoff games, are the first dates to fill. For short-notice requests, call or text (469) 279-2511 and we'll check availability."),
          ("What are the rules near the stadiums?", "On event days, the venues and the city manage traffic and parking around the stadiums, and some streets and lots are restricted. We plan where the truck drives and stops around those arrangements, and only park on private property with permission."),
          ("Do you run campaigns in Arlington?", "Yes. Arlington is part of our home market, about 15–20 minutes from Dallas, and one campaign can combine Arlington with Dallas or Fort Worth."),
          ("How much does LED truck advertising cost in Arlington?", f"We don't list prices because every campaign is quoted to fit. The cost depends on the date, the campaign length and how many trucks you need; more days and more trucks lower the price per day. {QUOTE_LINK} and we'll send exact pricing."),
          ("How long does the truck run on game day?", "A one-day campaign includes 8 hours of activation, which we plan around the event: usually the hours before kick-off or first pitch, and sometimes the time after the game as fans leave."),
          ("Can my ad change during the game day?", "Yes. You can rotate several ads, for example a pre-game offer and a post-game message, and switch versions as the day goes on."),
          ("What size are the screens?", f"The screens are {SCREENS}, bright enough to read in daylight and even more visible at night games.")])

OUT_FAQ_MIN = ("Is there a minimum campaign length outside Dallas–Fort Worth?", "No. There's no minimum campaign length. More days and more trucks lower the price per day, and travel fees can apply depending on distance.")
def price_faq(city):
    return (f"How much does mobile billboard advertising cost in {city}?", f"We don't list prices because every campaign is quoted to fit. The cost depends on the campaign length, the dates, how many trucks you need and, outside Dallas–Fort Worth, the travel distance. More days and more trucks lower the price per day. {QUOTE_LINK} and we'll send exact pricing.")
SCREEN_FAQ = ("What size are the screens?", f"The screens are {SCREENS}. You can show static images, animation or video, and change your ad during the campaign.")
GLANCE_OUT = lambda areas, events, drive: [("Served from:", f"MOD Media's base in Dallas–Fort Worth ({drive})"), ("Campaigns:", "daily, weekly and monthly"),
                                           ("Busiest areas:", areas), ("Big events:", events), ("Booking:", "no minimum length; travel fees can apply depending on distance")]

FRISCO = dict(
    name="Frisco & Plano", eb="Mobile billboards · Frisco &amp; Plano, TX", h1="Frisco and Plano Billboard Advertising on LED Trucks",
    hero_img='mod-media-frisco-legacy-aerial', why_img='mod-media-buckley-led-truck-legacy-west-plano',
    intro="Billboard advertising in Frisco and Plano that goes where your customers are. A dedicated LED billboard truck takes your ad through one of the fastest-moving parts of Dallas–Fort Worth. From Legacy West and The Star to Stonebriar and Toyota Stadium, MOD Media plans where and when your truck drives in Frisco and Plano.",
    why_h2="Why mobile billboards work for outdoor advertising in Frisco and Plano",
    why=["Frisco and Plano combine corporate campuses, busy shopping districts, new neighborhoods and major sports venues in one corridor along the Dallas North Tollway and SH 121. Professionals fill Legacy West at lunch, families shop at Stonebriar and The Shops at Legacy on weekends, and fans head to The Star, Toyota Stadium and Riders Field on game days. A fixed billboard reaches whoever passes one spot; a mobile billboard truck can reach each of those audiences in a single campaign.",
         "The area keeps growing, with new homes, offices, restaurants and stores opening all the time, which is exactly when a business needs to get noticed. A truck that drives the neighborhoods and shopping districts around a new location tells people you've arrived, in a way a static sign down the road never could. Weekends, evenings and event days are when Collin County is busiest, and we plan your truck's hours around them.",
         "Frisco and Plano businesses can book a <a href='/campaigns/daily/'>daily campaign</a> for an opening or event, a <a href='/campaigns/weekly/'>weekly campaign</a> for a promotion, or a <a href='/campaigns/monthly/'>monthly campaign</a> for long-term awareness. Both cities are part of our Dallas–Fort Worth home market, and one campaign can combine them with <a href='/mobile-billboards-dallas/'>Dallas</a> or McKinney and Allen."],
    glance=[("Served from:", "MOD Media's base in Rockwall, Dallas–Fort Worth"), ("Campaigns:", "daily, weekly and monthly"),
            ("Busiest areas:", "Legacy West, The Star, Stonebriar, the Dallas North Tollway"), ("Big events:", "FC Dallas and RoughRiders games, the FCS Championship, the Plano Balloon Festival"),
            ("Booking:", "no minimum length; more days or trucks lower the price")],
    areas_h2="Frisco and Plano areas and venues we target", areas_lede="Your truck goes where your customers already are.",
    areas=[("Legacy West", "District", "Plano's walkable mix of restaurants, shops and apartments, next to several large corporate campuses. Weekday lunches reach professionals; evenings and weekends reach diners and shoppers. A strong fit for restaurants, fitness, real estate and B2B brands."),
           ("The Star in Frisco", "Venue", "The Dallas Cowboys' headquarters and practice facility, with restaurants, shops and the Ford Center. Fans visit all year, and practices and events bring crowds, ideal for sports, food and consumer brands."),
           ("Stonebriar Centre", "Shopping", "One of the region's big shopping malls, surrounded by restaurants and retail along SH 121. Weekends and the holiday season bring heavy traffic, which suits retailers, restaurants and seasonal promotions."),
           ("The Shops at Legacy", "District", "Restaurants, bars and offices in the Legacy business district of Plano, busy at lunch and in the evening. Good for food and drink brands, recruiting and local services."),
           ("Toyota Stadium and Riders Field", "Venue", "Home of FC Dallas and the Frisco RoughRiders, plus the FCS college football championship. Game days bring families and fans: a natural audience for consumer, food and family brands."),
           ("Dallas North Tollway and SH 121", "Corridor", "The main commuter roads through both cities, busy every weekday morning and evening. A truck along the corridor reaches commuters heading to and from the area's offices.")],
    events_h2="Frisco and Plano events worth a campaign", events_lede="Book early for the busiest dates: game days and festivals fill up first.",
    events=[("FCS Championship", "January", "The college football championship game at Toyota Stadium brings fans from across the country to Frisco for one big weekend."),
            ("FC Dallas season", "Feb–Oct", "Home matches at Toyota Stadium through spring, summer and fall. A game-day truck reaches families and soccer fans on the way in."),
            ("Frisco RoughRiders season", "Apr–Sept", "Minor league baseball at Riders Field, with evening games and fireworks nights that draw local families all summer."),
            ("Plano Balloon Festival", "September", "Hot-air balloons, concerts and big crowds over a September weekend. A truck around the festival reaches families from across Collin County.")],
    ind_h2="Businesses that advertise with LED trucks in Frisco and Plano",
    ind=["Restaurants and retailers announce openings near Legacy West, Stonebriar and The Star. Home builders and apartment communities reach families moving into new neighborhoods. Employers recruit near the corporate campuses, healthcare providers and dentists build recognition in growing suburbs, and sports and entertainment brands use trucks around game days."],
    ind_chips=["Restaurants &amp; retail", "Home builders &amp; apartments", "Corporate &amp; recruiting", "Healthcare &amp; dental", "Sports &amp; entertainment", "Grand openings"],
    ph_h2="LED truck campaigns in Dallas–Fort Worth", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-frisco-legacy-aerial', 'mod-media-buckley-apartments-led-truck', 'mod-media-atlas-led-truck-night'],
    faq_h2="Mobile billboard questions in Frisco and Plano",
    faqs=[price_faq("Frisco"),
          ("Do you cover McKinney and Allen too?", "Yes. We cover all of Collin County, including McKinney, Allen, Prosper and the surrounding cities. One campaign can combine several of them."),
          ("Can the truck run around Legacy West?", "Yes. We can plan the truck's time on the streets around Legacy West and the nearby corporate campuses, for example at lunchtime and in the evening. Parking on private property needs the owner's permission."),
          ("Can I advertise on game days at Toyota Stadium or The Star?", "Yes. We plan the truck around the event schedule, so it's on the streets near the venue in the hours before and after the game, when fans are arriving and leaving."),
          ("Can I target new neighborhoods?", "Yes. Home builders, apartment communities and new businesses often target specific neighborhoods. Tell us the areas and we'll plan where and when the truck drives."),
          ("How is a mobile billboard different from a fixed billboard in Frisco?", "A fixed billboard stays in one place and reaches whoever passes that spot. A mobile billboard truck goes to your audience: Legacy West at lunch, Stonebriar on the weekend, Toyota Stadium on game day. It shows only your ads, and you choose the dates, so it suits launches, openings and events as well as ongoing outdoor advertising."),
          ("Is Frisco part of your home market?", "Yes. Frisco and Plano are part of Dallas–Fort Worth, our home market. MOD Media is based in Rockwall, east of Dallas."),
          SCREEN_FAQ,
          ("Can I run one campaign across Frisco, Plano and Dallas?", "Yes. One truck can split its time between several cities, or we can run trucks in each on the same dates. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")])

ROCKWALL = dict(
    name="Rockwall & Rowlett", eb="Mobile billboards · Rockwall &amp; Rowlett, TX", h1="Mobile Billboard Advertising in Rockwall and Rowlett",
    video=('mod-media-led-truck-the-den-poker-rowlett', 'A Rowlett business on the road', 'The Den Poker Lounge in Rowlett ran its ads on a dedicated MOD Media truck: both side screens and the back screen, all showing The Den.', 'The Den Poker Lounge ads on a MOD Media LED truck in Rowlett, Texas'),
    hero_img='mod-media-buckley-apartments-led-truck', why_img='mod-media-atlas-led-truck-night',
    intro="Rockwall is home. MOD Media is based at 181 County Line Road, so local businesses in Rockwall, Rowlett, Royse City and the rest of Rockwall County get a dedicated LED billboard truck that's already right around the corner.",
    why_h2="Why mobile billboards work in Rockwall and Rowlett",
    why=["Rockwall County is one of the fastest-growing counties in Texas, and most of its traffic runs along a few main roads: I-30, SH 205, SH 66 and the President George Bush Turnpike into Rowlett. Shoppers fill the stores along I-30, diners head to The Harbor on Lake Ray Hubbard, and families pack the high school stadiums on Friday nights. A mobile billboard truck reaches all of them where a single roadside sign can't.",
         "Because our trucks are based here, local campaigns are simple to plan and quick to start. We know the area: which streets are busy at lunch, where the weekend crowds go, and how to time a truck around local events. Our campaigns have covered Rockwall, Rowlett, Royse City, Fate, Heath, Garland and Wylie.",
         "Local businesses can book a <a href='/campaigns/daily/'>daily campaign</a> for a grand opening or event, a <a href='/campaigns/weekly/'>weekly campaign</a> for a sale or promotion, or a <a href='/campaigns/monthly/'>monthly campaign</a> to stay visible all season. For a bigger push, one campaign can add <a href='/mobile-billboards-dallas/'>Dallas</a>, <a href='/mobile-billboards-frisco-plano/'>Frisco and Plano</a> or the rest of DFW."],
    glance=[("Based at:", "181 County Line Road, Rockwall, TX 75032"), ("Campaigns:", "daily, weekly and monthly"),
            ("Busiest areas:", "the I-30 corridor, The Harbor, Downtown Rowlett, Royse City"), ("Big events:", "summer concerts at The Harbor, Fourth of July, Friday night football"),
            ("Booking:", "no minimum length; more days or trucks lower the price")],
    areas_h2="Rockwall County areas we target", areas_lede="Local knowledge means your truck is where your neighbors already are.",
    areas=[("The Harbor Rockwall", "Entertainment", "Restaurants, shops and a cinema on the shore of Lake Ray Hubbard, busiest on evenings, weekends and summer concert nights. A strong fit for restaurants, entertainment and local services."),
           ("I-30 corridor", "Corridor", "Rockwall's main retail and commuter corridor, lined with big stores, restaurants and car dealerships, and busy every day of the week. Good for retail, auto, healthcare and any business that wants commuters to see it."),
           ("Downtown Rockwall", "Downtown", "The historic square, with local shops, restaurants and community events throughout the year. Ideal for local businesses, grand openings and event promotions."),
           ("Rowlett", "City", "A lakeside city across Lake Ray Hubbard, with Downtown Rowlett, new neighborhoods and the President George Bush Turnpike. Good for home services, real estate, restaurants and recruiting."),
           ("Royse City and Fate", "Growing cities", "Fast-growing cities east along I-30, with new neighborhoods and new businesses opening often. A truck introduces your brand to families who've just moved in."),
           ("Heath", "Neighborhoods", "Residential communities south of Rockwall around Lake Ray Hubbard. Useful for home services, real estate, healthcare and family brands.")],
    events_h2="Rockwall County moments worth a campaign", events_lede="Local calendars fill up fast, so book early for the big weekends.",
    events=[("Summer concerts at The Harbor", "Summer", "Outdoor concerts by the lake draw big local crowds on summer evenings. A truck nearby reaches families before the music starts."),
            ("Fourth of July", "July", "Parades, fireworks and celebrations bring residents out across the county. A good date for local brands, restaurants and community-minded businesses."),
            ("Friday night football", "Aug–Nov", "High school football is a big event in Rockwall County. A truck near the stadiums on game nights reaches whole families at once."),
            ("Holiday shopping season", "Nov–Dec", "The stores along I-30 are at their busiest. A weekly or monthly campaign keeps your offer in front of holiday shoppers.")],
    ind_h2="Businesses that advertise with LED trucks in Rockwall County",
    ind=["Restaurants and retailers announce openings and specials around The Harbor and I-30. Home builders, realtors and apartment communities reach families moving into new neighborhoods in Royse City, Fate and Rowlett. Car dealerships, healthcare providers and home services build recognition, and employers recruit across the county."],
    ind_chips=["Restaurants &amp; retail", "Home builders &amp; realtors", "Auto dealers", "Healthcare &amp; dental", "Home services", "Recruiting"],
    ph_h2="LED truck campaigns near home", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-buckley-apartments-led-truck', 'mod-media-atlas-led-truck-night', 'mod-media-jackson-hewitt-led-truck-sunset'],
    faq_h2="Mobile billboard questions in Rockwall and Rowlett",
    faqs=[("Are you based in Rockwall?", "Yes. MOD Media is a family-owned company based at 181 County Line Road, Rockwall, TX 75032. Rockwall County is home, and Dallas–Fort Worth is our home market."),
          ("Do you cover Rowlett and Royse City?", "Yes. We cover all of Rockwall County and the surrounding cities. Our campaigns have covered Rockwall, Rowlett, Royse City, Fate, Heath, Garland and Wylie."),
          ("How quickly can a local campaign start?", "It depends on availability and your dates. Because our trucks are based here, there's no long drive to reach you. Call or text (469) 279-2511 and we'll check the earliest date we can start."),
          price_faq("Rockwall"),
          ("Can the truck park at my business?", "Yes. The truck can drive the surrounding area or park at your location for part of the day, for example during a grand opening. Parking on private property needs the owner's permission."),
          ("Can I target a specific neighborhood?", "Yes. We plan where and when the truck drives, so it can focus on the neighborhoods, roads and shopping areas that matter to you."),
          SCREEN_FAQ,
          ("Can a local campaign include Dallas too?", "Yes. One campaign can cover Rockwall County and add <a href='/mobile-billboards-dallas/'>Dallas</a> or other DFW cities on chosen days.")])

HOUSTON = dict(
    name="Houston", eb="Billboard truck · Houston, TX", h1="Billboard Truck Advertising and Rental in Houston",
    hero_img='mod-media-jackson-hewitt-led-truck-sunset', why_img='mod-media-led-truck-night-campaign-texas',
    intro="Rent a dedicated LED billboard truck for your Houston campaign: mobile billboard advertising that moves with your audience. From the Galleria and Downtown to NRG Park and Daikin Park, MOD Media plans where and when your truck drives, and handles the trip from Dallas–Fort Worth for you.",
    why_h2="Why mobile billboards work in Houston",
    why=["Houston is huge and spread out, with several business centers rather than one: Downtown, Uptown and the Galleria, the Energy Corridor, the Texas Medical Center and more. Each has its own audience and its own busy hours. A mobile billboard truck can move between them in a single campaign, reaching office workers, shoppers, conference visitors and fans that one fixed billboard would never cover.",
         "Houston also has one of the busiest event calendars in Texas. The Houston Livestock Show and Rodeo fills NRG Park every spring, the Texans, Astros and Rockets play at three different venues, and the George R. Brown Convention Center hosts conferences all year. We time your campaign around the dates and districts that matter to your audience.",
         "Houston campaigns can be a <a href='/campaigns/daily/'>single day</a> for an event, a <a href='/campaigns/weekly/'>week</a> for a promotion or a <a href='/campaigns/monthly/'>month</a> for brand awareness. For Houston plus other cities, see <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>."],
    glance=GLANCE_OUT("the Galleria, Downtown, the Energy Corridor, the Medical Center", "the Rodeo, Texans, Astros and Rockets games, conventions", "about a four-hour drive"),
    areas_h2="Houston areas and venues we target", areas_lede="Each part of Houston has its own audience and its own busy hours.",
    areas=[("Uptown and the Galleria", "District", "Houston's biggest shopping district, surrounded by office towers and hotels. Weekday lunches reach professionals; evenings and weekends reach shoppers. Strong for retail, luxury, restaurants and B2B brands."),
           ("Downtown Houston", "District", "Office towers, Discovery Green, the George R. Brown Convention Center and the Toyota Center, home of the Rockets. Workdays reach professionals; event days reach conference visitors and fans."),
           ("Energy Corridor", "Business district", "The office district along I-10 west, home to many energy companies. A truck here reaches commuters and professionals on weekdays: good for B2B, recruiting and services."),
           ("NRG Park", "Venue", "Home of the Houston Texans and the Houston Livestock Show and Rodeo, plus major conventions. Event days bring very large crowds to one place."),
           ("Daikin Park", "Venue", "Home of the Houston Astros, Downtown. Dozens of home games each season bring fans to the area before and after every game."),
           ("Texas Medical Center", "District", "One of the largest medical districts in the world, with tens of thousands of workers, patients and visitors every day. Useful for healthcare, recruiting, food and services.")],
    events_h2="Houston events worth a campaign", events_lede="Book early: the biggest Houston dates fill up first, and travel needs to be planned.",
    events=[("Houston Livestock Show and Rodeo", "Feb–Mar", "Several weeks of rodeo, concerts and visitors at NRG Park, one of the biggest events in Texas."),
            ("Houston Texans season", "Sept–Jan", "Home games at NRG Stadium bring a stadium-sized crowd. A game-day truck reaches fans in the hours before kick-off."),
            ("Houston Astros season", "Mar–Sept", "Dozens of home games at Daikin Park, Downtown. A weekly campaign can cover a full homestand."),
            ("Conferences and trade shows", "Year-round", "Major conferences at NRG Park and the George R. Brown Convention Center draw industry crowds. A truck outside puts your booth or brand in front of attendees.")],
    ind_h2="Businesses that advertise with LED trucks in Houston",
    ind=["Energy, industrial and B2B companies reach professionals in the Energy Corridor and around major conferences. Retailers and restaurants promote openings in Uptown and Downtown. Healthcare providers and employers recruit near the Medical Center, and national brands use trucks around the Rodeo, game days and concerts."],
    ind_chips=["Energy &amp; B2B", "Retail &amp; restaurants", "Healthcare &amp; recruiting", "Conferences &amp; trade shows", "Sports &amp; events", "National brands"],
    ph_h2="LED truck campaigns across Texas", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-jackson-hewitt-led-truck-sunset', 'mod-media-led-truck-night-campaign-texas', 'mod-media-khaite-led-billboard-truck-campaign'],
    faq_h2="Mobile billboard questions in Houston",
    faqs=[("Do you run campaigns in Houston?", "Yes. We run campaigns across Texas, including Houston. Our trucks travel from Dallas–Fort Worth for each campaign, and we plan the trip as part of your campaign."),
          ("How does the truck get to Houston?", "The truck is driven from Dallas–Fort Worth, about a four-hour drive, and arrives before your campaign starts. Travel fees can apply depending on distance, and we include them in your quote."),
          OUT_FAQ_MIN, price_faq("Houston"),
          ("Can I advertise around NRG Park during the Rodeo or a Texans game?", "Yes. We plan the truck's time on the streets around NRG Park in the hours before and after the event, when crowds arrive and leave. Parking in venue lots or on private property needs permission."),
          ("Can one campaign cover several Houston areas?", "Yes. We plan where and when the truck drives each day, so one campaign can cover the Galleria, Downtown, the Energy Corridor or any other areas you choose."),
          ("How far ahead should I book a Houston campaign?", "As early as you can, especially around the Rodeo, big games and major conferences. Out-of-town campaigns need travel planned too, so earlier booking gives you the best choice of dates."),
          ("Can I run Houston together with Dallas, Austin or San Antonio?", "Yes. We can move a truck between cities or run trucks in several cities at once. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")])

AUSTIN = dict(
    name="Austin", eb="Mobile billboards · Austin, TX", h1="Mobile Billboard Advertising in Austin",
    hero_img='mod-media-atlas-led-truck-night', why_img='mod-media-led-truck-night-campaign-texas',
    intro="Put a dedicated LED billboard truck in front of Austin's crowds. Around SXSW, ACL, race weekend and UT game days, MOD Media plans where and when your truck drives, and brings it to Austin from Dallas–Fort Worth.",
    why_h2="Why mobile billboards work in Austin",
    why=["Austin is a city of walkable districts and big events. Downtown, 6th Street, Rainey Street and South Congress are full of people on foot, The Domain draws shoppers and tech workers, and the University of Texas brings tens of thousands of students and fans. On foot, people have time to read a moving screen, which makes a mobile billboard truck stand out here.",
         "Austin's event calendar is the main reason brands bring trucks to the city. SXSW takes over Downtown every March, ACL Music Festival fills Zilker Park in October, the Formula 1 weekend brings international visitors to Circuit of the Americas, and UT game days pack the area around campus. These dates attract national brands, startups and agencies, and a truck lets you be seen without booking a booth.",
         "Because Austin's calendar is so event-driven, a <a href='/campaigns/daily/'>daily campaign</a> or a <a href='/campaigns/weekly/'>weekly campaign</a> often fits best; a <a href='/campaigns/monthly/'>monthly campaign</a> builds awareness for a launch. For Austin plus other cities, see <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>."],
    glance=GLANCE_OUT("Downtown, 6th Street, South Congress, The Domain, UT", "SXSW, ACL, the F1 weekend, UT football", "about a three-hour drive"),
    areas_h2="Austin areas and venues we target", areas_lede="Austin's crowds are on foot, which gives your ad more time to be seen.",
    areas=[("Downtown and Congress Avenue", "District", "Offices, hotels, the Austin Convention Center and the State Capitol. Weekdays reach professionals; event weeks like SXSW turn the whole area into one big crowd."),
           ("6th Street and Rainey Street", "Entertainment", "Austin's best-known nightlife streets, packed on evenings and weekends. A bright LED truck stands out after dark: ideal for drinks, food, nightlife and event promotions."),
           ("South Congress", "District", "Shops, restaurants and the famous view of the Capitol, busy with locals and visitors all week. Good for retail, food, lifestyle and consumer brands."),
           ("The Domain", "Shopping", "North Austin's shopping and office district, surrounded by tech offices and apartments. Reaches shoppers and tech workers: strong for retail, tech, recruiting and real estate."),
           ("University of Texas", "Campus", "One of the largest universities in the country, with Darrell K Royal–Texas Memorial Stadium and the Moody Center. Reaches students, staff and, on game days, huge crowds of fans."),
           ("Circuit of the Americas", "Venue", "The racetrack east of the airport that hosts the Formula 1 weekend, MotoGP and major concerts. Race weekends bring large international crowds.")],
    events_h2="Austin events worth a campaign", events_lede="These dates sell out early. Book well ahead and we'll plan the trip from DFW.",
    events=[("SXSW", "March", "More than a week of conferences, music and film Downtown, attended by brands, startups and media from around the world. One of the busiest weeks of the year for brand activations."),
            ("ACL Music Festival", "October", "Two weekends of music at Zilker Park. A truck around the festival and Downtown reaches fans before and after each day."),
            ("Formula 1 weekend", "October", "The United States Grand Prix at Circuit of the Americas brings international visitors to Austin for race weekend."),
            ("UT football", "Sept–Nov", "Home games at Darrell K Royal–Texas Memorial Stadium bring very large crowds to campus and Downtown on game days.")],
    ind_h2="Businesses that advertise with LED trucks in Austin",
    ind=["Tech companies and startups reach attendees during SXSW and recruit near The Domain. Consumer, drinks and lifestyle brands promote launches on 6th Street and South Congress. Restaurants and retailers announce openings, and national brands and agencies use trucks around ACL, race weekend and UT game days."],
    ind_chips=["Tech &amp; startups", "Consumer &amp; lifestyle", "Food &amp; drink", "Recruiting", "Events &amp; music", "National brands &amp; agencies"],
    ph_h2="LED truck campaigns across Texas", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-atlas-led-truck-night', 'mod-media-led-truck-night-campaign-texas', 'mod-media-khaite-led-screen-closeup'],
    faq_h2="Mobile billboard questions in Austin",
    faqs=[("Can you run a truck during SXSW or ACL?", "Yes. We can plan your campaign around SXSW, ACL and other big Austin events. Areas near festival sites often have road closures and restrictions on event days, so we plan where the truck drives around them. Book early: these dates fill up first."),
          ("Do you run campaigns in Austin?", "Yes. We run campaigns across Texas, including Austin. Our trucks travel from Dallas–Fort Worth, about a three-hour drive, and arrive before your campaign starts."),
          OUT_FAQ_MIN, price_faq("Austin"),
          ("Can I advertise on UT game days?", "Yes. We plan the truck's time on the streets around campus and Downtown in the hours before and after the game, when fans are arriving and leaving."),
          ("Can the truck run at night on 6th Street?", "Yes. The LED screens are bright in daylight and stand out even more after dark. We plan the 8 hours of activation around the hours your audience is out."),
          SCREEN_FAQ,
          ("Can I run Austin together with Dallas, Houston or San Antonio?", "Yes. We can move a truck between cities or run trucks in several cities at once. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")])

SANANTONIO = dict(
    name="San Antonio", eb="Mobile billboards · San Antonio, TX", h1="San Antonio Billboard Advertising on LED Trucks",
    hero_img='mod-media-led-truck-night-campaign-texas', why_img='mod-media-jackson-hewitt-led-truck-sunset',
    intro="Billboard advertising in San Antonio, on a dedicated LED billboard truck that goes to the crowds. Around the River Walk, the Pearl, the Alamodome and Spurs game nights, MOD Media plans where and when your truck drives, and brings it from Dallas–Fort Worth.",
    why_h2="Why mobile billboards work in San Antonio",
    why=["San Antonio draws millions of visitors a year, and most of them pass through a compact Downtown: the River Walk, the Alamo, the Henry B. González Convention Center and the Alamodome. Locals fill the Pearl, the shopping districts of the north side and the city's sports venues. A mobile billboard truck can reach visitors and locals in a single campaign.",
         "The city's calendar gives campaigns clear dates to aim for. Fiesta San Antonio fills April with parades and events, the San Antonio Stock Show &amp; Rodeo runs in February, the Spurs play through the winter, and the Alamodome hosts bowl games, concerts and conventions. We time your truck around the events and districts your audience uses.",
         "San Antonio campaigns can be a <a href='/campaigns/daily/'>single day</a> for an event, a <a href='/campaigns/weekly/'>week</a> for a promotion, or a <a href='/campaigns/monthly/'>month</a> for brand awareness. For San Antonio plus other cities, see <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>."],
    glance=GLANCE_OUT("the River Walk, Downtown, the Pearl, the north side", "Fiesta, the Stock Show &amp; Rodeo, Spurs games, the Alamo Bowl", "about a four-and-a-half-hour drive"),
    areas_h2="San Antonio areas and venues we target", areas_lede="Visitors and locals, often in the same few blocks.",
    areas=[("River Walk and Downtown", "District", "San Antonio's busiest visitor area, with hotels, restaurants, the Alamo and the convention center. Visitors are out all day and evening: strong for tourism, food, retail and event promotions."),
           ("The Pearl", "District", "A former brewery turned into restaurants, shops, a weekend market and apartments, popular with locals. Good for food, lifestyle, real estate and consumer brands."),
           ("Frost Bank Center", "Venue", "Home of the San Antonio Spurs and the Stock Show &amp; Rodeo grounds. Game nights and rodeo days bring large crowds to the east side."),
           ("Alamodome", "Venue", "Downtown's stadium for college football, bowl games, concerts and conventions. Event days fill the surrounding streets with fans."),
           ("The Rim and La Cantera", "Shopping", "The big shopping and dining districts on the northwest side, next to Six Flags Fiesta Texas and UTSA. Weekends bring heavy shopper traffic."),
           ("I-35 and Loop 410", "Corridor", "The main commuter and freight corridors through the city. A truck along these corridors reaches commuters every weekday.")],
    events_h2="San Antonio events worth a campaign", events_lede="Book early: the biggest weeks fill up first, and travel needs to be planned.",
    events=[("San Antonio Stock Show &amp; Rodeo", "February", "Several weeks of rodeo, concerts and visitors at the Frost Bank Center grounds."),
            ("Fiesta San Antonio", "April", "Parades and events across the city for more than a week, with huge crowds Downtown. One of the city's biggest moments for local and consumer brands."),
            ("Spurs season", "Oct–Apr", "Home games at the Frost Bank Center through the winter. A truck near the arena reaches fans on their way in."),
            ("Alamo Bowl", "December", "The college bowl game at the Alamodome brings two fan bases to Downtown San Antonio for a busy holiday weekend.")],
    ind_h2="Businesses that advertise with LED trucks in San Antonio",
    ind=["Restaurants, attractions and hotels reach visitors along the River Walk. Retailers promote sales at The Rim and La Cantera. Healthcare providers, law firms and home services build recognition across the city, employers recruit along the main corridors, and national brands use trucks around Fiesta, the Rodeo and game nights."],
    ind_chips=["Tourism &amp; hotels", "Restaurants &amp; retail", "Healthcare", "Legal services", "Recruiting", "Events &amp; national brands"],
    ph_h2="LED truck campaigns across Texas", ph_lede="Real MOD Media trucks and campaigns.",
    photos=['mod-media-led-truck-night-campaign-texas', 'mod-media-jackson-hewitt-led-truck-sunset', 'mod-media-grimaldis-led-truck-game-day'],
    faq_h2="Mobile billboard questions in San Antonio",
    faqs=[("Do you run campaigns in San Antonio?", "Yes. We run campaigns across Texas, including San Antonio. Our trucks travel from Dallas–Fort Worth and arrive before your campaign starts."),
          OUT_FAQ_MIN, price_faq("San Antonio"),
          ("How does the truck get to San Antonio?", "The truck is driven from Dallas–Fort Worth, about four and a half hours away. Travel fees can apply depending on distance, and we include them in your quote."),
          ("Can the truck run along the River Walk?", "The River Walk itself is a pedestrian path below street level, so the truck drives the Downtown streets above and around it, where visitors walk between hotels, the Alamo and the convention center."),
          ("Can I advertise during Fiesta?", "Yes. We plan the truck around Fiesta's busiest days and areas. Parade streets are closed to traffic, so we plan where the truck drives around the closures. Book early for Fiesta week."),
          SCREEN_FAQ,
          ("Can I run San Antonio together with Austin or Houston?", "Yes. We can move a truck between cities or run trucks in several cities at once. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")])

# ===================== OUR WORK / ABOUT / GET PRICING / THANK YOU / FAQ =====================
import re as _re, html as _html

def page_hero(eb, h1, intro, image_key, buttons=True):
    hr = hero(eb, h1, intro, image_key)
    hr["elements"][0]["elements"].insert(0, crumbs())
    if not buttons: hr["elements"][0]["elements"].pop()
    return hr

def wfig(key, cap):
    return Wd("image", image=img(key), image_size="large", link_to="file", open_lightbox="yes", caption_source="custom", caption=cap,
              css_classes="mm-wfig", _title=cap)

WORK = [("mod-media-khaite-led-truck-new-york", "KHAITE · New York City"), ("mod-media-led-truck-game-night-arlington", "Game night · Arlington"),
        ("mod-media-jackson-hewitt-led-truck-sunset", "Jackson Hewitt"), ("mod-media-khaite-led-billboard-truck-campaign", "KHAITE campaign"), ("mod-media-khaite-led-truck-new-york-street", "KHAITE · New York City street"),
        ("mod-media-grimaldis-led-truck-game-day", "Grimaldi's · Game day"), ("mod-media-led-truck-dallas-skyline-sunset", "Dallas at sunset"),
        ("mod-media-buckley-apartments-led-truck", "The Buckley"), ("mod-media-led-truck-the-den-poker-rowlett-still", "The Den Poker Lounge · Rowlett"), ("mod-media-khaite-led-screen-closeup", "KHAITE · On the LED screen"),
        ("mod-media-atlas-led-truck-night", "Night campaign"), ("mod-media-dallas-skyline-reunion-tower-led-truck", "Reunion Tower · Dallas"),
        ("mod-media-frisco-legacy-aerial", "Frisco"), ("mod-media-led-truck-night-campaign-texas", "Night campaign · Texas"),
        ("mod-media-led-truck-american-airlines-center-dallas", "American Airlines Center · Dallas"), ("mod-media-breckyn-apartments-led-truck", "Breckyn apartments"),
        ("mod-media-led-truck-reunion-tower-dallas-sunset", "Reunion Tower · Dallas at sunset"), ("mod-media-buckley-led-truck-legacy-west-plano", "The Buckley · Plano"),
        ("mod-media-khaite-led-trucks-soho-new-york", "KHAITE · Two trucks in SoHo"), ("mod-media-led-billboard-truck-fleet", "Our fleet")]
BRAND_NAMES = ["HP", "Choctaw Casinos &amp; Resorts", "Jackson Hewitt Tax Service", "Academy Sports + Outdoors", "NFL", "KHAITE", "Intuit",
               "Fiesta Food Marts", "Cricket Wireless", "Big 12 Conference", "JD Sports", "Wild Planet"]

OUR_WORK = [
    page_hero("Our work · Real campaigns", "Our Work: Real LED Truck Campaigns",
              "Real MOD Media trucks running real campaigns, from game nights in Arlington to luxury fashion in New York City. Every photo on this page is from a campaign we've put on the road.",
              'mod-media-khaite-led-truck-new-york'),
    fresh(STRIP),
    section("in-action", [*sec_head("See it in action", "Real trucks. Real streets. Real campaigns."),
        vid("mod-media-led-truck-highlights", "MOD Media campaigns in Dallas–Fort Worth and New York City", "MOD Media LED billboard truck highlights")],
        title="See it in action"),
    section("gallery", [*sec_head("Campaign gallery", "LED truck advertising examples",
                                  "Click any photo to see it full size. Every photo is shown whole, the way it was taken."),
        con([wfig(k, c) for k, c in WORK], content_width="full", css_classes="mm-masonry", _title="Masonry gallery")], title="Gallery"),
    section("brands-named", [two_col(
        con([eyebrow("Who we've worked with"), h2("National brands and local businesses", 18, 600),
             text_block(["MOD Media trucks have carried campaigns for national retailers, technology companies, professional and college sports, luxury fashion and consumer brands, as well as restaurants, apartment communities and local businesses across Dallas–Fort Worth.",
                         "Whether it's one game-day truck in Arlington or a campaign in New York City, every client gets a dedicated truck that shows only their ads and a plan for where and when it drives. See how it works on our <a href='/campaigns/'>campaigns</a> page."])]),
        con([H("Brands that have run campaigns with MOD Media", 'h3', 'card_h3', 'text', mb=14), chips(BRAND_NAMES)]), "1fr 1fr")],
        bg='bg_alt', title="Brands named"),
    fresh(BRANDWALL), fresh(REVIEWS),
    section("next", [*sec_head("Your campaign next", "Put your brand on the road"),
        grid([link_card(*CAMPS[k]) for k in ("daily", "weekly", "monthly", "multi")], 4, 2, 1, 18)], title="Campaign types"),
    fresh(QUOTE),
]

ABOUT = [
    page_hero("About MOD Media", "About MOD Media",
              "MOD Media is a family-owned mobile LED billboard truck company based in Rockwall, Texas. We put brands on the road across Dallas–Fort Worth, Texas and nationwide, with the personal service of a family business.",
              'mod-media-led-billboard-truck-fleet'),
    fresh(STRIP),
    section("story", [two_col(
        con([eyebrow("Our story"), h2("A family business built on getting brands seen", 18, 600),
             text_block(["MOD Media Ads, LLC was established in 2022 in Rockwall, Texas, as a family-owned business with a simple idea: advertising should go to the people, instead of waiting for them to drive past. Our first LED truck campaigns hit the road in May 2023.",
                         "Since then, our trucks have carried campaigns for national brands including HP, Intuit, the NFL and KHAITE, as well as restaurants, apartment communities and local businesses across Dallas–Fort Worth. We've run campaigns from game nights in Arlington to the streets of New York City.",
                         "Today we run <a href='/campaigns/daily/'>daily</a>, <a href='/campaigns/weekly/'>weekly</a> and <a href='/campaigns/monthly/'>monthly</a> campaigns, plus <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a> for brands and agencies. Every campaign gets a dedicated truck that shows only the client's ads, and a plan for where and when it drives."])]),
        glance("MOD Media at a glance", [("Established:", "2022, in Rockwall, Texas"), ("On the road since:", "May 2023"), ("Ownership:", "family-owned"),
                                         ("Based at:", "181 County Line Road, Rockwall, TX 75032"), ("Serving:", "Dallas–Fort Worth, Texas and nationwide"),
                                         ("Screens:", SCREENS)]))], title="Our story"),
    section("values", [*sec_head("What we believe", "Trust, integrity and personal service",
                                 "The values we started with are the ones we run every campaign by."),
        grid([info_card("Trust", "You're putting your brand in our hands. We do what we say: the truck runs when and where we planned, and you get photos of your ad on the road.", "Value 1"),
              info_card("Integrity", "Straight answers and honest advice. We'll tell you which campaign length fits your goal, even when that means a shorter campaign.", "Value 2"),
              info_card("Personal service", "You deal with a family business, not a call center. One point of contact plans your campaign with you from the first call to the last day.", "Value 3")], 3, 1, 1, 18)],
        bg='bg_alt', title="Values"),
    con([eyebrow("Our promise"), h2("With MOD Media, you're not just seen. You're remembered.", 18, 720),
         button("Plan your campaign →", "#quote", mt=28)],
        content_width="boxed", _title="Promise", css_classes="mm-feat", min_height=px(420), flex_justify_content="center",
        flex_align_items="flex-start", padding=box(80, 20), overflow="hidden", background_background="classic",
        background_image=img('mod-media-khaite-led-screen-closeup'), background_position="center center", background_size="cover", background_color="#000000"),
    section("brands-named", [*sec_head("Brands we've worked with", "Twelve brands that have put campaigns on our trucks",
                                       "From national retailers and tech companies to professional sports and luxury fashion."),
        chips(BRAND_NAMES)], pt=110, title="Brands named"),
    fresh(BRANDWALL),
    section("where", [*sec_head("Where we work", "Based in Rockwall. Campaigns wherever your audience is.",
                                "Dallas–Fort Worth is our home market, and our trucks travel for campaigns across Texas and nationwide."),
        link_chips(CITY_LINKS)], title="Where we work"),
    fresh(REVIEWS),
    fresh(QUOTE),
]

def quote_form_only():
    q = fresh(QUOTE)
    def find(e):
        if e.get("widgetType") == "form": return e
        for c in e.get("elements", []):
            r = find(c)
            if r: return r
    return copy.deepcopy(find(q))

import copy
_form = quote_form_only()
GET_PRICING = [
    con([con([crumbs(), eyebrow("Get pricing", mb=22),
              H("Get Campaign Pricing", 'h1', 'hero_h1', 'text', _element_width='initial', _element_custom_width=px(560)),
              H("Tell us about your campaign and we'll send a plan and an exact quote. Every campaign is priced to fit, so we quote rather than list prices.",
                'p', None, '#C8D1E6', mt=24, **custom_type('Inter', 400, 19, 1.65), _element_width='initial', _element_custom_width=CU('52ch')),
              H("What to include", 'h2', 'card_h3', 'text', mt=30, mb=10),
              bullets(["The campaign length you have in mind: a day, a week or a month", "Your cities or areas, and your dates",
                       "Who you want to reach, and any events you're timing around", "Your ad message, if you have one ready"]),
              row([button("Call (469) 279-2511", "tel:+14692792511", 'ghost'), button("Text us", "sms:+14692792511", 'ghost')], g=14, wrap=True, margin=box(26, 0, 0, 0))]),
         _form],
        content_width="boxed", _title="Pricing hero with form", _element_id="quote", css_classes="mm-hero mm-hero-led", container_type="grid",
        grid_columns_grid=CU(".95fr 1.05fr"), grid_columns_grid_tablet=CU("1fr"), grid_columns_grid_mobile=CU("1fr"),
        grid_rows_grid={"unit": "fr", "size": 1, "sizes": []}, grid_gaps=gap(56), grid_align_items="start",
        padding=box(90, 20, 90, 20), padding_mobile=box(76, 20, 64, 20), overflow="hidden", background_background="classic", background_color="#06080F"),
    section("next-steps", [*sec_head("What happens next", "From your request to your truck on the road"),
        grid([step("01", "We review your request", "We look at your goal, dates, areas and audience, and call or email if we need anything else."),
              step("02", "You get a plan and a quote", "We send a campaign plan with the right length, where and when the truck drives, and exact pricing."),
              step("03", "We get your ad ready", "Once you approve, send your artwork or your message and we format it for the LED screens."),
              step("04", "Your truck hits the road", "Your dedicated truck runs on the agreed dates, and you get photos of your ad on the road.")], 4, 2, 1, 18)],
        bg='bg_alt', title="Next steps"),
    section("faq", [*sec_head("Questions", "Quote questions"),
        faq([("How fast will I get a quote?", "Within the day. We review every request personally and reply the same day. If your campaign is urgent, call or text (469) 279-2511 so we can check availability right away."),
             ("What details should I include?", "The campaign length you have in mind, your cities or areas, your dates, the audience you want to reach and any events you're timing around. If you already have an ad message, add it too."),
             ("Why don't you list prices?", "Every campaign is different: the length, the dates, the number of trucks and the travel distance all change the price. We quote each campaign so you get an exact price, not a rough range."),
             ("Is there a minimum campaign length?", "No. You can book a single day. More days and more trucks lower the price per day."),
             ("Can I get one quote for several cities?", "Yes. Tell us every city and date and we'll quote the whole campaign together. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>."),
             ("Do I need my ad ready before I ask for a quote?", "No. Many clients ask for pricing first. Once you approve the plan, send your artwork, or your message and we'll format it for the screens.")])],
        title="FAQ"),
    fresh(REVIEWS),
]

THANK_YOU = [
    con([eyebrow("Request received", mb=22),
         H("Thanks. We got your request.", 'h1', 'hero_h1', 'text', _element_width='initial', _element_custom_width=px(720)),
         H("We'll review your goals, dates and areas and get back to you within the day with a campaign plan and pricing. If your campaign is urgent, call or text us now.",
           'p', None, '#C8D1E6', mt=24, **custom_type('Inter', 400, 19, 1.65), _element_width='initial', _element_custom_width=CU('56ch')),
         row([button("Call (469) 279-2511", "tel:+14692792511"), button("Text us", "sms:+14692792511", 'ghost')], g=14, wrap=True, margin=box(34, 0, 0, 0))],
        content_width="boxed", _title="Thank you", css_classes="mm-hero", min_height=px(520), flex_justify_content="center", flex_align_items="flex-start",
        padding=box(100, 20, 90, 20), overflow="hidden", background_background="classic", background_color="#06080F"),
    section("while", [*sec_head("While you wait", "See what a MOD Media campaign looks like"),
        grid([link_card("Real campaigns", "Our Work", "Photos of real MOD Media campaigns, from Arlington to New York City.", "/our-work/", "See our work →"),
              link_card("Campaign types", "Daily, weekly or monthly", "How each campaign length works, and who it suits.", "/campaigns/", "Compare campaigns →"),
              link_card("Questions", "FAQ", "Screens, hours, your ad, permits and reporting.", "/faq/", "Read the FAQ →")], 3, 1, 1, 18)],
        bg='bg_alt', title="While you wait"),
]

FAQ_GROUPS = [
    ("cost", "Cost and booking", [
        ("How much does it cost to rent a mobile billboard truck in Dallas?", "We don't list prices because every campaign is quoted to fit. The price depends on the campaign length, the dates, how many trucks you need and, outside Dallas–Fort Worth, the travel distance. <a href='/get-pricing/'>Request a quote</a> and we'll send exact pricing."),
        ("Can I rent a billboard truck?", "Yes. You can rent a dedicated LED billboard truck by the <a href='/campaigns/daily/'>day</a>, <a href='/campaigns/weekly/'>week</a> or <a href='/campaigns/monthly/'>month</a>. The rental includes the truck, a driver, 8 hours of activation per day and a plan for where and when the truck drives. The truck shows only your ads."),
        ("Is a longer campaign cheaper per day?", "Yes. More days lower the price per day, so a <a href='/campaigns/weekly/'>weekly</a> or <a href='/campaigns/monthly/'>monthly</a> campaign costs less per day than booking single days. More trucks lower it too."),
        ("Is there a minimum campaign length?", "No. You can book a single day, in Dallas–Fort Worth or anywhere else we travel."),
        ("How far ahead should I book?", "As early as you can, especially for game days, holidays, festivals and big conventions, when trucks are in demand. For short-notice campaigns, call or text (469) 279-2511 and we'll check availability.")]),
    ("truck", "The truck and the screens", [
        ("What is a mobile LED billboard truck?", "A truck fitted with large, high-resolution LED screens that drives your ad through the areas where your audience lives, works and gathers, or parks it at an event or store. It's out-of-home advertising that goes to the people."),
        ("How big are the screens?", f"The screens are {SCREENS}, so your ad is visible to traffic and people beside and behind the truck."),
        ("How many hours does the truck run each day?", "Each campaign day includes 8 hours of activation. We plan those hours around your audience, for example the morning commute, lunchtime or the hours before a game."),
        ("Can the truck run at night?", "Yes. The LED screens are bright enough for daylight and stand out even more after dark, which suits nightlife areas, evening events and night games.")]),
    ("your-ad", "Your ad", [
        ("What kind of ad can I show?", "Static images, animation or video. You can run one ad or rotate several."),
        ("Can I change my ad during the campaign?", "Yes. The screens are digital, so you can update your ad, rotate versions or change the offer during the campaign."),
        ("Do you help with the ad?", "Yes. Send finished artwork, or send your message, logo and offer, and we'll format it for the LED screens before your campaign starts. You can also <a href='/#try'>try your ad on a truck</a> on our homepage."),
        ("Can the truck play sound with my ad?", "Yes. The trucks can play audio with your ad, such as music or a voiceover. Tell us if your ad has sound and we'll plan when and where it plays."),
        ("What makes a good LED truck ad?", "Keep the headline under 7 words, use strong contrast, show your brand early and give one clear next step: a phone number, a short web address or a QR code.")]),
    ("where", "Where the truck drives", [
        ("Can I choose where the truck goes?", "Yes. Every campaign gets a custom plan for where and when the truck drives: business districts, neighborhoods, events or busy corridors, timed to when your audience is out."),
        ("Can the truck park at my event or business?", "Yes. The truck can drive the surrounding area or park at a set location for part or all of the day. Parking on private property needs the owner's or organizer's permission."),
        ("Do you run campaigns outside Dallas?", "Yes. We're based in Rockwall, in Dallas–Fort Worth, and run campaigns across Texas, including <a href='/mobile-billboards-houston/'>Houston</a>, <a href='/mobile-billboards-austin/'>Austin</a> and <a href='/mobile-billboards-san-antonio/'>San Antonio</a>, and in other states. Travel fees can apply depending on distance."),
        ("Can I run campaigns in several cities at once?", "Yes. We can move a truck between cities or run trucks in several cities on the same dates. See <a href='/campaigns/multi-city-agency/'>multi-city campaigns</a>.")]),
    ("rules", "Permits and rules", [
        ("Do I need a permit for a mobile billboard truck?", "You don't need to arrange anything for the truck itself: MOD Media operates the truck and plans where it drives and parks. If you want the truck parked at a venue, an event or on private property, the owner's or organizer's permission is needed, and we'll help you plan for it."),
        ("Can I run political ads?", "Yes. Political ads in Texas need a disclosure of who paid for them. Include it in your artwork, and we'll make sure it's large enough to read on the screen."),
        ("What about stadiums and big events?", "On event days, venues and cities manage traffic and parking around stadiums and festival sites, and some streets close. We plan where the truck drives around those arrangements, and only park on private property with permission.")]),
    ("results", "Results and tracking", [
        ("How do I track my results?", "You'll get campaign photos of your ad on the road. On request, we also provide an impressions report. Adding a QR code, short web address or promo code to your ad makes responses easy to count."),
        ("What's in the impressions report?", "Reports are measured by the Mobilytics platform, which counts every unique phone within 50 yards of your truck. They include impressions by city and by hour, time in each area, daily impressions on longer campaigns and a GPS map of where the truck drove."),
        ("How effective are mobile billboards?", "A truck reaches people where they already are, shows only your ads and is hard to miss. Results vary with the area, the time of day and the events your truck drives past, so we don't promise a fixed number; the report shows what your campaign delivered."),
        ("Do you work with advertising agencies?", "Yes. We regularly support media and advertising agencies adding mobile billboards to their clients' campaigns, with reports on request.")]),
]
def _plain(s): return _html.unescape(_re.sub(r'<[^>]+>', '', s))
FAQ_LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for _, _, qs in FAQ_GROUPS for q, a in qs]})
def faq_nf(qs):
    w = faq(qs); w["settings"]["faq_schema"] = ""; return w
FAQ_PAGE = [
    page_hero("FAQ · Mobile billboard trucks", "Mobile Billboard Truck Questions, Answered",
              "Straight answers about cost, the trucks and screens, your ad, where the truck drives, permits and results. Can't find your question? Call or text (469) 279-2511.",
              'mod-media-khaite-led-screen-closeup'),
    section("topics", [link_chips([(t, "#" + a) for a, t, _ in FAQ_GROUPS])], pt=40, pb=0, title="Topics"),
    *[section(a, [*sec_head(f"{i + 1:02d}", t), faq_nf(qs)], bg=('bg_alt' if i % 2 else 'bg_main'), pt=(70 if i else 60), pb=70, title=t)
      for i, (a, t, qs) in enumerate(FAQ_GROUPS)],
    con([Wd("html", html=f'<script type="application/ld+json">{FAQ_LD}</script>', _title="FAQ structured data")], _title="FAQ structured data", padding=box(0)),
    fresh(QUOTE),
]

# ===================== BLOG / PRIVACY POLICY / TERMS =====================
def simple_hero(eb, h1, intro):
    return con([crumbs(), eyebrow(eb, mb=22),
                H(h1, 'h1', 'hero_h1', 'text', _element_width='initial', _element_custom_width=px(760)),
                H(intro, 'p', None, '#C8D1E6', mt=24, **custom_type('Inter', 400, 19, 1.65), _element_width='initial', _element_custom_width=CU('60ch'))],
               content_width="boxed", _title="Page header", css_classes="mm-hero", padding=box(90, 20, 70, 20), padding_mobile=box(76, 20, 56, 20),
               overflow="hidden", background_background="classic", background_color="#06080F")

def prose(html):
    return section("content", [Wd("text-editor", editor=html, text_color="#C8D1E6", css_classes="mm-prose mm-legal",
                                  **custom_type('Inter', 400, 17, 1.75), _element_width="initial", _element_custom_width=px(780))],
                   pt=64, title="Content")

BLOG = [
    simple_hero("MOD Media blog", "MOD Media Blog: Mobile Billboard Advertising Tips",
                "Practical guides on planning LED truck campaigns, designing ads for a moving screen and getting the most from mobile billboards in Dallas–Fort Worth and across Texas."),
    section("posts", [Wd("posts", _skin="cards", posts_post_type="post", posts_per_page=9, cards_columns="3", cards_columns_tablet="2", cards_columns_mobile="1",
                         cards_thumbnail_size_size="medium_large", cards_item_ratio={"unit": "px", "size": 0.62, "sizes": []}, cards_show_excerpt="yes",
                         cards_excerpt_length=22, cards_meta_data=["date"], cards_read_more_text="Read the article →", cards_show_badge="",
                         cards_show_avatar="", pagination_type="numbers", css_classes="mm-posts",
                         nothing_found_message="New articles are on the way. In the meantime, our FAQ answers the most common questions about mobile billboard trucks.",
                         _title="Blog posts"),
                      Wd("text-editor", editor="<p><strong>New articles are on the way.</strong> Our first guides, on what changes the price of a mobile billboard campaign and how to plan an LED truck campaign for an event, are coming soon. In the meantime, the <a href='/faq/'>FAQ</a> answers the most common questions.</p>",
                         css_classes="mm-empty", text_color="#C8D1E6", **custom_type('Inter', 400, 18, 1.6), _title="Shown until the first post is published")],
                     pt=64, title="Posts"),
    section("start-here", [*sec_head("Start here", "Popular guides on the site"),
        grid([link_card("Questions", "Mobile billboard FAQ", "Cost, screens, hours, your ad, permits and reports, answered.", "/faq/", "Read the FAQ →"),
              link_card("Campaign types", "Daily, weekly or monthly?", "How each campaign length works and who it suits.", "/campaigns/", "Compare campaigns →"),
              link_card("Real campaigns", "Our Work", "Photos and videos of real MOD Media campaigns.", "/our-work/", "See our work →")], 3, 1, 1, 18)],
        bg='bg_alt', title="Start here"),
    fresh(QUOTE),
]

PRIVACY = [
    simple_hero("Privacy", "Privacy Policy", "How MOD Media collects, uses and protects the information you share with us on this website."),
    prose("""<p><em>Last updated: December 2026</em></p>
<p>This Privacy Policy explains how MOD Media Ads, LLC (&ldquo;MOD Media&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;) handles information collected through this website. If you have questions, contact us using the details at the end of this page.</p>
<h2>Information we collect</h2>
<p><strong>Information you give us.</strong> When you request pricing or contact us, we collect the details you enter in the form: your name, business name, phone number, email address, the campaign type, area and start date you choose, and any message you write.</p>
<p><strong>Information collected automatically.</strong> Like most websites, our site and our hosting provider record basic technical information such as your browser type, device, the pages you visit and your approximate location based on your IP address. We may use analytics tools, such as Google Analytics, to understand how visitors use the site and to count quote requests, calls and texts.</p>
<h2>How we use your information</h2>
<ul><li>To reply to your request, prepare a campaign plan and send you a quote.</li>
<li>To plan and run a campaign you book with us, and to send campaign photos and reports you ask for.</li>
<li>To improve this website and understand which pages are useful.</li>
<li>To keep the site secure and prevent spam or misuse.</li></ul>
<p>We do not sell your personal information.</p>
<h2>How your information is shared</h2>
<p>We share information only with service providers that help us run the website and our business, such as our website host, email provider and analytics provider, and only as needed for them to provide their service. We may also share information if the law requires it.</p>
<h2>Cookies and analytics</h2>
<p>The site uses cookies and similar technologies that are needed for it to work, and analytics cookies that help us understand how the site is used. You can block or delete cookies in your browser settings; the site will still work, although some features may be affected. To opt out of Google Analytics, you can use Google's opt-out browser add-on.</p>
<h2>How long we keep information</h2>
<p>We keep quote requests and messages for as long as we need them to respond to you, run your campaign and keep business records, and then delete them.</p>
<h2>Your choices</h2>
<p>You can ask us to tell you what information we hold about you, to correct it or to delete it. Email or call us using the details below and we'll respond as quickly as we can.</p>
<h2>Children</h2>
<p>This website is intended for businesses and is not directed at children under 13. We do not knowingly collect information from children.</p>
<h2>Links to other websites</h2>
<p>Our site links to other websites, such as Google Maps, Facebook and Instagram. Their own privacy policies apply when you visit them.</p>
<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. The date at the top of the page shows when it last changed.</p>
<h2>Contact us</h2>
<p>MOD Media Ads, LLC<br>181 County Line Road, Rockwall, TX 75032<br>Phone: <a href="tel:+14692792511">(469) 279-2511</a><br>Email: <a href="mailto:info@modmediaads.com">info@modmediaads.com</a></p>"""),
]

TERMS = [
    simple_hero("Terms", "Terms of Use", "The terms that apply when you use the MOD Media website."),
    prose("""<p><em>Last updated: December 2026</em></p>
<p>These Terms of Use apply to this website, operated by MOD Media Ads, LLC (&ldquo;MOD Media&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;). By using the site, you agree to these terms. If you don't agree, please don't use the site.</p>
<h2>Using the site</h2>
<p>You may use this website to learn about our services and to contact us. Please don't misuse the site, for example by trying to break its security, sending spam through its forms or copying large parts of it.</p>
<h2>Quotes and campaigns</h2>
<p>Information on this website, including campaign descriptions, is general information and not an offer. Prices are not listed because every campaign is quoted individually. A quote is an estimate until we confirm the campaign details, dates and price with you in writing. Each booked campaign is governed by the agreement we make with you for that campaign.</p>
<h2>Results</h2>
<p>Campaign results, such as impressions and responses, vary with the area, the dates, the time of day and the events a truck drives past. Any examples on this site describe past campaigns and are not a promise of future results.</p>
<h2>Content and trademarks</h2>
<p>The text, photos, videos and design of this website belong to MOD Media or are used with permission. You may not copy or reuse them without our permission. Brand names and logos shown on this site belong to their owners and are shown to reflect campaigns MOD Media has run; their use does not imply endorsement.</p>
<h2>Links to other websites</h2>
<p>This site links to other websites. We are not responsible for their content or practices.</p>
<h2>No warranty</h2>
<p>We work to keep this website accurate and available, but we provide it &ldquo;as is&rdquo; and can't guarantee that it will always be complete, current or free of errors.</p>
<h2>Limitation of liability</h2>
<p>To the extent the law allows, MOD Media is not liable for any loss or damage arising from your use of this website or your reliance on its content.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Texas.</p>
<h2>Changes to these terms</h2>
<p>We may update these terms from time to time. The date at the top of the page shows when they last changed.</p>
<h2>Contact us</h2>
<p>MOD Media Ads, LLC<br>181 County Line Road, Rockwall, TX 75032<br>Phone: <a href="tel:+14692792511">(469) 279-2511</a><br>Email: <a href="mailto:info@modmediaads.com">info@modmediaads.com</a></p>"""),
]

PAGES = {
    "campaigns": dict(title="Campaigns", slug="campaigns", parent=None, data=HUB,
                      seo=("Mobile Billboard Truck Rental: Daily, Weekly, Monthly | MOD Media",
                           "Rent a dedicated LED billboard truck by the day, week or month in Dallas–Fort Worth, Texas and nationwide. Your ads only, planned around your audience.",
                           "mobile billboard truck")),
    "daily": dict(title="Daily Campaigns", slug="daily", parent="campaigns", data=campaign(DAILY),
                  seo=("LED Billboard Truck Rental for a Day | MOD Media",
                       "Rent a dedicated LED billboard truck for a day in Dallas–Fort Worth: 8 hours of activation for launches, grand openings, events and game days.",
                       "LED billboard truck rental")),
    "weekly": dict(title="Weekly Campaigns", slug="weekly", parent="campaigns", data=campaign(WEEKLY),
                   seo=("Weekly Mobile Billboard Campaigns in DFW | MOD Media",
                        "A full week on a dedicated LED billboard truck. Repeat exposure across Dallas–Fort Worth for promotions, sales, openings and recruiting.",
                        "weekly mobile billboard campaign")),
    "monthly": dict(title="Monthly Campaigns", slug="monthly", parent="campaigns", data=campaign(MONTHLY),
                    seo=("Monthly Mobile Billboard Advertising | MOD Media",
                         "Monthly mobile billboard advertising on a dedicated LED truck: lasting brand awareness, political and market-launch campaigns in DFW and beyond.",
                         "monthly mobile billboard advertising")),
    "dallas": dict(title="Mobile Billboards Dallas", slug="mobile-billboards-dallas", parent=None, data=city(DALLAS),
                   seo=("Mobile Billboard Truck Advertising Dallas, TX | MOD Media",
                        "Billboard truck advertising in Dallas: dedicated LED trucks in Downtown, Uptown, Deep Ellum, Victory Park and Fair Park. Daily, weekly or monthly.",
                        "billboard truck Dallas")),
    "multi": dict(title="Multi-City & Agency Campaigns", slug="multi-city-agency", parent="campaigns", data=campaign(MULTI),
                  seo=("Multi-City Mobile Billboard Campaigns | MOD Media",
                       "Digital billboard trucks in several cities at once, across Texas and nationwide. Coordinated campaigns for brands and advertising agencies.",
                       "mobile billboard for advertising agencies")),
    "fortworth": dict(title="Mobile Billboards Fort Worth", slug="mobile-billboards-fort-worth", parent=None, data=city(FORTWORTH),
                      seo=("Mobile Billboard Advertising Fort Worth, TX | MOD Media",
                           "Mobile billboard trucks in Fort Worth: Sundance Square, the Stockyards, Dickies Arena, West 7th and TCU. Daily, weekly or monthly campaigns.",
                           "mobile billboard Fort Worth")),
    "arlington": dict(title="LED Truck Advertising Arlington", slug="mobile-billboards-arlington", parent=None, data=city(ARLINGTON),
                      seo=("LED Truck Advertising Arlington, TX | MOD Media",
                           "LED billboard trucks for game days in Arlington: AT&T Stadium, Globe Life Field and Texas Live!. Daily, weekly or monthly campaigns.",
                           "LED truck advertising Arlington")),
    "frisco": dict(title="Mobile Billboards Frisco & Plano", slug="mobile-billboards-frisco-plano", parent=None, data=city(FRISCO),
                   seo=("Frisco & Plano Billboard Advertising on LED Trucks | MOD Media",
                        "Billboard advertising in Frisco and Plano on a dedicated LED truck: Legacy West, The Star, Stonebriar and Toyota Stadium. Daily, weekly or monthly campaigns.",
                        "billboard advertising Frisco")),
    "rockwall": dict(title="Mobile Billboards Rockwall & Rowlett", slug="mobile-billboards-rockwall-rowlett", parent=None, data=city(ROCKWALL),
                     seo=("Billboard Advertising Rockwall, Rowlett & Royse City | MOD Media",
                          "Mobile billboard trucks based in Rockwall, TX. Local LED truck campaigns in Rockwall, Rowlett, Royse City, Fate and Heath.",
                          "mobile billboard Rockwall TX")),
    "houston": dict(title="Mobile Billboards Houston", slug="mobile-billboards-houston", parent=None, data=city(HOUSTON),
                    seo=("Houston Billboard Truck Rental & Advertising | MOD Media",
                         "Rent a mobile LED billboard truck in Houston: the Galleria, Downtown, the Energy Corridor, NRG Park and Daikin Park. No minimum length.",
                         "billboard truck rental Houston")),
    "austin": dict(title="Mobile Billboards Austin", slug="mobile-billboards-austin", parent=None, data=city(AUSTIN),
                   seo=("Mobile Billboard Advertising Austin, TX | MOD Media",
                        "LED billboard trucks in Austin for SXSW, ACL, the F1 weekend and UT game days. Daily, weekly or monthly campaigns.",
                        "mobile billboard Austin")),
    "sanantonio": dict(title="Mobile Billboards San Antonio", slug="mobile-billboards-san-antonio", parent=None, data=city(SANANTONIO),
                       seo=("San Antonio Billboard Advertising on LED Trucks | MOD Media",
                            "Billboard advertising in San Antonio on LED trucks: the River Walk, the Pearl, the Alamodome and Spurs game nights. No minimum length.",
                            "billboard advertising San Antonio")),
    "ourwork": dict(title="Our Work", slug="our-work", parent=None, data=OUR_WORK,
                    seo=("LED Truck Advertising Examples | MOD Media",
                         "Real MOD Media LED truck campaigns: KHAITE in New York, game nights in Arlington, Jackson Hewitt and more. See our mobile billboard work.",
                         "LED truck advertising examples")),
    "about": dict(title="About", slug="about", parent=None, data=ABOUT,
                  seo=("About MOD Media | Mobile LED Billboard Trucks, Texas",
                       "MOD Media is a family-owned mobile LED billboard truck company in Rockwall, Texas, established in 2022. Campaigns across DFW, Texas and nationwide.",
                       "MOD Media Dallas")),
    "getpricing": dict(title="Get Pricing", slug="get-pricing", parent=None, data=GET_PRICING,
                       seo=("Mobile Billboard Truck Quote | MOD Media",
                            "Request pricing for a mobile LED billboard truck campaign in Dallas–Fort Worth, Texas or nationwide. Tell us your dates and areas for an exact quote.",
                            "mobile billboard truck rental")),
    "thankyou": dict(title="Thank You", slug="thank-you", parent=None, data=THANK_YOU, robots=["noindex", "follow"],
                     seo=("Thank You | MOD Media", "Thanks for your request. MOD Media will be in touch with your campaign plan and pricing.", "")),
    "faq": dict(title="FAQ", slug="faq", parent=None, data=FAQ_PAGE,
                seo=("Mobile Billboard Truck FAQ | MOD Media",
                     "Answers about mobile billboard trucks: cost, screens, hours, your ad, where the truck drives, permits and impressions reports.",
                     "mobile billboard questions")),
    "blog": dict(title="Blog", slug="blog", parent=None, data=BLOG,
                 seo=("Mobile Billboard Advertising Blog | MOD Media",
                      "Tips and guides on mobile billboard and LED truck advertising: planning campaigns, designing ads and getting results in Dallas–Fort Worth.",
                      "mobile billboard advertising")),
    "privacy": dict(title="Privacy Policy", slug="privacy-policy", parent=None, data=PRIVACY,
                    seo=("Privacy Policy | MOD Media", "How MOD Media collects, uses and protects the information you share through this website.", "")),
    "terms": dict(title="Terms of Use", slug="terms", parent=None, data=TERMS,
                  seo=("Terms of Use | MOD Media", "The terms that apply when you use the MOD Media website.", "")),
}
from templates import fix_spacing
for p in PAGES.values(): fix_spacing(p["data"]); mark(p["data"])
json.dump(PAGES, open('pages_built.json', 'w'))
for k, p in PAGES.items():
    words = len(" ".join(str(x) for x in [json.dumps(p["data"])]).split())
    print(k, len(json.dumps(p["data"])) // 1024, 'KB')
