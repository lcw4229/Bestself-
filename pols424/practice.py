"""Practice items written in the instructor's in-class style: short real-world
examples you classify into a lecture concept (as in her 'Practice' and clicker slides)."""

P = {
1: ("Formal rule, informal rule, or organization (a player)?", [
    ("The U.S. Constitution", "formal institution"),
    ("Tipping at a restaurant", "informal institution"),
    ("The Democratic Party", "organization (a player, not a rule)"),
    ("A property deed enforced by courts", "formal institution; lowers transaction costs")]),
2: ("Which method, and what's the flaw?", [
    ("Study only countries that had revolutions to find the cause", "Method of Agreement; flaw: selection on the DV"),
    ("Compare similar households, one group got cholera, one didn't", "Method of Difference (Snow); careful: association ≠ causation"),
    ("Test \"rich democracies survive longer\" on 150 countries", "statistical method"),
    ("\"Democracy ought to guarantee equality\"", "normative claim; not an empirical test")]),
3: ("Contractarian or predatory? What changed: government, regime, state, or nation?", [
    ("Mayflower Compact", "contractarian"),
    ("Vikings demand payment not to attack", "predatory"),
    ("A lord defeats rivals, then taxes and protects villages", "predatory (stationary bandit)"),
    ("New president after an election", "government"),
    ("USSR breaks into sovereign units", "state")]),
4: ("Which DD condition? Which evaluation problem?", [
    ("Multiple parties compete and any could win", "ex ante uncertainty"),
    ("The winner is allowed to take office", "ex post irreversibility"),
    ("Losing parties can compete in future elections", "repeatability"),
    ("Same rules, different scores across coders", "reliability"),
    ("Score published without its rules or components", "replicability"),
    ("\"Democracy\" score counts only the number of elections", "validity")]),
5: ("Presidential, parliamentary, or semi-presidential?", [
    ("The legislature can vote the prime minister out", "parliamentary"),
    ("Executive elected separately for a fixed term; legislature can't remove them", "presidential"),
    ("Elected president + a PM who answers to the legislature", "semi-presidential"),
    ("Two presidential countries, but only one president can rule by decree", "label doesn't explain it; look at specific powers")]),
6: ("Geography or institutions?", [
    ("North vs. South Korea", "institutions (same geography and culture)"),
    ("Aztec/Inca areas rich in 1500, poorer today", "institutions (reversal of fortune)"),
    ("High settler mortality → Europeans extract instead of settling", "institutions (extractive)"),
    ("\"Tropical climate causes poverty\"", "geography hypothesis (Acemoglu rejects)")]),
7: ("Mechanical or strategic effect? How many viable candidates?", [
    ("A party wins 40% of votes but 60% of seats", "mechanical effect"),
    ("A voter switches from a third party to a major party", "strategic voting"),
    ("Donors refuse to fund a third candidate", "strategic (elite coordination)"),
    ("A district elects 3 seats (M = 3)", "about 4 viable candidates (M+1)")]),
8: ("Groups-run party or politician-run party?", [
    ("A gun-rights group backs a primary challenger", "intense policy demander controlling the nomination"),
    ("Party shifts a position and most voters don't notice", "electoral blind spot"),
    ("A candidate moves to the center to win the median voter", "office-seeking view (what Bawn et al. argue against)")]),
9: ("Social polarization, issue polarization, or sorting?", [
    ("Two voters agree on taxes but won't date across party lines", "social polarization"),
    ("Democrats and Republicans disagree on abortion", "issue polarization"),
    ("Party lines up with religion and race", "sorting"),
    ("Anger at the other party rises while issue views stay the same", "sorting → social polarization")]),
10: ("What does the autocratic election do?", [
    ("Regime raises spending where its vote share dropped", "information → policy responsiveness"),
    ("Regime wins 99% to show no one can challenge it", "signals strength"),
    ("Regime gives legislative seats to local elites", "co-optation"),
    ("Regime uses results to see which officials deliver votes", "information / identifying supporters")]),
11: ("What's the problem, or what's the solution?", [
    ("A votes for B's dam today; B's vote on A's bill comes next year", "enforcement problem (non-simultaneous exchange)"),
    ("Farm-state members on the agriculture committee", "self-selection (high-demand outliers)"),
    ("Committee refuses to send a bill to the floor", "gatekeeping"),
    ("Committee reshapes the bill in conference", "ex post veto")]),
12: ("Nodding or needling, and why is it allowed?", [
    ("Delegate asks a minister why a local hospital is unfinished", "needling → gives the regime information"),
    ("Delegate praises the party line", "nodding"),
    ("Regime broadcasts ministers being questioned", "information + responsive image (co-optation)"),
    ("No delegate questions the party's right to rule", "criticism stays limited")]),
13: ("Which peril of presidentialism?", [
    ("Both president and congress claim the people's mandate", "dual democratic legitimacy"),
    ("President at 15% approval can't be removed until the term ends", "rigidity (fixed terms)"),
    ("Losing candidate gets nothing for 4 years", "winner-take-all / zero-sum"),
    ("President calls opponents \"enemies of the people\"", "plebiscitarian style / intolerance")]),
14: ("Drift, police patrol, fire alarm, or ex ante procedure?", [
    ("Agency writes rules Congress didn't intend", "bureaucratic drift"),
    ("Committee holds regular oversight hearings", "police patrol"),
    ("Interest groups complain or sue when an agency strays", "fire alarm"),
    ("Law requires notice-and-comment before any rule", "ex ante procedure (stack the deck)")]),
15: ("Which unilateral tool, and can it be reversed?", [
    ("President directs agencies to change a policy", "executive order"),
    ("President signs a bill but says parts won't be enforced", "signing statement"),
    ("Deal with a foreign leader without the Senate", "executive agreement"),
    ("Congress passes a reversal; the president vetoes it", "needs 2/3 override → first mover wins")]),
16: ("Elite or mass threat, and how does the dictator respond?", [
    ("Generals plotting a coup", "elite threat → share power through a party or legislature"),
    ("Nationwide protests", "mass threat → policy concessions via a legislature"),
    ("Opposition given a few seats in parliament", "co-optation"),
    ("Dictator with no serious rivals", "less need to institutionalize")]),
17: ("Why would the regime want this court?", [
    ("Foreign investors fear their property will be seized", "credible commitment"),
    ("Regime wants to rein in corrupt local officials", "control the bureaucracy"),
    ("Court strikes down a policy the regime wanted gone", "offload blame for unpopular decisions"),
    ("Activists sue to challenge an emergency law", "judicialization (backfire)")]),
18: ("Who wins the pressure contest?", [
    ("A few sugar producers vs. millions of consumers", "producers (better at controlling free riders)"),
    ("A subsidy becomes extremely wasteful", "taxed groups push back harder (deadweight cost)"),
    ("A tariff is replaced by a less wasteful direct payment", "competition favors efficient policies")]),
19: ("Large or small W? Public or private goods?", [
    ("Leader builds national highways and schools", "large W → public goods"),
    ("Leader gives oil money to 200 generals", "small W → private goods"),
    ("Everyone votes, but only a tiny coalition matters", "small W / large S → loyalty norm, long survival"),
    ("Leader loses office after a recession", "large W (democracy)")]),
20: ("Which form of backsliding, rising or declining?", [
    ("Elected leader extends their own term through a friendly court", "executive aggrandizement (rising)"),
    ("Military coup that promises elections within a year", "promissory coup (rising)"),
    ("Opposition candidates disqualified months before the vote", "strategic manipulation (rising)"),
    ("Ballots stuffed on election day", "election-day fraud (declining)"),
    ("Tanks seize the palace and suspend the constitution", "classic coup (declining)")]),
}

def render(n):
    prompt, items = P[n]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in items)
    return (f'<h2>Practice: her style</h2><div class="ex"><p><b>{prompt}</b></p>'
            f'<table class="pr">{rows}</table></div>')

CSS = """
.ex table.pr td { border: none; border-bottom: 1px dotted #aaa; padding: 2px 4px; }
.ex table.pr td:first-child { font-weight: normal; width: 60%; }
.ex table.pr td:last-child { font-weight: bold; }
"""
