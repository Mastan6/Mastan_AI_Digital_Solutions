import base64
from pathlib import Path
from datetime import datetime
from urllib.parse import quote

import streamlit as st

ASSETS = Path(__file__).resolve().parent / "assets"

st.set_page_config(page_title="Mastan AI Digital Solutions", page_icon="✨",
                   layout="wide", initial_sidebar_state="collapsed")

# ============================ EDIT THESE DETAILS ============================
BRAND = "Mastan AI Digital Solutions"
EMAIL = "mastanvali6.shaik@gmail.com"
PHONE_TEXT = "+91 86863 62003"
WHATSAPP = "918686362003"
LOCATION = "Hyderabad, India"
LINKEDIN = "https://www.linkedin.com/in/mastanvali-shaik-26b87536/"
INSTAGRAM = "https://www.instagram.com/mastanvali6.shaik/"
YOUTUBE = "https://www.youtube.com/@MastanAIWonderStudio/"

# Paste your best YouTube video links here, e.g. ("Birthday song", "https://youtu.be/XXXX")
FEATURED_VIDEOS = []

# AI Trainer courses: change these to what you actually teach
COURSES = [
    ("Beginner", "AI Basics for Everyone", "మొదటిసారి AI వాడేవారి కోసం",
     ["What AI tools can do", "Writing good prompts", "AI for daily work"]),
    ("Creator", "AI Images & Video Creation", "Content creators కోసం",
     ["AI images and posters", "Short videos", "Songs and voiceovers"]),
    ("Professional", "AI Automation & Agents", "Developers మరియు business teams కోసం",
     ["n8n workflows", "Python with AI APIs", "Building a simple AI agent"]),
]

# (emoji, title, description, image)
PILLARS = [
    ("🎓", "AI Trainings", "Hands-on sessions in Telugu or English, from your first prompt to your first project.", "project_web_dashboard.jpg"),
    ("🎬", "AI Videos", "Promo videos, personalised songs, birthday and festival wishes, tributes and posters.", "project_ai_creative.jpg"),
    ("⚡", "Workflows & Agents", "n8n workflows, voice assistants and AI agents that handle repetitive work.", "project_automation.jpg"),
]

# (tag, title, audience, topics): change to what you actually teach
PROGRAMS = [
    ("START HERE", "AI Telugu Bootcamp", "Students, Homemakers, Job Seekers, Influencers, Teachers, Coaches, Business Owners",
     ["Power of ChatGPT / LLMs", "Image Creation using AI", "Video Creations", "Social Media Content",
      "YouTube Mastery using AI", "Money Making using AI", "Designing Masterclass", "Website Design & App Development"]),
    ("PRO", "Workflows & AI Agents", "Students, Developers and Business Owners",
     ["n8n workflows", "Python with AI APIs", "Build your first agent"]),
]

WHY = [
    ("💻", "Software background", "I come from software, so I explain how things work, not only which button to press."),
    ("🗣️", "In your language", "Learn in Telugu or English, with simple everyday examples."),
    ("🛠️", "Learn by building", "Every session ends with something you made yourself."),
    ("🎨", "Creator experience", "I run AI Wonder Studio, my own Telugu AI video channel."),
]

FAQS = [
    ("నాకు coding రాదు. నేను AI నేర్చుకోవచ్చా?", "అవును. AI నేర్చుకోవడానికి coding అవసరం లేదు."),
    ("Which language are the sessions in?", "Telugu or English."),
    ("Do you make videos for events?", "Yes: birthdays, anniversaries, festivals, campaigns and tributes."),
    ("Can you build an AI agent for my school or business?", "Yes. The scope depends on the languages and integrations you need."),
    ("What are the fees and timings?", "Send a WhatsApp message and I will share the current details."),
]
# ===========================================================================


def img(name):
    path = ASSETS / name
    mime = "webp" if path.suffix == ".webp" else "jpeg"
    return f"data:image/{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def show(markup):
    # Blank or indented lines would be shown as code by Markdown, so strip them
    st.markdown("".join(line.strip() + " " for line in markup.splitlines() if line.strip()),
                unsafe_allow_html=True)


def wa(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def heading(anchor, kicker, title, accent, desc=""):
    show(f'<div class="head" id="{anchor}"><div class="kicker">{kicker}</div><h2>{title} <em>{accent}</em></h2><p>{desc}</p></div>')


show("""<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700;800&family=Inter:wght@400;500;600;700&family=Noto+Sans+Telugu:wght@400;600;700;800&display=swap');
:root{--bg:#09070f;--card:#15111f;--line:#2b2440;--muted:#b4adc6;--grad:linear-gradient(95deg,#8b5cf6,#ec4899 50%,#ff9f43)}
html{scroll-behavior:smooth}
.stApp{background:radial-gradient(circle at 10% 0%,#24104a 0,transparent 30%),radial-gradient(circle at 95% 35%,#3a0d33 0,transparent 25%),var(--bg);color:#f6f4fb;font-family:'Inter','Noto Sans Telugu',sans-serif}
.block-container{max-width:1180px;padding:1rem 1rem 3rem}
header[data-testid="stHeader"],#MainMenu,footer,div[data-testid="stToolbar"]{display:none}
.stApp a{text-decoration:none}
.stApp h1,.stApp h2,.stApp h3{font-family:'Sora','Noto Sans Telugu',sans-serif;color:#fff;padding:0}
.stApp h1 a,.stApp h2 a,.stApp h3 a{display:none}
.stApp em{font-style:italic;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.12em}
.nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;padding:12px 22px;border:1px solid var(--line);border-radius:999px;background:rgba(21,17,31,.85)}
.nav b{font:800 20px 'Sora',sans-serif}.nav div{display:flex;gap:20px;flex-wrap:wrap;align-items:center}
.stApp .nav a{color:#d9d4e8;font-size:14px;font-weight:600}
.stApp a.btn{display:inline-block;text-align:center;padding:13px 24px;border-radius:999px;font-weight:700;font-size:14px;background:var(--grad);color:#fff;box-shadow:0 8px 26px rgba(236,72,153,.3);transition:transform .2s}
.stApp a.btn:hover{transform:translateY(-3px)}
.stApp a.btn.ghost{background:transparent;box-shadow:none;border:1px solid #5b4f7c}
.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:center;padding:56px 0 34px}
.chip{display:inline-block;border:1px solid var(--line);background:var(--card);border-radius:999px;padding:8px 16px;font-size:13px;font-weight:600;color:#ffc38a}
.stApp .hero h1{font-size:clamp(40px,6vw,72px);line-height:1.12;margin:20px 0 8px}
.hero h4{font-size:22px;color:#fff;margin:0 0 10px}
.hero p{color:var(--muted);font-size:17px;line-height:1.75;max-width:580px}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.photo{position:relative;padding:4px;border-radius:200px 200px 28px 28px;background:var(--grad);box-shadow:0 0 80px rgba(139,92,246,.45)}
.photo img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;border-radius:196px 196px 25px 25px}
.badge{position:absolute;background:#fff;color:#16102a;border-radius:14px;padding:11px 16px;font-weight:800;font-size:13px;box-shadow:0 10px 30px rgba(0,0,0,.4);animation:float 4s ease-in-out infinite}
.badge.one{left:-18px;top:45%}.badge.two{right:-10px;bottom:28px;animation-delay:2s}
@keyframes float{50%{transform:translateY(-10px)}}
.ticker{overflow:hidden;background:var(--grad);border-radius:14px;padding:13px 0;white-space:nowrap;font-weight:800}
.ticker div{display:inline-block;animation:slide 25s linear infinite}@keyframes slide{to{transform:translateX(-50%)}}
.head{text-align:center;padding:78px 0 28px}.stApp .head h2{font-size:clamp(29px,3.6vw,46px);margin:10px 0}.head p{color:var(--muted);max-width:680px;margin:0 auto;line-height:1.7}
.kicker{color:#ff9f43;font-size:12px;font-weight:800;letter-spacing:3px;text-transform:uppercase}
.grid{display:grid;gap:20px;grid-template-columns:repeat(3,1fr)}.grid.four{grid-template-columns:repeat(4,1fr)}.grid.two{grid-template-columns:repeat(2,1fr);max-width:860px;margin:0 auto}
.card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px;transition:.25s}
.card:hover{transform:translateY(-6px);border-color:#ec4899;box-shadow:0 18px 44px rgba(139,92,246,.25)}
.stApp .card h3{font-size:19px;margin:12px 0 8px}.card p,.card li{color:var(--muted);font-size:14px;line-height:1.75}
.ico{font-size:30px}
.pillar{padding:0;overflow:hidden}.pillar img{width:100%;height:210px;object-fit:cover;display:block}.pillar div{padding:22px 26px}
.num{position:absolute;top:14px;left:16px;background:var(--grad);border-radius:10px;padding:5px 12px;font-weight:800}
.course{display:flex;flex-direction:column}.course ul{flex:1;padding-left:18px}
.tag{align-self:flex-start;background:var(--grad);border-radius:999px;padding:5px 13px;font-size:11px;font-weight:800;letter-spacing:1px}
.band{margin-top:80px;text-align:center;padding:50px 24px;border-radius:30px;background:linear-gradient(120deg,#5b21b6,#be185d 60%,#ea580c)}
.stApp .band h2{font-size:clamp(27px,3.4vw,42px)}.band p{color:#ffe9f4}.band .btns{justify-content:center}
.stApp .band a.btn{background:#fff;color:#4c1070}.stApp .band a.btn.ghost{background:transparent;color:#fff;border-color:#fff}
.videos a{display:block;color:#fff}.videos img{width:100%;border-radius:16px}
div[data-testid="stExpander"] details{background:var(--card);border-color:var(--line);border-radius:14px}
div[data-testid="stExpander"] summary,div[data-testid="stExpander"] p{color:#f6f4fb}
div[data-testid="stForm"]{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px}
.stApp label,.stApp label p{color:#f6f4fb}
/* Text boxes: the border is on the box itself; wrappers draw nothing and clip nothing */
.stApp [data-testid="stTextInput"] div,.stApp [data-testid="stTextArea"] div{border:0!important;border-radius:0!important;box-shadow:none!important;outline:0!important;background:transparent!important;overflow:visible!important;height:auto!important;max-height:none!important}
.stApp [data-testid="stTextInput"] input,.stApp [data-testid="stTextArea"] textarea{box-sizing:border-box!important;display:block!important;width:100%!important;margin:0!important;padding:12px 14px!important;background:#0f0c18!important;border:1.5px solid #8f83b8!important;border-radius:12px!important;box-shadow:none!important;outline:0!important;color:#fff!important;-webkit-text-fill-color:#fff;caret-color:#fff}
.stApp [data-testid="stTextInput"] input:focus,.stApp [data-testid="stTextArea"] textarea:focus{border-color:#ec4899!important}
.stApp div[data-baseweb="select"]>div{background:#0f0c18!important;border:1.5px solid #8f83b8!important;border-radius:12px!important}
.stApp div[data-baseweb="select"] *{color:#fff}
.stApp div[data-testid="stFormSubmitButton"] button,.stApp div[data-testid="stLinkButton"] a{background:var(--grad);border:0;color:#fff;font-weight:700;border-radius:999px}
.foot{border-top:1px solid var(--line);margin-top:60px;padding:30px 0 60px;text-align:center;color:var(--muted);font-size:13px;line-height:2.2}
.stApp .foot a{color:#ffb86b;margin:0 10px}
.stApp a.float{position:fixed;right:18px;bottom:18px;z-index:999;background:#16a34a;color:#fff;border-radius:999px;padding:13px 20px;font-weight:700}
@media(max-width:860px){.hero,.grid,.grid.four,.grid.two{grid-template-columns:1fr}.hero{padding-top:30px}.photo{margin:0 18px}.nav{border-radius:20px}}
@media(prefers-reduced-motion:reduce){.badge,.ticker div{animation:none}}
</style>""")

# Navigation and hero
show(f"""
<div class="nav"><b>Mastan<em>AI.</em></b><div>
<a href="#story" target="_self">My Story</a><a href="#do" target="_self">What I Do</a><a href="#trainings" target="_self">Trainings</a>
<a href="#videos" target="_self">Videos</a><a href="#faq" target="_self">FAQ</a><a class="btn" href="#contact" target="_self">Join / Enquire</a>
</div></div>
<div class="hero">
<div>
<span class="chip">AI Trainer · Video Creator · Automation Builder</span>
<h1>Hi, I'm <em>Mastan</em></h1>
<h4>మీ ఆలోచనలకు AI తో రూపం.</h4>
<p>I teach AI in simple language, create AI videos, and build workflows and agents that save you time.</p>
<div class="btns"><a class="btn" href="#trainings" target="_self">🎓 Learn From Me</a>
<a class="btn ghost" href="{wa('Hi Mastan, I would like to book a call.')}" target="_blank">📞 Book a Call</a></div>
</div>
<div class="photo"><img src="{img('mastan_portrait.webp')}" alt="Mastan">
<div class="badge one">🤖 AI Agents</div><div class="badge two">🎓 AI Trainer</div></div>
</div>
<div class="ticker"><div>{"✦ AI Trainings &nbsp; ✦ AI Videos &nbsp; ✦ Prompt Writing &nbsp; ✦ n8n Workflows &nbsp; ✦ AI Agents &nbsp; ✦ Voice Assistants &nbsp; ✦ Python &nbsp; ✦ Websites &nbsp; " * 4}</div></div>
""")

heading("story", "My Story", "Technology made", "simple",
        "I am a software professional passionate about AI and creativity. My aim is to make AI useful for everyone: Students, Homemakers, Job Seekers, Influencers, Teachers, Coaches, Creators and Business Owners, in a language they are comfortable with.")
show('<div class="grid">' + "".join(
    f'<div class="card"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in [
        ("🧭", "What I believe", "AI should be understandable and useful, not confusing."),
        ("🚀", "What I am building", "Trainings and Smart AI Automation Solutions."),
        ("🤝", "Who I help", "Students, Homemakers, Job Seekers, Influencers, Content Creators, Teachers, Coaches, Creators, Business Owners, Schools and Small Businesses.")]) + "</div>")

heading("do", "What I Do", "Learn, Create &", "Automate")
show('<div class="grid">' + "".join(
    f'<div class="card pillar"><span class="num">0{n}</span><img src="{img(f)}" alt="{t}"><div><h3>{i} {t}</h3><p>{d}</p></div></div>'
    for n, (i, t, d, f) in enumerate(PILLARS, 1)) + "</div>")

heading("trainings", "Trainings", "Choose your", "AI journey", "Pick the program that matches where you are today.")
show('<div class="grid two">' + "".join(
    f'<div class="card course"><span class="tag">{tag}</span><h3>{t}</h3><p>{who}</p><ul>{"".join(f"<li>{x}</li>" for x in topics)}</ul>'
    f'<a class="btn" href="{wa("Hi Mastan, I want to join: " + t)}" target="_blank">Join now</a></div>'
    for tag, t, who, topics in PROGRAMS) + "</div>")

heading("why", "Why Choose Me", "Ideas into", "impact")
show('<div class="grid four">' + "".join(
    f'<div class="card"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in WHY) + "</div>")

show(f"""<div class="band" id="videos"><h2>AI Wonder Studio 🎬</h2>
<p>AI videos, personalised songs, motivation, interesting facts and prompt tutorials in Telugu.</p>
<div class="btns"><a class="btn" href="{YOUTUBE}" target="_blank">▶ Watch on YouTube</a>
<a class="btn ghost" href="{wa('Hi Mastan, I need a video.')}" target="_blank">Order a video</a></div></div>""")
if FEATURED_VIDEOS:
    cards = ""
    for title, url in FEATURED_VIDEOS:
        vid = url.split("v=")[-1].split("/")[-1].split("?")[0].split("&")[0]
        cards += f'<a href="{url}" target="_blank"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="{title}">{title}</a>'
    show(f'<div class="grid videos" style="margin-top:20px">{cards}</div>')

heading("faq", "FAQ", "Common", "questions")
for q, a in FAQS:
    with st.expander(q):
        st.write(a)

heading("contact", "Join / Enquire", "Tell me what you want to", "build or learn")
_, mid, _ = st.columns([0.15, 0.7, 0.15])
with mid:
    with st.form("enquiry"):
        name = st.text_input("Your name *")
        email = st.text_input("Email *")
        mobile = st.text_input("Mobile No *")
        topic = st.selectbox("I am interested in", ["AI Training", "AI Videos", "Workflow Automation", "AI Agents", "Website", "Other"])
        message = st.text_area("Your message *", height=110)
        ready = st.form_submit_button("Prepare WhatsApp message", use_container_width=True)
    if ready:
        if all(v.strip() for v in (name, email, mobile, message)):
            st.link_button("Send on WhatsApp ➜", wa(f"Hi Mastan, I am {name.strip()}.\nEmail: {email.strip()}\nMobile: {mobile.strip()}\nInterested in: {topic}\n{message.strip()}"), use_container_width=True)
        else:
            st.error("Please fill in all the fields marked *.")

show(f"""<div class="band"><h2>Ready to start your AI journey?</h2>
<div class="btns"><a class="btn" href="{wa('Hi Mastan, I want to learn AI.')}" target="_blank">💬 Message me</a></div></div>
<div class="foot"><b>{BRAND}</b><br>{PHONE_TEXT} · {EMAIL} · {LOCATION}<br>
<a href="{LINKEDIN}" target="_blank">LinkedIn</a><a href="{INSTAGRAM}" target="_blank">Instagram</a><a href="{YOUTUBE}" target="_blank">YouTube</a><br>
© {datetime.now().year} {BRAND}</div>
<a class="float" href="{wa('Hi Mastan')}" target="_blank">💬 WhatsApp</a>""")
