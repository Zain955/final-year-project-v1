from knowledge_base import PROJECTS, FACTS, RULES, INTERESTS, SKILLS
from engine import infer, recommend
from nlp import analyse

count = 0
def check(ok, message):
    global count
    assert ok, message
    count += 1

check(len(RULES) >= 100, "need 100 rules")
check(len(set(RULES)) == len(RULES), "duplicate rule")
check(len(FACTS) >= 300, "need 300 facts")
for conds, result in RULES:                      # every rule fires
    check(result in infer(conds)[0], f"rule failed: {conds}")
for name, p in PROJECTS.items():                 # every project is valid
    check(set(p["interests"]) <= set(INTERESTS), name)
    check(set(p["skills"]) <= set(SKILLS), name)
    check(2 <= p["months"] <= 8, name)
    check(p["level"] in (1, 2, 3), name)
    check(len(p["keywords"]) == 3, name)
for conds, result in RULES:                      # every wanted tag is used
    if result.startswith("want:"):
        check(any(result[5:] in p["keywords"] for p in PROJECTS.values()), result)

r = analyse("I know Pyhton and machine learning. I don't know arduino. Farming crops, 5 months, easy")
check({"python", "tensorflow", "crop", "farm"} <= r["words"], r)
check("arduino" in r["ignored"] and "arduino" not in r["words"], r)
check(r["months"] == 5 and r["level"] == 1, r)
top = recommend([], [], 5, 2, r["words"])[0]
check(top[0]["name"] == "Crop recommendation system", top)
print(f"{len(RULES)} rules, {len(FACTS)} facts, {count} assertions passed")
