import os, json, html
DOMAIN = "https://navekmg-collab.github.io"
NAME = "אקסטרה פאן"
NAVE, OHAD = "972524216936", "972546092267"

PRODUCTS = {
 "birthday-ninja": ("יום הולדת נינג'ה ופארקור", "🥷", "הפעלת יום הולדת נינג'ה ופארקור",
  "הפעלת נינג'ה ופארקור ליום הולדת: מסלולי מכשולים, שיווי משקל, קפיצות ובאזר סיום. מתאים לגילאי 3 ועד נוער.",
  ["אתגרילי (גילאי 3-6): מסלולי שיווי משקל, קורות עץ, מנהרות זחילה וטיפוס בטוח.",
   "מאנקי פרו פארקור (כיתות א'-ו'): ארגזי פארקור, צינורות, וולטים וגלגולי בטיחות.",
   "פארקור אקסטרים (נוער ובוגרים): משטח AirTrack מתנפח לסלטות ומופע ראווה.",
   "מגה נינג'ה ווריור: סולמות קופים, טבעות, שעון עצר אלקטרוני ובאזר סיום."]),
 "water-tag": ("ווטאר טאג ליום הולדת", "🔫", "הפעלת ווטאר טאג",
  "ווטאר טאג ליום הולדת: קרב מים עם אפודים ורובי לחץ לגילאי 6 ומעלה. הפעלה מצננת לקיץ.",
  ["אפודי מים ייחודיים עם מד קיבולת שקוף ורובי לחץ.", "זירת קרב רטובה עם משחקי קבוצות ותרחישים.", "גילאי 6 ומעלה. מומלץ להביא בגדים להחלפה ומגבות."]),
 "archery-tag": ("חץ וקשת טאג", "🏹", "הפעלת חץ וקשת טאג",
  "חץ וקשת טאג ליום הולדת ואירועים: קשתות, חיצי ספוג בטיחותיים ומסכות מגן. גילאי 8 ומעלה.",
  ["קשתות מיוחדות וחיצים עם ראשי ספוג בטיחותיים.", "מסכות מגן מלאות ועמדות מסתור מתנפחות.", "גילאי 8 ומעלה."]),
 "gel-ball": ("ג'לי בול ליום הולדת", "⚡", "הפעלת ג'לי בול",
  "ג'לי בול ליום הולדת: רובים חשמליים עם כדורי ג'ל מים רכים, בלי כאב ובלי לכלוך. גילאי 7 ומעלה.",
  ["רובים חשמליים שיורים כדורי ג'ל מים רכים ומתמוססים.", "ללא כאב וללא לכלוך.", "גילאי 7 ומעלה."]),
 "laser-tag": ("לייזר טאג", "🎯", "הפעלת לייזר טאג",
  "לייזר טאג ליום הולדת ואירועי חברה: כוונות לייזר, אפודי חישה ותרחישי כיבוש דגל. גילאי 7 ומעלה.",
  ["כוונות לייזר ואפודי חישה אלקטרוניים.", "תרחישי כיבוש דגל, ביום או בחושך.", "גילאי 7 ומעלה."]),
 "inflatables": ("השכרת מתנפחים", "🏰", "השכרת מתנפחים",
  "השכרת מתנפחים לימי הולדת ואירועים: מתנפח קרקס, ספארי משולב עם מגלשה ועוד. כולל רשתות בטיחות.",
  ["מתנפח קרקס (גילאי 3-10): מתחם קפיצה מרווח עם רשתות בטיחות היקפיות.", "מתנפח ספארי משולב (גילאי 4-12): קפיצה, מכשולים ומגלשה.", "מתנפחי מים לקיץ: שאלו אותנו על הזמינות."]),
}
TAG={"birthday-ninja":"מסלולי מכשולים, טיפוס וקפיצות. כל ילד יוצא גיבור.","water-tag":"אפודים, רובי מים וקרב אחד גדול. מומלץ להביא בגד להחלפה.","archery-tag":"קשתות, חיצי ספוג ומחסות. דיוק, אסטרטגיה והרבה צחוק.","gel-ball":"כדורי ג'ל רכים, בלי כאב ובלי לכלוך. הלהיט של השנה.","laser-tag":"כוונות, אפודי חישה וכיבוש דגל. כמו משחק מחשב, רק אמיתי.","inflatables":"קרקס, ספארי ומגלשות. הילדים קופצים וההורים נושמים."}
H1={"birthday-ninja":"יום הולדת נינג'ה: הילדים הופכים לגיבורים","water-tag":"ווטאר טאג ליום הולדת: קרב מים שכולם יוצאים ממנו מחייכים","archery-tag":"חץ וקשת טאג: קרב חיצים שלא שוכחים","gel-ball":"ג'לי בול ליום הולדת: המון אקשן, אפס כאב","laser-tag":"לייזר טאג: כיבוש דגל כמו במשחק מחשב","inflatables":"השכרת מתנפחים: הילדים קופצים, ההורים נושמים"}
AREAS = {
 "emek-hefer": ("עמק חפר", "הפעלות ליום הולדת ואירועים במושבים, בקיבוצים וביישובי עמק חפר: גינה פרטית, מתחם קהילתי או מגרש משחקים."),
 "netanya": ("נתניה", "הפעלות ליום הולדת בנתניה: בגינות, בפארקים, באולמות ובחצרות בתי ספר. מגיעים אליכם עם כל הציוד."),
 "hadera": ("חדרה", "יום הולדת והפעלות בחדרה והסביבה: פארקים, גינות ציבוריות, חצרות ומתחמי אירועים."),
 "sharon": ("השרון", "הפעלות ליום הולדת ואירועים בישובי השרון: כפר יונה, כפר סבא, הוד השרון, רעננה ועוד."),
 "center": ("המרכז", "ימי הולדת והפעלות לילדים באזור המרכז. שלחו לנו את הכתובת ונחזור עם הצעה."),
}
FAQ = [
 ("איך מזמינים יום הולדת?", "שולחים הודעה בוואטסאפ או ממלאים את הטופס הקצר באתר: תאריך, גיל החוגג/ת, מספר ילדים ואזור. נחזור אליכם עם הצעה."),
 ("איזה גילאים מתאימים להפעלות?", "נינג'ה ותנועה מגיל 3. ווטאר טאג מגיל 6, לייזר טאג וג'לי בול מגיל 7, חץ וקשת טאג מגיל 8."),
 ("כמה ילדים אפשר להזמין?", "הפעלנו כבר ימי הולדת עם כמעט 60 ילדים. ספרו לנו את מספר המשתתפים ונתאים את ההפעלה."),
 ("אתם מגיעים אלינו?", "כן. אנחנו פועלים בעמק חפר, נתניה, חדרה, השרון והמרכז, ומגיעים עם כל הציוד."),
 ("מה צריך להכין לפני האירוע?", "מקום בטוח לפעילות, חניה קרובה לפריקת הציוד, ואישור מהגורם האחראי אם האירוע בפארק או בשטח ציבורי."),
 ("מה קורה אם יורד גשם?", "בשטח פתוח, הלקוח דואג למקום חלופי המתאים למזג האוויר."),
 ("מה מדיניות הביטולים?", "ביטול עד 7 ימים לפני האירוע בתשלום של 50% מהעסקה. פחות מ-7 ימים: תשלום מלא. פירוט מלא בתקנון."),
]
TERMS = [
 "על הלקוח לקבל אישור מגורמי צד ג' שאפשר לקיים אירוע במקום שסוכם בין המפעיל למזמין.",
 "הלקוח מתבקש לדאוג לחניה קרובה ככל האפשר לאזור האירוע, כדי להקל על פריקת הציוד.",
 "ביטול עסקה אפשרי עד 7 ימים ממועד האירוע בתשלום של 50% מסך העסקה. פחות מ-7 ימים: תשלום מלא.",
 "במקרה של מלחמה או מגפה שבהם אי אפשר לקיים את ההפעלה לפי הנחיות הרשויות, הלקוח לא יחויב בדמי ביטול והאירוע יידחה בהתאם לזמינות שני הצדדים.",
 "אם מזג האוויר אינו מאפשר פעילות בשטח פתוח, הלקוח דואג למקום חלופי.",
 "הלקוח מתחייב לדאוג למקום פעילות בטוח.",
 "הלקוח מתחייב להישמע להוראות המפעיל, מתוך ניסיונו, כדי שהאירוע יעבור בלי הפרעות.",
 "בהפעלות בפארקים וגנים ציבוריים, הלקוח דואג למקום שבו מותר לנגן מוזיקה. המפעיל אינו אחראי לדו״ח שיינתן.",
 "במקרה של הגבלות התקהלות, האחריות לאכיפת ההנחיות על מזמין האירוע.",
]
REVIEWS = [
 ("הגר שחק מנשה","חגגנו יום הולדת 8 והזמנו כמעט 60 ילדים. נוה ואוהד הגיעו שעה לפני, פרסו את כל המתחם, שילבו את כל הילדים והיו שם במאה אחוז. הילדים נהנו מחוויה לכל החיים."),
 ("דיקלה לימן","הצוות הגיע שעה לפני, פרס הכל והיה מוכן הרבה לפני הזמן. הם הפעילו את הילדים בסבלנות ורגישות ולא היה רגע דל. כולם היו מרוצים."),
 ("ליטל למבז","כבר שנה שנייה שאנחנו עושים יום הולדת לתאומים שלנו איתם. הפעילות מגוונת ומהנה לילדים, והגישה סבלנית ומקצועית. ההורים מרוצים עם ראש שקט."),
 ("סיון בן משה","חגגנו לילד שלי יום הולדת 7 והיה מושלם. ההורים לא הפסיקו להחמיא על ההפעלה האנרגטית והיחס החם."),
]
NAV = [("/","בית"),("/birthday-ninja/","נינג'ה"),("/water-tag/","ווטאר טאג"),("/inflatables/","מתנפחים"),("/prices/","מחירים"),("/faq/","שאלות")]

TK="".join(f"<span>{w}</span>" for w in ["נינג'ה","פארקור","ווטאר טאג","ג'לי בול","חץ וקשת","לייזר טאג","מתנפחים","ימי הולדת"])
def e(s): return html.escape(s, quote=True)
def wa(num, text): 
    from urllib.parse import quote
    return f"https://wa.me/{num}?text={quote(text)}"

def schema_business():
    return {"@context":"https://schema.org","@type":"EntertainmentBusiness","name":NAME,"url":DOMAIN,
     "telephone":["+972524216936","+972546092267"],
     "description":"ימי הולדת, הפעלות לילדים, נינג'ה, פארקור, משחקי טאג והשכרת מתנפחים.",
     "areaServed":[{"@type":"AdministrativeArea","name":a[0]} for a in AREAS.values()],"priceRange":"₪₪"}

def form():
    areas = "".join(f"<option>{a[0]}</option>" for a in AREAS.values()) + "<option>אחר</option>"
    return f'''<section class="band" id="contact"><div class="wrap narrow"><h2>נבדוק אם התאריך שלכם פנוי</h2>
<p>ארבעה פרטים, הודעת וואטסאפ אחת, ואנחנו חוזרים אליכם עם הצעה.</p>
<form id="lead" class="lead"><label>תאריך<input type="date" name="d" required></label>
<label>גיל החוגג/ת<input type="number" name="a" min="1" max="99" inputmode="numeric" required></label>
<label>כמה ילדים בערך<input type="number" name="k" min="1" inputmode="numeric"></label>
<label>אזור<select name="r">{areas}</select></label>
<label class="full">שם<input type="text" name="n" required></label>
<button class="btn" type="submit">שלחו וקבלו הצעה</button></form>
<p class="alt">או התקשרו: <a href="tel:0524216936">נוה 052-4216936</a> · <a href="tel:0546092267">אוהד 054-6092267</a></p></div></section>'''

def page(path, title, desc, h1, body, extra_schema=None, lead=True):
    url = DOMAIN + path
    schemas = [schema_business()] + (extra_schema or [])
    sj = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{t}</a>' for u,t in NAV)
    prod = "".join(f'<li><a href="/{k}/">{v[0]}</a></li>' for k,v in PRODUCTS.items())
    ar = "".join(f'<li><a href="/{k}/">ימי הולדת ב{v[0]}</a></li>' for k,v in AREAS.items())
    out = f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{sj}</head><body>
<header class="top"><div class="wrap bar"><a class="brand" href="/"><i>⚡</i><span>{NAME}<small>אירועים, ימי הולדת & חוויות</small></span></a><nav aria-label="ראשי">{nav}</nav><a class="hcta" href="#contact">בדיקת תאריך</a></div></header>
<main><section class="hero"><div class="scene" aria-hidden="true"><div class="cube"><b>🥷</b><b>🔫</b><b>🏹</b><b>🏰</b><b>🎯</b><b>🎂</b></div></div><div class="wrap"><span class="badge">ימי הולדת והפעלות לילדים</span><h1>{h1}</h1>{body[0]}</div></section><div class="ticker" aria-hidden="true"><div class="track">{TK}{TK}</div></div>{body[1]}</main>
{form() if lead else ""}
<footer><div class="wrap cols"><div><strong>{NAME}</strong><p>ימי הולדת, הפעלות לילדים ואירועים בעמק חפר, נתניה, חדרה, השרון והמרכז.</p>
<p><a href="tel:0524216936">נוה 052-4216936</a><br><a href="tel:0546092267">אוהד 054-6092267</a></p></div>
<div><strong>הפעלות</strong><ul>{prod}</ul></div><div><strong>אזורים</strong><ul>{ar}</ul></div>
<div><strong>מידע</strong><ul><li><a href="/schools-events/">בתי ספר ואירועים</a></li><li><a href="/prices/">מחירים</a></li><li><a href="/faq/">שאלות נפוצות</a></li><li><a href="/terms/">תקנון</a></li></ul></div></div>
<p class="copy">© {NAME}</p></footer>
<a class="wa-float" href="{wa(NAVE,'היי, אני מתעניין/ת ביום הולדת')}" aria-label="וואטסאפ">וואטסאפ</a>
<script src="/assets/app.js" defer></script><script src="/assets/motion.js" defer></script></body></html>'''
    d = os.path.join(".", path.strip("/")); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)

CTA = f'<p class="cta"><a class="btn" href="#contact">בדיקת תאריך</a> <a class="btn ghost" href="{wa(NAVE,"היי, אני מתעניין/ת ביום הולדת")}">וואטסאפ</a></p>'
def hero(p): return f'<p class="lead-p">{p}</p>{CTA}'
def cards(items): return "".join(f'<li>{e(i)}</li>' for i in items)

# home
cardhtml = "".join(f'<a class="card" href="/{k}/"><span class="ic">{v[1]}</span><h3>{v[0]}</h3><p>{TAG[k]}</p><span class="go">לפרטים ←</span></a>' for k,v in PRODUCTS.items())
revs = "".join(f'<blockquote><p>{e(t)}</p><cite>{e(n)} ★★★★★</cite></blockquote>' for n,t in REVIEWS)
areal = "".join(f'<a href="/{k}/">{v[0]}</a>' for k,v in AREAS.items())
page("/", "יום הולדת והפעלות לילדים בעמק חפר, נתניה, חדרה והשרון | אקסטרה פאן",
 "ימי הולדת והפעלות לילדים: נינג'ה, פארקור, ווטאר טאג, ג'לי בול והשכרת מתנפחים. מגיעים אליכם בעמק חפר, נתניה, חדרה, השרון והמרכז.",
 "יום הולדת שהילדים יספרו עליו עד השנה הבאה",
 (hero("אנחנו מביאים נינג'ה, פארקור, קרבות טאג ומתנפחים עד אליכם. אתם מביאים את החוגג/ת, ואת השאר משאירים לנו."),
  f'<section class="band"><div class="wrap"><span class="eyebrow">ההפעלות שלנו</span><h2>איזו הרפתקה בא לכם?</h2><div class="grid">{cardhtml}</div></div></section>'
  '<section class="band"><div class="wrap"><span class="eyebrow">פשוט להזמין</span><h2>שלושה צעדים ליום הולדת</h2><div class="steps"><div class="step"><b>01</b><h3>בוחרים הפעלה</h3><p>נינג\'ה, טאג או מתנפחים. לא בטוחים? נעזור לבחור לפי הגיל.</p></div><div class="step"><b>02</b><h3>שולחים תאריך</h3><p>ארבעה פרטים בוואטסאפ, ומקבלים הצעה.</p></div><div class="step"><b>03</b><h3>אנחנו מגיעים</h3><p>מגיעים מוקדם עם כל הציוד ומתארגנים. אתם נהנים.</p></div></div></div></section>'+f'<section class="band alt"><div class="wrap"><span class="eyebrow">פריסה אזורית</span><h2>באיזה אזור החגיגה?</h2><div class="chips">{areal}</div></div></section>'
  f'<section class="band"><div class="wrap"><span class="eyebrow">הורים מספרים</span><h2>ככה זה נשמע מההורים</h2><div class="revs">{revs}</div></div></section>'))

# products
for k,(t,ic,svc,desc,items) in PRODUCTS.items():
    sch = {"@context":"https://schema.org","@type":"Service","name":svc,"provider":{"@type":"EntertainmentBusiness","name":NAME},"description":desc,"areaServed":[a[0] for a in AREAS.values()]}
    page(f"/{k}/", f"{t} | {NAME}", desc, H1[k],
     (hero(desc), f'<section class="band"><div class="wrap narrow"><h2>מה מחכה לילדים</h2><ul class="ticks">{cards(items)}</ul><p>מגיעים לגינה, לפארק, לאולם או לחצר. <a href="/prices/">מחירים</a> · <a href="/faq/">שאלות נפוצות</a></p></div></section>'), [sch])

# areas
for k,(n,txt) in AREAS.items():
    page(f"/{k}/", f"יום הולדת והפעלות לילדים ב{n} | {NAME}", f"{txt} נינג'ה, טאג, מתנפחים.", f"יום הולדת והפעלות לילדים ב{n}: אנחנו מגיעים אליכם",
     (hero(txt), f'<section class="band"><div class="wrap narrow"><h2>בחרו הרפתקה ב{n}</h2><ul class="ticks">'+"".join(f'<li><a href="/{pk}/">{pv[0]}</a></li>' for pk,pv in PRODUCTS.items())+'</ul></div></section>'))

# schools
page("/schools-events/", f"הפעלות לבתי ספר, יישובים וחברות | {NAME}", "ימי שיא בית ספריים, אירועים יישובים וקהילתיים, והפנינג משפחות לחברות: נינג'ה, משחקי טאג ומתנפחים.", "בתי ספר, יישובים וחברות: אירוע שכולם מדברים עליו",
 (hero("ימי שיא, פסטיבלים והפנינג משפחות. מתחמי פעילות שגדלים לפי כמות המשתתפים, מעשרות ועד מאות."),
  '<section class="band"><div class="wrap narrow"><ul class="ticks"><li>בתי ספר: יום שיא ותחנות אתגר.</li><li>קיבוצים ומושבים: אירועי קיץ, שבועות והפעלות לילדים ולנוער.</li><li>רשויות: מתחמי פעילות לפסטיבלים, בסבבים רציפים.</li><li>חברות: הפנינג משפחות וימי גיבוש.</li></ul></div></section>'))

# prices
page("/prices/", f"מחירי ימי הולדת והפעלות | {NAME}", "ימי הולדת בחבילות לכל תקציב, החל מ-1,000 ש״ח. המחיר תלוי בהפעלה, במספר הילדים ובמיקום.", "מחירים: יום הולדת מגיע בכל תקציב",
 (hero("חבילות ימי הולדת החל מ-1,000 ש״ח. המחיר המדויק תלוי בהפעלה, במספר הילדים ובאזור."),
  '<section class="band"><div class="wrap narrow"><p>שלחו תאריך, גיל ומספר ילדים ונחזור עם הצעה לפי התקציב שלכם.</p></div></section>'))

# faq
fa = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
page("/faq/", f"שאלות נפוצות על ימי הולדת והפעלות | {NAME}", "תשובות להורים: גילאים, מספר ילדים, אזורי פעילות, גשם וביטולים.", "שאלות? יש לנו תשובות",
 (hero("הכל שרצית לדעת לפני שסוגרים."), '<section class="band"><div class="wrap narrow">'+"".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)+'</div></section>'), [fa])

# terms
page("/terms/", f"תקנון | {NAME}", "תנאי ההתקשרות, ביטולים ואחריות של אקסטרה פאן.", "תקנון",
 ('', '<section class="band"><div class="wrap narrow"><ol>'+cards(TERMS)+'</ol></div></section>'), lead=False)

# 404 + sitemap + robots
page("/404/", f"העמוד לא נמצא | {NAME}", "העמוד לא נמצא.", "העמוד לא נמצא", (hero("חזרו לדף הבית או שלחו לנו הודעה."),''), lead=False)
os.replace("404/index.html","404.html"); os.rmdir("404")
urls = ["/"]+[f"/{k}/" for k in list(PRODUCTS)+list(AREAS)]+["/schools-events/","/prices/","/faq/","/terms/"]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{DOMAIN}{u}</loc></url>" for u in urls)+"</urlset>")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
open("README.md","w",encoding="utf-8").write("""# אתר אקסטרה פאן
1. ערכו `DOMAIN` ב-build.py והריצו: python3 build.py (או ערכו את קבצי ה-HTML ישירות).
2. העלו ל-GitHub. Settings > Pages > Branch: main > Save.
3. דומיין משלכם: הוסיפו קובץ CNAME עם הדומיין והגדירו DNS אצל הרשם.
4. הוסיפו תמונות אמיתיות ב-assets/img (og.jpg בגודל 1200x630) ושלחו sitemap.xml ל-Google Search Console.
""")
