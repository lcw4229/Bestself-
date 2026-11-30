# POLS 209 | Final Project, Question 7 (New): Poverty and council abolition
# Author: Landon Worrich (lworrich@tamu.edu)
#
# Question: In 2010, did the share of officially poor households differ
# between council-abolition and comparison communes?
#
# Put this script in the same folder as the project_files folder, then
# Session -> Set Working Directory -> To Source File Location.

library(ggplot2)
library(flextable)
library(officer)

# 1. Load data and keep 2010 --------------------------------------------
df <- read.csv("project_files/malesky_vietnam_recentralization/analysis.csv")
df <- df[df$survey_year == 2010, ]
nrow(df)                                # 2,045 communes in 2010

# Outcome: poverty_rate is a proportion (0-1). Multiply by 100 so it is in
# percent, and a difference of 1 means one percentage point.
df$poverty_pct <- 100 * df$poverty_rate
sum(is.na(df$poverty_pct))              # 9 communes missing poverty

# Keep communes with the outcome and all controls recorded
df_q7 <- df[!is.na(df$poverty_pct) & !is.na(df$treated_district) &
            !is.na(df$log_household_density) &
            !is.na(df$distance_to_nearest_town_km) &
            !is.na(df$program_135_commune), ]
nrow(df_q7)                             # 2,036 communes

# 2. Group averages -------------------------------------------------------
tapply(df_q7$poverty_pct, df_q7$treated_district, mean)   # 0: 15.98, 1: 12.98
table(df_q7$treated_district)                             # 0: 1,765, 1: 271
sd(df_q7$poverty_pct)                                     # 15.47

# 3. Regressions ------------------------------------------------------------
# Model 1: no controls
m1 <- lm(poverty_pct ~ treated_district, data = df_q7)
# Model 2: the team's controls (density, distance, Program 135)
m2 <- lm(poverty_pct ~ treated_district + log_household_density +
           distance_to_nearest_town_km + program_135_commune, data = df_q7)
# Model 3: same as Model 2 but WITHOUT Program 135 (check on that control)
m3 <- lm(poverty_pct ~ treated_district + log_household_density +
           distance_to_nearest_town_km, data = df_q7)

summary(m1); summary(m2); summary(m3)
confint(m1)["treated_district", ]
confint(m2)["treated_district", ]
confint(m3)["treated_district", ]

# 4. Table 3: regression table ---------------------------------------------
fmt <- function(m, term) {
  if (!term %in% names(coef(m))) return("")
  est <- coef(summary(m))[term, "Estimate"]
  se  <- coef(summary(m))[term, "Std. Error"]
  p   <- coef(summary(m))[term, "Pr(>|t|)"]
  stars <- ifelse(p < 0.01, "***", ifelse(p < 0.05, "**", ifelse(p < 0.1, "*", "")))
  paste0(formatC(est, format = "f", digits = 2), stars, "\n(",
         formatC(se, format = "f", digits = 2), ")")
}
terms <- c("treated_district", "log_household_density",
           "distance_to_nearest_town_km", "program_135_commune", "(Intercept)")
term_labels <- c("Council abolished (1 = yes)", "Log household density",
                 "Distance to nearest town (km)", "Program 135 commune (1 = yes)",
                 "Constant")
models <- list(m1, m2, m3)
table3 <- data.frame(Variable = term_labels,
                     `(1) No controls` = sapply(terms, function(t) fmt(m1, t)),
                     `(2) All controls` = sapply(terms, function(t) fmt(m2, t)),
                     `(3) No Program 135` = sapply(terms, function(t) fmt(m3, t)),
                     check.names = FALSE)
table3 <- rbind(table3,
  data.frame(Variable = c("Observations", "R-squared"),
             `(1) No controls` = c(format(nobs(m1), big.mark = ","), formatC(summary(m1)$r.squared, format = "f", digits = 3)),
             `(2) All controls` = c(format(nobs(m2), big.mark = ","), formatC(summary(m2)$r.squared, format = "f", digits = 3)),
             `(3) No Program 135` = c(format(nobs(m3), big.mark = ","), formatC(summary(m3)$r.squared, format = "f", digits = 3)),
             check.names = FALSE))
table3

ft3 <- theme_booktabs(flextable(table3))
ft3 <- fontsize(ft3, size = 10, part = "all")
ft3 <- width(ft3, j = 1, width = 2.6)
ft3 <- width(ft3, j = 2:4, width = 1.3)
ft3 <- align(ft3, j = 2:4, align = "center", part = "all")
ft3 <- add_footer_lines(ft3, paste(
  "Outcome: share of households officially counted as poor, in percent (0-100).",
  "OLS regressions, 2010 communes. Standard errors in parentheses.",
  "* p < 0.10, ** p < 0.05, *** p < 0.01."))
ft3 <- fontsize(ft3, size = 9, part = "footer")

table_doc <- read_docx()
table_doc <- body_add_par(table_doc, "Table 3. Council abolition and the share of poor households, 2010")
table_doc <- body_add_flextable(table_doc, ft3)
print(table_doc, target = "Table3_Q7.docx")

# 5. Figure 5: average poverty share by group, with 95% intervals -----------
grp <- aggregate(poverty_pct ~ treated_district, data = df_q7,
                 FUN = function(x) c(mean = mean(x), se = sd(x) / sqrt(length(x))))
grp <- data.frame(treated_district = grp$treated_district,
                  mean = grp$poverty_pct[, "mean"], se = grp$poverty_pct[, "se"])
grp$label <- factor(grp$treated_district, levels = c(0, 1),
                    labels = c("Kept council", "Council abolished"))

plot_q7 <- ggplot(grp, aes(x = label, y = mean)) +
  geom_col(fill = "#500000", width = 0.6) +
  geom_errorbar(aes(ymin = mean - 1.96 * se, ymax = mean + 1.96 * se), width = 0.15) +
  geom_text(aes(y = mean + 1.96 * se + 1.2, label = sprintf("%.1f%%", mean))) +
  scale_y_continuous(limits = c(0, 20), expand = expansion(mult = c(0, 0.02))) +
  labs(title = "Figure 5. Share of poor households by council status, 2010",
       subtitle = "Bars show group averages; lines show 95% confidence intervals",
       x = "District council status in 2010",
       y = "Households officially counted as poor (%)",
       caption = "N = 2,036 communes. Source: Malesky, Nguyen & Tran (2014).") +
  theme_minimal(base_size = 12)
plot_q7
ggsave("Figure5_Q7.png", plot = plot_q7, width = 7, height = 4.5,
       units = "in", dpi = 300, bg = "white")
