import copy
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Inches(1))
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.line_spacing = 2.0; st.paragraph_format.space_after = Pt(0)
cp = doc.core_properties; cp.author = "Landon Worrich"; cp.comments = ""; cp.title = "Q7 section"

def P(t, indent=True):
    p = doc.add_paragraph(t)
    if indent: p.paragraph_format.first_line_indent = Inches(0.5)
    return p
def H(t):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    r = p.add_run(t); r.bold = True
def H2(t):
    p = doc.add_paragraph(); p.paragraph_format.keep_with_next = True
    r = p.add_run(t); r.bold = True

H("Question 7 (New): Council Abolition and the Share of Poor Households")
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run("Author: Landon Worrich").italic = True

H2("Question")
P("In 2010, did the share of officially poor households differ between council-abolition and comparison communes? My outcome is poverty_rate, which is the share of a commune's households that the government officially counts as poor. I multiplied it by 100 so it is in percent, which means a difference of 1 is one percentage point. X is the same as in the Main Question: treated_district is 1 if the commune's district lost its elected council in 2009 and 0 if the district kept it.")

H2("Reasoning and Expectation")
P("I expected communes that lost their council to have a slightly higher share of poor households, about 1 to 2 percentage points higher. My reasoning builds on the Main Question. If council members were the ones speaking up for small villages, then losing them could mean fewer roads, markets, and support programs reaching the poorest communes. Officials who answer to the province would probably focus on bigger and more visible projects, and poor households in small villages would be easier to overlook. Over time, that could leave more households below the poverty line.")
P("I was not very confident in this. The councils were only gone for about a year before the 2010 survey, and poverty usually changes slowly, so there may not have been enough time for any effect to show up. It is also possible that the central government did a better job of reaching poor communes once the council was out of the way, which would push poverty down instead of up.")

H2("Sample and Models")
P("I used the 2010 wave and kept the 2,036 communes that have poverty and all of the controls recorded, which drops 9 of the 2,045 communes because their poverty rate is blank. The average commune has 15.6% of its households counted as poor, with a standard deviation of about 15.5 percentage points. Table 3 shows three regressions. Model 1 has no controls. Model 2 adds the team's three controls: log household density, distance to the nearest town, and whether the commune is a Program 135 commune. Model 3 is the same as Model 2 but drops the Program 135 control, so I can check whether that one control is driving the result.")

H2("Results")
PLACEHOLDER_TABLE = doc.add_paragraph("[[TABLE3]]")
P("Before adding controls, the result goes the opposite way from what I expected. Communes that lost their council have 13.0% of their households counted as poor, compared to 16.0% in communes that kept their council (Figure 5). Model 1 shows this gap is about 3.0 percentage points (95% CI: -5.0 to -1.0), and it is statistically significant.")
PLACEHOLDER_FIG = doc.add_paragraph("[[FIG5]]")
cap = doc.add_paragraph(); cap.paragraph_format.line_spacing = 1.0; cap.paragraph_format.space_after = Pt(12)
r = cap.add_run("Figure 5. "); r.bold = True
cap.add_run("Average share of households officially counted as poor in 2010, for communes in districts that kept their council (N = 1,765) and districts that lost it (N = 271). Error bars show 95% confidence intervals. The raw gap of about 3 percentage points mostly disappears once Table 3 adds controls.")
P("Once I add the controls, most of that gap goes away. In Model 2 the difference shrinks to -0.46 percentage points (95% CI: -1.90 to 0.97), which is very small compared to the 15.5-point standard deviation and is not statistically different from zero. The reason seems to be that the abolition communes were already different. They are more crowded (a median of about 169 households per square kilometer compared to about 110) and a little closer to town, and crowded communes near towns tend to have less poverty no matter what happened to their council. So the lower poverty in abolition communes looks like it comes from where those communes are, not from losing the council.")
P("Model 3 gives almost the same answer without the Program 135 control (-0.42 percentage points, 95% CI: -1.97 to 1.13). This tells me the result does not depend on that one control. Overall, I did not find evidence for my expectation that abolition raised poverty. After accounting for density and distance, communes that lost their council look about the same as communes that kept it.")

H2("Main Limitation")
P("The biggest problem with this question is the Program 135 control. Program 135 is the government's program for very poor communes, so whether a commune is in it is almost a measure of poverty itself. In my data, Program 135 communes have about 35% of their households counted as poor, compared to about 11% for other communes. Controlling for it means I am partly comparing communes that are already equally poor, which can hide a real difference in poverty instead of revealing it. Program 135 status could also have been changed by the reform if the province decided which communes got help. Model 3 helps with this, since the result barely moves without that control, but it does not solve the bigger issue that poverty was measured in 2010, after the councils were removed. Because of that, and because districts were not picked at random, this question shows an association and not a causal effect.")

# insert Table 3 from R export and Figure 5
body = doc.element.body
tdoc = Document("Table3_Q7.docx")
anchor = PLACEHOLDER_TABLE._p
for el in list(tdoc.element.body):
    if el.tag.endswith("sectPr"): continue
    anchor.addprevious(copy.deepcopy(el))
anchor.getparent().remove(anchor)
fp = PLACEHOLDER_FIG
fp.text = ""; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fp.paragraph_format.line_spacing = 1.0
fp.paragraph_format.keep_with_next = True
fp.add_run().add_picture("Figure5_Q7.png", width=Inches(5.8))
doc.save("Q7_Section_Landon.docx"); print("ok")
