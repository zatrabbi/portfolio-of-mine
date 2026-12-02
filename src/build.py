"""Build the portfolio: site/ (deployable, full SEO head) and preview.html (single-file local preview).

DOMAIN: every absolute URL (canonical, Open Graph, Twitter image, JSON-LD, sitemap, robots)
comes from SITE_URL below. It is a PLACEHOLDER until the Vercel project exists.
After the first deploy, put the real address here (or run: SITE_URL=https://your.domain python build.py).

GOOGLE SEARCH CONSOLE: the verification meta tag is only written when GSC_CODE is set
(GSC_CODE=abc123 python build.py). No code is invented.
"""
import json, os, pathlib, datetime, re
SITE_URL = os.environ.get("SITE_URL", "https://zubayer-ahmad.vercel.app").rstrip("/")   # PLACEHOLDER: replace with the real Vercel domain
GSC_CODE = os.environ.get("GSC_CODE", "").strip()
here = pathlib.Path(__file__).parent
body = (here/"content.html").read_text(encoding="utf-8")
TITLE = "Zubayer Ahmad | ML Researcher & Software Engineer, Dhaka"
DESC = ("Zubayer Ahmad, software engineer and ML researcher from Dhaka: papaya leaf disease research, "
        "PlantSense AI, NanoSense TinyML and full-stack web projects.")
OG_ALT = "Zubayer Ahmad: papaya leaf disease research, machine learning and software engineering"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,650;12..96,700;12..96,800'
 '&family=JetBrains+Mono:wght@400;500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">')
person = {"@type":"Person","@id":SITE_URL+"/#person","name":"Zubayer Ahmad","givenName":"Zubayer","familyName":"Ahmad",
  "alternateName":["Zubayer","zatrabbi","Zubayer Ahmad DIU"],"url":SITE_URL+"/","mainEntityOfPage":SITE_URL+"/",
  "description":"Zubayer Ahmad is a software engineer and machine learning researcher from Dhaka, Bangladesh, and a co-author of a papaya leaf disease dataset and deep learning benchmark at Dhaka International University.",
  "jobTitle":"Software engineer and machine learning researcher","image":SITE_URL+"/img/zubayer-ahmad.jpg",
  "affiliation":{"@type":"CollegeOrUniversity","name":"Dhaka International University","url":"https://diu.ac/"},
  "knowsAbout":["Software engineering","Machine learning","Grad-CAM","Explainable AI","TinyML","ESP32","IoT","Next.js","Django","Deep learning","Computer vision","Plant disease detection","Image classification","Object detection","YOLO11","MaxViT","PyTorch"],
  "email":"mailto:zubayer.ahmad.cs@gmail.com","address":{"@type":"PostalAddress","addressLocality":"Dhaka","addressCountry":"BD"},"knowsLanguage":["bn","en"],
  "sameAs":["https://www.linkedin.com/in/zubayer-ahmad/","https://github.com/zatrabbi","https://github.com/zatrabbi/portfolio-of-mine"],
  "nationality":{"@type":"Country","name":"Bangladesh"}}
thesis = {"@type":"Thesis","@id":SITE_URL+"/#thesis",
  "name":"Papaya Leaf Disease Classification and Lesion Detection with Deep Learning: A Field Dataset and Benchmark",
  "about":["Papaya leaf disease","Image classification","Deep learning"],
  "author":[{"@type":"Person","name":"Md Saihan Alam","sameAs":"https://www.linkedin.com/in/md-saihan-alam"},{"@type":"Person","name":"Md Shajeduzzaman"},{"@id":SITE_URL+"/#person"},{"@type":"Person","name":"Marzia Azad Shoshi"}],
  "contributor":{"@type":"Person","name":"Jahanur Biswas","jobTitle":"Assistant Professor (supervisor)"},"dateCreated":"2026-11",
  "inSupportOf":"B.Sc. in Computer Science and Engineering",
  "sourceOrganization":{"@type":"CollegeOrUniversity","name":"Dhaka International University"},
  "abstract":"A six-class field dataset of 4,436 papaya leaf photographs (split 3,105/665/666), labels verified by a BARC plant pathologist. Ten ImageNet-pretrained CNN, transformer and hybrid networks were fine-tuned with one recipe and three seeds; MaxViT-Tiny scored highest (97.75 ± 0.45% accuracy, macro F1 97.57%). On external sets of 688 own photographs and 1,321 public images it reached 91.91% and 84.20%. A YOLO11m detection pilot on 1,250 box-annotated images reached 59.16% mAP50.",
  "url":SITE_URL+"/#research"}
dataset = {"@type":"Dataset","name":"Papaya leaf disease field dataset (6 classes)","url":"https://doi.org/10.5281/zenodo.21833164",
  "identifier":"https://doi.org/10.5281/zenodo.21833164","sameAs":"https://zenodo.org/records/21833164",
  "description":"4,436 field photographs of papaya leaves in six classes (Anthracnose, Healthy, Mealybug Infestation, Black Spot, Papaya Mosaic Virus, Papaya Ring Spot Virus), labels verified by a BARC plant pathologist.",
  "keywords":["papaya","leaf disease","plant pathology","image classification","deep learning","Bangladesh"],
  "creator":[{"@type":"Person","name":"Md Saihan Alam"},{"@type":"Person","name":"Md Shajeduzzaman"},{"@id":SITE_URL+"/#person"},{"@type":"Person","name":"Marzia Azad Shoshi"}]}
nano = {"@type":"CreativeWork","name":"NanoSense","url":"https://nanosense.vercel.app",
  "description":"TinyML fall-detection wristband: a 923-parameter model on an ESP32 detects falls in 2.9 ms and sends SMS alerts with GPS, heart rate and blood oxygen.",
  "keywords":"TinyML, ESP32, fall detection, IoT, wearable, elderly care",
  "creator":[{"@id":SITE_URL+"/#person"},{"@type":"Person","name":"Md Saihan Alam"}]}
app = {"@type":"WebApplication","name":"PlantSense AI","url":"https://plantsense-ai.vercel.app",
  "applicationCategory":"Agriculture","operatingSystem":"Any (web browser)","isAccessibleForFree":True,
  "creator":[{"@id":SITE_URL+"/#person"}]}
site = {"@type":"WebSite","@id":SITE_URL+"/#website","url":SITE_URL+"/","name":"Zubayer Ahmad","inLanguage":"en"}
page = {"@type":"ProfilePage","url":SITE_URL+"/","name":TITLE,"mainEntity":{"@id":SITE_URL+"/#person"},"isPartOf":{"@id":SITE_URL+"/#website"}}
ld = json.dumps({"@context":"https://schema.org","@graph":[page,site,person,thesis,dataset,app,nano]}, ensure_ascii=False, indent=1)
# move the theme script and the stylesheet into <head> so the page paints in the right look first
m = re.match(r"\s*(<script>.*?</script>)\s*(<style>.*?</style>)\s*", body, re.S)
EARLY, page_body = (m.group(1) + "\n" + m.group(2) + "\n", body[m.end():]) if m else ("", body)
GSC_TAG = f'<meta name="google-site-verification" content="{GSC_CODE}">\n' if GSC_CODE else ""
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Zubayer Ahmad">
<link rel="me" href="https://www.linkedin.com/in/zubayer-ahmad/"><link rel="me" href="https://github.com/zatrabbi">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE_URL}/">
<meta name="theme-color" content="#05090A">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Zubayer Ahmad">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{SITE_URL}/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{OG_ALT}">
<meta property="og:locale" content="en_US">
<meta property="profile:first_name" content="Zubayer"><meta property="profile:last_name" content="Ahmad">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{SITE_URL}/og-image.png">
<meta name="twitter:image:alt" content="{OG_ALT}">
{GSC_TAG}{EARLY}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
"""
out = here.parent/"site"; out.mkdir(exist_ok=True)
(out/"index.html").write_text(head+page_body+"\n</body>\n</html>\n", encoding="utf-8")
(out/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
today = datetime.date.today().isoformat()
(out/"sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE_URL}/</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>1.0</priority></url>
</urlset>
""")
(out/"404.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Zubayer Ahmad</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#05090A;color:#E8F5F1;font-family:system-ui,sans-serif;text-align:center;padding:24px}}
a{{color:#05090A;background:#39FF88;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:600}}h1{{font-size:2rem;margin:0 0 8px}}p{{color:#93AAA6;margin:0 0 24px}}</style></head>
<body><main><h1>Page not found</h1><p>This page does not exist.</p><a href="/">Back to the portfolio</a></main></body></html>
""", encoding="utf-8")
(out/"favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#05090A" stroke="#39FF88" stroke-width="3"/><text x="32" y="41" font-family="Arial,sans-serif" font-weight="700" font-size="26" text-anchor="middle" fill="#39FF88">ZA</text></svg>')
# artifact preview: skeleton is added by the host
(here.parent/"preview.html").write_text('<title>Zubayer Ahmad Portfolio</title>\n'+os.environ.get("PREVIEW_HEAD","")+FONTS+"\n"+body, encoding="utf-8")
print("built", out)
