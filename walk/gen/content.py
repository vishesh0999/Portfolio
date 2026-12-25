SITE=BASE or 'https://visheshprajapati.com/new/'
ROBOTS='<meta name="robots" content="noindex">' if '/new/' in SITE else ''
ARROW='<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M2 8h11M8.5 3.5 13 8l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>'
w1=r1[CL]; al=r4['approval_replay']['all']
STUDIES=[
 dict(id='shopmind',name='ShopMind',q='How much should a shopping agent do alone?',f=f"A customer's yes came before {pc(w1['wrong_changes_after_a_chat_yes']/w1['wrong_changes'])} of one agent's wrong changes, and before {pc(w1['right_changes_after_a_chat_yes']/w1['right_changes'])} of its right ones. A second run that had to match cut wrong changes by {pc(1-w1['policies'][TWO]['wrong_change_per_100_requests']/w1['policies'][YES]['wrong_change_per_100_requests'])}.",cap='115 requests, each tried eight times. The top row was solved at least once. The bottom row was solved every time.'),
 dict(id='evalpilot',name='EvalPilot',q='Is this AI assistant ready to release?',f=f"A 20-question test passes a bad release {pc(sb['n=20']['point'])} of the time. My release gate judges each task on its own and looks at the worst likely error rate.",cap='2,937 GPT-4 answers checked by people. A bright dot is an answer that made something up.'),
 dict(id='modelrouter',name='ModelRouter',q='When is the expensive AI model worth it?',f=f"Once one wrong answer costs more than about {100*r3['money']['break_even_cost_of_a_wrong_answer']:.1f} cents, at the prices in the study. Near that point the best mix of two models saves about 10%. Everywhere else it saves less.",cap='1,319 maths questions answered by a cheap and an expensive model.'),
 dict(id='trustlayer',name='TrustLayer',q='How do you protect an agent and keep it useful?',f=f"Giving the agent only the tools it needs cut successful attacks from {pc(S4['gpt-4o-2024-05-13']['attack_success']['rate'])} to {pc(S4['gpt-4o-2024-05-13-tool_filter']['attack_success']['rate'])}, and normal work stayed about the same.",cap='629 attacks on the same agent, twice. A bright dot is an attack that worked.'),
 dict(id='retailops',name='RetailOps',q='A better forecast, or a better to-do list?',f=f"The list, if help can arrive the next day. Topping up 250 of 5,000 items a week cut lost sales by {pc(-q['runs out before the next delivery']['lost_units_change'])} in a simulation on Walmart's public data.",cap='5,000 store items. The tall columns are where the sales were lost.')]
TEARDOWNS=[
 dict(id='spotify',co='Spotify',q='Let listeners steer their own discovery',f='A dial that lets people choose how adventurous their recommendations are.',md='''**The problem I chose:** people who have used a music app for years often get the same few artists back. The app learns their habits so well that it stops surprising them.

## The idea

A dial on every recommended playlist, from "familiar" to "adventurous". The listener sets it, sees the playlist change, and can turn it back.

I also looked at an exploration tab and a monthly summary of new artists found. The dial comes first because it gives control at the moment the problem is felt.

## How I would test it

1. Put the dial on one weekly playlist for a small group.
2. Compare songs saved, songs skipped and return visits with a group that has no dial.
3. Watch what people do after a bad pick. Turning the dial back is fine. Leaving the playlist is not.

## What could go wrong

- **People set it once and forget it.** Then a better default is worth more than a control.
- **"Adventurous" gives random songs.** New music still has to fit the listener, so quality checks matter more as the dial goes up.
- **More saves, less listening.** I would not ship on saves alone.'''),
 dict(id='youtube-music',co='YouTube Music',q='Win with the video library nobody else has',f='Grow a music app through the thing its rivals cannot copy.',md='''**The problem I chose:** YouTube Music competes with Spotify on the same features, such as playlists and recommendations, where Spotify is already strong.

## The idea

Compete where YouTube is different: live sets, covers, remixes and concert footage that other music apps do not have.

I considered five directions: better discovery, deeper Google integration, growth in new markets, creator content and a clearer brand. I would start with creator content, because the other four can be matched by a rival with enough money.

## How I would test it

1. For one genre, show the live and cover versions beside the studio song.
2. Measure how many listeners play one, and whether they come back more often in the next month.
3. Repeat in a market where people already use YouTube for music.

## What could go wrong

- **Video history confuses music taste.** Watching a cooking video should not change a playlist, so the two need separate signals.
- **Rights are unclear for remixes.** Start only with content that is already cleared.
- **It feels like YouTube again.** The listening screen must stay simple.'''),
 dict(id='uber-eats',co='Uber Eats',q='Show drivers what they will really earn',f='Fix trust with drivers before trying to deliver faster.',md='''**The problem I chose:** drivers complain in public forums that a promised tip can disappear after delivery. A driver who does not trust the number shown will turn down orders, and food arrives late.

## The idea

Show one guaranteed minimum before the driver accepts, and pay it even if the tip is removed later. After a short time the tip locks, and removing it needs a reason.

I also looked at better pickup timing and at adding more shop types. Trust comes first because both of the others depend on drivers saying yes.

## How I would test it

1. Offer the guarantee in one city, with a similar city as a comparison.
2. Measure orders accepted, delivery time and the cost of topping up removed tips.
3. Interview drivers after two weeks. The number may be right and still not be believed.

## What could go wrong

- **The guarantee costs too much.** Set a weekly limit and stop if it is passed.
- **Customers feel punished.** A cold meal is a fair reason to change a tip, so the reasons must be easy to give.
- **Drivers game it.** Check for orders accepted only for the minimum and then dropped.'''),
 dict(id='creditwise',co='Capital One',q='Turn a credit score into next steps',f='A score tells people where they are. A plan tells them what to do on Monday.',md='''**The problem I chose:** credit apps show a number and general tips. People still do not know which action matters most for them, or how long it will take to show.

## The idea

A personal plan in five stages: assess, plan, act, monitor, improve. Each stage shows one action at a time, why it matters for this person, and when a change could appear.

## How I would test it

1. Start with people who have one clear issue, such as high card use.
2. Give half of them the single next step and half the current list of tips.
3. Measure how many finish the action within 30 days. A score change comes later and has many causes.

## What could go wrong

- **It sounds like a promise.** Nobody can guarantee a score, so the wording must say "could", with a range.
- **The advice is wrong for someone.** Closing a card can hurt. Every rule needs review by a credit specialist.
- **It treats groups unfairly.** Compare the advice given across age and income groups before launch.''')]
SKILLS=[('Product management','Find the problem, write it down clearly, ship it in small steps.',['Requirements','Roadmaps','User research','Prioritisation','Go-to-market','Goals and KPIs','Stakeholders','Agile delivery']),
 ('AI products','Choose what the model may do, and what it must hand back to a person.',['Generative AI','Search with RAG','AI agents','Prompt design','Model routing','Evaluation','Hybrid search','Tool calling']),
 ('Responsible AI','Decide what “safe enough” means before launch, not after.',['Human review','Guardrails','Bias checks','Explainability','Audit trails','Data privacy','AI governance']),
 ('Data and experiments','Let a test settle the argument.',['SQL','Python','A/B testing','KPI design','Cohort analysis','Tableau','Power BI']),
 ('Platforms','Know the tools well enough to argue about the trade-offs.',['Vertex AI','Gemini','BigQuery','Azure OpenAI','SageMaker','LangChain','Claude','GPT-4o'])]
CERTS=[('IBM RAG and Agentic AI','May 2026','RAG%20and%20Agentic%20AI.pdf'),('Claude API, Anthropic','May 2026','Calude%20API.pdf'),('Microsoft AI Product Manager','Feb 2026','Microsoft%20AI%20Product%20Manager.pdf'),('IBM Data Science Fundamentals','Jul 2025','Data%20Science.pdf'),('AI Fluency, Anthropic','','Calude%20AI%20Fluency.pdf')]
NAV=[('about','About'),('skills','Skills'),('experience','Experience'),('work','Work'),('contact','Contact')]
CERTDIR='../Certi/' if '/new/' in SITE else 'Certi/'
MAIL='vishesh.aipm@gmail.com'
def index_html():
    li=lambda rows:''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in rows)
    st=''.join(f'''<article class="study {'L' if i%2==0 else 'R'}" id="{s['id']}" data-piece="{i}"><div class="in"><div class="txt"><p class="over">{s['name']}</p><h3>{e(s['q'])}</h3><p>{e(s['f'])}</p><p class="cap">{e(s['cap'])}</p><a class="go" data-open href="work/{s['id']}/">Read the case study {ARROW}</a></div></div></article>''' for i,s in enumerate(STUDIES))
    sk=''.join(f'<li{" class=on" if i==0 else ""}><button type="button">{n}</button><div><p>{l}</p><ul>{"".join(f"<li>{x}</li>" for x in t)}</ul></div></li>' for i,(n,l,t) in enumerate(SKILLS))
    return HEAD('Vishesh Prajapati, AI product manager','AI product manager in Chicago. Five case studies on agents, evaluation, cost, safety and retail, with data and code.','','','home-page')+f'''<body data-theme="day">
<a class="skip" href="#about">Skip to content</a>
<div id="sky" aria-hidden="true"></div><canvas id="world" aria-hidden="true"></canvas><div id="veil" aria-hidden="true"><i class="vt"></i><i class="vl"></i><i class="vr"></i><i class="vb"></i><i class="vc"></i><i class="vf"></i></div><div id="labels" aria-hidden="true"></div>
<header class="bar"><a class="me" href="#home">Vishesh Prajapati</a><button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Sections">{''.join(f'<a href="#{k}">{n}</a>' for k,n in NAV)}</nav></header>
<main>
<section id="home" class="hero"><div class="top"><h1>Vishesh Prajapati <span>AI product manager for tools people rely on at work.</span></h1><p>I lead an AI knowledge platform that serves 470,000+ store associates at The Home Depot.</p></div>
<dl class="facts"><div><dt>Now</dt><dd>The Home Depot</dd></div><div><dt>Based in</dt><dd>Chicago, Illinois</dd></div><div><dt>Local time</dt><dd id="clock">Chicago time</dd></div></dl><p class="cta"><a class="go" href="#work">See the work {ARROW}</a><a class="go" href="mailto:{MAIL}">Email me {ARROW}</a></p></section>
<section id="about" class="long"><div class="in"><div class="txt"><h2>I started in software delivery. Now I decide when AI is ready to ship.</h2><p>For three years at Accenture in India I ran product roadmaps for manufacturing clients. Then I moved to Chicago for a master's in data science, and today I lead an AI platform used across a retailer's stores.</p><p>My work sits between the model and the person who has to act on its answer: what it may say, what it must check, and when it should hand over to someone.</p>
<ul class="nums">{li([('470,000+','associates served'),('2,300+','store locations'),('40%','fewer made-up answers'),('12','people on the team I lead')])}</ul></div><img class="me-photo" src="assets/vishesh.webp" width="800" height="1200" alt="Vishesh Prajapati in a dark blazer, light blue shirt and glasses"></div></section>
<section id="skills" class="long"><div class="in"><div class="txt"><h2>What I bring to a team</h2><ol class="skills">{sk}</ol></div></div></section>
<section id="experience"><h2 class="sr">Experience</h2>
<div class="job L"><div class="in"><div class="txt"><p class="over">August 2025 to now</p><h3>The Home Depot</h3><p class="role">AI Product Manager, Chicago</p><p>I own the strategy, requirements and roadmap for an AI knowledge platform on Google Cloud. Store associates ask a question and get an answer drawn from the company's own documents.</p><ul class="outs">{li([('40%','fewer made-up answers, after changing how the system finds and ranks documents'),('30%','better precision in what it finds'),('28%','more daily users'),('30%','lower model cost, through routing and shorter prompts'),('98%','adherence in AI compliance reviews')])}</ul><p class="cap">Every light on the water stands for one of its 2,300+ stores.</p></div></div></div>
<div class="job R"><div class="in"><div class="txt"><p class="over">September 2020 to August 2023</p><h3>Accenture</h3><p class="role">Product Manager, India</p><p>I owned the roadmap and rollout of business software for six manufacturing clients.</p><ul class="outs">{li([('95%','on-time delivery across six releases'),('28%','shorter order fulfilment cycle'),('18%','higher adoption of the platform')])}</ul><p class="over ed">Education</p><p class="edu"><b>M.S. in Data Science</b>, DePaul University, Chicago<br><b>B.Sc. in Computer Application and IT</b>, Ganpat University, India</p></div></div></div></section>
<section id="work"><div class="intro"><div class="in"><div class="txt"><h2>Five product decisions, tested on public data</h2><p>These are independent case studies, not work for an employer. Each one has the analysis code, product requirements and a decision log.</p><p class="cap">Each dot ahead is a real record from the study.</p></div></div></div>{st}</section>
<section id="more"><div class="in two"><div><h2>Product teardowns</h2><p>Ideas for products I do not work on, each with a way to test it.</p><ul class="rows">{''.join(f'<li><a data-open href="work/{t["id"]}/"><span>{t["co"]}</span><b>{e(t["q"])}</b>{ARROW}</a></li>' for t in TEARDOWNS)}</ul></div><div><h2>Certificates</h2><ul class="rows small">{''.join(f'<li><a href="{CERTDIR}{f}"><b>{n}</b><span>{y}</span>{ARROW}</a></li>' for n,y,f in CERTS)}</ul></div></div></section>
<section id="contact"><div class="in"><h2>Hiring an AI product manager?</h2><p>Tell me what you are building and where it is stuck.</p><p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p><p class="links"><button type="button" id="copy">Copy email</button><a href="https://www.linkedin.com/in/vishesh-prajapati-pm" rel="noopener">LinkedIn</a><a href="https://github.com/vishesh0999" rel="noopener">GitHub</a></p><p role="status" id="said" class="sr"></p></div>
<footer><p>The setting is modelled on the flooded salt desert of Kutch, in Gujarat, India.</p><p>Set in Cabinet Grotesk and General Sans by Indian Type Foundry.</p></footer></section>
</main><dialog id="reader" aria-label="Case study"><div class="rbar"><button type="button" class="close">Close</button></div><div class="rbody"></div></dialog></body></html>'''

