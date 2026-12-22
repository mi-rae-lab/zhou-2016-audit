# Independent base R arithmetic and model checks. From the repository root
# run Rscript analysis/check.R after generating sites.csv and speech.csv.
# Each key in results/R.csv identifies the source, subset and quantity.
options(digits = 17, warn = 1)
out <- list()
record <- function(prefix, v) {
    stopifnot(is.numeric(v), !is.null(names(v)), all(is.finite(v)))
    keys <- paste(prefix, names(v), sep = ".")
    stopifnot(!anyDuplicated(keys), !any(keys %in% names(out)))
    out[keys] <<- as.list(unname(v))
}

sites <- read.csv("results/sites.csv", stringsAsFactors = FALSE)
speech <- read.csv("results/speech.csv", stringsAsFactors = FALSE)
sites$ear <- factor(sites$ear)
stim <- c("LR1", "LR2", "SD1", "SD2", "HR1", "HR2")
stopifnot(nrow(sites) == 24, nlevels(sites$ear) == 11,
          !anyDuplicated(sites[c("ear", "site")]), !anyNA(sites),
          nrow(speech) == 12, !anyDuplicated(speech$ear),
          all(is.na(speech$R_dB) == is.na(speech$R_pct)),
          sum(complete.cases(speech)) == 6)

# Table 3. Nested comparisons test each term conditional on the other.
base_fit <- lm(slope ~ ear, data = sites)
for (label in stim) {
    d <- transform(sites, threshold = sites[[label]])
    full <- lm(slope ~ ear + threshold, data = d)
    xonly <- lm(slope ~ threshold, data = d)
    sm <- summary(full)
    f <- sm$fstatistic
    stopifnot(full$rank == 12, df.residual(full) == 12)
    record(paste0("GLM.", label), c(
        coef = unname(coef(full)["threshold"]),
        p_cov = anova(base_fit, full)[2, "Pr(>F)"],
        p_ear = anova(xonly, full)[2, "Pr(>F)"],
        p_model = pf(f[[1]], f[[2]], f[[3]], lower.tail = FALSE),
        r2 = sm$r.squared, adj_r2 = sm$adj.r.squared,
        delta_r2 = sm$r.squared - summary(base_fit)$r.squared))
}
# Table 4. Ordinary site-level Pearson tests reproduce the stated convention.
for (pair in combn(stim, 2, simplify = FALSE)) {
    test <- cor.test(sites[[pair[1]]], sites[[pair[2]]], method = "pearson")
    record(paste("cor", pair[1], pair[2], sep = "."),
           c(r = unname(test$estimate), p = test$p.value))
}

# Speech. First letter is the reference. A positive change favors the
# second map. Lower dB and higher percent-correct are improvements.
for (u in c("dB", "pct")) {
    maps <- c("C", "H", "R")
    z <- speech[paste(maps, u, sep = "_")]
    names(z) <- maps
    complete <- complete.cases(z)
    stopifnot(sum(complete) == 6, all(complete.cases(z[c("C", "H")])))
    for (contrast in c("CH12", "CH6", "CR6", "RH6")) {
        group <- if (contrast == "CH12") z else z[complete, ]
        a <- group[[substr(contrast, 1, 1)]]
        b <- group[[substr(contrast, 2, 2)]]
        s <- if (u == "dB") -1 else 1
        change <- s * (b - a)
        test <- t.test(s * b, s * a, paired = TRUE, conf.level = 0.95)
        record(paste("pair", u, contrast, sep = "."), c(
            n = length(change), mean = mean(change), sd = sd(change),
            t = unname(test$statistic), df = unname(test$parameter),
            lo = test$conf.int[1], hi = test$conf.int[2],
            p = test$p.value, dz = mean(change) / sd(change)))
    }
    # Complete ears only. The within-ear stratum tests all three maps.
    long <- data.frame(ear = factor(rep(speech$ear[complete], times = 3)),
                       map = factor(rep(maps, each = sum(complete))),
                       score = as.vector(as.matrix(z[complete, ])))
    ans <- summary(aov(score ~ map + Error(ear), data = long))
    tab <- ans[["Error: Within"]][[1]]
    stopifnot(tab[1, "Df"] == 2, tab[2, "Df"] == 10)
    record(paste0("rm.", u), c(F = tab[1, "F value"],
           df1 = tab[1, "Df"], df2 = tab[2, "Df"], p = tab[1, "Pr(>F)"]))
}

# Published numeric test statistics (pp. 9–11). Endpoints are sorted
# p values for the interval of +/- 0.5 units at the last printed digit.
# F denominator df are assumptions. Only t(11) has complete reported df.
bounds <- function(u, label, x, digits, df1, df2) {
    grid <- x + c(0, -0.5, 0.5) * 10^(-digits)
    ps <- if (label == "t") {
        2 * pt(-abs(grid), df = df2)
    } else {
        pf(grid, df1, df2, lower.tail = FALSE)
    }
    key <- paste("printed", u, label, paste0("df", df2), sep = ".")
    record(key, c(center = ps[1], lower = min(ps), upper = max(ps)))
}
bounds("sd", "t", -2.9, 1, NA, 11)
bounds("dB", "rm", 7.02, 2, 2, 10)
bounds("pct", "rm", 6.22, 2, 2, 10)
for (df2 in c(5, 11)) {
    bounds("dB", "CH", 10.76, 2, 1, df2)
    bounds("pct", "CH", 9.18, 2, 1, df2)
}
bounds("dB", "CR", 0.943, 3, 1, 5)
bounds("pct", "CR", 0.733, 3, 1, 5)

res <- data.frame(key = names(out), value = unlist(out, use.names = FALSE))
stopifnot(!anyDuplicated(res$key), all(is.finite(res$value)))
write.csv(res, file = "results/R.csv", row.names = FALSE, quote = FALSE)
cat("Recorded", nrow(res), "base R checks.\n")
