#!/usr/bin/env python3
"""Bygger Feltnoter-bloggen i to udgaver: feltnoter/ (dansk) og en/field-notes/ (engelsk).

Rediger teksterne i NOTES herunder, og kør:  python3 scripts/byg-feltnoter.py
Siderne er almindelig statisk HTML bagefter; der er intet build-trin på GitHub Pages.
En ny note: tilføj den sidst i NOTES med næste nummer. Forrige/næste-links,
forsiden af bloggen og JSON-LD opdateres automatisk.
"""
import html
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nikhilunarkant.com"
CSS_V = "4"
UPDATED = ("2026-12-18", "18. december 2026")

THEMES = {
    "drift": "Fra pilot til drift",
    "mennesker": "Mennesker før teknologi",
    "kreativitet": "Kreativitet og innovation",
}

# ---------- small helpers for writing note bodies ----------

def p(t, cls=None):
    return f'<p class="{cls}">{t}</p>' if cls else f"<p>{t}</p>"

def h2(t):
    return f"<h2>{t}</h2>"

def arrows(*items):
    return '<ul class="fn-arrows">\n' + "\n".join(f"<li>{i}</li>" for i in items) + "\n</ul>"

def aside(t):
    return f'<span aria-hidden="true" class="fn-aside">{t}</span>'

def lede(t):
    return p(t, "fn-lede")

def link(href, text):
    return f'<a href="{href}">{text}</a>'

BOOK = "../publications.html"
YDELSER = "../ydelser.html"

# ---------- the notes, oldest first (only posts from 2026 onwards) ----------

NOTES = [
  dict(
    n=1, slug="dont-be-the-guitarist", lang="en", theme="mennesker",
    date="2026-03-20", shown="March 2026",
    title="Don't be <mark>the guitarist</mark>",
    summary="Leaders don't need to master the electric guitar. They need to conduct the orchestra.",
    description="Why leaders should conduct the orchestra rather than become the best AI user, and why most AI failures come down to people.",
    body=[
      lede("Most AI books and courses I've come across as a leader focus on one thing: how I get better at prompting, or how I find new AI use cases. Very few teach something far more important: how I, as a leader, lead real people who work in a world where AI is here to stay."),
      h2("The electric guitar"),
      p("Right now, AI is treated like a tool everyone must master individually. It's like an orchestra that has only ever played acoustic guitar, and suddenly an electric guitar is introduced."),
      p("In a real orchestra, the conductor wouldn't rush to become the best electric guitar player. The conductor would learn what the instrument can do, and then use that knowledge to get a better sound from the entire orchestra."),
      p("<mark>Most AI books are about becoming a better electric guitar player. Mine is about becoming a better conductor for your organisation.</mark>"),
      aside("Leave the guitar solos to the people who love them."),
      h2("The numbers"),
      p("For well-established organisations, the numbers tell a clear story. According to MIT, 95% of AI projects fail to reach their intended business value. According to BCG, 70% of that failure comes down to people. Not data. Not algorithms. Not the newest model. People."),
      p("As the saying goes, culture eats strategy for breakfast. If you have an AI strategy but don't put at least the same focus on your AI culture, your strategy will get eaten alive."),
      h2("Who the book is for"),
      p("It's not for Silicon Valley veterans. It's for people who have sat in steering group committees. For leaders who know AI is important but still have a few Excel warriors in the department. And for people who have used the word “roadmap” just a few too many times."),
      aside("Guilty."),
      h2("Written with people"),
      p(f"After a decade of working with AI in a well-established organisation, I'm convinced waterfall delivery is as dead as a dinosaur, for books too. So I left the last third open and iterated the content with actual, living people. Not ChatGPT. Not AI agents. People. Here's {link('74-leaders.html', 'what they told me')}."),
    ],
    so_what=[
      f"The book {link(BOOK, 'AI Leadership')}.",
      f"The leadership seminar under {link(YDELSER, 'Ydelser')}.",
      f"{link('../hvad-er-ai-ledelse.html', 'Hvad er AI-ledelse?')} In Danish.",
    ],
    question="Are you trying to become the best guitarist in your orchestra, or its conductor?",
    question_from_linkedin=False,
  ),
  dict(
    n=2, slug="74-leaders", lang="en", theme="mennesker",
    date="2026-06-16", shown="June 2026",
    title="74 leaders told me <mark>where I was wrong</mark>",
    summary="What changed in the book after two months of feedback, and what held.",
    description="What 74 leaders and AI professionals changed in the book AI Leadership: risk management, navigation, and the assumptions that held.",
    body=[
      lede("A few months before publishing AI Leadership, I said I just needed a few final inputs. A few turned into 74."),
      p("Over two months I talked with 74 leaders and AI professionals who gave feedback, shared their experiences and helped shape the final version of the book. Here's where they proved me wrong, and where they didn't."),
      aside("“A few” turned out to be a flexible unit."),
      h2("Where I was wrong"),
      p("<strong>I assumed leaders felt reasonably equipped to navigate AI risks.</strong> They didn't. Governance, ethics, compliance, ownership and hallucinations came up again and again. So I significantly expanded the chapter on AI risk management."),
      p("<strong>I assumed leaders wanted the same thing from a book about AI and leadership.</strong> They didn't. Each leader had different priorities, so I added a Q&amp;A section that helps readers find the chapters most relevant to their role, challenges and organisation."),
      h2("What held"),
      arrows(
        "Leaders still want a book that moves the conversation from “we need to work with AI” to a practical guide to what to do tomorrow morning.",
        "Change management in AI is still something leaders find hard to navigate.",
        "The three-part structure resonated: AI in daily leadership practice, strategic use of AI, and developing your own AI leadership mindset.",
      ),
      h2("Why I'm telling you this"),
      p("Because it's the same lesson I give leaders about AI: <mark>your assumptions about what people need are probably wrong in at least two places.</mark> The only way to find out is to ask, early and more than once. It cost me two extra months. It made the book better."),
      aside("Waterfall would have shipped the wrong book on time."),
    ],
    so_what=[
      f"The book {link(BOOK, 'AI Leadership')}, including the expanded risk chapter.",
      f"The {link(YDELSER, 'seminars')}, built on the same three parts.",
      f"{link('dont-be-the-guitarist.html', 'Feltnote #01')} on why I wrote the book in the first place.",
    ],
    question="Which of your assumptions about what your people need have you actually tested?",
    question_from_linkedin=False,
  ),
  dict(
    n=3, slug="competitive-advantage", lang="en", theme="kreativitet",
    date="2026-08-30", shown="August 2026",
    title="AI won't be your <mark>competitive advantage</mark>",
    summary="Because everyone will have it. What you combine it with will be.",
    description="When every organisation has AI, the advantage moves to what people do with it: creativity, judgement, leadership and adaptability.",
    body=[
      lede("What if I told you that AI won't be the competitive advantage? Because everyone will have it."),
      p("The real advantage will be what organisations do with it, and whether they can combine AI with what technology still struggles to replicate: <mark>human creativity, judgement, leadership and adaptability.</mark>"),
      aside("Everyone has electricity too."),
      h2("Creative thinking is moving up the list"),
      p("The World Economic Forum ranks creative thinking among the fastest-growing and most important skills for the future workforce, alongside AI and technological literacy. That's no coincidence. When the tools become equal, the thinking you bring to them is what's left to compete on."),
      h2("Less theatre, more practice"),
      p("That was the idea behind The Creativity Summit 2026, which our podcast Creativity Boosters hosted at Microsoft in Lyngby on 27 November: one day with large Danish organisations, ambitious scale-ups, leaders, innovators and AI practitioners."),
      p("The ground rules: no AI hype, no innovation theatre and no endless talk about what might happen. Instead, real experiences, hard-earned lessons and honest conversations about what it takes to make creativity matter in the age of AI."),
      h2("What it means for leaders"),
      arrows(
        "Stop treating AI adoption as the finish line. Everyone will cross it.",
        "Invest in the human side with the same seriousness: creativity, judgement and adaptability.",
        "Ask what your organisation can do with AI that a competitor with the same tools can't.",
      ),
      aside("Same tools, different orchestra."),
    ],
    so_what=[
      f"The book {link(BOOK, 'AI Leadership')}, part 3 on your own AI leadership mindset.",
      f"The {link(YDELSER, 'seminars')} for leadership teams.",
    ],
    question="If your competitor had exactly the same AI tools as you, what would still make you different?",
    question_from_linkedin=False,
  ),
  dict(
    n=4, slug="ai-strategy-or-ai-goal", lang="en", theme="drift",
    date="2026-10-19", shown="October 2026",
    title="AI strategy, or just <mark>an AI goal?</mark>",
    summary="Means, signals and mechanism: the three things a goal doesn't pay for.",
    description="Three things separate an AI strategy from an AI goal: means, signals and a mechanism for removing roadblocks.",
    body=[
      lede("Does your organisation have an AI strategy, or just an AI goal? The last couple of senior leaders I asked didn't know the difference. So here's what I told them: an AI strategy provides, among other things, three elements that an AI goal doesn't."),
      h2("1. Means, and licences are not means"),
      p("An actual strategy funds the means required to succeed. Most AI “strategies” start by funding a lot of Copilot licences, and that's also where their funding ends."),
      p("<mark>If your AI strategy doesn't structurally fund more than AI tools, you don't have an AI strategy. You have an AI goal.</mark>"),
      aside("Most AI budgets begin and end with licences."),
      h2("2. Signals, and expecting usage is not a signal"),
      p("An actual strategy is anchored in KPIs and metrics that let you follow progress. Most company leaders sit on their hands and wait for magical AI use cases to appear and move the company."),
      p("If your AI strategy doesn't have a structured way to receive signals from the average employee doing average tasks, you don't have an AI strategy. You have an AI goal."),
      h2("3. Mechanism, and a steering group is not a mechanism"),
      p("AI roadblocks are almost never technical. They're a team with no time, because it's still delivering on its weekly targets. They're a compliance question about which data may be used, and nobody owns the answer. They're a project that made perfect sense two years ago and now optimises something that should no longer exist."),
      p("If you don't have people, spread across the organisation, who are responsible for removing those roadblocks and empowered to do it, you don't have an AI strategy. You have an AI goal."),
      aside("A steering group meets monthly. Roadblocks show up daily."),
      h2("The free part and the expensive part"),
      p("Saying “we want to work with AI” is free. It fits on a slide, survives a town hall and costs nothing. The other three cost something. That's how you tell them apart."),
    ],
    so_what=[
      f"The {link(YDELSER, 'AI audit')}, which maps where your own bottleneck sits.",
      f"{link('../fra-ai-pilot-til-vaerdi.html', 'Hvordan kommer en stor organisation videre fra AI-piloter?')} In Danish.",
      f"The strategic seminar under {link(YDELSER, 'Ydelser')}.",
    ],
    question="Which of the three — means, signals or mechanism — is missing where you work?",
    question_from_linkedin=True,
  ),
  dict(
    n=5, slug="amplify-dont-amputate", lang="en", theme="mennesker",
    date="2026-11-14", shown="November 2026",
    title="Amplify, <mark>don't amputate</mark>",
    summary="The CFO who claps at year-one FTE savings, and the rehiring bill that follows.",
    description="Gartner expects many AI-driven layoffs to be reversed at a premium. Four shifts, and why amplifying people beats cutting them.",
    body=[
      lede("By 2029, 30% of employees laid off because AI replaced them will need to be rehired, often at significantly higher cost, according to Gartner."),
      p("Imagine being the CFO who claps their hands in year one at all those FTE savings, only for their jaw to drop when they realise they need to rehire 30% at a premium. That isn't in the business case."),
      aside("Nobody models year three."),
      h2("Four shifts"),
      p("Gartner sees four shifts shaping the future of work. In short, the opportunity isn't laying off the workforce. It's amplifying it."),
      arrows(
        "<strong>AI as a collaborative worker, not a replacement.</strong> It should sharpen judgement, creativity and decision-making, while accountability stays with people.",
        "<strong>Adapt, not just adopt.</strong> People who keep learning and can handle fluid roles, and executives who are AI-savvy themselves, not passive sponsors.",
        "<strong>Protect context and judgement.</strong> As AI moves into more processes, the “why” behind them can disappear unless someone designs to keep it.",
        "<strong>Build for compound value.</strong> Each AI use case should be faster, cheaper and safer than the last. It's all about learning velocity.",
      ),
      h2("Easy and hard"),
      p("Cost cutting is easy. It fits on a slide, survives a quarterly review and shows up in the numbers by Q2. Amplifying is harder. <mark>It takes leaders who know what their people could do with an extra day a week, and the nerve to let them do it.</mark>"),
      h2("Decide where the time goes"),
      p("If AI saves time, the time goes somewhere: into the budget, back into the same tasks, or into something new. Only the last one compounds. So decide it on purpose, before the freed-up time quietly fills up with something else."),
      aside("Unplanned free time turns into meetings."),
    ],
    so_what=[
      f"The organisational seminar under {link(YDELSER, 'Ydelser')}.",
      f"Upskilling your people in AI, also under {link(YDELSER, 'Ydelser')}.",
      f"The book {link(BOOK, 'AI Leadership')}.",
    ],
    question="So when AI frees up time in your organisation, where does it go: into the budget, back into the same tasks, or into something new?",
    question_from_linkedin=True,
  ),
  dict(
    n=6, slug="fun-zone", lang="en", theme="drift",
    date="2026-11-26", shown="26 November 2026",
    title="Every organisation is crushing it at AI. <mark>For about six months.</mark>",
    summary="Then someone asks for production, and the fun zone ends. Two things help.",
    description="Why AI programmes stall when someone asks for production, and two things leaders can do about it: count changed workflows, and move phase 2 decisions into the leadership team.",
    body=[
      lede("That's the fun zone. Copilot licences everywhere, usage dashboards glowing green, and one person in finance who now writes every email in a tone of voice nobody recognises. Everybody's happy."),
      h2("Then Johnny asks for production"),
      p("Then Johnny from the management team says: “Let us make sure we actually get AI into production.”"),
      aside("Why would you ruin such a happy time, Johnny?"),
      p("And suddenly the walls appear:"),
      arrows(
        "There's a data ownership gap. Nobody can say who owns the data the solution needs.",
        "Compliance would like a meeting. Then another one.",
        "Nobody knows who owns the process, or the agent.",
        "Complexity overtakes value, and the mood goes from “AI is super easy” to “wait… this wasn't part of the plan?”",
      ),
      p("Notice that <mark>none of these walls are technical.</mark> They're leadership questions that were there all along. The fun zone only let us postpone them."),
      aside("Not one of these is solved by a smarter model."),
      h2("Two ways out"),
      p("In my recent conversations with leaders, this is the real struggle. And there are two ways from here."),
      p("You can go back to the fun zone, with a warm cup of coffee in your cosy office chair and your favourite Christmas jingles in your ears. Or you can push through the hard part of being a leader: clear prioritisation and clear AI direction for your people."),
      p("Most organisations end up in the first option without ever choosing it. When nobody prioritises, everyone starts a little on their own, nobody has the overview, and the result is another round of simple pilots."),
      h2("1. Count changed workflows, not Copilot users"),
      p("A usage dashboard tells you people opened the tool. It doesn't tell you whether anything about the work changed. You don't measure your employees' efficiency by the amount of electricity their computer uses. (Or well, let's have a talk if that's the case.)"),
      p("A simpler measure: once a month, ask every team lead one question. <em>Which workflow in your team works differently now than three months ago, and what does that change save or improve?</em> Write the answers down. A short list of workflows that really changed is a better AI dashboard than any licence report."),
      aside("A short honest list beats a glowing dashboard."),
      h2("2. Move the phase 2 decisions into the leadership team"),
      p("Phase 1, with tools, licences and the first training, can sit in IT. Phase 2 can't. The hard questions are about roles, competences and accountability, not which model is 3% smarter this week:"),
      arrows(
        "Who owns this process when an agent does half of it?",
        "Which competences do we need more of, and which less?",
        "Who is accountable when the output is wrong?",
      ),
      p("Only a leadership team can answer those. And they don't get easier by waiting until the fun zone has worn off on its own."),
    ],
    so_what=[
      f"The book {link(BOOK, 'AI Leadership')}, part 2 on the strategic use of AI.",
      f"{link('../fra-ai-pilot-til-vaerdi.html', 'Hvordan kommer en stor organisation videre fra AI-piloter?')} Five levers, in Danish.",
      f"The {link(YDELSER, 'AI audit')}, if you want to find out where your own bottleneck sits.",
    ],
    question="How many workflows have significantly changed during your leadership?",
    question_from_linkedin=True,
  ),
  dict(
    n=7, slug="set-your-frodos-up", lang="en", theme="drift",
    date="2026-12-07", shown="December 2026",
    title="Set your <mark>Frodos</mark> up for success",
    summary="The road to production is never the straight line the project plan promised.",
    description="Leading an AI project to production is a long, non-linear journey. The leader's job is to prepare the team, clear the path and bring the learnings home.",
    body=[
      lede("Every family has its own traditions for what to watch at Christmas. For us, it's rewatching The Lord of the Rings. Readers of AI Leadership might have noticed."),
      h2("The journey to production"),
      p("If you've led AI projects all the way to production and scale, you might recognise the feeling. You set out on an adventure with a clear mission, a dedicated delivery team and a bag full of enthusiasm. Then you realise that <mark>the journey to production is anything but linear.</mark>"),
      aside("No project plan has a line item for Moria."),
      p("And when you return to Rivendell, your own organisation, you come back with scars (the AI experiments that went wrong), experience from the dark (the risk assessment workshops) and learnings that will make your colleagues' heads spin."),
      h2("The leader isn't the one carrying the ring"),
      p("In the story, the wise ones don't carry the ring themselves. They prepare the people who will, and help with the hard calls about the route. That's the leader's job in an AI project too:"),
      arrows(
        "Give the team a clear mission, and say out loud that the road won't be straight.",
        "Clear the path you can clear before the team hits it: data access, compliance questions and ownership.",
        "Treat the scars as learning, not failure, and bring them back so the next team travels faster.",
      ),
      h2("Bring the learnings home"),
      p(f"Most organisations are good at sending teams out. Fewer are good at welcoming them back and using what they learned. That's where the compound value sits: each use case faster, cheaper and safer than the last, as I wrote in {link('amplify-dont-amputate.html', 'Amplify, don\u2019t amputate')}."),
      aside("The second journey should be shorter than the first."),
    ],
    so_what=[
      f"The book {link(BOOK, 'AI Leadership')}, including the chapter on AI risk management.",
      f"{link('../fra-ai-pilot-til-vaerdi.html', 'Hvordan kommer en stor organisation videre fra AI-piloter?')} In Danish.",
      f"AI champions and opportunity mapping under {link(YDELSER, 'Ydelser')}.",
    ],
    question="When your last AI team came back from the road, did anyone ask what they learned?",
    question_from_linkedin=False,
  ),
  dict(
    n=8, slug="hvad-er-tilbage-til-os", lang="da", theme="mennesker",
    date="2026-12-17", shown="december 2026",
    title="Hvad er der tilbage <mark>til os mennesker?</mark>",
    summary="Når AI tager flere af opgaverne, må vi blive langt bedre til det, der er tilbage.",
    description="Når AI overtager flere opgaver, skal mennesker blive bedre til tænkning, dømmekraft og handlekraft. Om Innoversitetet og det samme spørgsmål i virksomhederne.",
    body=[
      lede("Når AI overtager stadig flere af vores opgaver, hvad er der så egentlig tilbage til os mennesker? Og hvordan bliver vi virkelig gode til netop det?"),
      p("De spørgsmål har fået os til at gentænke videregående uddannelse helt fra bunden."),
      h2("En tidlig julegave"),
      p("Den almennyttige fond, der skal drive Danmarks nye videregående uddannelsesinstitution, Innoversitetet, er nu officielt etableret. Og de første seks ansøgere har allerede meldt sig til studiestart i 2027."),
      aside("Seks ansøgere allerede. Det er en god start."),
      h2("Uddannelse vendt på hovedet"),
      p("På Innoversitetet vender vi det meste af det, vi kender fra uddannelsesverdenen, på hovedet. Vi bruger AI som en intellektuel løftestang, der skal <mark>styrke menneskets tænkning, dømmekraft og handlekraft</mark>, ikke erstatte dem."),
      h2("Det samme spørgsmål i virksomhederne"),
      p("Det er i virkeligheden det samme spørgsmål, jeg arbejder med hos ledere i store organisationer. Når AI tager en del af opgaverne, skal nogen beslutte, hvad medarbejderne så skal blive bedre til. Dømmekraft, kreativitet og evnen til at handle, når billedet er uklart, kommer ikke af sig selv. Det skal trænes, både i uddannelsen og på arbejdet."),
      aside("Det tager ikke AI sig af."),
      p('Nysgerrig på, hvordan man bliver uerstattelig i en AI-tidsalder? Gå på opdagelse på <a href="https://innoversitet.dk" rel="noopener" target="_blank">innoversitet.dk</a>.'),
    ],
    so_what=[
      f"{link('../hvad-er-ai-ledelse.html', 'Hvad er AI-ledelse?')}",
      f"Opkvalificering af medarbejdere i AI under {link(YDELSER, 'Ydelser')}.",
      f"{link('amplify-dont-amputate.html', 'Feltnote #05')} om at forstærke medarbejderne i stedet for at skære dem væk (på engelsk).",
    ],
    question="Hvad skal dine medarbejdere blive virkelig gode til, når AI har overtaget en del af deres opgaver?",
    question_from_linkedin=False,
  ),
]

# ---------- English translation of the Danish note ----------

for _n in NOTES:
    if _n["slug"] == "hvad-er-tilbage-til-os":
        _n["en"] = dict(
            title="What's left <mark>for us humans?</mark>",
            summary="As AI takes over more of the work, we have to get far better at what's left.",
            description="As AI takes over more tasks, people need to get better at thinking, judgement and action. On Innoversitetet, and the same question inside companies.",
            shown="December 2026",
            body=[
              lede("As AI takes over more and more of our tasks, what is actually left for us humans? And how do we get really good at exactly that?"),
              p("Those questions made us rethink higher education from the ground up."),
              h2("An early Christmas present"),
              p("The non-profit foundation that will run Innoversitetet, Denmark's new higher education institution, has now been officially established. And the first six applicants have already signed up to start in 2027."),
              aside("Six applicants already. Not a bad start."),
              h2("Education turned upside down"),
              p("At Innoversitetet we turn most of what we know from education upside down. We use AI as an intellectual lever to <mark>strengthen human thinking, judgement and action</mark>, not to replace them."),
              h2("The same question inside companies"),
              p("It's really the same question I work on with leaders in large organisations. When AI takes over part of the work, someone has to decide what people should get better at instead. Judgement, creativity and the ability to act when the picture is unclear don't come by themselves. They have to be trained, in education and at work."),
              aside("AI won't take care of that part."),
              p('Curious about how to become irreplaceable in the age of AI? Explore <a href="https://innoversitet.dk" rel="noopener" target="_blank">innoversitet.dk</a> (in Danish).'),
            ],
            so_what=[
              f"{link('../hvad-er-ai-ledelse.html', 'Hvad er AI-ledelse?')} What AI leadership is, in Danish.",
              f"Upskilling your people in AI under {link(YDELSER, 'Services')}.",
              f"{link('amplify-dont-amputate.html', 'Field note #05')} on amplifying people instead of cutting them.",
            ],
            question="What should your people get really good at once AI has taken over part of their work?",
        )

# ---------- page chrome ----------

UI = {
    "en": dict(by="By", first="first on LinkedIn", so="So what?", where="Where this shows up",
               q_li="The question I asked on LinkedIn", q_own="A question to take with you"),
    "da": dict(by="Af", first="først på LinkedIn", so="Så hvad?", where="Her møder du det igen",
               q_li="Spørgsmålet, jeg stillede på LinkedIn", q_own="Et spørgsmål at tage med"),
}
MONTHS = {
    "da": ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}
EN_PAGES = {"index.html", "ydelser.html", "publications.html", "about.html", "contact.html", "thanks.html"}

# Two editions of the blog. The Danish one is the default (x-default).
ED = {
    "da": dict(
        dir="feltnoter", up="../", url=f"{SITE}/feltnoter/", locale="da_DK", blog="Feltnoter",
        themes=THEMES, note="Feltnote", all_="Alle", filter="Filtrér efter tema",
        prev="← Forrige", next="Næste", back="← Alle feltnoter",
        talk="Tag snakken med mig på LinkedIn →", pager_label="Forrige og næste feltnote",
        meta_desc="Nikhil Unarkants feltnoter om AI og ledelse i store organisationer: tanker fra LinkedIn, skrevet længere ud.",
        og_desc="Tanker om AI og ledelse i store organisationer, skrevet længere ud end LinkedIn tillader.",
        eyebrow="Nikhil Unarkant · notesbog",
        intro='Det, jeg ser, når store organisationer prøver at få AI til at skabe værdi. Det meste startede som et LinkedIn-opslag. Her får tankerne den plads, et opslag ikke har: <span class="fn-mark">eksemplerne, forbeholdene og det, man faktisk kan gøre i morgen.</span>',
        scribble="Nogle er på engelsk, nogle på dansk. Ligesom på kontoret.",
        blog_desc="Tanker om AI og ledelse i store organisationer.",
        nav=[("index.html", "Forside"), ("ydelser.html", "Ydelser"), ("publications.html", "Udgivelser"), (None, "Feltnoter"), ("about.html", "Om mig")],
        footer_extra=[("viden.html", "Viden")], contact=("contact.html", "Kom i kontakt", "Kontakt"),
        place="Skanderborg, Danmark", tagline="AI Leadership — kultur før strategi",
        updated=f'Opdateret <time datetime="{UPDATED[0]}">{UPDATED[1]}</time>',
    ),
    "en": dict(
        dir="en/field-notes", up="../../", url=f"{SITE}/en/field-notes/", locale="en_GB", blog="Field notes",
        themes={"drift": "From pilot to production", "mennesker": "People before technology", "kreativitet": "Creativity and innovation"},
        note="Field note", all_="All", filter="Filter by theme",
        prev="← Previous", next="Next", back="← All field notes",
        talk="Talk to me about it on LinkedIn →", pager_label="Previous and next field note",
        meta_desc="Nikhil Unarkant's field notes on AI and leadership in large organisations: thoughts from LinkedIn, written out at length.",
        og_desc="Thoughts on AI and leadership in large organisations, with more room than a LinkedIn post allows.",
        eyebrow="Nikhil Unarkant · notebook",
        intro='What I see when large organisations try to make AI create value. Most of it started as a LinkedIn post. Here the thoughts get the room a post doesn\u2019t have: <span class="fn-mark">the examples, the caveats and what you can actually do tomorrow morning.</span>',
        scribble="Written from the field, not from the slide deck.",
        blog_desc="Thoughts on AI and leadership in large organisations.",
        nav=[("index.html", "Home"), ("ydelser.html", "Services"), ("publications.html", "Publications"), (None, "Field notes"), ("about.html", "About")],
        footer_extra=[], contact=("contact.html", "Get in contact", "Contact"),
        place="Skanderborg, Denmark", tagline="AI Leadership — culture before strategy",
        updated='Updated <time datetime="2026-12-18">18 December 2026</time>',
    ),
}


def other(ed):
    return "en" if ed == "da" else "da"

def site_href(ed, page):
    """Link from a blog page to a normal site page in the same language."""
    if ed == "da":
        return "../" + page
    return "../" + page if page in EN_PAGES else "../../" + page

def cross_href(ed, filename):
    """Link from a blog page to the same page in the other edition."""
    return ("../en/field-notes/" if ed == "da" else "../../feltnoter/") + filename

def page_url(ed, filename):
    return ED[ed]["url"] + ("" if filename == "index.html" else filename)

def hreflang(filename):
    return "\n".join([
        f'<link href="{page_url("da", filename)}" hreflang="da" rel="alternate"/>',
        f'<link href="{page_url("en", filename)}" hreflang="en" rel="alternate"/>',
        f'<link href="{page_url("da", filename)}" hreflang="x-default" rel="alternate"/>',
    ])

def view(note, ed):
    """The note as shown in an edition: Danish notes get their English text in the English edition."""
    v = dict(note)
    if ed == "en" and note["lang"] != "en":
        v.update(note["en"])
        v["lang"] = "en"
    if ed == "en":
        def fix(t):
            t = re.sub(r'href="\.\./([^"]+)"', lambda m: f'href="{site_href("en", m.group(1))}"', t)
            return t.replace("Feltnote #", "Field note #").replace(">Ydelser</a>", ">Services</a>")
        v["body"] = [fix(x) for x in v["body"]]
        v["so_what"] = [fix(x) for x in v["so_what"]]
    return v


UMAMI = '<script data-domains="nikhilunarkant.com" data-website-id="c86361c3-c00c-47aa-8007-474bf5d1f5ff" defer src="https://cloud.umami.is/script.js"></script>'

def head_common(ed):
    up = ED[ed]["up"]
    return f'''<link href="{up}assets/img/favicon.png" rel="icon" type="image/png"/>
<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500&amp;family=DM+Serif+Display&amp;family=Poppins:wght@400;500;600&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&amp;display=swap" rel="stylesheet"/>
<link href="{up}css/style.css?v=11" rel="stylesheet"/>
<link href="{up}css/feltnoter.css?v={CSS_V}" rel="stylesheet"/>'''

def header(ed, filename):
    E = ED[ed]
    links = []
    for page, label in E["nav"]:
        if page is None:
            links.append(f'<a class="active" href="index.html">{label}</a>')
        else:
            links.append(f'<a href="{site_href(ed, page)}">{label}</a>')
    c = E["contact"]
    links.append(f'<a class="btn btn-outline-light" href="{site_href(ed, c[0])}">{c[1]}</a>')
    if ed == "da":
        sw = f'<a aria-current="true" href="{filename}" hreflang="da" lang="da">DA</a><a href="{cross_href(ed, filename)}" hreflang="en" lang="en">EN</a>'
    else:
        sw = f'<a href="{cross_href(ed, filename)}" hreflang="da" lang="da">DA</a><a aria-current="true" href="{filename}" hreflang="en" lang="en">EN</a>'
    nl = "\n"
    return f'''<header class="site-header">
<div class="container">
<a class="brand" href="{site_href(ed, "index.html")}">
<img alt="Nikhil Unarkant logo" src="{E["up"]}assets/img/logo.png"/>
<span>Nikhil Unarkant</span>
</a>
<nav aria-label="Main navigation" class="site-nav">
{nl.join(links)}
</nav>
<nav aria-label="Sprog / Language" class="lang-switch">{sw}</nav>
<button aria-expanded="false" aria-label="Menu" class="nav-toggle">
<span></span><span></span><span></span>
</button>
</div>
</header>'''

def footer(ed):
    E = ED[ed]
    items = []
    for page, label in E["nav"]:
        items.append(f'<a href="index.html">{label}</a>' if page is None else f'<a href="{site_href(ed, page)}">{label}</a>')
    for page, label in E["footer_extra"]:
        items.append(f'<a href="{site_href(ed, page)}">{label}</a>')
    items.append(f'<a href="{site_href(ed, E["contact"][0])}">{E["contact"][2]}</a>')
    nl = "\n"
    return f'''<footer class="site-footer">
<div class="container">
<div class="footer-grid">
<a class="footer-brand" href="{site_href(ed, "index.html")}">
<img alt="" src="{E["up"]}assets/img/logo.png"/>
          Nikhil Unarkant
        </a>
<nav aria-label="Footer navigation" class="footer-nav">
{nl.join(items)}
</nav>
<div class="footer-contact">
{E["place"]}<br/>
<a data-umami-event="Ring" href="tel:+4528737677">+45 28 73 76 77</a><br/>
<a data-umami-event="LinkedIn" href="https://www.linkedin.com/in/nikhil-unarkant/" rel="noopener" target="_blank">LinkedIn</a>
</div>
</div>
<div class="footer-bottom">
<span>Copyright © 2026 Nikhil Unarkant</span>
<span>{E["tagline"]}</span>
<span>{E["updated"]}</span></div>
</div>
</footer>
<script src="{E["up"]}js/main.js?v=10"></script>'''

ARROW_KEYS = '''<script>
/* Left/right arrow keys go to the previous/next note */
document.addEventListener("keydown", function (e) {
  if (e.altKey || e.ctrlKey || e.metaKey || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
  var link = e.key === "ArrowLeft" ? document.querySelector("a.fn-prev") : e.key === "ArrowRight" ? document.querySelector("a.fn-nextnote") : null;
  if (link) location.href = link.href;
});
</script>'''


def plain(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t))

def attr(t):
    return html.escape(plain(t), quote=True)

def json_str(s):
    import json
    return json.dumps(s, ensure_ascii=False)

def minutes(v):
    words = len(plain(" ".join(v["body"] + v["so_what"] + [v["question"]])).split())
    return max(2, math.ceil(words / 200))

def short_date(note, ed):
    d = note["date"]
    return d if len(d) == 4 else f"{MONTHS[ed][int(d[5:7]) - 1]} {d[:4]}"

def published(v):
    d = v["date"]
    return d if len(d) == 4 else f'<time datetime="{d}">{v["shown"]}</time>'

def num(n):
    return f"#{n:02d}"

def pager(note, ed):
    E = ED[ed]
    i = NOTES.index(note)
    prev_n = NOTES[i - 1] if i > 0 else None
    next_n = NOTES[i + 1] if i + 1 < len(NOTES) else None
    out = [f'<nav aria-label="{E["pager_label"]}" class="fn-pager" lang="{ed}">']
    if prev_n:
        out.append(f'<a class="fn-pager-link fn-prev" href="{prev_n["slug"]}.html" rel="prev"><span class="fn-label">{E["prev"]} · {num(prev_n["n"])}</span><span class="fn-pager-title">{plain(view(prev_n, ed)["title"])}</span></a>')
    if next_n:
        out.append(f'<a class="fn-pager-link fn-nextnote" href="{next_n["slug"]}.html" rel="next"><span class="fn-label">{E["next"]} · {num(next_n["n"])} →</span><span class="fn-pager-title">{plain(view(next_n, ed)["title"])}</span></a>')
    out.append("</nav>")
    return "\n".join(out)


def note_page(note, ed):
    E = ED[ed]
    v = view(note, ed)
    ui = UI[v["lang"]]
    filename = note["slug"] + ".html"
    url = page_url(ed, filename)
    title_txt = plain(v["title"])
    so = "\n".join(f"<li>{x}</li>" for x in v["so_what"])
    qlabel = ui["q_li"] if v["question_from_linkedin"] else ui["q_own"]
    body = "\n".join(v["body"])
    return f'''<!DOCTYPE html>
<html lang="{ed}">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<title>{html.escape(title_txt)} — {E["blog"]}</title>
<meta content="{attr(v["description"])}" name="description"/>
<meta content="{attr(v["title"])}" property="og:title"/>
<meta content="{attr(v["summary"])}" property="og:description"/>
<meta content="article" property="og:type"/>
<meta content="{url}" property="og:url"/>
<meta content="{SITE}/assets/img/hero.jpg" property="og:image"/>
<meta content="{E["locale"]}" property="og:locale"/>
<meta content="summary_large_image" name="twitter:card"/>
<link href="{url}" rel="canonical"/>
{hreflang(filename)}
{head_common(ed)}
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "@id": "{url}#note",
  "url": "{url}",
  "headline": {json_str(title_txt)},
  "description": {json_str(plain(v["description"]))},
  "inLanguage": "{v["lang"]}",
  "datePublished": "{v["date"]}",
  "dateModified": "{UPDATED[0]}",
  "author": {{ "@id": "{SITE}/#person", "@type": "Person", "name": "Nikhil Unarkant", "url": "{SITE}/" }},
  "isPartOf": {{ "@id": "{E["url"]}#blog" }},
  "image": "{SITE}/assets/img/hero.jpg"
}}
</script>
{UMAMI}
</head>
<body class="feltnoter" data-solid-header="">
<!-- Genereret af scripts/byg-feltnoter.py — ret teksten dér, ikke her. -->
{header(ed, filename)}

<main class="section article-page fn-paper">
<article class="container fn-note" lang="{v["lang"]}">

<span class="fn-label">{E["note"]} {num(note["n"])} · {E["themes"][note["theme"]]} · {minutes(v)} min</span>
<h1>{v["title"]}</h1>
<p class="fn-byline">{ui["by"]} <a href="{site_href(ed, "about.html")}">Nikhil Unarkant</a> · {ui["first"]}, {published(v)}</p>

<div class="fn-body">

{body}

<aside class="fn-shows-up">
<span class="fn-label">{ui["so"]}</span>
<h2>{ui["where"]}</h2>
<ul>
{so}
</ul>
</aside>

<div class="fn-question">
<span class="fn-label">{qlabel}</span>
{v["question"]}
</div>

</div>

{pager(note, ed)}

<nav aria-label="{E["blog"]}" class="fn-next" lang="{ed}">
<a href="index.html">{E["back"]}</a>
<a data-umami-event="LinkedIn" href="https://www.linkedin.com/in/nikhil-unarkant/" rel="noopener" target="_blank">{E["talk"]}</a>
</nav>

</article>
</main>

{footer(ed)}
{ARROW_KEYS}
</body>
</html>
'''


def index_page(ed):
    E = ED[ed]
    items = []
    for note in reversed(NOTES):
        v = view(note, ed)
        title = v["title"].replace("<mark>", '<span class="fn-mark">').replace("</mark>", "</span>")
        tag = f'{v["lang"].upper()} · ' if ed == "da" else ""
        items.append(
            f'<li class="fn-item" data-theme="{note["theme"]}" lang="{v["lang"]}"><a href="{note["slug"]}.html">'
            f'<span class="fn-num">{num(note["n"])}</span><div><h2>{title}</h2>'
            f'<p>{v["summary"]}</p></div><div class="fn-meta" lang="{ed}"><span>{short_date(note, ed)}</span><span>{tag}{minutes(v)} min</span></div></a></li>'
        )
    posts = ",\n    ".join(f'{{ "@id": "{page_url(ed, n["slug"] + ".html")}#note" }}' for n in reversed(NOTES))
    buttons = "\n".join(
        f'<button aria-pressed="false" class="fn-theme" data-theme="{k}" type="button">{t}</button>' for k, t in E["themes"].items()
    )
    nl = "\n"
    return f'''<!DOCTYPE html>
<html lang="{ed}">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<title>{E["blog"]} — Nikhil Unarkant</title>
<meta content="{E["meta_desc"]}" name="description"/>
<meta content="{E["blog"]} — Nikhil Unarkant" property="og:title"/>
<meta content="{E["og_desc"]}" property="og:description"/>
<meta content="website" property="og:type"/>
<meta content="{E["url"]}" property="og:url"/>
<meta content="{SITE}/assets/img/hero.jpg" property="og:image"/>
<meta content="{E["locale"]}" property="og:locale"/>
<meta content="summary_large_image" name="twitter:card"/>
<link href="{E["url"]}" rel="canonical"/>
{hreflang("index.html")}
{head_common(ed)}
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Blog",
  "@id": "{E["url"]}#blog",
  "url": "{E["url"]}",
  "name": "{E["blog"]}",
  "description": "{E["blog_desc"]}",
  "inLanguage": "{ed}",
  "dateModified": "{UPDATED[0]}",
  "author": {{ "@id": "{SITE}/#person", "@type": "Person", "name": "Nikhil Unarkant", "url": "{SITE}/" }},
  "blogPost": [
    {posts}
  ]
}}
</script>
{UMAMI}
</head>
<body class="feltnoter" data-solid-header="">
<!-- Genereret af scripts/byg-feltnoter.py — ret teksten dér, ikke her. -->
{header(ed, "index.html")}

<main class="section article-page fn-paper">
<div class="container">

<div class="fn-intro">
<span class="fn-label">{E["eyebrow"]}</span>
<h1>{E["blog"]}</h1>
<p>{E["intro"]}</p>
<span class="fn-scribble">{E["scribble"]}</span>
</div>

<div aria-label="{E["filter"]}" class="fn-themes" role="group">
<button aria-pressed="true" class="fn-theme" data-theme="alle" type="button">{E["all_"]}</button>
{buttons}
</div>

<ol class="fn-list" reversed>
{nl.join(items)}
</ol>

</div>
</main>

{footer(ed)}
<script>
document.querySelectorAll(".fn-theme").forEach(function (btn) {{
  btn.addEventListener("click", function () {{
    var theme = btn.dataset.theme;
    document.querySelectorAll(".fn-theme").forEach(function (b) {{ b.setAttribute("aria-pressed", String(b === btn)); }});
    document.querySelectorAll(".fn-item").forEach(function (item) {{ item.hidden = theme !== "alle" && item.dataset.theme !== theme; }});
  }});
}});
</script>
</body>
</html>
'''


def main():
    for ed, E in ED.items():
        out = os.path.join(ROOT, E["dir"])
        os.makedirs(out, exist_ok=True)
        for note in NOTES:
            with open(os.path.join(out, note["slug"] + ".html"), "w", encoding="utf-8") as f:
                f.write(note_page(note, ed))
        with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
            f.write(index_page(ed))
    for note in NOTES:
        print(f'{num(note["n"])}  {minutes(view(note, "en"))} min  {note["slug"]}.html  (da + en)')


if __name__ == "__main__":
    main()
