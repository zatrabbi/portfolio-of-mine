"""Generates content.html (styles + page body). Edit text here, then run: python gen.py && python build.py"""
import pathlib
here = pathlib.Path(__file__).parent

# Thesis Table 5.1 (cross-seed aggregate): name, family, test acc, sd, macro F1, params M, T4 latency ms
BENCH = [
    ("MaxViT-Tiny", "Hybrid", 97.75, 0.45, 97.57, 30.41, 26.82),
    ("ConvNeXt-Tiny", "CNN", 97.45, 0.75, 97.29, 27.82, 6.15),
    ("CoAtNet-0", "Hybrid", 97.20, 0.38, 96.99, 26.67, 10.50),
    ("Swin-Tiny", "Transformer", 97.00, 0.40, 96.84, 27.52, 11.39),
    ("Xception", "CNN", 96.60, 0.23, 96.36, 20.82, 5.75),
    ("ViT-B/16", "Transformer", 96.55, 0.45, 96.30, 85.80, 15.76),
    ("DenseNet121", "CNN", 96.40, 0.65, 96.09, 6.96, 16.02),
    ("EfficientNetV2-S", "CNN", 96.05, 0.31, 95.70, 22.16, 17.09),
    ("ResNet50", "CNN", 94.74, 0.75, 94.22, 23.52, 5.84),
    ("MobileNetV3-Large", "CNN", 94.64, 0.57, 94.26, 4.21, 6.38),
]
LO, HI = 93.0, 99.0
pct = lambda v: (v - LO) / (HI - LO) * 100

rows = []
for i, (n, fam, acc, sd, f1, p, lat) in enumerate(BENCH):
    cls = "bar" + (" bar--best" if i == 0 else "") + (" bar--top" if i < 6 else "")
    rows.append(f'''        <div class="{cls}" role="row">
          <span class="bar__name" role="rowheader">{n}<small>{fam} · {p:g}M params</small></span>
          <span class="bar__track" role="cell" aria-label="{acc:.2f} ± {sd:.2f} percent test accuracy">
            <span class="bar__fill" style="width:{pct(acc):.2f}%"></span>
            <span class="bar__err" style="left:{pct(acc-sd):.2f}%;width:{pct(acc+sd)-pct(acc-sd):.2f}%"></span>
          </span>
          <span class="bar__val" role="cell">{acc:.2f}<small>± {sd:.2f}</small></span>
          <span class="bar__f1" role="cell">{f1:.2f}</span>
          <span class="bar__lat" role="cell">{lat:g} ms</span>
        </div>''')
ticks = "".join(f'<span style="left:{pct(t):.2f}%">{t}%</span>' for t in (93, 94, 95, 96, 97, 98, 99))
BARS = "\n".join(rows)

CLASSES = [
    ("anthracnose", "Anthracnose", "Fungal", 610, "Dark, sunken, water-soaked spots that grow and merge (<i>Colletotrichum gloeosporioides</i>)."),
    ("black-spot", "Black spot", "Fungal", 558, "Small angular black spots, then yellowing and leaf drop (<i>Asperisporium caricae</i>)."),
    ("mealybug", "Mealybug infestation", "Pest", 840, "White, cottony sap-sucking insects; yellowing, curling, stunting."),
    ("mosaic", "Papaya mosaic virus", "Viral", 651, "Light and dark green mosaic, distorted leaves."),
    ("ring-spot", "Ring spot virus (PRSV)", "Viral", 734, "Aphid-spread; mottling, curling and severe stunting."),
    ("healthy", "Healthy leaf", "Control", 1043, "No visible disease or pest damage."),
]
cards = "\n".join(f'''          <figure class="leaf{' leaf--ok' if k=='healthy' else ''}">
            <img src="img/leaf-{k}.jpg" alt="{name}: example photo from the dataset" width="640" height="480" loading="lazy" decoding="async">
            <figcaption><span class="leaf__type">{t}</span><strong>{name}</strong><span class="leaf__n">{n:,} images</span><span class="leaf__d">{d}</span></figcaption>
          </figure>''' for k, name, t, n, d in CLASSES)
strip = "".join(f'<img src="img/strip-{i:02d}.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">' for i in range(18))

CSS = open(here / "style.css", encoding="utf-8").read()
JS = open(here / "monitor.js", encoding="utf-8").read()
NAVJS = r"""
(function(){var links=[].slice.call(document.querySelectorAll('.top nav a[href^="#"]'));if(!('IntersectionObserver' in window)||!links.length)return;
var map={};links.forEach(function(a){var el=document.getElementById(a.getAttribute('href').slice(1));if(el)map[el.id]=a;});
var groups={external:'results',publications:'research',experience:'about'};
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var id=groups[e.target.id]||e.target.id,a=map[id];if(!a)return;
links.forEach(function(l){l.removeAttribute('aria-current')});a.setAttribute('aria-current','true');
var nav=a.parentNode;if(nav.scrollWidth>nav.clientWidth){var l=a.offsetLeft-16;nav.scrollTo({left:l,behavior:'auto'});}});},{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('main section[id]').forEach(function(s){io.observe(s)});
var first=document.getElementById('research');window.addEventListener('scroll',function(){if(first&&first.getBoundingClientRect().top>window.innerHeight*.5)links.forEach(function(l){l.removeAttribute('aria-current')});},{passive:true});})();
(function(){var b=document.getElementById('copy-mail'),o=document.getElementById('copy-ok');if(!b)return;
b.addEventListener('click',function(){var m=b.getAttribute('data-mail');function ok(){o.textContent='Copied';setTimeout(function(){o.textContent=''},2500)}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(m).then(ok,function(){o.textContent=m});}else{o.textContent=m;}});})();
"""
MODEJS = r"""
(function(){var b=document.getElementById('mode'),l=document.getElementById('mode-label');if(!b)return;
function sync(){var light=document.documentElement.getAttribute('data-mode')==='light';l.textContent=light?'Neon':'Light';b.setAttribute('aria-pressed',light?'true':'false');}
b.addEventListener('click',function(){var r=document.documentElement,light=r.getAttribute('data-mode')==='light';
if(light)r.removeAttribute('data-mode');else r.setAttribute('data-mode','light');try{localStorage.setItem('za-mode',light?'neon':'light')}catch(e){}sync();});sync();})();
"""

HTML = '''<script>
(function(){var m='neon';try{m=localStorage.getItem('za-mode')||'neon'}catch(e){}
if(m==='light')document.documentElement.setAttribute('data-mode','light');})();
</script>
''' + f'''<style>
{CSS}
</style>

<a class="skip" href="#research">Skip to the research</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="#top" aria-label="Zubayer Ahmad, home">Zubayer Ahmad</a>
    <div class="top__right">
    <nav aria-label="Sections">
      <a href="#research">Research</a>
      <a href="#results">Results</a>
      <a href="#detection">Detection</a>
      <a href="#plantsense">PlantSense AI</a>
      <a href="#nanosense" class="nav-live"><span aria-hidden="true"></span>NanoSense</a>
      <a href="#projects">Engineering</a>
      <a href="#about">About</a>
      <a href="#contact" class="nav-cta">Contact</a>
    </nav>
    <button type="button" class="mode" id="mode" aria-label="Switch between neon and light look"><i aria-hidden="true"></i><span id="mode-label">Light</span></button>
    </div>
  </div>
</header>

<main id="top">
  <div class="wrap">
    <div class="hero">
      <div class="hero__text">
        <p class="label">B.Sc. thesis defended · CSE, Dhaka International University · 2026</p>
        <h1><span class="h1-name">Zubayer Ahmad</span> Teaching machines to read a <em>papaya leaf</em></h1>
        <p class="lede">I am Zubayer Ahmad, a software engineer and machine learning researcher from Dhaka. Our team photographed 4,436 papaya leaves in the field, benchmarked ten deep learning models on them, and turned the top scorer into a free app farmers can use in Bangla and English.</p>
        <div class="hero__stats" role="list">
          <div role="listitem"><span class="hs-n">97.75<small>%</small></span><span class="hs-l">test accuracy, MaxViT-Tiny</span></div>
          <div role="listitem"><span class="hs-n">4,436</span><span class="hs-l">field photos, 6 classes</span></div>
          <div role="listitem"><span class="hs-n">10<small>×3</small></span><span class="hs-l">models × random seeds</span></div>
        </div>
        <div class="cta">
          <a class="btn btn--primary" href="#research">See the research</a>
          <a class="btn" href="https://plantsense-ai.vercel.app" target="_blank" rel="noopener">Try the live model</a>
          <a class="btn btn--cv" href="Zubayer-Ahmad-CV.pdf" download><span aria-hidden="true">↓</span> Download CV</a>
        </div>
      </div>
      <figure class="portrait">
        <img src="img/zubayer-ahmad.jpg" alt="Zubayer Ahmad in a black suit, holding the thesis book in front of the Department of Computer Science and Engineering sign at Dhaka International University" width="900" height="985" fetchpriority="high">
        <span class="hud" aria-hidden="true"></span>
        <span class="chip-float chip-float--a"><b>97.75%</b> test accuracy</span>
        <a class="chip-float chip-float--b" href="#nanosense"><i aria-hidden="true"></i>NanoSense live monitor</a>
        <figcaption><span class="label">Zubayer Ahmad</span>Software engineering · ML · computer vision</figcaption>
      </figure>
    </div>
  </div>

  <div class="strip" aria-hidden="true">
    <div class="strip__track">{strip}{strip}</div>
  </div>

  <section class="s" id="research" aria-labelledby="h-research">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§1</span>
        <h2 id="h-research">A field dataset of papaya leaves</h2>
        <p>Several papaya leaf diseases look so alike that growers confuse them. We built a dataset from real field photos so a model could learn the difference.</p>
      </div>
      <div class="s-body">
        <div class="facts" role="list">
          <div role="listitem"><strong>4,436</strong><span>photos after removing exact and near-duplicates</span></div>
          <div role="listitem"><strong>3,105 / 665 / 666</strong><span>train / validation / test, no image shared</span></div>
          <div role="listitem"><strong>BARC</strong><span>labels checked by plant pathologist Dr. Md. Mahfuz Alam</span></div>
        </div>
        <a class="doi" href="https://doi.org/10.5281/zenodo.21833164" target="_blank" rel="noopener"><span class="label">Open dataset · Zenodo</span><span>Download the papaya leaf dataset</span><span class="mono">doi:10.5281/zenodo.21833164 ↗</span></a>
        <div class="leaves">
{cards}
        </div>
      </div>
    </div>
  </section>

  <section class="s" id="results" aria-labelledby="h-results">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§2</span>
        <h2 id="h-results">Ten models, one recipe, three seeds</h2>
        <p>Every ImageNet-pretrained network was fine-tuned the same way and trained three times. Bars show mean test accuracy; the thin line is ± one standard deviation.</p>
      </div>
      <div class="s-body">
        <div class="chart" role="table" aria-label="Test accuracy of ten models on 666 test images">
          <div class="bar bar--head" role="row">
            <span role="columnheader">Model</span>
            <span class="bar__axis" role="columnheader" aria-label="Test accuracy">{ticks}</span>
            <span role="columnheader">Test acc.</span>
            <span class="bar__f1" role="columnheader">Macro F1</span>
            <span class="bar__lat" role="columnheader">T4 latency</span>
          </div>
{BARS}
        </div>
        <p class="note"><span class="key"></span>Shaded rows: the top six. Bootstrap intervals and Holm-corrected McNemar tests could not separate them, so the honest claim is "MaxViT-Tiny scored highest", not "MaxViT-Tiny is best". Offline augmentation mainly helped the small networks (MobileNetV3 +1.80 pp, EfficientNetV2-S +1.20 pp) and gave transformers no consistent gain.</p>
      </div>
    </div>
  </section>

  <section class="s" id="external" aria-labelledby="h-ext">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§3</span>
        <h2 id="h-ext">Does it hold up on new photos?</h2>
        <p>We tested MaxViT-Tiny on two sets it had never seen, after checking with perceptual hashing that none of them matched the training data.</p>
      </div>
      <div class="s-body">
        <div class="ext" role="list">
          <div class="ext__item" role="listitem"><span class="ext__n">97.75%</span><span class="ext__bar"><span style="width:97.75%"></span></span><span class="ext__l">Main test set · 666 images</span></div>
          <div class="ext__item" role="listitem"><span class="ext__n">91.91%</span><span class="ext__bar"><span style="width:91.91%"></span></span><span class="ext__l">Our own new photographs · 688 images</span></div>
          <div class="ext__item" role="listitem"><span class="ext__n">84.20%</span><span class="ext__bar"><span style="width:84.20%"></span></span><span class="ext__l">Public online images · 1,321 images</span></div>
        </div>
        <p class="note" style="margin-top:12px">Mean over three seeds. Averaging the three checkpoints lifts these to 95.64% and 87.06%. The drop on online images is the domain shift a field app has to live with.</p>

        <figure class="cam">
          <div class="cam__row">
            <div><img src="img/gradcam-0.jpg" alt="Leaf with papaya ring spot virus" width="480" height="477" loading="lazy"><span class="label">Input · true class PRSV</span></div>
            <div><img src="img/gradcam-1.jpg" alt="Grad-CAM heat map of the original model focusing on the wrong area" width="480" height="477" loading="lazy"><span class="label bad">Original model · Mosaic, 88% ✗</span></div>
            <div><img src="img/gradcam-2.jpg" alt="Grad-CAM heat map of the augmented model focusing on the symptom area" width="480" height="477" loading="lazy"><span class="label good">Augmented model · PRSV, 79% ✓</span></div>
          </div>
          <figcaption>Grad-CAM shows where MaxViT-Tiny looks. Here augmentation moved its attention and fixed a ring-spot leaf it had called mosaic.</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="s" id="detection" aria-labelledby="h-det">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§4</span>
        <h2 id="h-det">From "what" to "where": a YOLO11 detection pilot</h2>
        <p>We drew boxes on 1,250 images by hand, following a written annotation protocol, and trained YOLO11m to find each lesion.</p>
      </div>
      <div class="s-body">
        <div class="det-grid">
          <figure><img src="img/det-black-spot.jpg" alt="YOLO11 predictions boxing black spot lesions on a papaya leaf" width="660" height="495" loading="lazy"><figcaption>Black spot lesions</figcaption></figure>
          <figure><img src="img/det-mealybug.jpg" alt="YOLO11 predictions boxing mealybug colonies on a papaya leaf" width="660" height="498" loading="lazy"><figcaption>Mealybug colonies</figcaption></figure>
          <figure><img src="img/det-anthracnose.jpg" alt="YOLO11 predictions boxing many anthracnose lesions on a papaya leaf" width="660" height="495" loading="lazy"><figcaption>Anthracnose, dozens of small lesions</figcaption></figure>
        </div>
        <div class="facts facts--3" role="list">
          <div role="listitem"><strong>59.16%</strong><span>mAP50 overall</span></div>
          <div role="listitem"><strong>&gt;90%</strong><span>AP50 on whole-leaf classes, but 19–31% on small lesions</span></div>
          <div role="listitem"><strong>±17 pts</strong><span>per-class AP50 shift from re-annotating the test images alone</span></div>
        </div>
        <p class="note">The finding: annotation consistency, not the detector, is the main limit. That is why detection is reported as a pilot and future work.</p>
        <figure class="fusion">
          <img src="img/papayafusionnet.jpg" alt="PapayaFusionNet conceptual framework: a leaf image goes to classification, detection and segmentation branches, joined by cross-attention feature fusion into one disease analysis" width="1400" height="799" loading="lazy">
          <figcaption><strong>Next: PapayaFusionNet.</strong> A proposed framework that joins classification, detection and segmentation through cross-attention, to report the disease, where its lesions are and their shape.</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="s" id="plantsense" aria-labelledby="h-ps">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§5</span>
        <h2 id="h-ps">PlantSense AI puts the model in a farmer's hand</h2>
        <p>A free web app in English and Bangla. The model runs inside the browser, so photos never leave the phone.</p>
      </div>
      <div class="s-body">
        <div class="pipe">
          <div class="st"><span class="mono">1</span><h3>Leaf photo</h3><p>Taken or uploaded on any phone.</p></div>
          <div class="st"><span class="mono">2</span><h3>Preprocess</h3><p>224 × 224, ImageNet normalisation, matched to Python pixel for pixel.</p></div>
          <div class="st"><span class="mono">3</span><h3>Classify</h3><p>MaxViT-Tiny as FP16 ONNX on WebAssembly.</p></div>
          <div class="st"><span class="mono">4</span><h3>Advise</h3><p>Disease notes, prevention and treatment in Bangla or English.</p></div>
        </div>
        <p class="note">FP16 storage halved the model to 62.2 MB without changing a single test prediction. A guava model (ConvNeXtV2-Tiny with separable self-attention, 99.8% test accuracy) runs in the same app.</p>
        <div class="cta">
          <a class="btn btn--primary" href="https://plantsense-ai.vercel.app" target="_blank" rel="noopener">Open PlantSense AI</a>
          <a class="btn" href="https://plantsense-ai.vercel.app/bn/" target="_blank" rel="noopener" lang="bn">বাংলা সংস্করণ</a>
          <a class="btn" href="https://github.com/MdSaihanAlam/PlantSense-AI" target="_blank" rel="noopener">Source on GitHub</a>
        </div>
      </div>
    </div>
  </section>

  <section class="s neon" id="nanosense" aria-labelledby="h-nano">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§6</span>
        <h2 id="h-nano">NanoSense, a TinyML fall-detection wristband</h2>
        <p>Falls are the second leading cause of unintentional injury deaths worldwide (WHO). The danger is often lying on the floor for hours with no one knowing. NanoSense notices and calls for help.</p>
      </div>
      <div class="s-body">
        <div class="monitor" data-state="ok">
          <div class="monitor__bar">
            <span class="monitor__dot" aria-hidden="true"></span>
            <span class="monitor__title">NANOSENSE · WRIST UNIT 01</span>
            <span class="monitor__sim">Simulated signals</span>
            <button type="button" class="monitor__btn" id="v-fall">Simulate a fall</button>
          </div>
          <div class="monitor__body">
            <div class="monitor__screen">
              <span class="lane-tag" style="top:4%;color:#39FF88">PULSE · ECG-STYLE</span>
              <span class="lane-tag" style="top:37%;color:#2BE4FF">SpO₂ · PLETH</span>
              <span class="lane-tag" style="top:70%;color:#FFD23F">MOTION · |a| (g)</span>
              <span class="sweep" id="v-sweep" aria-hidden="true"></span>
              <canvas id="vitals" role="img" aria-label="Animated vital signs: pulse, blood oxygen waveform and motion, showing what happens during a fall"></canvas>
            </div>
            <div class="monitor__side">
              <div class="read read--hr"><span>HR</span><strong id="v-hr">76</strong><small>bpm</small></div>
              <div class="read read--spo2"><span>SpO₂</span><strong id="v-spo2">98</strong><small>%</small></div>
              <div class="read read--g"><span>PEAK</span><strong id="v-g">1.00</strong><small>g</small></div>
            </div>
          </div>
          <div class="monitor__status"><strong id="v-state">MONITORING</strong><span id="v-detail">Motion and pulse read every moment, on the wrist</span></div>
          <p class="sr-only" id="v-live" aria-live="polite"></p>
        </div>
        <ol class="flow" aria-label="How NanoSense handles a fall">
          <li class="flow__step"><span class="flow__k">Sense</span><strong>Read the body</strong><span>Motion sensor and pulse-oximeter sensor stream readings continuously.</span></li>
          <li class="flow__step"><span class="flow__k">Decide</span><strong>923-parameter model</strong><span>Runs on the ESP32 itself and decides in 2.9 ms, with no internet.</span></li>
          <li class="flow__step"><span class="flow__k">Warn</span><strong>15-second buzzer</strong><span>Two presses cancel a false alarm. Three presses send SOS any time.</span></li>
          <li class="flow__step"><span class="flow__k">Alert</span><strong>SMS + dashboard</strong><span>Up to 3 family members get GPS, heart rate and SpO₂. The web dashboard updates within about 15 s.</span></li>
        </ol>
        <div class="signals">
          <div class="sig sig--hr"><span class="sig__k">Heart rate</span><p>A pulse sensor shines light into the skin. Each heartbeat pushes more blood under it and changes how much light comes back, so the time between peaks gives beats per minute.</p></div>
          <div class="sig sig--spo2"><span class="sig__k">Blood oxygen</span><p>The same sensor compares red and infrared light. Oxygen-rich blood absorbs them differently, and that ratio becomes SpO₂ in percent.</p></div>
          <div class="sig sig--g"><span class="sig__k">Fall</span><p>The accelerometer reads about 1 g at rest. A fall looks like a dip toward 0 g, a sharp impact spike, then stillness. The tiny model learned that pattern from motion and pulse together, which cut false alarms 8× compared with a simple threshold.</p></div>
        </div>
        <div class="nano-stats" role="list">
          <div role="listitem"><span class="nano-n">923</span><span class="label">parameters, about 1 KB</span></div>
          <div role="listitem"><span class="nano-n">2.9<small>ms</small></span><span class="label">on-device inference, ESP32</span></div>
          <div role="listitem"><span class="nano-n">24<small>/29</small></span><span class="label">simulated falls detected</span></div>
          <div role="listitem"><span class="nano-n">8×</span><span class="label">fewer false alarms than a threshold detector</span></div>
        </div>
        <p class="note" style="margin-top:10px">Early lab results; testing with more people is under way.</p>
        <figure class="demo" id="nanosense-video">
          <video controls playsinline preload="none" poster="nanosense-poster.jpg" width="720" height="1282">
            <source src="nanosense-demo.mp4" type="video/mp4">
            Your browser cannot play this video. <a href="nanosense-demo.mp4">Download the demo (MP4)</a>.
          </video>
          <figcaption>
            <span class="label">Demo · 31 s</span>
            <h3>A fall, from sensor to SMS</h3>
            <ol>
              <li>The ESP32 streams acceleration, impact force and pulse readings while the wearer moves normally.</li>
              <li>A fall is detected on the device itself, with no internet needed.</li>
              <li>The family member's phone gets an <strong>Emergency alert: Fall detected</strong> SMS with impact force, heart rate, temperature and a Google Maps link.</li>
              <li>Tapping the link opens the wearer's location in Maps.</li>
            </ol>
            <div class="duo duo--tight">
              <ul>
                <li>Manual SOS: three presses.</li>
                <li>15-second buzzer warning; two presses cancel a false alarm.</li>
                <li>SMS to up to three family members.</li>
              </ul>
              <ul>
                <li>Web dashboard: live vitals, location, alert history.</li>
                <li>Edit contacts, add Wi-Fi, set medicine reminders.</li>
                <li>Changes reach the band in about 15 s.</li>
              </ul>
            </div>
            <div class="cta" style="margin-top:8px"><a class="btn btn--primary" href="https://nanosense.vercel.app" target="_blank" rel="noopener">Open NanoSense</a></div>
            <p class="note">Built with Md Saihan Alam.</p>
          </figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="s" id="publications" aria-labelledby="h-pub">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§7</span>
        <h2 id="h-pub">Publications &amp; thesis</h2>
      </div>
      <div class="s-body" style="display:grid;gap:24px">
        <article class="pub">
          <span class="label">B.Sc. thesis · defended and submitted, November 2026</span>
          <h3>Papaya Leaf Disease Classification and Lesion Detection with Deep Learning: A Field Dataset and Benchmark</h3>
          <p class="meta">Md Saihan Alam, Md Shajeduzzaman, <strong>Zubayer Ahmad</strong>, Marzia Azad Shoshi. Supervised by Jahanur Biswas, Assistant Professor. Department of Computer Science &amp; Engineering, Dhaka International University.</p>
          <p class="pub__links"><a href="https://doi.org/10.5281/zenodo.21833164" target="_blank" rel="noopener">Dataset ↗</a><a href="https://github.com/MdSaihanAlam/PlantSense-AI" target="_blank" rel="noopener">Code (PlantSense AI) ↗</a><a href="#results">Results on this page</a></p>
        </article>
        <article class="pub">
          <span class="label">Dataset · Zenodo</span>
          <h3>Papaya leaf disease field dataset (6 classes)</h3>
          <p class="meta">Md Saihan Alam, Md Shajeduzzaman, <strong>Zubayer Ahmad</strong>, Marzia Azad Shoshi. <a href="https://doi.org/10.5281/zenodo.21833164" target="_blank" rel="noopener">doi.org/10.5281/zenodo.21833164</a></p>
        </article>
        <article class="pub">
          <span class="label">Journal article · in preparation</span>
          <h3>Extended papaya leaf disease study for journal submission</h3>
          <p class="meta">Background-bias analysis, SAM-based lesion masks, lesion segmentation and severity estimation on the same dataset. Details will be added here once the paper is submitted.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="s" id="projects" aria-labelledby="h-proj">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§8</span>
        <h2 id="h-proj">Engineering: from idea to working product</h2>
        <p>The research shows what I can measure. These projects show what I can ship. I plan the data model, write the back end and the front end, connect local payments, and set up tests and CI so the work keeps running after launch.</p>
      </div>
      <div class="s-body">
        <div class="eng-sum" role="list">
          <div role="listitem"><strong>6</strong><span>products: 4 web systems, 1 ML web app, 1 wearable</span></div>
          <div role="listitem"><strong>3</strong><span>live today: KUASHA, PlantSense AI, NanoSense dashboard</span></div>
          <div role="listitem"><strong>64</strong><span>automated tests across ZATIX and BookBazar</span></div>
        </div>
        <nav class="eng-jump" aria-label="Engineering projects"><a href="#legal-lights">Legal Lights</a><a href="#eng-research">PlantSense AI</a><a href="#eng-research">NanoSense</a><a href="#zatix">ZATIX</a><a href="#kuasha">KUASHA</a><a href="#bookbazar">BookBazar</a></nav>
        <article class="case" id="legal-lights" aria-labelledby="legal-lights-h">
          <header class="case__head">
            <span class="case__num">8.1</span>
            <div class="case__title">
              <div class="proj__top"><span class="tag">MERN · client project</span><span class="proj__status proj__status--wip"><i aria-hidden="true"></i>In development · preview online</span></div>
              <h3 id="legal-lights-h">Legal Lights: law chamber website and case portal</h3>
              <p class="case__sum">A public website and two private portals for a law chamber in Dhaka, so clients can follow their own case without calling the office.</p>
            </div>
          </header>
          <div class="case__grid">
            <div class="case__story">
              <div><span class="label">The need</span><p>Clients of a law chamber want to know where their case stands: its status, the next hearing and the latest papers. That information is private, so each client must see their own case and nothing else.</p></div>
              <div><span class="label">What I built</span><p>A public site that presents the chamber, a client portal and a staff portal. Clients sign in with their case number and a one-time secret code. Staff search cases by tender, case or file number and manage hearings, clients and documents.</p></div>
              <div><span class="label">How it works</span><ol class="case__flow"><li><span class="mono">01</span><strong>Client signs in</strong><span>with a case number and a one-time secret code</span></li><li><span class="mono">02</span><strong>Sees one case only</strong><span>status, next hearing, updates and shared papers</span></li><li><span class="mono">03</span><strong>Staff update the case</strong><span>hearings, clients and documents from the staff portal</span></li><li><span class="mono">04</span><strong>Records stay protected</strong><span>sensitive fields and papers are encrypted at rest</span></li></ol></div>
            </div>
            <aside class="case__side">
              <div class="case__facts"><div><strong>2</strong><span>private portals: client and staff</span></div><div><strong>AES-256</strong><span>encryption for client details and papers</span></div><div><strong>Audit</strong><span>full audit log, rate limits, checked uploads</span></div></div>
              <div><span class="label">Stack</span><div class="chips"><span class="chip">React + Vite</span><span class="chip">Express</span><span class="chip">MongoDB</span><span class="chip">Node.js</span><span class="chip">nginx</span><span class="chip">zod</span></div></div>
              <div class="proj__links"><a class="btn btn--primary" href="https://legal-lights.netlify.app/" target="_blank" rel="noopener">See the preview ↗</a><span class="mono proj__note">Code private · not yet in production</span></div>
            </aside>
          </div>
        </article>
        <div class="proj-grid proj-grid--lead" id="eng-research">
          <article class="proj proj--feature">
            <div class="proj__top"><span class="tag tag--leaf">Research → product · ONNX</span><span class="proj__status"><i aria-hidden="true"></i>Live</span></div>
            <h3>PlantSense AI: leaf disease checker</h3>
            <p>The thesis model as a free web app in English and Bangla. MaxViT-Tiny runs inside the browser as FP16 ONNX on WebAssembly, so leaf photos never leave the phone. A guava model runs in the same app.</p>
            <ul class="proj__pts">
              <li><b>Half the size, same answers</b> FP16 storage cut the model to 62.2 MB without changing a single test prediction</li>
              <li><b>Matched preprocessing</b> 224 × 224 input with ImageNet normalisation, checked pixel for pixel against Python</li>
            </ul>
            <div class="proj__links"><a class="btn btn--primary" href="https://plantsense-ai.vercel.app" target="_blank" rel="noopener">Open the app ↗</a><a class="btn" href="https://github.com/MdSaihanAlam/PlantSense-AI" target="_blank" rel="noopener">Code ↗</a><a class="proj__more" href="#plantsense">How it works</a></div>
          </article>
          <article class="proj proj--feature">
            <div class="proj__top"><span class="tag tag--cyan">TinyML · ESP32 · with Md Saihan Alam</span><span class="proj__status proj__status--wip"><i aria-hidden="true"></i>Prototype</span></div>
            <h3>NanoSense: fall-detection wristband</h3>
            <p>A 923-parameter model on an ESP32 spots falls in 2.9 ms with no internet, sounds a 15-second buzzer, then texts up to three family members with GPS, heart rate and SpO₂. A web dashboard shows live vitals and alert history.</p>
            <ul class="proj__pts">
              <li><b>24 of 29 simulated falls detected</b> early lab results; testing with more people is under way</li>
              <li><b>8× fewer false alarms</b> than a simple threshold detector</li>
            </ul>
            <div class="proj__links"><a class="btn btn--primary" href="#nanosense">See the live monitor</a><a class="btn" href="https://nanosense.vercel.app" target="_blank" rel="noopener">Dashboard ↗</a><a class="proj__more" href="#nanosense-video">Watch the demo</a></div>
          </article>
        </div>
        <p class="label proj-sub">More products</p>
        <article class="case" id="zatix" aria-labelledby="zatix-h">
          <header class="case__head">
            <span class="case__num">8.2</span>
            <div class="case__title">
              <div class="proj__top"><span class="tag">Node.js · own store</span><span class="proj__status proj__status--wip"><i aria-hidden="true"></i>In development</span></div>
              <h3 id="zatix-h">ZATIX: electronics accessories store</h3>
              <p class="case__sum">An English/Bangla shop for smart watches, earbuds, chargers and gadgets, built so that a faked payment is caught before an order ships.</p>
            </div>
          </header>
          <div class="case__grid">
            <div class="case__story">
              <div><span class="label">The need</span><p>Small online shops in Bangladesh take cash on delivery, bKash and Nagad. A screenshot of a payment is easy to fake, and stock can be sold twice while a customer is still paying.</p></div>
              <div><span class="label">What I built</span><p>A bilingual store with a bilingual admin panel. Customers order with an account or as a guest, pay by cash on delivery, bKash or Nagad, and follow each order from placed to delivered.</p></div>
              <div><span class="label">How it works</span><ol class="case__flow"><li><span class="mono">01</span><strong>Customer orders</strong><span>with an account or as a guest</span></li><li><span class="mono">02</span><strong>Stock is held</strong><span>for 30 minutes while an online payment is pending</span></li><li><span class="mono">03</span><strong>Server verifies</strong><span>amount, currency and transaction ID with bKash or SSLCommerz</span></li><li><span class="mono">04</span><strong>Order is tracked</strong><span>from placed to delivered; double payments are flagged for refund</span></li></ol></div>
            </div>
            <aside class="case__side">
              <div class="case__facts"><div><strong>38</strong><span>automated tests: orders, payments, accounts, tracking</span></div><div><strong>30 min</strong><span>stock hold for unpaid online orders</span></div><div><strong>2</strong><span>languages, for shoppers and admins</span></div></div>
              <div><span class="label">Stack</span><div class="chips"><span class="chip">Node.js</span><span class="chip">Express</span><span class="chip">bKash API</span><span class="chip">SSLCommerz</span><span class="chip">helmet</span><span class="chip">zod</span></div></div>
              <div class="proj__links"><span class="mono proj__note">Code private · not yet launched</span></div>
            </aside>
          </div>
        </article>
        <article class="case" id="kuasha" aria-labelledby="kuasha-h">
          <header class="case__head">
            <span class="case__num">8.3</span>
            <div class="case__title">
              <div class="proj__top"><span class="tag">Next.js · Supabase · 2026</span><span class="proj__status"><i aria-hidden="true"></i>Live</span></div>
              <h3 id="kuasha-h">KUASHA: bilingual clothing store</h3>
              <p class="case__sum">A full-stack store I built and deployed for a real winter-clothing business in Bangladesh.</p>
            </div>
          </header>
          <div class="case__grid">
            <div class="case__story">
              <div><span class="label">The need</span><p>The business needed to sell online in Bangla and English, take local payments, and manage its own products and orders.</p></div>
              <div><span class="label">What I built</span><p>A Next.js store with an English/Bangla switch, a PostgreSQL schema on Supabase for products, variants, orders, reviews and Q&amp;A, and an admin dashboard protected by Supabase Auth through Next.js middleware.</p></div>
              <div><span class="label">How it works</span><ol class="case__flow"><li><span class="mono">01</span><strong>Shopper browses</strong><span>in English or Bangla, reads reviews and asks questions</span></li><li><span class="mono">02</span><strong>Checks out</strong><span>cash on delivery or manual bKash/Nagad payment</span></li><li><span class="mono">03</span><strong>Gets an email</strong><span>order confirmation sent automatically over SMTP</span></li><li><span class="mono">04</span><strong>Admin manages</strong><span>products, variants and orders from a protected dashboard</span></li></ol></div>
            </div>
            <aside class="case__side">
              <div class="case__facts"><div><strong>Live</strong><span>store for a real business</span></div><div><strong>CI</strong><span>unit tests, production build and container smoke test on every push</span></div><div><strong>Docker</strong><span>multi-stage build, non-root user, health check</span></div></div>
              <div><span class="label">Stack</span><div class="chips"><span class="chip">Next.js</span><span class="chip">Supabase</span><span class="chip">PostgreSQL</span><span class="chip">Docker</span><span class="chip">GitHub Actions</span><span class="chip">SMTP</span></div></div>
              <div class="proj__links"><a class="btn btn--primary" href="https://kuashabd.netlify.app/" target="_blank" rel="noopener">Visit the live store ↗</a><span class="mono proj__note">Code on request</span></div>
            </aside>
          </div>
        </article>
        <article class="case" id="bookbazar" aria-labelledby="bookbazar-h">
          <header class="case__head">
            <span class="case__num">8.4</span>
            <div class="case__title">
              <div class="proj__top"><span class="tag">Django · Stripe · 2025</span><span class="proj__status proj__status--code"><i aria-hidden="true"></i>Open source</span></div>
              <h3 id="bookbazar-h">BookBazar: online bookstore</h3>
              <p class="case__sum">A complete Django bookstore, from accounts and catalogue to cart, coupons and payment.</p>
            </div>
          </header>
          <div class="case__grid">
            <div class="case__story">
              <div><span class="label">The need</span><p>A bookstore needs more than a product list: authors, publishers, categories inside categories, search, reviews, and a checkout that handles discounts and card payments.</p></div>
              <div><span class="label">What I built</span><p>A Django 4.2 store with email-based custom user accounts, nested categories (django-mptt), authors and publishers, search with pagination, reviews and wishlists, plus staff pages to add, edit and delete books.</p></div>
              <div><span class="label">How it works</span><ol class="case__flow"><li><span class="mono">01</span><strong>Reader finds a book</strong><span>by category, author or search</span></li><li><span class="mono">02</span><strong>Adds to cart</strong><span>applies a coupon code at checkout</span></li><li><span class="mono">03</span><strong>Pays</strong><span>with Stripe in test mode</span></li><li><span class="mono">04</span><strong>Every push is tested</strong><span>26 automated tests run on GitHub Actions</span></li></ol></div>
            </div>
            <aside class="case__side">
              <div class="case__facts"><div><strong>26</strong><span>automated tests on every push</span></div><div><strong>Stripe</strong><span>test-mode checkout with coupons</span></div><div><strong>.env</strong><span>secrets moved out of the code</span></div></div>
              <div><span class="label">Stack</span><div class="chips"><span class="chip">Django 4.2</span><span class="chip">Python</span><span class="chip">SQLite</span><span class="chip">Stripe</span><span class="chip">django-mptt</span><span class="chip">GitHub Actions</span></div></div>
              <div class="proj__links"><a class="btn btn--primary" href="https://github.com/zatrabbi/Django-project-Bookbazar-E-Commerce-platform.-" target="_blank" rel="noopener">Code on GitHub ↗</a></div>
            </aside>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="s" id="about" aria-labelledby="h-about">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§9</span>
        <h2 id="h-about">About &amp; skills</h2>
      </div>
      <div class="s-body">
        <div class="about">
          <div class="prose">
            <p>I have defended and submitted my B.Sc. thesis in Computer Science and Engineering at Dhaka International University (2022–2026). I work where software engineering meets machine learning: computer vision for agriculture, tiny on-device models for health, and full-stack products people actually use.</p>
            <p>I like problems where a model or a system has to survive outside the notebook: messy field photos, careful datasets, real payments and users on low-end phones. Next, I am looking for graduate study and for research or engineering roles in machine learning and computer vision.</p>
          </div>
          <div class="about__card">
            <span class="label">In short</span>
            <ul>
              <li><b>Research</b> 4,436-image dataset, 10-model benchmark, YOLO11 pilot</li>
              <li><b>Engineering</b> 4 web systems, 1 ML web app, 1 TinyML wearable</li>
              <li><b>Teaching</b> private tutor since April 2024</li>
              <li><b>Community</b> Youth Organizer, BFTUC (an ITUC affiliate)</li>
            </ul>
            <a class="btn btn--primary btn--cv" href="Zubayer-Ahmad-CV.pdf" download><span aria-hidden="true">↓</span> Download CV (PDF)</a>
          </div>
        </div>
        <p class="label skills-h">Skills</p>
        <div class="skills">
<div class="skill"><span class="label">Programming</span><div class="chips"><span class="chip">Python</span><span class="chip">JavaScript</span><span class="chip">SQL</span><span class="chip">HTML / CSS</span></div></div>
<div class="skill"><span class="label">Frameworks</span><div class="chips"><span class="chip">Django</span><span class="chip">React</span><span class="chip">Next.js</span><span class="chip">Express</span><span class="chip">Bootstrap</span></div></div>
<div class="skill"><span class="label">Back end &amp; data</span><div class="chips"><span class="chip">PostgreSQL / Supabase</span><span class="chip">MongoDB</span><span class="chip">SQLite</span><span class="chip">Stripe</span><span class="chip">bKash · SSLCommerz</span><span class="chip">SMTP email</span></div></div>
<div class="skill"><span class="label">DevOps</span><div class="chips"><span class="chip">Docker</span><span class="chip">GitHub Actions</span><span class="chip">Git / GitHub</span><span class="chip">Vercel</span><span class="chip">Netlify</span><span class="chip">Linux / macOS shell</span></div></div>
<div class="skill"><span class="label">Machine learning</span><div class="chips"><span class="chip">PyTorch</span><span class="chip">timm</span><span class="chip">YOLO11</span><span class="chip">Grad-CAM</span><span class="chip">ONNX</span><span class="chip">Label Studio</span><span class="chip">Roboflow</span><span class="chip">Kaggle</span><span class="chip">TinyML / ESP32</span></div></div>
<div class="skill skill--office"><span class="label">Office &amp; documents</span><div class="chips"><span class="chip">MS Word</span><span class="chip">MS Excel</span><span class="chip">MS PowerPoint</span><span class="chip">Google Docs · Sheets · Slides</span><span class="chip">Canva</span><span class="chip">Reports &amp; presentations</span><span class="chip">Formal documents</span></div></div>
<div class="skill"><span class="label">Languages</span><div class="chips"><span class="chip">Bangla · native</span><span class="chip">English · working proficiency</span><span class="chip">Public speaking &amp; debate</span></div></div>
        </div>
      </div>
    </div>
  </section>

  <section class="s" id="experience" aria-labelledby="h-exp">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§10</span>
        <h2 id="h-exp">Education &amp; experience</h2>
        <p>Where I studied, where I have worked, and what I did outside the classroom.</p>
      </div>
      <div class="s-body">
        <div class="tl-grid">
          <div>
            <p class="label tl-h">Education</p>
            <ol class="tl">
              <li><span class="tl__when">2022 – 2026</span><strong>B.Sc. in Computer Science &amp; Engineering</strong><span class="tl__where">Dhaka International University</span><span class="tl__badge">CGPA 3.34 / 4.00</span><span class="tl__note">Thesis defended and submitted, November 2026</span></li>
              <li><span class="tl__when">2020</span><strong>Higher Secondary Certificate (HSC), Science</strong><span class="tl__where">Chunarughat Govt Degree College</span><span class="tl__badge">GPA 5.00 / 5.00</span></li>
              <li><span class="tl__when">2018</span><strong>Secondary School Certificate (SSC)</strong><span class="tl__where">Masud Chowdhury School and College</span><span class="tl__badge">GPA 5.00 / 5.00</span></li>
            </ol>
          </div>
          <div>
            <p class="label tl-h">Experience</p>
            <ol class="tl">
              <li><span class="tl__when">Jan 2025 – Jul 2026</span><strong>Youth Organizer</strong><span class="tl__where">Bangladesh Free Trade Union Congress (BFTUC), Dhaka · an affiliate of the International Trade Union Confederation (ITUC)</span><span class="tl__note">Prepared documents, reports, project work and presentations as part of a team, and delivered them on time.</span></li>
              <li><span class="tl__when">Apr 2024 – present</span><strong>Private Tutor</strong><span class="tl__where">Dhaka · in person and online</span><span class="tl__note">Explain lessons in simple steps and set exams to track each student's progress.</span></li>
              <li><span class="tl__when">Client work</span><strong>Computer Operator &amp; web developer</strong><span class="tl__where">Legal Lights law chamber, Dhaka</span><span class="tl__note">Prepared formal legal documents, and am building the chamber's website and case portal (<a href="#legal-lights">see 8.1</a>).</span></li>
            </ol>
          </div>
        </div>
        <div class="extra">
          <div><span class="label">Leadership</span><ul><li>Joint Secretary, Debating Club, Dept. of CSE, DIU</li><li>Member, Programming Club, Dept. of CSE, DIU</li><li>Youth Organizer, BFTUC (ITUC affiliate)</li></ul></div>
          <div><span class="label">Training</span><ul><li>Advanced English Course, Centre for Excellence in Career Development (CECD), DIU · Jan–Apr 2026</li><li>University Activation Programme 2025 (Innovation &amp; Entrepreneurship), iDEA Project, Bangladesh Computer Council</li></ul></div>
          <div><span class="label">Awards</span><ul><li>Best Debater, upazila-level competition (HSC)</li><li>Best Speaker in school debating, including once before the head of the Anti-Corruption Commission, Sylhet Division</li><li>Best Written Work, college science fair</li></ul></div>
        </div>
      </div>
    </div>
  </section>

  <section class="s" id="contact" aria-labelledby="h-contact">
    <div class="wrap">
      <div class="s-head">
        <span class="s-num">§11</span>
        <h2 id="h-contact">Contact</h2>
        <p>Open to graduate study, research collaboration and machine learning or software roles. Email is the fastest way to reach me.</p>
      </div>
      <div class="s-body">
        <div class="contact-main">
          <div>
            <span class="label">Email</span>
            <a class="contact-mail" href="mailto:zubayer.ahmad.cs@gmail.com">zubayer.ahmad.cs@gmail.com</a>
          </div>
          <div class="contact-actions">
            <a class="btn btn--primary" href="mailto:zubayer.ahmad.cs@gmail.com">Send an email</a>
            <a class="btn btn--cv" href="Zubayer-Ahmad-CV.pdf" download><span aria-hidden="true">↓</span> CV (PDF)</a>
            <button type="button" class="btn" id="copy-mail" data-mail="zubayer.ahmad.cs@gmail.com">Copy address</button>
            <span class="mono copy-ok" id="copy-ok" aria-live="polite"></span>
          </div>
        </div>
        <div class="contact">
          <a href="https://www.linkedin.com/in/zubayer-ahmad/" target="_blank" rel="noopener"><span class="label">LinkedIn</span>in/zubayer-ahmad ↗</a>
          <a href="https://github.com/zatrabbi" target="_blank" rel="noopener"><span class="label">GitHub</span>zatrabbi ↗</a>
          <div><span class="label">Based in</span>Dhaka, Bangladesh · UTC+6</div>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <span>© 2026 Zubayer Ahmad (Zubayer, zatrabbi) · <a href="https://www.linkedin.com/in/zubayer-ahmad/" rel="me noopener" target="_blank">LinkedIn</a> · <a href="https://github.com/zatrabbi" rel="me noopener" target="_blank">GitHub</a></span>
    <span>Papaya leaf disease research · Dhaka, Bangladesh</span>
  </div>
</footer>
'''
HTML += '\n<script>\n' + JS + MODEJS + NAVJS + '</script>\n'
(here / "content.html").write_text(HTML, encoding="utf-8")
print("content.html written")
