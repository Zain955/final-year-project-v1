"""Edit freely. PROJECTS become facts (assertions); RULES are IF-THEN rules."""
INTERESTS = ["Education", "Health", "Business", "Security", "Games", "Smart devices", "Farming", "Social good"]
SKILLS = ["Python", "Web (HTML/JS)", "Mobile apps", "Database", "AI / ML", "Networking", "Hardware"]
I = dict(zip("E H B S G D F O".split(), INTERESTS))
K = dict(zip("py web mob db ai net hw".split(), SKILLS))

# name | interests | skills | months | level | keywords | first steps
TABLE = """
Smart attendance system|E|py ai db|4|2|attendance face school|Collect consented face photos; build the database; test recognition.
Study planner chatbot|E|py|2|1|chatbot planning study|List student problems; write rules; build the chat screen.
Clinic appointment system|H B|web db|3|1|booking clinic queue|Interview a clinic; draw the database; build booking first.
Medicine reminder app|H O|mob db|3|1|reminder medicine elderly|Sketch screens; add reminders; test with real users.
Inventory and sales manager|B|db web|3|1|inventory shop sales|Visit a shop; list its records; build stock entry.
Phishing link detector|S|py ai|4|2|phishing classify fraud|Find a labelled URL dataset; pick features; train a model.
Network intrusion monitor|S|net py|5|3|monitor attack traffic|Set up a lab network; capture traffic; write detection rules.
Educational puzzle game|G E|mob|3|2|puzzle quiz children|Design one level; playtest it; add more.
Smart home controller|D|hw mob|5|3|home control automation|Order parts early; control one light; add the app.
Smart irrigation system|F D|hw py|5|3|irrigation sensor water|Order a soil sensor; log readings; automate the pump.
Crop recommendation system|F|py ai|3|2|crop soil predict|Get soil and crop data; compare models; build the form.
Blood donor finder|O H|web db|3|1|blood donor search|Define donor records; protect contact details; add search.
Plagiarism checker|E|py db|3|2|plagiarism text school|Collect sample essays; compare text overlap; show matches.
Online quiz platform|E|web db|3|1|quiz exam school|Design the question bank; add timed quizzes; report scores.
Sign language learning app|E O|mob ai|5|3|sign accessibility study|Pick a small sign set; gather data; test recognition.
Library management system|E|db web|3|1|library booking search|List library records; model loans; add search.
Symptom triage chatbot|H|py|3|2|chatbot symptom clinic|Agree safe scope with a clinician; write rules; add warnings.
Disease risk predictor|H|py ai|4|2|predict disease diagnosis|Find a public dataset; train a baseline; explain results.
Fitness tracking app|H|mob db|3|1|fitness planning tracker|Choose activities; log them; draw progress charts.
Online store|B|web db|3|1|shop sales ecommerce|List products; build the cart; test checkout without payments.
Sales forecasting dashboard|B|py ai db|4|2|sales predict dashboard|Gather sales history; forecast monthly; chart errors.
Review sentiment analyser|B|py ai|3|2|sentiment text classify|Collect labelled reviews; train a classifier; show trends.
Restaurant ordering system|B|web mob db|4|2|food queue ecommerce|Map the order flow; build the menu; add kitchen view.
Password strength coach|S E|web|2|1|password security study|List strength rules; build the checker; never store input.
Secure file sharing portal|S|web db net|5|3|encryption privacy sharing|Model threats; use a vetted encryption library; test access.
Spam message filter|S|py ai|3|2|spam classify fraud|Get a labelled dataset; clean text; compare models.
Chess practice game|G|py ai|4|2|chess opponent puzzle|Code the moves; add a simple opponent; tune difficulty.
Typing speed game|G E|web|2|1|typing quiz children|Show text; time typing; keep a score table.
Multiplayer quiz game|G|web net db|4|2|multiplayer quiz realtime|Build one room; sync answers; add scores.
Smart parking system|D B|hw web db|5|3|parking sensor realtime|Test one sensor; send status; show free slots.
RFID access system|D S|hw db|4|2|rfid security control|Read one card; store permissions; log entries.
Air quality monitor|D O|hw py|4|2|pollution sensor dashboard|Calibrate the sensor; log data; plot readings.
Plant disease detector|F|ai mob py|5|3|crop disease diagnosis|Find leaf images; train a model; test on new photos.
Farm market platform|F B|web db|3|1|market ecommerce farmer|Interview farmers; list produce; add orders.
Livestock record keeper|F|mob db|3|1|livestock tracker farmer|List animal records; add entry forms; add reminders.
Weather alert app for farmers|F O|mob web|4|2|weather alert farmer|Choose a weather source; set thresholds; send alerts.
Lost and found portal|O|web db|2|1|lost search sharing|Design the report form; add photos; match items.
Disaster relief coordinator|O|web db net|5|3|disaster alert realtime|Define requests; map resources; plan for weak networks.
Food donation matcher|O B|web mob db|4|2|food donor sharing|Interview a charity; record donations; match by area.
Complaint tracking system|O|web db|3|1|complaint tracker queue|Define categories; track status; report delays.
"""

PROJECTS, FACTS = {}, set()
for row in TABLE.strip().splitlines():
    name, i, s, months, level, words, steps = row.split("|")
    p = PROJECTS[name] = {"interests": [I[x] for x in i.split()], "skills": [K[x] for x in s.split()],
                          "months": int(months), "level": int(level), "keywords": words.split(), "steps": steps}
    FACTS |= {(name, "interest", x) for x in p["interests"]}
    FACTS |= {(name, "requires", x) for x in p["skills"]}
    FACTS |= {(name, "keyword", x) for x in p["keywords"]}
    FACTS |= {(name, "months", p["months"]), (name, "level", p["level"]), (name, "first_steps", steps)}

# Rules: "condition & condition > conclusion". word: comes from NLP.
RULES = []
def _add(prefix, kind, groups):
    for target, words in groups.items():
        RULES.extend((("word:" + w,), f"{kind}:{target}") for w in words.split())

# 1. tool named -> skill
_add("word", "skill", {
 K["py"]: "python django flask pandas", K["web"]: "html css javascript react php",
 K["mob"]: "android flutter kotlin swift ios", K["db"]: "sql mysql mongodb firebase sqlite",
 K["ai"]: "tensorflow pytorch keras sklearn opencv", K["net"]: "networking cisco router wireshark tcp",
 K["hw"]: "arduino raspberry esp32 electronics robotics"})
# 2. topic mentioned -> interest
_add("word", "interest", {
 I["E"]: "teacher student university classroom exam", I["H"]: "hospital doctor patient clinic medical",
 I["B"]: "shop store market company customer", I["S"]: "hacking cyber phishing malware fraud",
 I["G"]: "game gaming puzzle chess", I["D"]: "iot sensor automation smart",
 I["F"]: "farm crop agriculture soil irrigation", I["O"]: "charity community disability volunteer disaster"})
# 3. combined evidence -> wanted feature
for line in """
Education+ai>attendance
Education+py>plagiarism
Education+web>quiz
Education+mob>puzzle
Health+ai>predict
Health+web>booking
Health+mob>reminder
Health+py>symptom
Business+db>inventory
Business+web>ecommerce
Business+ai>sales
Security+ai>phishing
Security+net>attack
Security+web>encryption
Security+hw>rfid
Games+web>multiplayer
Games+ai>opponent
Farming+hw>irrigation
Farming+ai>crop
Farming+mob>weather
Farming+web>market
Smart devices+mob>home
Smart devices+py>pollution
Smart devices+web>parking
Social good+web>complaint
Social good+mob>food
Social good+net>disaster
Social good+db>donor
""".strip().splitlines():
    left, tag = line.split(">")
    interest, skill = left.split("+")
    RULES.append((("interest:" + interest, "skill:" + K[skill]), "want:" + tag))
