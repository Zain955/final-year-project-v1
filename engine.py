from knowledge_base import PROJECTS, RULES


def infer(facts):
    """Forward chaining: fire rules until nothing new can be concluded."""
    facts, fired, changed = set(facts), [], True
    while changed:
        changed = False
        for conds, result in RULES:
            if result not in facts and all(c in facts for c in conds):
                facts.add(result)
                fired.append(f"IF {' AND '.join(conds)} THEN {result}")
                changed = True
    return facts, fired


def recommend(interests, skills, months, level, words=(), limit=3):
    """Infer new facts, then score each project and explain the score."""
    facts, fired = infer({f"word:{w}" for w in words} | {f"interest:{i}" for i in interests}
                         | {f"skill:{s}" for s in skills})
    results = []
    for name, p in PROJECTS.items():
        same = [i for i in p["interests"] if f"interest:{i}" in facts]
        have = [s for s in p["skills"] if f"skill:{s}" in facts]
        hits = [k for k in p["keywords"] if f"want:{k}" in facts or k in words]
        if p["months"] > months or not (same or have or hits):
            continue
        score = (40 * bool(same) + round(30 * len(have) / len(p["skills"]))
                 + min(20, 10 * len(hits)) + (10 if p["level"] <= level else 0))
        why = []
        if same:
            why.append("Matches your interest in " + ", ".join(same))
        if have:
            why.append("You already know " + ", ".join(have))
        if hits:
            why.append("Related to " + ", ".join(hits))
        why.append(f"Fits your time (needs about {p['months']} months)")
        if p["level"] > level:
            why.append("It is harder than the level you chose")
        results.append({"name": name, "score": score, "why": why, "steps": p["steps"],
                        "learn": [s for s in p["skills"] if s not in have]})
    return sorted(results, key=lambda r: -r["score"])[:limit], fired
