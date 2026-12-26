# Edit content here, then run: python3 build.py
import pathlib
OUT=pathlib.Path(__file__).resolve().parent
GH='https://github.com/redsorceressss'; MAIL='sreenidhiforwork@gmail.com'
def a(u,t): return f'<a href="{u}">{t}</a>'
def fig(f,c): return f'<figure><img src="img/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>'
def row(h,b,id=''): return f'<section class="row" id="{id}"><h2>{h}</h2><div>{b}</div></section>'
def page(file,title,desc,body):
    nav=''.join(a('index.html#'+i,t) for i,t in [('experience','Experience'),('projects','Projects'),('skills','Skills'),('contact','Contact')])
    (OUT/file).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css">
<script>try{{let t=localStorage.theme;if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head><body><a class="skip" href="#main">Skip to content</a>
<header><a href="index.html">D.V. Sreenidhi</a><nav aria-label="Main">{nav}<button id="t">Change theme</button></nav></header><main id="main">{body}</main>
<footer><p>© 2026 D.V. Sreenidhi</p><p>{a('privacy.html','Privacy')}</p></footer>
<script>document.getElementById('t').onclick=()=>{{let r=document.documentElement,d=r.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'),n=d=='dark'?'light':'dark';r.dataset.theme=n;try{{localStorage.theme=n}}catch(e){{}}}}</script></body></html>''')

# Add a project: append one entry, then run the script.
P=[
dict(f='kalasetu.html',n='KalaSetu',s='A platform for Indian heritage crafts and the artisans who make them, with price estimation and Kannada speech input.',meta='Full stack and machine learning. In development since September.',img='kala-home.jpg',
links=[(GH+'/KalaSetu','GitHub repository'),('https://kalasetu-7y6n.onrender.com','Live site'),('https://youtu.be/ouG6S4th2M4','Demo video')],
body=[('Problem','<p>Traditional craftspeople need a way to describe, price and show their work to buyers who may not share their language. KalaSetu brings listing, pricing, translation and craft stories into one place.</p>'),
('Architecture','<p>A web frontend with a Node server that handles the Bhashini calls, and a Python FastAPI service that serves the pricing model over REST. There is also an Android implementation.</p>'),
('Pricing model','<p>TF-IDF on text, one-hot encoding for categories and scaling for numeric fields, feeding Ridge regression (alpha 8). Evaluated on a 20% held-out split.</p><dl><dt>Mean absolute error</dt><dd>₹127.67</dd><dt>Root mean squared error</dt><dd>₹357.24</dd><dt>R²</dt><dd>0.8046</dd></dl><p>RMSE is much larger than MAE, which suggests a smaller number of items with large errors.</p>'+fig('kala-price.jpg','Price breakdown and model estimate')),
('Speech and translation','<p>Bhashini provides speech recognition for Kannada and Kannada to English translation. The interface supports Kannada, Hindi, Bengali, Telugu and Tamil.</p>'+fig('kala-speech.jpg','Bhashini translation')+fig('kala-share.jpg','Share your craft flow')),
('Still in progress','<p>Building and normalising a structured dataset of crafts and pottery across India. Craft trend forecasting is a future goal and is not built.</p>')]),
dict(f='succession.html',n='SUCCESSION',s='A dual-custody gold ledger that keeps records and handovers traceable between jewellers, karigars and assayers.',meta='Team TheMentalist, Tech 4 Bharat Hackathon 2026. Working prototype.',img='succession.jpg',
links=[(GH+'/SUCCESSION','GitHub repository')],
body=[('Problem','<p>Gold passes between several hands. Each party needs to see what was recorded, confirm it or dispute it, and trace later corrections.</p>'),
('Architecture','<p>Python and FastAPI, SQLAlchemy and Pydantic, JWT authentication, Alembic migrations and SQLite in development, with a JavaScript progressive web app frontend. Weight calculations use decimal arithmetic.</p>'),
('Workflow','<p>Role-based records with version history, evidence, confirmation and correction, disputes, independent verification and controlled settlement.</p>'),
('Assistive AI','<p>Heuristic OCR for scale photos, rule-based parsing of Hindi and Kannada voice drafts, BM25 retrieval over policy documents and an advisory agent that cannot approve or settle anything.</p>'),
('Engineering decision','<p>Financial decisions stay with people. Unreadable scale photos are reported as unreadable and need manual confirmation.</p>'),
('Status and limits','<p>The repository README reports 177 passing Python tests. The scale OCR has no measured in-domain accuracy, live language model connectivity is unverified, and PostgreSQL has not been runtime validated.</p>')])]

for p in P:
    l=' '.join(a(*x) for x in p['links'])
    page(p['f'],p['n']+' | D.V. Sreenidhi',p['s'],f'<div class="hero"><h1>{p["n"]}</h1><p class="lead">{p["s"]}</p><p>{p["meta"]}</p><p class="links">{l}</p></div>'+(fig(p['img'],p['n']+' home screen') if p['img'] else '')+''.join(row(*x) for x in p['body']))

proj=''.join(f'<article class="proj"><h3>{a(p["f"],p["n"])}</h3><p class="lead">{p["s"]}</p><p>{p["meta"]}</p>'+(fig(p['img'],p['n']+' home screen') if p['img'] else '')+'</article>' for p in P)
skills=''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k,v in [('Used in projects','Python, FastAPI, REST APIs, scikit-learn, JavaScript, Bhashini'),('Programming','Python, C++, Java, C'),('Web','HTML, CSS, JavaScript'),('Data','NumPy, Pandas, SQL, data analysis'),('ML and AI study','Machine learning, PyTorch, NLP, transformers, LLMs, RAG, vector databases, AI agents'),('Tools','Git, GitHub, VS Code'),('Core CS','Data structures and algorithms, problem solving'),('Currently learning','AI security, ML security, adversarial machine learning, secure AI systems')])
body=f'''<div class="hero home"><img class="me" src="img/portrait.jpg" alt="D.V. Sreenidhi" width="620" height="620"><h1>D.V.<br>Sreenidhi</h1><p class="lead">I build web applications and machine learning features, including a craft price model and a Kannada speech flow for KalaSetu.</p><p>Second-year Computer Science (AI &amp; ML) student at Global Academy of Technology, Bengaluru. Web Developer at BRIO Overseas LLP.</p><p class="links">{a('#projects','See projects')} {a('#experience','See experience')} {a(GH,'GitHub')}</p></div>'''
body+=row('About','<p>I like problems where software has to deal with real people and imperfect inputs: a spoken Kannada sentence, a blurry scale photo, a record two parties must agree on. My long-term interest is securing AI systems.</p>')
body+=row('Experience',f'''<h3>Web Developer, BRIO Overseas LLP</h3><p>December 2026 to present</p><p>Working on the website for a merchant exporter of food and non-food goods. It has a searchable product catalogue, a quote request form and light and dark themes.</p>{fig('brio-home.jpg','BRIO Overseas home page')}<div class="pair">{fig('brio-products.jpg','Product catalogue')}{fig('brio-quote.jpg','Quote request form')}</div>
<h3>Marketing Intern, DataSphere EduSolutions</h3><p>February 2026 to May 2026</p><p>Maintained the Google Business Profile and WordPress website, updated web pages, planned and published daily content and supported online brand management.</p>''','experience')
body+=row('Projects',proj,'projects')+row('Skills',f'<dl>{skills}</dl>','skills')
body+=row('Education','<h3>B.E. CSE (AI &amp; ML), Global Academy of Technology</h3><p>September 2025 to July 2029. CGPA 9.43.</p><p>Class XII, Karnataka State Board, Aakash Institute Integrated GR PU College, 2024: 87%.<br>Class X, ICSE, Sri Krishna International School, 2022: 93%.</p><p>Shortlisted for Smart India Hackathon 2026.</p>')
body+=row('Beyond engineering','<p>I also write fiction, and have won prizes in fiction writing competitions.</p>')
body+=row('Contact',f'<p class="lead">{a("mailto:"+MAIL,MAIL)}</p><p class="links">{a(GH,"GitHub")}</p>','contact')
page('index.html','D.V. Sreenidhi | Web development and AI/ML','Engineering portfolio of D.V. Sreenidhi: experience, KalaSetu, SUCCESSION and skills.',body)
page('privacy.html','Privacy | D.V. Sreenidhi','Privacy information for this portfolio.','<div class="hero"><h1>Privacy</h1><p>This site has no analytics, forms or advertising cookies. Your theme choice is stored in your browser. Fonts load from Google Fonts and the site is hosted on GitHub Pages, so those providers may receive technical data such as your IP address. If you email me, I use your message to reply.</p></div>')
