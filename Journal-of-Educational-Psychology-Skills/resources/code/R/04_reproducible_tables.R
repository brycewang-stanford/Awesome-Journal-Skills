# Reproducible APA/JEP table skeletons.

if (!exists("student_data")) source("R/00_setup.R")

message_section("Table 1: descriptives by condition")

table1 <- aggregate(
  cbind(prior_score, motivation, post_score) ~ treat,
  data = student_data,
  FUN = function(x) sprintf("%.2f (%.2f)", mean(x), stats::sd(x))
)
table1$treat <- ifelse(table1$treat == 1, "Intervention", "Control")
print(table1, row.names = FALSE)

message_section("Table 2: model-summary skeleton")

student_data$z_prior <- standardize(student_data$prior_score)
student_data$z_post <- standardize(student_data$post_score)
fit <- stats::lm(z_post ~ treat + z_prior, data = student_data)
# Standard errors clustered by class, the unit of randomization (CR1, t with G - 1 df).
x_mat <- stats::model.matrix(fit)
scores <- rowsum(x_mat * stats::residuals(fit), student_data$class_id)
n_class <- nrow(scores)
bread <- solve(crossprod(x_mat))
adj <- n_class / (n_class - 1) * (nrow(x_mat) - 1) / (nrow(x_mat) - ncol(x_mat))
est <- stats::coef(fit)
se_cl <- sqrt(diag(adj * bread %*% crossprod(scores) %*% bread))
crit <- stats::qt(0.975, df = n_class - 1)
table2 <- data.frame(
  term = names(est),
  estimate = round(est, 3),
  se = round(se_cl, 3),
  ci_lower = round(est - crit * se_cl, 3),
  ci_upper = round(est + crit * se_cl, 3),
  p = signif(2 * stats::pt(-abs(est / se_cl), df = n_class - 1), 3),
  row.names = NULL
)
print(table2, row.names = FALSE)

message_section("Transparency and Openness note")

transparency_note <- data.frame(
  item = c("Data", "Materials", "Analysis code", "Preregistration", "Reporting standard"),
  manuscript_text = c(
    "Repository DOI or protected-access explanation goes here.",
    "Intervention materials and measures repository DOI goes here.",
    "R scripts and session info deposited with the manuscript package.",
    "URL and deviations, or explicit 'not preregistered' statement.",
    "JARS/JARS-REC checklist completed for the design."
  )
)
print(transparency_note, row.names = FALSE)

cat("\nJEP table note: include N at every analytic level, effect sizes with CIs, and enough\n")
cat("model information for reviewers to match tables to the preregistered analysis plan.\n")
