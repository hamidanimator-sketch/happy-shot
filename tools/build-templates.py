#!/usr/bin/env python3
"""
Happy Shot — Elementor Free template generator.

Builds genuine Elementor-importable JSON ("version": "0.4") for every page and
for the reusable section library, in Persian (fa) and English (en), plus the
pages manifest used by the WordPress bootstrap script and a readable copy deck.

Only widgets that ship with Elementor FREE are used:
heading, text-editor, button, image, icon-box, icon-list, spacer, divider,
shortcode. No Pro widgets, no dynamic tags, no theme builder, no containers.

Usage:  python3 build-templates.py <repo-root>
"""

import hashlib
import json
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
TPL_DIR = os.path.join(ROOT, "wordpress", "elementor-templates")
CONTENT_DIR = os.path.join(ROOT, "wordpress", "content")

FOREST, BOTANICAL, SAGE, IVORY = "#123D2D", "#557B54", "#DCE7D2", "#F7F6EE"
INK, GOLD, MUTED, WHITE = "#18392D", "#C6A45C", "#5D6F62", "#FFFFFF"
ASSET = "/wp-content/uploads/happy-shot/"

# ------------------------------------------------------------------ flavors
FLAVORS = [
    dict(slug="apple", en="Apple", fa="سیب", cat="fruit", accent="#8FA84E", tint="#EEF3E2",
         img="flavor-apple.jpg",
         desc_en="Crisp orchard apple, fermented slowly into a bright, dry sparkle. A green-apple lift on the first sip and a soft botanical finish.",
         desc_fa="سیب باغی با طعمی روشن و خشک؛ تخمیر آرام، گاز طبیعی و پایانی گیاهی و ملایم.",
         ing_en="Pressed orchard apples are fermented over a small botanical base, so the fruit keeps its acidity instead of being sweetened.",
         ing_fa="سیب باغی فشرده‌شده روی پایه‌ای گیاهی تخمیر می‌شود تا اسیدیتی میوه حفظ شود، نه اینکه با شکر پوشانده شود."),
    dict(slug="grape", en="Grape", fa="انگور", cat="fruit", accent="#6E4E7C", tint="#F0E9F2",
         img="flavor-grape.jpg",
         desc_en="Dark grape character with a wine-like depth, softened by fine natural carbonation and a dry, clean close.",
         desc_fa="انگور تیره با عمقی شبیه به طعم شراب، اما بدون الکل؛ حباب‌های طبیعی ریز و پایانی خشک و تمیز.",
         ing_en="Whole dark grapes give colour, tannin and depth. Fermentation does the rest — no alcohol is produced or added.",
         ing_fa="انگور تیره‌ی کامل رنگ، تانن و عمق می‌دهد؛ بقیه‌ی کار را تخمیر انجام می‌دهد. الکل نه تولید می‌شود و نه افزوده."),
    dict(slug="barberry", en="Barberry", fa="زرشک", cat="fruit", accent="#B33A3A", tint="#F7E6E3",
         img="flavor-barberry.jpg",
         desc_en="Tart Persian barberry, vivid and jewel-like, with a clean sour edge that keeps the palate awake.",
         desc_fa="زرشک ایرانی با ترشی روشن و رنگی یاقوتی؛ پایانی تمیز و بیدارکننده.",
         ing_en="Iranian barberries bring a sharp, mineral acidity that fermentation rounds out without flattening it.",
         ing_fa="زرشک ایرانی اسیدیتی تیز و معدنی می‌آورد؛ تخمیر آن را گرد می‌کند بی‌آنکه صافی‌اش را بگیرد."),
    dict(slug="date", en="Date", fa="خرما", cat="fruit", accent="#8A5A2B", tint="#F5EBE0",
         img="flavor-date.jpg",
         desc_en="The caramel roundness of Persian dates, fermented into a mellow, softly sparkling drink — with no added sugar.",
         desc_fa="شیرینی طبیعی خرمای ایرانی، تخمیرشده به طعمی ملایم و کاراملی؛ بدون شکر افزوده.",
         ing_en="Dates carry their own sugar, so nothing is added: fermentation turns that sweetness into a soft, rounded sparkle.",
         ing_fa="خرما شکر خود را همراه دارد و شکر افزوده‌ای لازم نیست؛ تخمیر همان شیرینی را به حبابی نرم و گرد تبدیل می‌کند."),
    dict(slug="lemon-ginger", en="Lemon &amp; Ginger", fa="لیمو و زنجبیل", cat="fruit", accent="#C9A227", tint="#FBF3DC",
         img="flavor-lemon-ginger.jpg",
         desc_en="Sunlit lemon with a warm ginger bite — dry, precise and the most refreshing of the collection.",
         desc_fa="لیموی آفتابی با گرمای زنجبیل؛ خشک، دقیق و با طراوت‌ترین طعم مجموعه.",
         ing_en="Fresh lemon peel and ginger root are steeped before fermentation, so the warmth arrives late and stays long.",
         ing_fa="پوست لیموی تازه و ریشه‌ی زنجبیل پیش از تخمیر دم می‌شوند؛ گرمای زنجبیل دیر می‌رسد و طولانی می‌ماند."),
    dict(slug="mint", en="Mint", fa="نعنا", cat="botanical", accent="#4E8B5E", tint="#E9F3E8",
         img="flavor-mint.jpg",
         desc_en="Cold-pressed mint character — clean, green and cooling, with a long fresh finish.",
         desc_fa="نعنای خنک و سبز؛ تمیز، گیاهی و با پایانی طولانی و خنک‌کننده.",
         ing_en="Spearmint is used rather than peppermint: softer, greener and gentler with the fermentation.",
         ing_fa="به‌جای نعنای فلفلی از نعنای سبز استفاده می‌شود؛ ملایم‌تر، سبزتر و سازگارتر با تخمیر."),
    dict(slug="rosemary", en="Rosemary", fa="رزماری", cat="botanical", accent="#4E7A5A", tint="#EAF0E9",
         img="flavor-rosemary.jpg",
         desc_en="Resinous rosemary needles over a pale, dry base — savoury, aromatic and quietly unusual.",
         desc_fa="رزماری معطر بر پایه‌ای روشن و خشک؛ طعمی گیاهی، خوش‌عطر و آرام متفاوت.",
         ing_en="A short infusion of rosemary keeps the resinous note bright instead of bitter.",
         ing_fa="دم‌کردن کوتاه رزماری رایحه‌ی صمغی آن را روشن نگه می‌دارد و تلخی را کنار می‌زند."),
    dict(slug="tarragon", en="Tarragon", fa="ترخون", cat="botanical", accent="#6E8B3D", tint="#EEF2E1",
         img="flavor-tarragon.jpg",
         desc_en="Anise-like tarragon leaves give a soft liquorice whisper to a delicate, dry sparkle.",
         desc_fa="ترخون با رایحه‌ای شبیه بادیان، زمزمه‌ای ملایم از شیرین‌بیان در حبابی لطیف و خشک.",
         ing_en="Tarragon is added late in the process so its delicate anise note survives the fermentation.",
         ing_fa="ترخون در پایان فرایند افزوده می‌شود تا رایحه‌ی لطیف بادیانش از تخمیر جان سالم به در ببرد."),
    dict(slug="coffee", en="Coffee", fa="قهوه", cat="caffeinated", accent="#6B4A35", tint="#F1E7E0",
         img="flavor-coffee.jpg",
         desc_en="Cold-brewed coffee fermented into a deep, dry sparkle — an unexpected way to end a meal.",
         desc_fa="قهوه‌ی دم‌سرد تخمیرشده با حبابی تیره و خشک؛ پایانی غیرمنتظره برای یک وعده غذایی.",
         ing_en="Coarse-ground coffee is cold-brewed for twelve hours, then fermented — bitter edges become depth.",
         ing_fa="قهوه‌ی آسیاب‌شده‌ی درشت دوازده ساعت دم‌سرد و سپس تخمیر می‌شود؛ تلخی به عمق تبدیل می‌شود."),
]

CAT = {"fruit": ("Fruit", "میوه‌ای"), "botanical": ("Botanical", "گیاهی"),
       "caffeinated": ("Caffeinated", "کافئین‌دار")}
FLAVOR_BY_SLUG = {f["slug"]: f for f in FLAVORS}

# Slugs per language. Polylang + WordPress resolve pages by path, so the two
# languages must not share a slug; the Persian site gets native Persian URLs.
PAGE_SLUGS = {
    "home": {"fa": "خانه", "en": "home"},
    "products": {"fa": "محصولات", "en": "products"},
    "our-story": {"fa": "داستان-ما", "en": "our-story"},
    "about-us": {"fa": "درباره-ما", "en": "about-us"},
    "contact": {"fa": "تماس-با-ما", "en": "contact"},
    "distributor-partnership": {"fa": "همکاری-در-پخش", "en": "distributor-partnership"},
}
for _flavor in FLAVORS:
    PAGE_SLUGS["product-" + _flavor["slug"]] = {"fa": _flavor["fa"], "en": _flavor["slug"]}

# --------------------------------------------------------------------- copy
COPY = {}

COPY["en"] = dict(
    hero=dict(eyebrow="Natural Goodness",
              h1="Natural Fermentation.<br>Pure Refreshment.",
              text="Discover a new generation of refreshing beverages crafted with fruit, botanical ingredients and the natural art of fermentation.",
              cta1="Explore Our Flavors", cta2="Become a Distributor",
              trust=["No added sugar", "Natural carbonation", "250 ml glass bottle"]),
    flavors=dict(eyebrow="The Collection", h2="Discover Your Flavor",
                 sub="A distinctive collection of natural flavors.", card_cta="Discover Product"),
    philosophy=dict(eyebrow="Our Philosophy", h2="Better Ingredients.<br>A Different Refreshment.",
                    p1="Happy Shot combines the natural character of fruit and botanical ingredients with the distinctive experience of fermentation.",
                    p2="Our approach brings together traditional fermentation principles and modern beverage innovation to create a refreshing and memorable drinking experience.",
                    cta="Our Story"),
    why=dict(eyebrow="What Makes It Different", h2="Why Happy Shot?",
             items=[("fas fa-seedling", "Natural Fermentation",
                     "The sparkle comes from fermentation itself, never from injected gas."),
                    ("fas fa-cube", "No Added Sugar",
                     "Sweetness arrives from fruit and time, not from the sugar bowl."),
                    ("fas fa-lemon", "Fruit &amp; Botanical Ingredients",
                     "Real fruit and real botanicals, chosen for flavour first."),
                    ("fas fa-tint", "Distinctive Refreshment",
                     "Drier and more layered than a conventional soft drink.")]),
    story=dict(eyebrow="Our Story", h2="Tradition Meets Innovation.",
               p1="Fermentation is the oldest way of preserving fruit and giving it character — a method that has lived in Iranian kitchens for centuries.",
               p2="Happy Shot pairs that logic with modern beverage making: real fruit, aromatic botanicals and enough time.",
               p3="The result is a drink with fine natural bubbles, a dry finish and a flavour that stays with you.",
               cta="Read Our Story"),
    distributor=dict(eyebrow="Partnership", h2="A New Opportunity in the Beverage Market.",
                     text="Happy Shot is developing a distinctive beverage brand for modern consumers and professional business partners seeking innovative, refreshing and health-oriented beverage products.",
                     cta="Become Our Distribution Partner", form_title="Business inquiry",
                     form_note="Tell us about your company and we will get back to you."),
    stats=dict(eyebrow="By the Numbers", h2="Happy Shot Today",
               items=[("9", "Product Flavors"), ("—", "Markets"), ("—", "Distribution Partners"),
                      ("—", "Years of Experience")],
               note="Placeholder figures — replace with confirmed numbers in Elementor."),
    cta=dict(h2="Refreshing Moments.<br>Naturally Different.",
             text="Discover the distinctive world of Happy Shot.", button="Explore Our Products"),
    products=dict(eyebrow="The Collection", h1="Nine Flavors.<br>One Approach.",
                  intro="Every Happy Shot flavour starts the same way: real fruit or botanicals, a slow natural fermentation and no added sugar. What changes is the character."),
    product=dict(characteristics_title="At a glance",
                 chars=["250 ml glass bottle", "Fermented carbonated beverage", "No added sugar", "No alcohol"],
                 spec=[("250 ml", "Bottle size"), ("Fermented", "Natural carbonation"),
                       ("0 g", "Added sugar"), ("0.0%", "Alcohol")],
                 ingredient_title="The Ingredient", ferm_title="How natural fermentation works",
                 ferm_p1="Fruit and botanicals meet water and a starter culture. Over days the natural sugars are slowly converted and carbon dioxide forms inside the bottle.",
                 ferm_p2="Nothing is injected and nothing is rushed. The bubbles you taste are the visible part of that process.",
                 cta_title="Interested in this flavor?",
                 cta_text="We work with importers, distributors and retail partners in Iran and abroad.",
                 cta_button="Business Inquiry", back="All flavors"),
    about=dict(eyebrow="About Us", h1="Karman Ardeshir Kousha",
               intro="The company behind Happy Shot: a beverage producer built around natural ingredients, fermentation and a long view of the Iranian drinks market.",
               s1_title="The company",
               s1_p1="Karman Ardeshir Kousha produces and develops the Happy Shot range. The company was built around a simple observation: the Iranian market is ready for a soft drink that tastes of something real.",
               s1_p2="We keep production close, work with a small number of suppliers we know, and let the product — not the packaging — carry the brand.",
               s2_title="Our philosophy",
               s2_p1="A shorter ingredient list is harder to make and easier to trust. We choose fruit and botanicals for flavour and let fermentation do the work that additives usually do.",
               s3_title="Production and fermentation",
               s3_p1="Happy Shot is produced in small batches. Fermentation is temperature-controlled and monitored, so each batch keeps the same character from one month to the next.",
               s3_p2="Carbonation is a by-product of that process, which is why the bubbles are finer and softer than in a force-carbonated drink.",
               s4_title="Innovation and quality",
               s4_items=[("fas fa-flask", "Product development",
                          "New flavours are developed in small trials before they reach production."),
                         ("fas fa-check", "Batch consistency",
                          "Every batch is checked for taste, aroma and carbonation before release."),
                         ("fas fa-globe", "Market vision",
                          "Built for the Iranian market first, with export partnerships in mind.")],
               s5_title="Where we are going",
               s5_p1="Happy Shot is at the beginning of its story. Our focus is on building a brand distributors can grow with: consistent product, clear positioning and honest communication.",
               cta="Talk to us"),
    storypage=dict(eyebrow="Our Story", h1="Fermentation,<br>Before It Was a Trend.",
                   intro="Long before carbonated drinks existed, Iranian kitchens were already fermenting fruit, herbs and vinegar into flavours that lasted through the year.",
                   b1_title="The heritage",
                   b1_p1="Fermentation was a way of keeping the summer: sour, sweet, aromatic and alive. It relied on time, temperature and the ingredients themselves.",
                   b2_title="The ingredients",
                   b2_p1="We stayed with that idea. Fruit is chosen for acidity and aroma, botanicals for their scent, and nothing is added to make the drink sweeter than it needs to be.",
                   b3_title="The innovation",
                   b3_p1="What is new is the control. Modern fermentation lets us hold a flavour steady, bottle it safely and send it across the country without losing its character.",
                   quote="A drink should taste of the thing it is made from.",
                   cta_title="Taste the result", cta_text="Nine flavors, one approach.",
                   cta_button="Explore Our Flavors"),
    contact=dict(eyebrow="Contact", h1="Let's Talk.",
                 intro="For distribution, wholesale, export or press inquiries, write to us — we answer every message.",
                 details_title="Direct contact",
                 details_note="Contact details stay hidden until they are filled in under Appearance → Customize → Happy Shot — Brand Details.",
                 general_title="General inquiry",
                 distributor_title="Distributor inquiry",
                 distributor_text="Planning to import or distribute Happy Shot? Use this form so we can review your market.",
                 social_title="Follow Happy Shot",
                 social_note="Social profiles are added under Appearance → Customize → Happy Shot — Brand Details."),
    distributorpage=dict(eyebrow="Partnership", h1="Become Our<br>Distribution Partner.",
                         intro="Happy Shot is looking for importers, distributors and retail partners who want to build a premium beverage brand with us.",
                         why_title="Why partner with Happy Shot",
                         why=[("fas fa-seedling", "A distinct product",
                               "Fermented, naturally carbonated and sugar-free — a shelf position of its own."),
                              ("fas fa-box", "A tight range",
                               "Nine flavours in one visual system, easy to merchandise and to explain."),
                              ("fas fa-handshake", "Direct support",
                               "Samples, brand assets and answers from the team that makes the product.")],
                         form_title="Tell us about your business",
                         form_text="Fill in the form and our team will reply with the next steps.",
                         process_title="How it works",
                         process=[("01", "Enquiry", "Send the form with your market and company details."),
                                  ("02", "Samples", "We arrange samples and a short product presentation."),
                                  ("03", "Agreement", "We agree on territory, volumes and terms."),
                                  ("04", "First order", "Production, documentation and delivery.")],
                         cta_title="Questions before you start?",
                         cta_text="Write to us and we will answer directly.", cta_button="Contact Us"),
    nav=dict(home="Home", products="Products", story="Our Story", about="About Us",
             contact="Contact", distributor="Become a Distributor"),
    footer=dict(brand_note="A premium fermented carbonated beverage made with fruit and botanical ingredients. 250 ml glass bottle. No added sugar. No alcohol.",
                products_title="Products", company_title="Company", contact_title="Contact",
                copyright="© 2026 Happy Shot — Karman Ardeshir Kousha. All rights reserved."),
    meta=dict(home="Happy Shot — natural fermentation, pure refreshment. Premium fermented carbonated drinks made with fruit and botanicals, no added sugar, 250 ml glass bottles.",
              products="Explore the nine Happy Shot flavors: fruit, botanical and caffeinated fermented drinks in 250 ml glass bottles. No added sugar, no alcohol.",
              about="Karman Ardeshir Kousha, the company behind Happy Shot: natural ingredients, controlled fermentation and a quality-first approach to beverages.",
              story="The story of Happy Shot: fermentation heritage, natural ingredients and modern beverage innovation.",
              contact="Contact Happy Shot for distribution, wholesale, export and press inquiries.",
              distributor="Become a Happy Shot distribution partner. Importers, distributors and retailers: request samples and terms."),
)

COPY["fa"] = dict(
    hero=dict(eyebrow="خوبیِ طبیعت",
              h1="تخمیر طبیعی.<br>طراوت متفاوت.",
              text="نسلی متفاوت از نوشیدنی‌های گازدار، تهیه‌شده از میوه‌ها و ترکیبات گیاهی با بهره‌گیری از فرایند طبیعی تخمیر.",
              cta1="مشاهده طعم‌ها", cta2="همکاری در پخش",
              trust=["بدون شکر افزوده", "گاز طبیعی تخمیر", "بطری شیشه‌ای ۲۵۰ میلی‌لیتر"]),
    flavors=dict(eyebrow="مجموعه طعم‌ها", h2="طعم خود را پیدا کنید",
                 sub="مجموعه‌ای متمایز از طعم‌های طبیعی.", card_cta="دیدن محصول"),
    philosophy=dict(eyebrow="فلسفه ما", h2="ترکیبات بهتر.<br>طراوتی متفاوت.",
                    p1="هپی‌شات شخصیت طبیعی میوه‌ها و ترکیبات گیاهی را با تجربه‌ی متمایز تخمیر در هم می‌آمیزد.",
                    p2="رویکرد ما اصول سنتی تخمیر را با نوآوری مدرن در نوشیدنی ترکیب می‌کند تا تجربه‌ای تازه و به‌یادماندنی بسازد.",
                    cta="داستان ما"),
    why=dict(eyebrow="چه چیزی متفاوت است", h2="چرا هپی‌شات؟",
             items=[("fas fa-seedling", "تخمیر طبیعی",
                     "گازِ نوشیدنی از خودِ فرایند تخمیر می‌آید، نه از تزریق صنعتی."),
                    ("fas fa-cube", "بدون شکر افزوده",
                     "شیرینی از میوه و زمان می‌آید، نه از شکر."),
                    ("fas fa-lemon", "میوه و ترکیبات گیاهی",
                     "میوه‌ی واقعی و گیاهان معطر، با اولویت طعم."),
                    ("fas fa-tint", "طراوتی متمایز",
                     "خشک‌تر و لایه‌لایه‌تر از نوشیدنی‌های گازدار معمول.")]),
    story=dict(eyebrow="داستان ما", h2="سنت در کنار نوآوری.",
               p1="تخمیر، قدیمی‌ترین راه نگه‌داشتن میوه و بخشیدن شخصیت به آن است؛ روشی که قرن‌ها در آشپزی ایرانی زنده مانده.",
               p2="هپی‌شات همین منطق را با دانش امروز نوشیدنی‌سازی همراه می‌کند: میوه‌ی واقعی، گیاهان معطر و زمانِ کافی.",
               p3="نتیجه، نوشیدنی‌ای است با حباب‌های ریز طبیعی، پایانی خشک و طعمی که در ذهن می‌ماند.",
               cta="داستان ما را بخوانید"),
    distributor=dict(eyebrow="همکاری", h2="فرصتی تازه در بازار نوشیدنی.",
                     text="هپی‌شات در حال ساختن برندی متمایز برای مصرف‌کننده‌ی امروز و شرکای تجاری حرفه‌ای است که به دنبال نوشیدنی‌های نوآورانه، با طراوت و سلامت‌محور هستند.",
                     cta="شریک پخش ما شوید", form_title="درخواست همکاری",
                     form_note="درباره‌ی شرکت خود بنویسید تا با شما تماس بگیریم."),
    stats=dict(eyebrow="در یک نگاه", h2="هپی‌شات امروز",
               items=[("۹", "طعم"), ("—", "بازار"), ("—", "شریک پخش"), ("—", "سال تجربه")],
               note="اعداد نمونه — پس از تأیید در المنتور جایگزین شود."),
    cta=dict(h2="لحظه‌های با طراوت.<br>به‌طور طبیعی متفاوت.",
             text="دنیای متمایز هپی‌شات را کشف کنید.", button="مشاهده محصولات"),
    products=dict(eyebrow="مجموعه طعم‌ها", h1="نه طعم.<br>یک رویکرد.",
                  intro="همه‌ی طعم‌های هپی‌شات از یک‌جا شروع می‌شوند: میوه یا گیاه واقعی، تخمیر آرام طبیعی و بدون شکر افزوده. آنچه تغییر می‌کند، شخصیت طعم است."),
    product=dict(characteristics_title="در یک نگاه",
                 chars=["بطری شیشه‌ای ۲۵۰ میلی‌لیتر", "نوشیدنی گازدار تخمیری", "بدون شکر افزوده", "بدون الکل"],
                 spec=[("۲۵۰ میلی‌لیتر", "حجم بطری"), ("تخمیری", "گاز طبیعی"),
                       ("۰ گرم", "شکر افزوده"), ("۰٪", "الکل")],
                 ingredient_title="ماده‌ی اصلی", ferm_title="تخمیر طبیعی چگونه کار می‌کند",
                 ferm_p1="میوه و گیاه با آب و مایه‌ی تخمیر همراه می‌شوند. در طول چند روز، قندهای طبیعی آرام‌آرام تبدیل می‌شوند و دی‌اکسید کربن درون بطری شکل می‌گیرد.",
                 ferm_p2="هیچ گازی تزریق نمی‌شود و هیچ مرحله‌ای شتاب نمی‌گیرد. حباب‌هایی که می‌چشید، بخش دیدنی همین فرایند است.",
                 cta_title="به این طعم علاقه‌مندید؟",
                 cta_text="ما با واردکنندگان، پخش‌کنندگان و فروشگاه‌های زنجیره‌ای در ایران و خارج از ایران همکاری می‌کنیم.",
                 cta_button="درخواست همکاری تجاری", back="همه‌ی طعم‌ها"),
    about=dict(eyebrow="درباره ما", h1="کارمان اردشیر کوشا",
               intro="شرکتی پشت برند هپی‌شات: تولیدکننده‌ای نوشیدنی با تمرکز بر ترکیبات طبیعی، تخمیر و نگاهی بلندمدت به بازار نوشیدنی ایران.",
               s1_title="شرکت",
               s1_p1="کارمان اردشیر کوشا مجموعه‌ی هپی‌شات را تولید و توسعه می‌دهد. این شرکت بر پایه‌ی یک مشاهده‌ی ساده شکل گرفت: بازار ایران آماده‌ی نوشیدنی گازداری است که طعم چیزی واقعی را داشته باشد.",
               s1_p2="تولید را نزدیک خود نگه می‌داریم، با شمار محدودی تأمین‌کننده‌ی شناخته‌شده کار می‌کنیم و می‌گذاریم محصول — نه بسته‌بندی — برند را معرفی کند.",
               s2_title="فلسفه ما",
               s2_p1="فهرست کوتاه‌تر ترکیبات، ساختنش سخت‌تر و اعتمادش آسان‌تر است. میوه و گیاه را برای طعم انتخاب می‌کنیم و می‌گذاریم تخمیر کاری را انجام دهد که معمولاً افزودنی‌ها انجام می‌دهند.",
               s3_title="تولید و تخمیر",
               s3_p1="هپی‌شات در دسته‌های کوچک تولید می‌شود. تخمیر با کنترل دما و پایش انجام می‌شود تا شخصیت هر دسته از ماهی به ماه دیگر یکسان بماند.",
               s3_p2="گاز نوشیدنی محصول جانبی همین فرایند است؛ به همین دلیل حباب‌ها ریزتر و نرم‌تر از نوشیدنی‌های گازدار تزریقی هستند.",
               s4_title="نوآوری و کیفیت",
               s4_items=[("fas fa-flask", "توسعه‌ی محصول",
                          "طعم‌های تازه پیش از تولید، در دسته‌های آزمایشی ساخته می‌شوند."),
                         ("fas fa-check", "یکنواختی دسته‌ها",
                          "هر دسته پیش از عرضه از نظر طعم، رایحه و گاز بررسی می‌شود."),
                         ("fas fa-globe", "چشم‌انداز بازار",
                          "نخست برای بازار ایران و با نگاه به همکاری‌های صادراتی.")],
               s5_title="به کجا می‌رویم",
               s5_p1="هپی‌شات در آغاز راه است. تمرکز ما ساختن برندی است که پخش‌کننده بتواند با آن رشد کند: محصول یکدست، جایگاه روشن و ارتباط صادقانه.",
               cta="با ما صحبت کنید"),
    storypage=dict(eyebrow="داستان ما", h1="تخمیر،<br>پیش از آنکه مد شود.",
                   intro="مدت‌ها پیش از آنکه نوشیدنی‌های گازدار به وجود بیایند، آشپزی ایرانی میوه، گیاه و سرکه را تخمیر می‌کرد تا طعمی برای تمام سال بسازد.",
                   b1_title="میراث",
                   b1_p1="تخمیر راهی برای نگه‌داشتن تابستان بود: ترش، شیرین، معطر و زنده. کاری که به زمان، دما و خودِ مواد تکیه داشت.",
                   b2_title="مواد اولیه",
                   b2_p1="ما به همان ایده وفادار ماندیم. میوه برای اسیدیتی و رایحه انتخاب می‌شود، گیاه برای عطرش، و چیزی افزوده نمی‌شود تا نوشیدنی شیرین‌تر از آنچه باید باشد شود.",
                   b3_title="نوآوری",
                   b3_p1="آنچه تازه است، کنترل است. تخمیر مدرن به ما اجازه می‌دهد طعمی را ثابت نگه داریم، آن را سالم بطری کنیم و بدون از دست دادن شخصیتش به سراسر کشور بفرستیم.",
                   quote="نوشیدنی باید طعم چیزی را بدهد که از آن ساخته شده است.",
                   cta_title="نتیجه را بچشید", cta_text="نه طعم، یک رویکرد.",
                   cta_button="مشاهده طعم‌ها"),
    contact=dict(eyebrow="تماس", h1="با ما صحبت کنید.",
                 intro="برای همکاری در پخش، فروش عمده، صادرات یا رسانه برای ما بنویسید؛ به همه‌ی پیام‌ها پاسخ می‌دهیم.",
                 details_title="تماس مستقیم",
                 details_note="اطلاعات تماس تا زمانی که در نمایش ← سفارشی‌سازی ← هپی‌شات — اطلاعات برند وارد نشود، نمایش داده نمی‌شود.",
                 general_title="درخواست عمومی",
                 distributor_title="درخواست همکاری در پخش",
                 distributor_text="قصد واردات یا پخش هپی‌شات را دارید؟ این فرم را پر کنید تا بازار شما را بررسی کنیم.",
                 social_title="هپی‌شات را دنبال کنید",
                 social_note="شبکه‌های اجتماعی در نمایش ← سفارشی‌سازی ← هپی‌شات — اطلاعات برند افزوده می‌شوند."),
    distributorpage=dict(eyebrow="همکاری", h1="شریک پخش<br>ما شوید.",
                         intro="هپی‌شات به دنبال واردکنندگان، پخش‌کنندگان و فروشگاه‌هایی است که می‌خواهند برند نوشیدنی پرمیوم را با ما بسازند.",
                         why_title="چرا با هپی‌شات همکاری کنیم",
                         why=[("fas fa-seedling", "محصولی متمایز",
                               "تخمیری، گازدار طبیعی و بدون شکر — جایگاهی مستقل روی قفسه."),
                              ("fas fa-box", "مجموعه‌ای محدود",
                               "نه طعم با یک نظام بصری یکسان؛ چیدمان و توضیحش آسان."),
                              ("fas fa-handshake", "پشتیبانی مستقیم",
                               "نمونه، دارایی‌های برند و پاسخ از تیم تولیدکننده.")],
                         form_title="درباره‌ی کسب‌وکار خود بگویید",
                         form_text="فرم را پر کنید تا تیم ما مراحل بعدی را ارسال کند.",
                         process_title="چطور پیش می‌رود",
                         process=[("۰۱", "درخواست", "فرم را با اطلاعات بازار و شرکت خود ارسال کنید."),
                                  ("۰۲", "نمونه", "نمونه و معرفی کوتاه محصول را هماهنگ می‌کنیم."),
                                  ("۰۳", "توافق", "درباره‌ی منطقه، حجم و شرایط توافق می‌کنیم."),
                                  ("۰۴", "اولین سفارش", "تولید، مدارک و تحویل.")],
                         cta_title="پیش از شروع سؤالی دارید؟",
                         cta_text="برای ما بنویسید تا مستقیم پاسخ دهیم.", cta_button="تماس با ما"),
    nav=dict(home="خانه", products="محصولات", story="داستان ما", about="درباره ما",
             contact="تماس با ما", distributor="همکاری در پخش"),
    footer=dict(brand_note="نوشیدنی گازدار تخمیری پرمیوم، تهیه‌شده از میوه و ترکیبات گیاهی. بطری شیشه‌ای ۲۵۰ میلی‌لیتر. بدون شکر افزوده. بدون الکل.",
                products_title="محصولات", company_title="شرکت", contact_title="تماس",
                copyright="© ۲۰۲۶ هپی‌شات — کارمان اردشیر کوشا. تمام حقوق محفوظ است."),
    meta=dict(home="هپی‌شات — تخمیر طبیعی، طراوت متفاوت. نوشیدنی گازدار تخمیری پرمیوم با میوه و ترکیبات گیاهی، بدون شکر افزوده، بطری شیشه‌ای ۲۵۰ میلی‌لیتر.",
              products="نه طعم هپی‌شات را ببینید: طعم‌های میوه‌ای، گیاهی و کافئین‌دار در بطری شیشه‌ای ۲۵۰ میلی‌لیتر. بدون شکر افزوده، بدون الکل.",
              about="کارمان اردشیر کوشا، شرکت پشت برند هپی‌شات: ترکیبات طبیعی، تخمیر کنترل‌شده و رویکردی کیفیت‌محور در تولید نوشیدنی.",
              story="داستان هپی‌شات: میراث تخمیر، مواد اولیه‌ی طبیعی و نوآوری مدرن در نوشیدنی.",
              contact="تماس با هپی‌شات برای همکاری در پخش، فروش عمده، صادرات و ارتباط با رسانه.",
              distributor="شریک پخش هپی‌شات شوید. واردکنندگان، پخش‌کنندگان و فروشگاه‌ها: درخواست نمونه و شرایط همکاری."),
)

# ------------------------------------------------------------------ helpers
_seq = [0]


def uid(seed=None):
    if seed is None:
        _seq[0] += 1
        seed = "hs-%d" % _seq[0]
    return hashlib.md5(seed.encode("utf-8")).hexdigest()[:7]


def fam(lang, serif=True):
    if lang == "fa":
        return "Vazirmatn"
    return "Playfair Display" if serif else "Jost"


def al(lang):
    return "right" if lang == "fa" else "left"


def px(v):
    return {"unit": "px", "size": v, "sizes": []}


def box(t, r, b, l, linked=False):
    return {"unit": "px", "top": str(t), "right": str(r), "bottom": str(b), "left": str(l),
            "isLinked": linked}


def typo(lang, size, serif=True, weight=None, lh=None, ls=None, transform=None,
         mobile=None, tablet=None, prefix="typography_"):
    s = {prefix + "typography": "custom",
         prefix + "font_family": fam(lang, serif),
         prefix + "font_size": px(size)}
    if weight:
        s[prefix + "font_weight"] = weight
    if lh:
        s[prefix + "line_height"] = {"unit": "em", "size": lh, "sizes": []}
    if ls is not None:
        s[prefix + "letter_spacing"] = px(ls)
    if transform:
        s[prefix + "text_transform"] = transform
    if tablet:
        s[prefix + "font_size_tablet"] = px(tablet)
    if mobile:
        s[prefix + "font_size_mobile"] = px(mobile)
    return s


def widget(kind, settings, seed=None, css=None):
    if css:
        settings["_css_classes"] = css
    return {"id": uid(seed), "elType": "widget", "widgetType": kind,
            "settings": settings, "elements": []}


def heading(text, lang, size=44, color=INK, tag="h2", serif=True, weight=None,
            lh=None, ls=None, align=None, css=None, mobile=None, tablet=None,
            transform=None, seed=None):
    if lang == "fa":
        weight = weight or "600"
        lh = lh or 1.55
        ls = 0
    else:
        weight = weight or ("400" if serif else "500")
        lh = lh or (1.1 if serif else 1.4)
    s = {"title": text, "header_size": tag, "align": align or al(lang), "title_color": color}
    s.update(typo(lang, size, serif, weight, lh, ls, transform, mobile, tablet))
    return widget("heading", s, seed, css)


def para(html, lang, size=17, color=MUTED, align=None, css=None, lh=None,
         mobile=None, weight=None, seed=None):
    if lang == "fa":
        lh = lh or 2.0
        weight = weight or "400"
    else:
        lh = lh or 1.8
    s = {"editor": "<p>%s</p>" % html, "text_color": color}
    if align:
        s["align"] = align
    s.update(typo(lang, size, False, weight, lh, 0 if lang == "fa" else None, None, mobile))
    return widget("text-editor", s, seed, css)


def button(text, url, lang, ghost=False, align=None, size=12, css=None, seed=None):
    if lang == "fa":
        size = 14
        letterspacing = 0
        transform = "none"
        weight = "500"
    else:
        letterspacing = 1.9
        transform = "uppercase"
        weight = "500"
    s = {
        "text": text,
        "link": {"url": url, "is_external": "", "nofollow": "", "custom_attributes": ""},
        "align": align or al(lang),
        "size": "md",
        "border_border": "solid",
        "border_width": box(1, 1, 1, 1),
        "border_radius": box(999, 999, 999, 999),
        "text_padding": box(17 if lang != "fa" else 15, 34 if lang != "fa" else 32,
                            17 if lang != "fa" else 15, 34 if lang != "fa" else 32),
    }
    if ghost:
        s.update({"background_color": "rgba(0,0,0,0)", "button_text_color": FOREST,
                  "border_color": "rgba(24,57,45,0.42)",
                  "button_background_hover_color": FOREST, "hover_color": IVORY,
                  "hover_border_color": FOREST})
    else:
        s.update({"background_color": FOREST, "button_text_color": IVORY,
                  "border_color": FOREST, "button_background_hover_color": BOTANICAL,
                  "hover_color": IVORY, "hover_border_color": BOTANICAL})
    s.update(typo(lang, size, False, weight, 1.1, letterspacing, transform))
    return widget("button", s, seed, css)


def link_button(text, url, lang, seed=None):
    """Text-link style button used inside product cards."""
    s = {
        "text": text,
        "link": {"url": url, "is_external": "", "nofollow": "", "custom_attributes": ""},
        "align": al(lang),
        "background_color": "rgba(0,0,0,0)",
        "button_text_color": FOREST,
        "border_border": "solid",
        "border_width": box(0, 0, 1, 0),
        "border_color": "rgba(24,57,45,0.3)",
        "border_radius": box(0, 0, 0, 0),
        "text_padding": box(0, 0, 6, 0),
        "hover_color": BOTANICAL,
        "button_background_hover_color": "rgba(0,0,0,0)",
        "hover_border_color": BOTANICAL,
    }
    s.update(typo(lang, 11.5 if lang != "fa" else 13, False, "500", 1.2,
                  1.4 if lang != "fa" else 0,
                  "uppercase" if lang != "fa" else "none"))
    return widget("button", s, seed)


def image(file, css=None, width=100, radius=None, alt="", seed=None, full_height=False):
    s = {"image": {"url": ASSET + file, "id": "", "alt": alt, "source": "library"},
         "image_size": "full", "align": "center"}
    if width != 100:
        s["width"] = {"unit": "%", "size": width, "sizes": []}
    if radius:
        s["image_border_radius"] = box(radius, radius, radius, radius)
    if full_height:
        s["_element_height"] = "full"
    return widget("image", s, seed, css)


def icon_box(icon, title, desc, lang, css="hs-icon-box", seed=None):
    s = {"selected_icon": {"value": icon, "library": "fa-solid"},
         "title_text": title, "description_text": desc,
         "position": "top", "title_size": "h3",
         "primary_color": BOTANICAL, "title_color": INK, "description_color": MUTED,
         "icon_space": px(18), "title_bottom_space": px(10)}
    s.update(typo(lang, 20 if lang != "fa" else 18, True, "400" if lang != "fa" else "600",
                  1.25 if lang != "fa" else 1.6, prefix="title_typography_"))
    s.update(typo(lang, 14.5, False, "400", 1.8 if lang != "fa" else 2.0,
                  prefix="description_typography_"))
    return widget("icon-box", s, seed, css)


def icon_list(items, lang, color=INK, icon="fas fa-check", icon_color=GOLD, css=None,
              size=15, gap=12, inline=False, align=None, seed=None):
    s = {"icon_list": [{"text": t, "selected_icon": {"value": icon, "library": "fa-solid"},
                        "_id": uid()} for t in items],
         "icon_color": icon_color, "text_color": color,
         "space_between": px(gap), "icon_size": px(11)}
    if inline:
        s["view"] = "inline"
        if align:
            s["align"] = align
    s.update(typo(lang, size, False, "400", 1.5, prefix="text_typography_"))
    return widget("icon-list", s, seed, css)


def spacer(size=24, seed=None):
    return widget("spacer", {"space": px(size)}, seed)


def divider(lang, seed=None):
    return widget("divider", {"color": "rgba(198,164,92,0.65)", "weight": px(1),
                              "width": px(64), "align": al(lang),
                              "gap": px(18)}, seed, "hs-rule")


def shortcode(code, seed=None, css=None):
    return widget("shortcode", {"shortcode": code}, seed, css)


def column(widgets, size=50, bg=None, pad=None, radius=None, valign=None, css=None,
           inline_size=None, seed=None, pad_mobile=None):
    s = {"_column_size": size, "_inline_size": inline_size}
    if bg:
        s["background_background"] = "classic"
        s["background_color"] = bg
    if pad:
        s["padding"] = pad
    if pad_mobile:
        s["padding_mobile"] = pad_mobile
    if radius:
        s["border_radius"] = box(radius, radius, radius, radius)
    if valign:
        s["content_position"] = valign
    if css:
        s["_css_classes"] = css
    return {"id": uid(seed), "elType": "column", "settings": s, "elements": widgets,
            "isInner": False}


def inner_section(columns, css=None, seed=None, gap="default"):
    s = {"structure": "%d0" % len(columns), "gap": gap}
    if css:
        s["_css_classes"] = css
    return {"id": uid(seed), "elType": "section", "settings": s, "elements": columns,
            "isInner": True}


def section(columns, bg=None, pad=(110, 0, 110, 0), pad_mobile=(64, 0, 64, 0), css=None,
            gap="default", structure=None, bg_image=None, overlay=None, min_height=None,
            seed=None, content_width=None):
    s = {}
    if bg:
        s["background_background"] = "classic"
        s["background_color"] = bg
    if bg_image:
        s["background_background"] = "classic"
        s["background_image"] = {"url": ASSET + bg_image, "id": "", "source": "library"}
        s["background_size"] = "cover"
        s["background_position"] = "center center"
        s["background_repeat"] = "no-repeat"
        if overlay:
            s["background_overlay_background"] = "classic"
            s["background_overlay_color"] = overlay[0]
            s["background_overlay_opacity"] = {"unit": "px", "size": overlay[1], "sizes": []}
    s["padding"] = box(pad[0], pad[1], pad[2], pad[3])
    s["padding_mobile"] = box(pad_mobile[0], pad_mobile[1], pad_mobile[2], pad_mobile[3])
    if gap:
        s["gap"] = gap
    if min_height:
        s["min_height"] = {"unit": "vh", "size": min_height, "sizes": []}
    if content_width:
        s["content_width"] = {"unit": "px", "size": content_width, "sizes": []}
    if css:
        s["_css_classes"] = css
    if structure:
        s["structure"] = structure
    else:
        s["structure"] = "%d0" % max(1, len(columns))
    return {"id": uid(seed), "elType": "section", "settings": s, "elements": columns,
            "isInner": False}


def actions(primary, secondary, lang, seed=None):
    """Two CTAs side by side (inner section, auto-width columns)."""
    cols = [
        column([button(primary[0], primary[1], lang, seed=seed + "-a")], size=50,
               inline_size=None, seed=seed + "-ca"),
        column([button(secondary[0], secondary[1], lang, ghost=True, seed=seed + "-b")],
               size=50, inline_size=None, seed=seed + "-cb"),
    ]
    return inner_section(cols, css="hs-actions", seed=seed + "-is")


def url(lang, key=""):
    """Root-relative URL of a page, in the language's own slug."""
    key = (key or "").strip("/")
    if key in ("", "home"):
        return "/%s/" % lang
    slugs = PAGE_SLUGS.get(key)
    if slugs is None:
        return "/%s/%s/" % (lang, key)
    if key.startswith("product-"):
        # Product pages live under the products overview page.
        return "/%s/%s/%s/" % (lang, PAGE_SLUGS["products"][lang], slugs[lang])
    return "/%s/%s/" % (lang, slugs[lang])


def product_url(lang, slug):
    return url(lang, "product-" + slug)


# ------------------------------------------------------------ shared blocks
def title_block(lang, eyebrow, h2, sub=None, align="center", css=None, seed=None):
    c = COPY[lang]
    out = [heading(eyebrow, lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                   serif=False, css="hs-eyebrow", transform="uppercase",
                   ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
           heading(h2, lang, 46, INK, tag="h2", align=align, mobile=30, tablet=38,
                   seed=seed + "-h")]
    if sub:
        out.append(para(sub, lang, 17, MUTED, align=align, seed=seed + "-sub"))
    return section([column(out, size=100, seed=seed + "-col")], bg=None,
                   pad=(0, 0, 46, 0), pad_mobile=(0, 0, 30, 0), seed=seed + "-sec", css=css)


def hero_section(lang, seed="hero"):
    c = COPY[lang]["hero"]
    text_col = [
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
        heading(c["h1"], lang, 62, INK, tag="h1", lh=1.06 if lang != "fa" else 1.45,
                mobile=33, tablet=46, seed=seed + "-h1"),
        para(c["text"], lang, 17.5, MUTED, seed=seed + "-p"),
        spacer(10, seed=seed + "-sp"),
        actions((c["cta1"], url(lang, "products")), (c["cta2"], url(lang, "distributor-partnership")),
                lang, seed=seed + "-cta"),
        spacer(30, seed=seed + "-sp2"),
        icon_list(c["trust"], lang, color=MUTED, size=14, gap=18, inline=True,
                  align=al(lang), seed=seed + "-trust"),
    ]
    return section(
        [column(text_col, size=52, seed=seed + "-c1", valign="center"),
         column([image("hero-bottle.jpg", css="hs-hero__bottle", radius=18,
                       alt="Happy Shot 250 ml glass bottle", seed=seed + "-img")],
                size=48, seed=seed + "-c2", valign="center")],
        bg=SAGE, pad=(70, 0, 80, 0), pad_mobile=(46, 0, 54, 0), css="hs-hero hs-reveal",
        gap="no", seed=seed + "-sec")


def flavor_card(lang, flavor, seed):
    c = COPY[lang]["flavors"]
    cat = CAT[flavor["cat"]][0 if lang == "en" else 1]
    name = flavor[lang]
    desc = flavor["desc_en"] if lang == "en" else flavor["desc_fa"]
    widgets = [
        heading(cat, lang, 10.5 if lang != "fa" else 12, flavor["accent"], tag="p",
                serif=False, transform="uppercase", ls=2.6 if lang != "fa" else 0,
                weight="500", seed=seed + "-cat"),
        image(flavor["img"], radius=14, alt="Happy Shot %s bottle" % flavor["en"],
              seed=seed + "-img"),
        spacer(6, seed=seed + "-sp"),
        heading(name, lang, 25, INK, tag="h3", css="hs-card__name", mobile=21,
                seed=seed + "-name"),
        para(desc, lang, 14.5, MUTED, seed=seed + "-desc"),
        spacer(6, seed=seed + "-sp2"),
        link_button(c["card_cta"], product_url(lang, flavor["slug"]), lang, seed=seed + "-btn"),
    ]
    return column(widgets, size=33, bg=flavor["tint"], pad=box(26, 26, 30, 26),
                  pad_mobile=box(18, 18, 22, 18), radius=22, valign="top",
                  css="hs-card hs-reveal", seed=seed + "-col")


def flavors_section(lang, seed="flavors", heading_block=True, only_cat=None):
    c = COPY[lang]["flavors"]
    secs = []
    if heading_block:
        secs.append(title_block(lang, c["eyebrow"], c["h2"], c["sub"], seed=seed + "-title"))
    rows = [FLAVORS[i:i + 3] for i in range(0, len(FLAVORS), 3)]
    for ri, row in enumerate(rows):
        cols = [flavor_card(lang, f, "%s-%d-%s" % (seed, ri, f["slug"])) for f in row]
        while len(cols) < 3:
            cols.append(column([], size=33, seed="%s-%d-empty%d" % (seed, ri, len(cols))))
        secs.append(section(cols, bg=None, pad=(0 if ri else 0, 0, 34, 0),
                            pad_mobile=(0, 0, 18, 0), seed="%s-row%d" % (seed, ri)))
    return secs


def philosophy_section(lang, seed="philosophy"):
    c = COPY[lang]["philosophy"]
    text_col = [
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
        heading(c["h2"], lang, 44, INK, tag="h2", mobile=29, tablet=36, seed=seed + "-h"),
        para(c["p1"], lang, 17, MUTED, seed=seed + "-p1"),
        para(c["p2"], lang, 17, MUTED, seed=seed + "-p2"),
        spacer(12, seed=seed + "-sp"),
        button(c["cta"], url(lang, "our-story"), lang, ghost=True, seed=seed + "-btn"),
    ]
    return section(
        [column([image("philosophy-lifestyle.jpg", radius=24,
                       alt="Happy Shot bottles with fresh fruit and botanicals", seed=seed + "-img")],
                size=50, seed=seed + "-c1", valign="center"),
         column(text_col, size=50, seed=seed + "-c2", valign="center",
                pad=box(0, 0, 0, 56), pad_mobile=box(0, 0, 0, 0))],
        bg=IVORY, pad=(110, 0, 110, 0), css="hs-reveal", gap="no", seed=seed + "-sec")


def why_section(lang, seed="why"):
    c = COPY[lang]["why"]
    cols = [column([icon_box(i, t, d, lang, seed="%s-%d" % (seed, n))], size=25,
                   seed="%s-c%d" % (seed, n)) for n, (i, t, d) in enumerate(c["items"])]
    return [title_block(lang, c["eyebrow"], c["h2"], seed=seed + "-title"),
            section(cols, bg=SAGE, pad=(78, 0, 86, 0), pad_mobile=(50, 0, 54, 0),
                    css="hs-reveal", seed=seed + "-sec")]


def story_section(lang, seed="story"):
    c = COPY[lang]["story"]
    text_col = [
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, "#B6CBAA", tag="p",
                serif=False, css="hs-eyebrow", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
        heading(c["h2"], lang, 44, IVORY, tag="h2", mobile=29, tablet=36, seed=seed + "-h"),
        para(c["p1"], lang, 16.5, "#C3D3BC", seed=seed + "-p1"),
        para(c["p2"], lang, 16.5, "#C3D3BC", seed=seed + "-p2"),
        para(c["p3"], lang, 16.5, "#C3D3BC", seed=seed + "-p3"),
        spacer(10, seed=seed + "-sp"),
        button(c["cta"], url(lang, "our-story"), lang, ghost=True, seed=seed + "-btn"),
    ]
    return section(
        [column(text_col, size=52, seed=seed + "-c1", valign="center"),
         column([image("story-editorial.jpg", radius=24,
                       alt="Happy Shot bottle in natural light with botanicals", seed=seed + "-img")],
                size=48, seed=seed + "-c2", valign="center")],
        bg=FOREST, pad=(96, 0, 96, 0), pad_mobile=(58, 0, 58, 0), gap="no",
        css="hs-dark hs-reveal", seed=seed + "-sec")


def distributor_section(lang, seed="distributor"):
    c = COPY[lang]["distributor"]
    text_col = [
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
        heading(c["h2"], lang, 40, INK, tag="h2", mobile=27, tablet=33, seed=seed + "-h"),
        para(c["text"], lang, 16.5, MUTED, seed=seed + "-p"),
        spacer(8, seed=seed + "-sp"),
        button(c["cta"], url(lang, "distributor-partnership"), lang, seed=seed + "-btn"),
    ]
    form_col = [
        heading(c["form_title"], lang, 22, INK, tag="h3", mobile=19, seed=seed + "-ft"),
        para(c["form_note"], lang, 14.5, MUTED, seed=seed + "-fn"),
        shortcode('[hs_form type="distributor"]', seed=seed + "-form"),
    ]
    return section(
        [column(text_col, size=48, seed=seed + "-c1", valign="center"),
         column(form_col, size=52, bg=WHITE, radius=20, pad=box(34, 34, 34, 34),
                pad_mobile=box(22, 22, 24, 22), seed=seed + "-c2", valign="center")],
        bg=IVORY, pad=(104, 0, 104, 0), pad_mobile=(58, 0, 58, 0), gap="extended",
        css="hs-reveal", seed=seed + "-sec")


def stats_section(lang, seed="stats"):
    c = COPY[lang]["stats"]
    cols = []
    for n, (value, label) in enumerate(c["items"]):
        cols.append(column([
            heading(value, lang, 58, GOLD, tag="p", css="hs-stat__value", mobile=38,
                    seed="%s-v%d" % (seed, n)),
            heading(label, lang, 11 if lang != "fa" else 13.5, "#B6CBAA", tag="p",
                    serif=False, css="hs-stat__label", transform="uppercase",
                    ls=2 if lang != "fa" else 0, seed="%s-l%d" % (seed, n)),
        ], size=25, seed="%s-c%d" % (seed, n)))
    return [section(
        [column([heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, "#B6CBAA", tag="p",
                         serif=False, css="hs-eyebrow", transform="uppercase",
                         ls=3.3 if lang != "fa" else 0, seed=seed + "-ey"),
                 heading(c["h2"], lang, 34, IVORY, tag="h2", mobile=25, seed=seed + "-h"),
                 spacer(20, seed=seed + "-sp")], size=100, seed=seed + "-intro")],
        bg=FOREST, pad=(72, 0, 20, 0), pad_mobile=(48, 0, 12, 0),
        css="hs-dark hs-reveal", seed=seed + "-sec0"),
        section(cols, bg=FOREST, pad=(20, 0, 30, 0), pad_mobile=(10, 0, 20, 0),
                css="hs-dark hs-reveal", seed=seed + "-sec1"),
        section([column([para(c["note"], lang, 12, "#8FA989", align=al(lang),
                              seed=seed + "-note")], size=100, seed=seed + "-notecol")],
                bg=FOREST, pad=(0, 0, 54, 0), pad_mobile=(0, 0, 34, 0),
                css="hs-dark", seed=seed + "-sec2")]


def cta_section(lang, seed="cta"):
    c = COPY[lang]["cta"]
    return section(
        [column([heading(c["h2"], lang, 46, IVORY, tag="h2", align="center", mobile=29,
                         tablet=36, seed=seed + "-h"),
                 para(c["text"], lang, 16.5, "#D8E2D2", align="center", seed=seed + "-p"),
                 spacer(10, seed=seed + "-sp"),
                 button(c["button"], url(lang, "products"), lang, align="center",
                        seed=seed + "-btn")], size=100, seed=seed + "-col")],
        bg_image="story-editorial.jpg", overlay=(FOREST, 0.62),
        pad=(110, 0, 110, 0), pad_mobile=(62, 0, 62, 0), css="hs-reveal", seed=seed + "-sec")


# ------------------------------------------------------------------- pages
def page_home(lang):
    secs = [hero_section(lang)]
    secs += flavors_section(lang)
    secs.append(philosophy_section(lang))
    secs += why_section(lang)
    secs.append(story_section(lang))
    secs.append(distributor_section(lang))
    secs += stats_section(lang)
    secs.append(cta_section(lang))
    return secs


def page_products(lang):
    c = COPY[lang]["products"]
    secs = [section([column([
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", align="center", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed="pl-ey"),
        heading(c["h1"], lang, 56, INK, tag="h1", align="center", mobile=31, tablet=42,
                seed="pl-h1"),
        para(c["intro"], lang, 17, MUTED, align="center", seed="pl-intro"),
    ], size=100, seed="pl-c")], bg=SAGE, pad=(80, 0, 80, 0), pad_mobile=(52, 0, 52, 0),
        seed="pl-sec")]
    for cat_key in ("fruit", "botanical", "caffeinated"):
        items = [f for f in FLAVORS if f["cat"] == cat_key]
        if not items:
            continue
        label = CAT[cat_key][0 if lang == "en" else 1]
        secs.append(section([column([
            heading(label, lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                    serif=False, css="hs-eyebrow", transform="uppercase",
                    ls=3.3 if lang != "fa" else 0, seed="pl-%s-ey" % cat_key),
        ], size=100, seed="pl-%s-t" % cat_key)], bg=None, pad=(64, 0, 26, 0),
            pad_mobile=(40, 0, 16, 0), seed="pl-%s-tsec" % cat_key))
        rows = [items[i:i + 3] for i in range(0, len(items), 3)]
        for ri, row in enumerate(rows):
            cols = [flavor_card(lang, f, "pl-%s-%d-%s" % (cat_key, ri, f["slug"])) for f in row]
            while len(cols) < 3:
                cols.append(column([], size=33, seed="pl-%s-%d-e%d" % (cat_key, ri, len(cols))))
            secs.append(section(cols, bg=None, pad=(0, 0, 34, 0), pad_mobile=(0, 0, 18, 0),
                                seed="pl-%s-%d" % (cat_key, ri)))
    secs.append(cta_section(lang, seed="pl-cta"))
    return secs


def page_product(lang, flavor):
    c = COPY[lang]["product"]
    cat = CAT[flavor["cat"]][0 if lang == "en" else 1]
    name = flavor[lang]
    desc = flavor["desc_en"] if lang == "en" else flavor["desc_fa"]
    ing = flavor["ing_en"] if lang == "en" else flavor["ing_fa"]

    hero = section([
        column([image(flavor["img"], radius=24, alt="Happy Shot %s bottle" % flavor["en"],
                      seed="pd-img")], size=44, seed="pd-c1", valign="center"),
        column([
            heading(cat, lang, 11 if lang != "fa" else 13, flavor["accent"], tag="p",
                    serif=False, css="hs-eyebrow", transform="uppercase",
                    ls=3.3 if lang != "fa" else 0, seed="pd-cat"),
            heading(name, lang, 54, INK, tag="h1", mobile=34, tablet=42, seed="pd-h1"),
            para(desc, lang, 17, MUTED, seed="pd-p"),
            spacer(8, seed="pd-sp"),
            heading(c["characteristics_title"], lang, 11 if lang != "fa" else 13, BOTANICAL,
                    tag="p", serif=False, transform="uppercase",
                    ls=3 if lang != "fa" else 0, weight="500", seed="pd-chart"),
            icon_list(c["chars"], lang, size=15, gap=12, seed="pd-chars"),
            spacer(18, seed="pd-sp2"),
            actions((c["cta_button"], url(lang, "distributor-partnership")),
                    (c["back"], url(lang, "products")), lang, seed="pd-cta"),
        ], size=56, seed="pd-c2", valign="center", pad=box(0, 0, 0, 48),
            pad_mobile=box(0, 0, 0, 0)),
    ], bg=flavor["tint"], pad=(76, 0, 76, 0), pad_mobile=(44, 0, 48, 0), gap="no",
        css="hs-reveal", seed="pd-hero")

    specs = section([column([
        heading(v, lang, 26, INK, tag="p", align="center", serif=True, mobile=20,
                seed="pd-sv%d" % n),
        heading(l, lang, 10.5 if lang != "fa" else 12.5, MUTED, tag="p", serif=False,
                align="center", transform="uppercase", ls=2 if lang != "fa" else 0,
                seed="pd-sl%d" % n),
    ], size=25, seed="pd-sc%d" % n) for n, (v, l) in enumerate(c["spec"])],
        bg=WHITE, pad=(44, 0, 44, 0), pad_mobile=(28, 0, 28, 0), seed="pd-specs")

    ingredient = section([
        column([
            heading(c["ingredient_title"], lang, 34, INK, tag="h2", mobile=25, seed="pd-ing-h"),
            para(ing, lang, 17, MUTED, seed="pd-ing-p"),
        ], size=52, seed="pd-ing-c1", valign="center"),
        column([image("philosophy-lifestyle.jpg", radius=20,
                      alt="Fresh ingredients for Happy Shot", seed="pd-ing-img")],
               size=48, seed="pd-ing-c2", valign="center"),
    ], bg=IVORY, pad=(96, 0, 96, 0), pad_mobile=(52, 0, 52, 0), gap="extended",
        css="hs-reveal", seed="pd-ing")

    ferm = section([
        column([
            heading(c["ferm_title"], lang, 34, IVORY, tag="h2", mobile=25, seed="pd-f-h"),
            para(c["ferm_p1"], lang, 16.5, "#C3D3BC", seed="pd-f-p1"),
            para(c["ferm_p2"], lang, 16.5, "#C3D3BC", seed="pd-f-p2"),
        ], size=56, seed="pd-f-c1", valign="center"),
        column([image("story-editorial.jpg", radius=20,
                      alt="Natural fermentation", seed="pd-f-img")],
               size=44, seed="pd-f-c2", valign="center"),
    ], bg=FOREST, pad=(88, 0, 88, 0), pad_mobile=(52, 0, 52, 0), gap="extended",
        css="hs-dark hs-reveal", seed="pd-ferm")

    cta = section([column([
        heading(c["cta_title"], lang, 38, INK, tag="h2", align="center", mobile=26,
                seed="pd-cta-h"),
        para(c["cta_text"], lang, 16.5, MUTED, align="center", seed="pd-cta-p"),
        spacer(8, seed="pd-cta-sp"),
        button(c["cta_button"], url(lang, "distributor-partnership"), lang, align="center",
               seed="pd-cta-btn"),
    ], size=100, seed="pd-cta-c")], bg=SAGE, pad=(80, 0, 80, 0), pad_mobile=(52, 0, 52, 0),
        seed="pd-cta-sec")

    return [hero, specs, ingredient, ferm, cta]


def page_about(lang):
    c = COPY[lang]["about"]
    hero = section([column([
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", align="center", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed="ab-ey"),
        heading(c["h1"], lang, 50, INK, tag="h1", align="center", mobile=30, tablet=40,
                seed="ab-h1"),
        para(c["intro"], lang, 17, MUTED, align="center", seed="ab-intro"),
    ], size=100, seed="ab-c")], bg=SAGE, pad=(84, 0, 84, 0), pad_mobile=(52, 0, 52, 0),
        seed="ab-hero")

    s1 = section([
        column([image("philosophy-lifestyle.jpg", radius=22,
                      alt="Happy Shot production", seed="ab-s1-img")],
               size=50, seed="ab-s1-c1", valign="center"),
        column([
            heading(c["s1_title"], lang, 36, INK, tag="h2", mobile=26, seed="ab-s1-h"),
            para(c["s1_p1"], lang, 16.5, MUTED, seed="ab-s1-p1"),
            para(c["s1_p2"], lang, 16.5, MUTED, seed="ab-s1-p2"),
        ], size=50, seed="ab-s1-c2", valign="center", pad=box(0, 0, 0, 52),
            pad_mobile=box(0, 0, 0, 0)),
    ], bg=IVORY, pad=(96, 0, 96, 0), pad_mobile=(52, 0, 52, 0), gap="no",
        css="hs-reveal", seed="ab-s1")

    s2 = section([column([
        heading(c["s2_title"], lang, 34, INK, tag="h2", align="center", mobile=25,
                seed="ab-s2-h"),
        para(c["s2_p1"], lang, 19 if lang == "en" else 17.5, MUTED, align="center",
             seed="ab-s2-p"),
    ], size=100, seed="ab-s2-c")], bg=SAGE, pad=(88, 0, 88, 0), pad_mobile=(54, 0, 54, 0),
        seed="ab-s2", content_width=880)

    s3 = section([
        column([
            heading(c["s3_title"], lang, 36, IVORY, tag="h2", mobile=26, seed="ab-s3-h"),
            para(c["s3_p1"], lang, 16.5, "#C3D3BC", seed="ab-s3-p1"),
            para(c["s3_p2"], lang, 16.5, "#C3D3BC", seed="ab-s3-p2"),
        ], size=52, seed="ab-s3-c1", valign="center"),
        column([image("story-editorial.jpg", radius=22,
                      alt="Controlled fermentation", seed="ab-s3-img")],
               size=48, seed="ab-s3-c2", valign="center"),
    ], bg=FOREST, pad=(88, 0, 88, 0), pad_mobile=(52, 0, 52, 0), gap="extended",
        css="hs-dark hs-reveal", seed="ab-s3")

    s4 = [title_block(lang, c["eyebrow"], c["s4_title"], seed="ab-s4-title"),
          section([column([icon_box(i, t, d, lang, seed="ab-s4-%d" % n)], size=33,
                          seed="ab-s4-c%d" % n)
                   for n, (i, t, d) in enumerate(c["s4_items"])],
                  bg=IVORY, pad=(20, 0, 20, 0), pad_mobile=(10, 0, 10, 0), seed="ab-s4")]

    s5 = section([column([
        heading(c["s5_title"], lang, 34, INK, tag="h2", align="center", mobile=25,
                seed="ab-s5-h"),
        para(c["s5_p1"], lang, 17, MUTED, align="center", seed="ab-s5-p"),
        spacer(10, seed="ab-s5-sp"),
        button(c["cta"], url(lang, "contact"), lang, align="center", seed="ab-s5-btn"),
    ], size=100, seed="ab-s5-c")], bg=SAGE, pad=(88, 0, 88, 0), pad_mobile=(54, 0, 54, 0),
        seed="ab-s5")

    return [hero, s1, s2, s3] + s4 + [s5]


def page_story(lang):
    c = COPY[lang]["storypage"]
    hero = section([column([
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, "#B6CBAA", tag="p",
                serif=False, css="hs-eyebrow", align="center", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed="st-ey"),
        heading(c["h1"], lang, 56, IVORY, tag="h1", align="center", mobile=31, tablet=42,
                seed="st-h1"),
        para(c["intro"], lang, 17, "#D8E2D2", align="center", seed="st-intro"),
    ], size=100, seed="st-c")], bg_image="story-editorial.jpg", overlay=(FOREST, 0.7),
        pad=(130, 0, 130, 0), pad_mobile=(78, 0, 78, 0), css="hs-dark", seed="st-hero")

    b1 = section([
        column([image("philosophy-lifestyle.jpg", radius=22, alt="Fermentation heritage",
                      seed="st-b1-img")], size=50, seed="st-b1-c1", valign="center"),
        column([heading(c["b1_title"], lang, 34, INK, tag="h2", mobile=25, seed="st-b1-h"),
                para(c["b1_p1"], lang, 16.5, MUTED, seed="st-b1-p")],
               size=50, seed="st-b1-c2", valign="center", pad=box(0, 0, 0, 52),
               pad_mobile=box(0, 0, 0, 0)),
    ], bg=IVORY, pad=(96, 0, 96, 0), pad_mobile=(52, 0, 52, 0), gap="no",
        css="hs-reveal", seed="st-b1")

    b2 = section([
        column([heading(c["b2_title"], lang, 34, INK, tag="h2", mobile=25, seed="st-b2-h"),
                para(c["b2_p1"], lang, 16.5, MUTED, seed="st-b2-p")],
               size=50, seed="st-b2-c1", valign="center", pad=box(0, 52, 0, 0),
               pad_mobile=box(0, 0, 0, 0)),
        column([image("flavor-apple.jpg", radius=22, alt="Natural ingredients",
                      seed="st-b2-img")], size=50, seed="st-b2-c2", valign="center"),
    ], bg=IVORY, pad=(20, 0, 96, 0), pad_mobile=(10, 0, 52, 0), gap="no",
        css="hs-reveal", seed="st-b2")

    b3 = section([
        column([image("hero-bottle.jpg", radius=22, alt="Happy Shot bottle",
                      seed="st-b3-img")], size=50, seed="st-b3-c1", valign="center"),
        column([heading(c["b3_title"], lang, 34, INK, tag="h2", mobile=25, seed="st-b3-h"),
                para(c["b3_p1"], lang, 16.5, MUTED, seed="st-b3-p")],
               size=50, seed="st-b3-c2", valign="center", pad=box(0, 0, 0, 52),
               pad_mobile=box(0, 0, 0, 0)),
    ], bg=IVORY, pad=(0, 0, 96, 0), pad_mobile=(0, 0, 52, 0), gap="no",
        css="hs-reveal", seed="st-b3")

    quote = section([column([
        heading('&ldquo;%s&rdquo;' % c["quote"], lang, 30, IVORY, tag="p", align="center",
                serif=True, lh=1.35, mobile=22, seed="st-q"),
    ], size=100, seed="st-q-c")], bg=FOREST, pad=(92, 0, 92, 0), pad_mobile=(58, 0, 58, 0),
        css="hs-dark hs-reveal", seed="st-quote", content_width=900)

    cta = section([column([
        heading(c["cta_title"], lang, 38, INK, tag="h2", align="center", mobile=26,
                seed="st-cta-h"),
        para(c["cta_text"], lang, 16.5, MUTED, align="center", seed="st-cta-p"),
        spacer(8, seed="st-cta-sp"),
        button(c["cta_button"], url(lang, "products"), lang, align="center", seed="st-cta-btn"),
    ], size=100, seed="st-cta-c")], bg=SAGE, pad=(80, 0, 80, 0), pad_mobile=(52, 0, 52, 0),
        seed="st-cta")

    return [hero, b1, b2, b3, quote, cta]


def page_contact(lang):
    c = COPY[lang]["contact"]
    hero = section([column([
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, BOTANICAL, tag="p",
                serif=False, css="hs-eyebrow", align="center", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed="ct-ey"),
        heading(c["h1"], lang, 50, INK, tag="h1", align="center", mobile=30, seed="ct-h1"),
        para(c["intro"], lang, 17, MUTED, align="center", seed="ct-intro"),
    ], size=100, seed="ct-c")], bg=SAGE, pad=(84, 0, 84, 0), pad_mobile=(52, 0, 52, 0),
        seed="ct-hero")

    main = section([
        column([
            heading(c["details_title"], lang, 26, INK, tag="h2", mobile=21, seed="ct-dt"),
            shortcode("[hs_contact_details]", seed="ct-details"),
            spacer(16, seed="ct-sp"),
            heading(c["social_title"], lang, 26, INK, tag="h2", mobile=21, seed="ct-st"),
            shortcode("[hs_social_links]", seed="ct-social"),
            spacer(14, seed="ct-sp2"),
            para(c["details_note"], lang, 12.5, "#8A9A8E", seed="ct-note"),
        ], size=40, seed="ct-c1", valign="top"),
        column([
            heading(c["general_title"], lang, 26, INK, tag="h2", mobile=21, seed="ct-gt"),
            shortcode('[hs_form type="contact"]', seed="ct-form"),
        ], size=60, bg=WHITE, radius=20, pad=box(32, 32, 32, 32),
            pad_mobile=box(22, 22, 24, 22), seed="ct-c2", valign="top"),
    ], bg=IVORY, pad=(90, 0, 70, 0), pad_mobile=(52, 0, 40, 0), gap="extended",
        css="hs-reveal", seed="ct-main")

    dist = section([column([
        heading(c["distributor_title"], lang, 34, IVORY, tag="h2", mobile=25, seed="ct-dh"),
        para(c["distributor_text"], lang, 16.5, "#C3D3BC", seed="ct-dp"),
        shortcode('[hs_form type="distributor"]', seed="ct-dform", css="hs-form-dark"),
    ], size=100, seed="ct-dc")], bg=FOREST, pad=(88, 0, 88, 0), pad_mobile=(54, 0, 54, 0),
        css="hs-dark hs-reveal", seed="ct-dist", content_width=860)

    return [hero, main, dist]


def page_distributor(lang):
    c = COPY[lang]["distributorpage"]
    hero = section([column([
        heading(c["eyebrow"], lang, 11 if lang != "fa" else 13, "#B6CBAA", tag="p",
                serif=False, css="hs-eyebrow", align="center", transform="uppercase",
                ls=3.3 if lang != "fa" else 0, seed="dp-ey"),
        heading(c["h1"], lang, 54, IVORY, tag="h1", align="center", mobile=31, tablet=42,
                seed="dp-h1"),
        para(c["intro"], lang, 17, "#D8E2D2", align="center", seed="dp-intro"),
    ], size=100, seed="dp-c")], bg=FOREST, pad=(104, 0, 104, 0), pad_mobile=(64, 0, 64, 0),
        css="hs-dark", seed="dp-hero")

    why = [title_block(lang, c["eyebrow"], c["why_title"], seed="dp-why-title"),
           section([column([icon_box(i, t, d, lang, seed="dp-why-%d" % n)], size=33,
                           seed="dp-why-c%d" % n)
                    for n, (i, t, d) in enumerate(c["why"])],
                   bg=IVORY, pad=(10, 0, 30, 0), pad_mobile=(6, 0, 18, 0), seed="dp-why")]

    form = section([
        column([
            heading(c["form_title"], lang, 36, INK, tag="h2", mobile=26, seed="dp-fh"),
            para(c["form_text"], lang, 16.5, MUTED, seed="dp-fp"),
        ], size=44, seed="dp-fc1", valign="center"),
        column([shortcode('[hs_form type="distributor"]', seed="dp-form")], size=56, bg=WHITE,
               radius=20, pad=box(32, 32, 32, 32), pad_mobile=box(22, 22, 24, 22),
               seed="dp-fc2", valign="center"),
    ], bg=IVORY, pad=(40, 0, 96, 0), pad_mobile=(24, 0, 52, 0), gap="extended",
        css="hs-reveal", seed="dp-form-sec")

    process = section([column([
        heading(c["process_title"], lang, 34, IVORY, tag="h2", align="center", mobile=25,
                seed="dp-ph"),
        spacer(24, seed="dp-psp"),
        inner_section([column([
            heading(num, lang, 30, GOLD, tag="p", align="center", serif=True, mobile=22,
                    seed="dp-pn%d" % n),
            heading(title, lang, 19, IVORY, tag="h3", align="center", mobile=16,
                    seed="dp-pt%d" % n),
            para(text, lang, 14.5, "#C3D3BC", align="center", seed="dp-pd%d" % n),
        ], size=25, seed="dp-pc%d" % n) for n, (num, title, text) in enumerate(c["process"])],
            css="hs-process", seed="dp-pis", gap="extended"),
    ], size=100, seed="dp-pcol")], bg=FOREST, pad=(88, 0, 88, 0), pad_mobile=(54, 0, 54, 0),
        css="hs-dark hs-reveal", seed="dp-process")

    cta = section([column([
        heading(c["cta_title"], lang, 34, INK, tag="h2", align="center", mobile=25,
                seed="dp-ctah"),
        para(c["cta_text"], lang, 16.5, MUTED, align="center", seed="dp-ctap"),
        spacer(8, seed="dp-ctasp"),
        button(c["cta_button"], url(lang, "contact"), lang, align="center", seed="dp-ctabtn"),
    ], size=100, seed="dp-ctac")], bg=SAGE, pad=(80, 0, 80, 0), pad_mobile=(52, 0, 52, 0),
        seed="dp-cta")

    return [hero] + why + [form, process, cta]


# ------------------------------------------------------------- page manifest
PAGES = [
    dict(key="home", tpl="home", front=True, order=1, nav="home",
         title=dict(en="Home", fa="خانه"), meta="home"),
    dict(key="products", tpl="products", order=2, nav="products",
         title=dict(en="Products", fa="محصولات"), meta="products"),
    dict(key="our-story", tpl="story", order=3, nav="story",
         title=dict(en="Our Story", fa="داستان ما"), meta="story"),
    dict(key="about-us", tpl="about", order=4, nav="about",
         title=dict(en="About Us", fa="درباره ما"), meta="about"),
    dict(key="contact", tpl="contact", order=5, nav="contact",
         title=dict(en="Contact Us", fa="تماس با ما"), meta="contact"),
    dict(key="distributor-partnership", tpl="distributor",
         order=6, nav="distributor", nav_cta=True,
         title=dict(en="Distributor Partnership", fa="همکاری در پخش"), meta="distributor"),
]
for f in FLAVORS:
    PAGES.append(dict(key="product-" + f["slug"], tpl="product",
                      order=10 + FLAVORS.index(f), parent="products", product=f["slug"],
                      title={"en": f["en"].replace("&amp;", "&"), "fa": f["fa"]},
                      meta_en="Happy Shot %s — a fermented, naturally carbonated drink in a 250 ml glass bottle. No added sugar, no alcohol." % f["en"].replace("&amp;", "&"),
                      meta_fa="هپی‌شات %s — نوشیدنی تخمیری و گازدار طبیعی در بطری شیشه‌ای ۲۵۰ میلی‌لیتر. بدون شکر افزوده، بدون الکل." % f["fa"]))

for _page in PAGES:
    _page["slug"] = PAGE_SLUGS[_page["key"]]


def build_page(tpl, lang):
    if tpl == "home":
        return page_home(lang)
    if tpl == "products":
        return page_products(lang)
    if tpl == "about":
        return page_about(lang)
    if tpl == "story":
        return page_story(lang)
    if tpl == "contact":
        return page_contact(lang)
    if tpl == "distributor":
        return page_distributor(lang)
    raise ValueError(tpl)


def dump(name, content, title):
    payload = {"content": content, "page_settings": [], "version": "0.4", "title": title}
    path = os.path.join(TPL_DIR, name)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return name


def main():
    os.makedirs(TPL_DIR, exist_ok=True)
    os.makedirs(CONTENT_DIR, exist_ok=True)
    written = []

    # 1. full pages, both languages
    manifest = {"site": {"name": "HAPPY SHOT", "company": "Karman Ardeshir Kousha"},
                "languages": [
                    {"slug": "fa", "name": "فارسی", "locale": "fa_IR", "rtl": True, "default": True},
                    {"slug": "en", "name": "English", "locale": "en_US", "rtl": False, "default": False},
                ],
                "pages": []}

    for lang in ("fa", "en"):
        for p in PAGES:
            if p["tpl"] == "product":
                flavor = FLAVOR_BY_SLUG[p["product"]]
                content = page_product(lang, flavor)
            else:
                content = build_page(p["tpl"], lang)
            name = "page-%s-%s.json" % (p["key"], lang)
            written.append(dump(name, content, "%s — %s" % (p["title"][lang], COPY[lang]["nav"].get(p.get("nav") or "", ""))))

    # 2. reusable section library, both languages
    sections = {
        "hero": lambda l: [hero_section(l, seed="lib-hero-" + l)],
        "flavors": lambda l: flavors_section(l, seed="lib-flavors-" + l),
        "philosophy": lambda l: [philosophy_section(l, seed="lib-phil-" + l)],
        "why": lambda l: why_section(l, seed="lib-why-" + l),
        "story": lambda l: [story_section(l, seed="lib-story-" + l)],
        "distributor": lambda l: [distributor_section(l, seed="lib-dist-" + l)],
        "stats": lambda l: stats_section(l, seed="lib-stats-" + l),
        "cta": lambda l: [cta_section(l, seed="lib-cta-" + l)],
        "product-card": lambda l: [section([flavor_card(l, FLAVORS[0], "lib-card-" + l)],
                                           bg=None, pad=(0, 0, 0, 0), seed="lib-card-sec-" + l)],
    }
    for key, fn in sections.items():
        for lang in ("fa", "en"):
            name = "section-%s-%s.json" % (key, lang)
            written.append(dump(name, fn(lang), "Section: %s (%s)" % (key, lang)))

    # 3. manifest consumed by the WordPress bootstrap
    for p in PAGES:
        entry = {"key": p["key"], "order": p["order"], "front": p.get("front", False),
                 "parent": p.get("parent"), "nav": p.get("nav"),
                 "nav_cta": p.get("nav_cta", False),
                 "slug": {l: p["slug"][l] for l in ("fa", "en")},
                 "title": p["title"],
                 "template": {l: "page-%s-%s.json" % (p["key"], l) for l in ("fa", "en")},
                 "meta": {}}
        if p["tpl"] == "product":
            entry["meta"] = {"en": p["meta_en"], "fa": p["meta_fa"]}
            entry["product"] = p["product"]
        else:
            entry["meta"] = {l: COPY[l]["meta"][p["meta"]] for l in ("fa", "en")}
        manifest["pages"].append(entry)

    manifest["nav"] = {l: COPY[l]["nav"] for l in ("fa", "en")}
    manifest["footer"] = {l: COPY[l]["footer"] for l in ("fa", "en")}
    with open(os.path.join(CONTENT_DIR, "pages.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    # 4. readable copy deck for the client / migration package
    COPYKEYS = {
        "home": ["hero", "flavors", "philosophy", "why", "story", "distributor", "stats", "cta"],
        "products": ["products"],
        "about": ["about"],
        "story": ["storypage"],
        "contact": ["contact"],
        "distributor": ["distributorpage"],
    }
    for lang in ("fa", "en"):
        c = COPY[lang]
        lines = ["# Happy Shot — %s copy deck" % ("Persian (fa)" if lang == "fa" else "English (en)"),
                 "",
                 "This file mirrors the text that lives inside the Elementor pages. Edit the pages",
                 "in Elementor; this deck is here so the copy can be reviewed and translated.",
                 ""]
        for p in PAGES:
            lines.append("## %s  ·  `/%s/%s%s`" % (p["title"][lang], lang, p["slug"],
                                                  "/" if p["tpl"] != "home" else ""))
            lines.append("")
            if p["tpl"] == "product":
                f = FLAVOR_BY_SLUG[p["product"]]
                lines += ["**%s**" % f[lang], "",
                          f["desc_en"] if lang == "en" else f["desc_fa"], "",
                          "Ingredient: " + (f["ing_en"] if lang == "en" else f["ing_fa"]), ""]
            else:
                for ck in COPYKEYS[p["tpl"]]:
                    for k, v in c[ck].items():
                        if isinstance(v, str):
                            lines.append("- **%s:** %s" % (k, v.replace("<br>", " ")))
                        elif isinstance(v, list):
                            for item in v:
                                if isinstance(item, (list, tuple)):
                                    lines.append("- **%s:** %s" % (k, " / ".join(str(x) for x in item)))
                                else:
                                    lines.append("- **%s:** %s" % (k, item))
                lines.append("")
            lines += ["Meta description: %s" % (p.get("meta_en") if lang == "en" else p.get("meta_fa")) if p["tpl"] == "product" else "Meta description: %s" % c["meta"][p["meta"]], ""]
        with open(os.path.join(CONTENT_DIR, "copy-%s.md" % lang), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))

    print("wrote %d template files" % len(written))
    print("\n".join(sorted(written)))


if __name__ == "__main__":
    main()
