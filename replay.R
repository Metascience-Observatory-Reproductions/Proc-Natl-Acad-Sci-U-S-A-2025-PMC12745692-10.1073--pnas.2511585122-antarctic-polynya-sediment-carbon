# Regenerate the Fmar_sd and Fterr_sd columns of Supplementary Data 3 of PMC12745692 in base R.
#   set.seed(123)
#   Fmar_sd  <- runif(1500, 0.08, 0.18)     # stream positions    0-1499
#   Fterr_sd <- runif(1500, 0.08, 0.18)     # the next 1500 draws, positions 1500-2999
# Each sheet row with an Fmar_sd value holds one position of the first vector and the value 1500
# positions later in the second; RUNS lists the stretches (see replay.py). Printed = draw rounded
# to 8 decimals. Run:  Rscript replay.R   (exits non-zero on any mismatch)

d <- read.csv("sd03.csv", encoding = "UTF-8", check.names = FALSE, colClasses = "character")
set.seed(123)
stream <- runif(3000, 0.08, 0.18)

RUNS <- list(c(2, 922, 0), c(925, 927, 659), c(930, 935, 664), c(937, 937, 671), c(940, 1016, 674),
             c(1018, 1019, 752), c(1021, 1026, 755), c(1029, 1029, 763), c(1031, 1189, 765),
             c(1203, 1213, 937), c(1215, 1215, 949), c(1217, 1220, 951), c(1222, 1241, 956),
             c(1243, 1284, 977), c(1286, 1316, 1020), c(1321, 1337, 1055), c(1351, 1390, 1088),
             c(1400, 1412, 1137), c(1538, 1539, 1275), c(1541, 1541, 1278), c(1543, 1543, 1280),
             c(1545, 1914, 1282), c(1916, 1971, 1444), c(1972, 1990, 1435), c(1991, 2010, 646),
             c(2011, 2013, 586))

ok <- 0; n <- 0; covered <- integer(0)
for (run in RUNS) {
  pos <- run[3]
  for (sheet_row in run[1]:run[2]) {
    r <- d[d$sheet_row == sheet_row, ]
    if (r$Fmar_sd == "" && r$Fterr_sd == "") next
    for (cc in list(c("Fmar_sd", 0), c("Fterr_sd", 1500))) {
      g <- stream[pos + as.numeric(cc[2]) + 1]
      n <- n + 1
      ok <- ok + (abs(as.numeric(r[[cc[1]]]) - round(g, 8)) < 1e-12)
    }
    covered <- c(covered, sheet_row)
    pos <- pos + 1
  }
}
n <- n + 2 * sum((d$Fmar_sd != "" | d$Fterr_sd != "") & !(as.integer(d$sheet_row) %in% covered))
cat(sprintf("%d of %d published cells reproduced in R (Fmar_sd and Fterr_sd, 8 decimals)\n", ok, n))
quit(status = if (ok == n && n > 0) 0 else 1)
