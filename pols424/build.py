"""Build POLS424_Exam2_CheatSheet.pdf source (cheatsheet.html): 24 pages = 12 sheets double-sided.
Sheet 1: navigator / keyword index. Sheets 2-11: Q1-Q20. Sheet 12: case playbook / mock map."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import Q

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@page { size: letter; margin: 0.42in 0.5in; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Liberation Sans", Arial, sans-serif; font-size: 11.2pt; line-height: 1.3; color: #111;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { page-break-after: always; break-inside: avoid; }
.page:last-child { page-break-after: auto; }
.top { display: flex; justify-content: space-between; font-size: 8.5pt; color: #555; border-bottom: 1px solid #999; padding-bottom: 2px; margin-bottom: 6px; }
h1 { font-size: 17pt; line-height: 1.15; margin-bottom: 2px; }
.read { font-style: italic; color: #333; margin-bottom: 6px; font-size: 10.3pt; }
.big { background: #eee; border-left: 5px solid #500000; padding: 6px 9px; margin-bottom: 7px; }
.big .def { font-size: 10.8pt; padding-bottom: 4px; margin-bottom: 4px; border-bottom: 1px solid #bbb; }
.big .plain { font-weight: bold; font-size: 12.2pt; }
h2 { font-size: 11.5pt; color: #500000; text-transform: uppercase; letter-spacing: .4px; margin: 7px 0 3px; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #bbb; padding: 2.5px 5px; vertical-align: top; text-align: left; }
th { background: #ddd; font-size: 9.5pt; text-transform: uppercase; }
table.c td:first-child { font-weight: bold; width: 24%; }
table.c td:last-child { width: 30%; }
table.x td:first-child { width: 60%; }
table.x td:last-child { font-weight: bold; }
.trap { margin-top: 6px; border: 1.5px solid #500000; padding: 4px 8px; }
.mix { margin-top: 6px; font-size: 10.2pt; border-top: 1px dashed #777; padding-top: 4px; }
.q { color: #fff; background: #500000; font-weight: bold; text-align: center; white-space: nowrap; width: 0.55in; }
tr.hd td { background: #ddd; font-weight: bold; text-transform: uppercase; font-size: 8.8pt; }
.sub { font-style: italic; margin-bottom: 5px; color: #333; }
.small { font-size: 10pt; line-height: 1.2; }
.kw { column-count: 3; column-gap: 14px; font-size: 9.8pt; line-height: 1.24; }
.kw div { display: flex; justify-content: space-between; border-bottom: 1px dotted #aaa; break-inside: avoid; }
.kw b { color: #500000; }
.box { border: 1.5px solid #500000; padding: 5px 8px; margin: 5px 0; }
ul { padding-left: 16px; } li { margin-bottom: 1px; }
.two { display: flex; gap: 10px; } .two > div { flex: 1; }
"""

def top(right):
    return f'<div class="top"><span>POLS 424 · Exam 2</span><span>{right}</span></div>'

# ---------- Navigator (front of sheet 1) ----------
NAV = [
 ("Theory, method, states", [
  ("Which approach explains it (rational choice, historical, sociological)?", "1"),
  ("Which finding/case best tests a causal claim? Selection on the DV?", "2"),
  ("Ruler taxes/protects; Tilly's war making / state making / extraction", "3"),
 ]),
 ("Classifying regimes &amp; systems", [
  ("Dahl inclusion/contestation; measure includes the outcome", "4"),
  ("Presidential vs. parliamentary (who can remove the executive?)", "5"),
  ("Dominant-party vs. personalist dictatorship", "16"),
  ("Colonies, settler mortality, does a comparison prove causation?", "6"),
 ]),
 ("Elections &amp; parties", [
  ("Mixed-system seat math; effective number of parties; M+1; Cox's assumptions; linkage", "7"),
  ("Is it a party (common label)? Activists, nominations, blind spot", "8"),
  ("Anger at other party without policy change", "9"),
  ("Schedler's chain; why autocrats hold elections; dictator's dilemma", "10"),
 ]),
 ("Legislatures &amp; executives", [
  ("Trustee/delegate; logrolls; agenda control; bicameral veto; brawls", "11"),
  ("Officials respond, but citizens can't remove them", "12"),
  ("Gamson's law; confidence vote → new government; Linz deadlock", "13"),
  ("Executive order; Congress rarely reverses (anticipation)", "15"),
 ]),
 ("Bureaucracy, courts, groups", [
  ("Moral hazard; police patrol vs. fire alarm; targets + review", "14"),
  ("Autocrat's court protects investors; formal vs. real independence", "17"),
  ("Lobbying an ally; donations buy access, not proven influence", "18"),
 ]),
 ("Support, survival, breakdown", [
  ("W, S, loyalty norm; public vs. private goods", "19"),
  ("Surveys: nonresponse, fear, list experiment, age vs. cohort; regime vs. gov't support", "19"),
  ("Co-opting groups with seats; coercion (threats, leases)", "16"),
  ("Backsliding vs. breakdown; protest thresholds; franchise expansion", "20"),
 ]),
]

def nav_page():
    rows = ""
    for g, items in NAV:
        rows += f'<tr class="hd"><td colspan="2">{g}</td></tr>'
        rows += "".join(f'<tr><td>{s}</td><td class="q">Q{q}</td></tr>' for s, q in items)
    return f"""<div class="page">{top("How to navigate")}
<h1>How to Find the Right Page</h1>
<div class="sub">Exam: 30 multiple choice (2.5 pts each) + one 4-part case analysis (25 pts). Printed notes allowed.</div>
<div class="box small"><b>Step 1.</b> Find the course term the question is really asking about (it's usually named or described in the stem).
<b>Step 2.</b> Match it below and flip to that Q page. Its practice items come from the mock exams.
<b>Step 3.</b> For the case analysis, use the <b>Case Playbook</b> (second-to-last page).</div>
<div class="box small"><b>Answer-choice trap (true on both mocks):</b> wrong answers use absolute words: <b>always, every, all, only, must, guarantees, automatically, necessarily, proves, removes all, eliminates</b>.
Right answers are qualified: <b>can, may, tends to, helps, makes … riskier/harder</b>, or "challenges X without establishing Y."</div>
<table class="small"><tr class="hd"><td>If the question is about…</td><td class="q" style="font-size:8pt">Go to</td></tr>{rows}</table>
</div>"""

KEYWORDS = sorted([
 ("Accountability vs. responsiveness","12"),("Acemoglu / settler mortality","6"),("Access (donations)","18"),("Adverse selection","14"),
 ("Age vs. cohort effects","19"),("Agenda control (committee)","11"),("Alternation (DD)","4"),("Anticipation (exec orders)","15"),
 ("Aristotle","4"),("Backsliding vs. breakdown","20"),("Bawn et al. / policy demanders","8"),("Becker","18"),("Behavioralism","1"),
 ("Bermeo","20"),("Bicameralism (symmetry, congruence)","11"),("Blind spot (electoral)","8"),("Brawls (obstruction vs. signaling)","11"),
 ("Collective action problem","20"),("Confidence vote","5, 13"),("Co-optation","16"),("Courts in autocracies","17"),("Cox / M+1","7"),
 ("Credible commitment","17, 20"),("Dahl (inclusion, contestation)","4"),("Delegate (representation)","11"),("Dependent mixed system","7"),
 ("Dictator's dilemma","10"),("Dominant-party regime","16"),("Effective number of parties","7"),("Empowerment (Schedler)","10"),
 ("Encompassing interest","3"),("Executive aggrandizement","20"),("Executive order","15"),("Extraction (Tilly)","3"),
 ("Fire alarm / police patrol","14"),("Franchise expansion","20"),("Freedom House","4"),("Freedom of supply/demand","10"),
 ("Gamson's law","13"),("Gandhi &amp; Przeworski","16"),("Government vs. regime","3, 13"),("Historical institutionalism","1"),
 ("Howell","15"),("Inclusion (Dahl / Schedler)","4, 10"),("Independent mixed system","7"),("Insulation (Schedler)","10"),
 ("Integrity (Schedler)","10"),("Irreversibility","4, 10"),("Judicial independence (formal vs. real)","17"),("Linkage (party system)","7"),
 ("Linz","13"),("List experiment","19"),("Lobbying allies","18"),("Logroll / nonsimultaneous exchange","11"),("Loyalty norm (W/S)","19"),
 ("Malesky &amp; Schuler","12"),("Mason","9"),("McCubbins, Noll &amp; Weingast","14"),("Miller","10"),("Mill's methods","2"),
 ("Moral hazard","14"),("Moustafa","17"),("Necessary vs. sufficient","2"),("Nonresponse bias","19"),("North","1"),
 ("Party, definition","8"),("Personalist regime","16"),("Polarization (social vs. issue)","9"),("Polity","4"),
 ("Presidential vs. parliamentary","5"),("Principal–agent","14"),("Public vs. private goods","19"),("Random assignment","2"),
 ("Rational choice institutionalism","1"),("Regime vs. government support","19"),("Repression / coercion","16"),
 ("Rule of law vs. rule by law","17"),("Schedler's chain","10"),("Selection on the DV","2"),("Selectorate (S) / winning coalition (W)","19"),
 ("Semi-presidential","5"),("Social desirability","19"),("Sociological institutionalism","1"),("State making / war making","3"),
 ("Stationary vs. roving bandit","3"),("Strategic harassment","20"),("Targeted benefits","10"),("Threshold / tipping model","20"),
 ("Tilly","3"),("Trustee","11"),("Validity (outcome in measure)","4"),("Veto player","11"),("Weingast &amp; Marshall","11"),
], key=lambda k: k[0].lower().replace("&amp;", "&"))

def index_page():
    kws = "".join(f"<div><span>{k}</span><b>Q{q}</b></div>" for k, q in KEYWORDS)
    return f"""<div class="page">{top("Keyword index")}
<h1>Keyword Index</h1>
<div class="sub">See a name or term in the question? Find it here.</div>
<div class="kw">{kws}</div>
</div>"""

# ---------- Question pages ----------
def q_page(q):
    c = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{m}</td></tr>" for a, b, m in q["c"])
    x = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in q["x"])
    return f"""<div class="page">{top(f"Question {q['n']} of 20")}
<h1>Q{q['n']}. {q['t']}</h1>
<div class="read">Reading/lecture: {q['r']}</div>
<div class="big"><div class="def"><b>Definition:</b> {q['d']}</div><div class="plain">In plain words: {q['p']}</div></div>
<h2>Concepts she tests</h2>
<table class="c"><tr><th>Concept</th><th>How it shows up</th><th>Answer move</th></tr>{c}</table>
<h2>Practice: her style (from the mocks)</h2>
<table class="x"><tr><th>Scenario</th><th>Answer</th></tr>{x}</table>
<div class="trap"><b>Trap:</b> {q['trap']}</div>
<div class="mix"><b>Don't mix up:</b> {q['mix']}</div>
</div>"""

# ---------- Case playbook ----------
CASE = [
 ("Classify the system (pre-change)", "5", "Presidential: president and legislature elected <b>separately</b> for <b>fixed terms</b>; legislature <b>can't remove</b> the president by no confidence. Cite both features from the case."),
 ("Identify forms of backsliding", "20, 10", "<b>Executive aggrandizement</b>: majority lets president replace judges → court stops checking power (accountability). <b>Strategic harassment/manipulation</b>: suspending critical TV, state vehicles/staff for campaign → uneven field (competition). One labeled paragraph each."),
 ("\"Accurate count = healthy democracy\"", "10, 20", "Count = <b>integrity</b> only. Schedler links still broken: freedom of demand (media suspended), insulation, fair supply. Evidence for backsliding vs. breakdown: <b>can the opposition still realistically win and take office?</b> (meaningful competition, alternation)."),
 ("Evaluate a survey claim", "19", "(1) <b>Nonresponse</b>: only 400 of 1,000; supporters may answer more → overstates. (2) <b>Fear / social desirability</b>: \"can officials see my answers?\" → hide opposition. (Also: \"system\" ≠ government.) Fix: <b>list experiment / anonymity</b> (fear) or follow-up/weighting (nonresponse); say which problem it fixes."),
 ("Name the theory: seats for organized groups", "16", "<b>Co-optation</b> (Gandhi &amp; Przeworski): ruler gives seats + limited policy influence; groups deliver cooperation. Not democracy: no competitive elections, opposition can't replace the ruler."),
 ("Principal, agents, oversight, accountability", "14, 12", "Principal = ruler; agents = agency managers. Problem: <b>different goals</b> (favor relatives) + <b>hidden info</b> (conceal records) → moral hazard. Oversight = <b>fire alarm</b> (complaint channel). Ruler sanctions managers; citizens <b>can't</b> sanction the ruler → not accountability to citizens."),
 ("Form of control; quiet streets", "16, 19", "<b>Coercion through economic dependence</b> (lease threats). Quiet = <b>compliance</b>, not approval (people hide views). Observation: behavior when threat is removed or anonymous (list experiment), private vs. public attitudes."),
 ("Collective action + tipping", "20", "Protest is a public good with private risk → free-ride, stay home. Tipping: each joins when enough <b>others</b> do; cascade if early joiners trigger the next threshold, stall if a gap. Encourager: threats <b>not enforced</b> / bigger visible crowd → lowers perceived risk."),
]

def case_page():
    rows = "".join(f'<tr><td><b>{p}</b></td><td class="q">Q{q}</td><td>{w}</td></tr>' for p, q, w in CASE)
    return f"""<div class="page">{top("Case analysis playbook")}
<h1>Case Analysis Playbook (25 pts)</h1>
<div class="box small"><b>Formula for every part:</b> (1) <b>Name</b> the concept in course terms → (2) point to a <b>specific fact</b> from the case → (3) explain the <b>mechanism</b> ("because…") → (4) if asked to evaluate, say what the evidence <b>does and doesn't</b> show.
If a part asks for <b>two</b> things, write two labeled paragraphs. Write legibly: she won't grade what she can't read.</div>
<table class="small"><tr><th>Prompt type (from mocks)</th><th class="q" style="background:#ddd;color:#111">Page</th><th>What to write</th></tr>{rows}</table>
</div>"""

# ---------- Mock map ----------
MOCK = {
 "A": ("C A B C C D A A D B A A B A C C D B B C D B D D B D A B C A",
       "1 2 3 4 5 6 7 7 7 7 8 9 10 10 11 11 12 13 13 14 14 15 19 19 17 18 19 19 20 20",
       [("A","5"),("B","20, 10"),("C","10, 20"),("D","19")]),
 "B": ("A A C C D D C A C B A B D A C D B B D C A D A A B D C B B C",
       "1 2 3 4 16 6 7 7 7 7 8 8 10 10 11 11 11 13 13 14 14 15 19 19 17 18 19 19 20 20",
       [("A","16"),("B","14, 12"),("C","16, 19"),("D","20")]),
}

def mock_page():
    out = ""
    for m, (ans, qs, case) in MOCK.items():
        ans, qs = ans.split(), qs.split()
        cells = "".join(f"<tr><td>{i+1}</td><td><b>{a}</b></td><td>Q{q}</td>"
                        f"<td>{i+16}</td><td><b>{ans[i+15]}</b></td><td>Q{qs[i+15]}</td></tr>"
                        for i, (a, q) in enumerate(zip(ans[:15], qs[:15])))
        cs = " · ".join(f"Part {p} → Q{q}" for p, q in case)
        out += f"""<div><h2>Mock {m}</h2>
<table class="small" style="text-align:center"><tr><th>#</th><th>Ans</th><th>Page</th><th>#</th><th>Ans</th><th>Page</th></tr>{cells}</table>
<div class="small" style="margin-top:4px"><b>Case:</b> {cs}</div></div>"""
    return f"""<div class="page">{top("Mock exam map")}
<h1>Mock Exams: Answers → Page</h1>
<div class="sub">Self-check: take a mock with this packet, then grade here. Every item maps to a page that covers it.</div>
<div class="two">{out}</div>
<div class="box small" style="margin-top:8px"><b>Math checks.</b> Dependent mixed (A #7): target 50 each → A 50−40 = <b>10</b>, B 50−20 = <b>30</b>.
Independent (B #7): A 20+20 = <b>40</b>, B 40+20 = <b>60</b>.
ENP (A #9, B #9): 1 ÷ (0.5² + 0.5²) = <b>2</b>.
Thresholds A #29 (0,1,3,4): 1 → 2 → needs 3, sees 2 → <b>2</b>. B #29 (0,1,2,4): 1 → 2 → 3 → needs 4, sees 3 → <b>3</b>.</div>
</div>"""

pages = [nav_page(), index_page()] + [q_page(q) for q in Q] + [case_page(), mock_page()]
open(os.path.join(HERE, "cheatsheet.html"), "w").write(
    f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>POLS 424 Exam 2 Notes</title><style>{CSS}</style></head><body>'
    + "\n".join(pages) + "</body></html>")
print(len(pages), "pages")
