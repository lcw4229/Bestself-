"""Two navigation pages (front and back of sheet 1) for the POLS 424 notes."""

GROUPS = [
 ("Where states and rules come from", [
   ("A group agrees to create a ruler, OR a strongman forces taxes for protection; is X a state?", "How did this state form?", "3"),
   ("Why rules or property rights matter; enforcing deals; \"it's always been this way\"", "Why do rules shape behavior?", "1"),
   ("Why one country is rich and another poor; colonies; North vs. South Korea", "Is it institutions, not geography?", "6"),
 ]),
 ("Studying &amp; classifying", [
   ("How to study something with few countries; a flawed study; is a claim testable?", "Is this about research method?", "2"),
   ("Is country X a democracy? Which measure (DD, Polity, Freedom House)?", "Is this about defining or measuring?", "4"),
   ("Presidential vs. parliamentary label; same label, different powers", "Is this about system type?", "5"),
 ]),
 ("Elections, parties &amp; voters", [
   ("Two parties vs. many; wasted votes; electoral rules", "How many parties, and why?", "7"),
   ("Activists or groups pick candidates; party is more extreme than voters", "Who controls the party?", "8"),
   ("Voters hate the other side but agree on issues; polarization", "Why are voters loyal?", "9"),
 ]),
 ("Branches of government (mostly democracies)", [
   ("Vote trading; committees; seniority in Congress", "How do legislators get deals done?", "11"),
   ("Presidential deadlock; unpopular president can't be removed", "Is presidentialism the problem?", "13"),
   ("Agency ignores Congress; hearings and red tape required", "How are bureaucrats controlled?", "14"),
   ("President uses an executive order; Congress can't undo it", "Is the president acting alone?", "15"),
   ("Lobbying; subsidies vs. taxes; small group beats big group", "Which group has more pressure?", "18"),
 ]),
 ("Dictatorships", [
   ("Dictator holds elections they're sure to win; spends more after a weak result", "Is the election for information?", "10"),
   ("Delegates in a one-party parliament criticize ministers", "What does the legislature do?", "12"),
   ("Dictator creates a legislature or allows parties; lasts longer", "Why create institutions?", "16"),
   ("Regime creates an independent-looking court; court later defies it", "Why have courts?", "17"),
   ("Leader pays off generals (small group) vs. builds schools (everyone)", "Who must the leader keep happy?", "19"),
 ]),
 ("Democracy declining", [
   ("Elected leader slowly packs courts and the media; coup promising elections", "Is democracy eroding?", "20"),
 ]),
]


HOWSHEASKS = [
 ("\"Contractarian or predatory?\" / \"What changed: government, regime, state, or nation?\"", "3"),
 ("\"Which DD condition is this?\" / \"Validity, reliability, or replicability?\" / \"Which of Aristotle's regimes?\"", "4"),
 ("\"Method of Agreement or Difference?\" / \"What's wrong with this study?\"", "2"),
 ("\"Presidential, parliamentary, or semi-presidential?\"", "5"),
 ("\"Which measure should you use to test…?\"", "4"),
]

PAIRS = [
 ("1 vs 6", "Q1 = why rules matter in general. Q6 = evidence that institutions cause wealth (colonies, Korea)."),
 ("2 vs 4", "Q2 = how to compare and test. Q4 = how to define and measure democracy."),
 ("5 vs 13", "Q5 = labels tell you little. Q13 = presidentialism is risky."),
 ("13 vs 15", "Q13 = dangers of presidential systems. Q15 = tools presidents use alone."),
 ("8 vs 9", "Q8 = groups control parties. Q9 = voters' identities drive loyalty."),
 ("10 vs 12 vs 16", "Q10 = elections give information. Q12 = what delegates do. Q16 = why create legislatures and parties."),
 ("16 vs 19", "Q16 = institutions co-opt rivals. Q19 = size of the coalition decides public vs. private goods."),
 ("11 vs 14", "Q11 = legislators organizing themselves. Q14 = Congress controlling agencies."),
 ("4 vs 20", "Q4 = is it a democracy? Q20 = how a democracy erodes."),
]

KEYWORDS = sorted([
 ("Acemoglu","6"),("Activists","8"),("Agency / bureaucracy","14"),("Agreement, Mill's Method of","2"),("Alternation in power","4"),
 ("Anocracy","4"),("Aristotle's regimes","4"),("Autogolpe / self-coup","20"),("Backsliding","20"),("Bandit, roving / stationary","3"),
 ("Bawn et al.","8"),("Becker","18"),("Bermeo","20"),("Blind spot (electoral)","8"),("Botswana","4"),("Bueno de Mesquita","19"),
 ("Bureaucratic drift","14"),("Cheibub, Elkins &amp; Ginsburg","5"),("Cheibub, Gandhi &amp; Vreeland","4"),("Colonies / settler mortality","6"),
 ("Committees","11"),("Contestation / inclusion","4"),("Contractarian view","3"),("Co-optation","16"),("Courts","17"),("Cox","7"),
 ("Credible commitment","17"),("Dahl / polyarchy","4"),("DD measure","4"),("Deadweight cost","18"),("Difference, Mill's Method of","2"),
 ("Dual legitimacy","13"),("Duverger's Law","7"),("Egypt","17"),("Elections in dictatorships","10"),("Executive aggrandizement","20"),
 ("Executive order","15"),("Falsifiability","2"),("Fire alarm / police patrol","14"),("Formal / informal rules","1"),
 ("Freedom House","4"),("Free riders","18"),("Gandhi &amp; Przeworski","16"),("Herbst","3"),("Howell","15"),("Interest groups","18"),
 ("Korea, North vs South","6"),("Lijphart","2"),("Linz","13"),("Logrolling / vote trading","11"),("M+1 rule","7"),
 ("Malesky &amp; Schuler","12"),("Mason","9"),("McCubbins, Noll &amp; Weingast","14"),("Miller","10"),("Moustafa","17"),
 ("Nominations","8"),("North","1"),("Parliamentary system","5"),("Path dependence","1"),("Polarization","9"),("Polity IV","4"),
 ("Predatory view","3"),("Presidential system","5, 13"),("Principal–agent","14"),("Promissory coup","20"),("Property rights","1, 6"),
 ("Proportional representation","7"),("Public vs. private goods","19"),("Reliability / validity","4"),("Reversal of fortune","6"),
 ("Selection on the DV","2"),("Selectorate / winning coalition","19"),("Semi-presidential","5"),("Small N","2"),("Sorting (partisan)","9"),
 ("Stack the deck","14"),("State, definition (Weber)","3"),("State of nature","3"),("Strategic voting","7"),("Tilly","3"),
 ("Transaction costs","1"),("Unilateral powers","15"),("Vietnam","12"),("Weingast &amp; Marshall","11"),("Wittfogel","3"),
], key=lambda k: k[0].lower().replace("&amp;", "&"))

CSS = """
.nav h1 { font-size: 18pt; margin-bottom: 2px; }
.nav .sub { font-style: italic; margin-bottom: 8px; color: #333; }
.nav table.g { width: 100%; border-collapse: collapse; font-size: 9.1pt; line-height: 1.18; }
.nav table.g td { border: 1px solid #bbb; padding: 1.5px 5px; vertical-align: middle; }
.nav table.g td.qq { width: 0.55in; text-align: center; font-weight: bold; font-size: 11pt; color: #fff; background: #500000; }
.nav table.g td.ask { width: 30%; font-style: italic; }
.nav table.g td:first-child { font-weight: normal; width: auto; }
.nav tr.hd td { background: #ddd; font-weight: bold; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .4px; border-color: #999; }
.nav .steps { font-size: 9.6pt; line-height: 1.2; margin-bottom: 4px; }
.nav .steps li { margin-bottom: 1px; }
.kw { column-count: 3; column-gap: 14px; font-size: 9.6pt; line-height: 1.28; }
.kw div { display: flex; justify-content: space-between; border-bottom: 1px dotted #aaa; break-inside: avoid; }
.kw b { color: #500000; }
.nav .ask2 { font-size: 9.4pt; line-height: 1.25; margin-bottom: 3px; }
.nav table.hs { margin-bottom: 7px; }
.pairs td { font-size: 10pt; padding: 2px 6px; }
.pairs td:first-child { width: 1.1in; font-weight: bold; }
"""

def build():
    rows = ""
    for g, items in GROUPS:
        rows += f'<tr class="hd"><td colspan="3">{g}</td></tr>'
        for sit, ask, q in items:
            rows += f'<tr><td>{sit}</td><td class="ask">{ask}</td><td class="qq">Q{q}</td></tr>'
    hs = "".join(f'<tr><td>{a}</td><td class="qq">Q{q}</td></tr>' for a, q in HOWSHEASKS)
    p1 = f"""<div class="page nav">
<div class="top"><span>POLS 424 · Exam 2</span><span>How to navigate</span></div>
<h1>How to Find the Right Question</h1>
<div class="sub">Read the exam scenario, figure out what kind of situation it is, then flip to that page.</div>
<ol class="steps">
<li><b>Who's involved?</b> A dictatorship → see the Dictatorships section. Voters or parties → Elections. A branch of government → Branches.</li>
<li><b>What's the puzzle?</b> Match it to a row below. Not sure? Look up a keyword on the back of this page.</li>
<li><b>Flip to the page</b> and use its "How to answer" steps. The top-right corner of each page shows the question number.</li>
</ol>
<div class="ask2"><b>How she asks:</b> she lists short real-world examples and has you <b>classify each one</b> into a lecture concept ("Which…?", "X or Y?"). Each question page ends with practice items in that format. Her signature formats:</div>
<table class="g hs">{hs}</table>
<table class="g"><tr class="hd"><td>If the situation involves…</td><td class="ask">Ask yourself</td><td class="qq" style="font-size:9.5pt">Go to</td></tr>{rows}</table>
</div>"""
    kws = "".join(f"<div><span>{k}</span><b>Q{q}</b></div>" for k, q in KEYWORDS)
    prs = "".join(f"<tr><td>Q{a}</td><td>{b}</td></tr>" for a, b in PAIRS)
    p2 = f"""<div class="page nav">
<div class="top"><span>POLS 424 · Exam 2</span><span>Keyword index</span></div>
<h1>Keyword Index</h1>
<div class="sub">See a name, term, or country in the question? Find it here.</div>
<div class="kw">{kws}</div>
<h2>Easy to mix up</h2>
<table class="pairs">{prs}</table>
</div>"""
    return p1 + "\n" + p2 + "\n"
