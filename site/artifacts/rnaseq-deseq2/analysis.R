suppressPackageStartupMessages({
  library(DESeq2)
})

counts_df <- read.csv("counts.csv", check.names = FALSE)
samples <- read.csv("samples.csv", stringsAsFactors = TRUE)

stopifnot(all(c("gene_id") %in% names(counts_df)))
stopifnot(all(c("sample_id", "condition", "batch") %in% names(samples)))

counts <- as.matrix(counts_df[, setdiff(names(counts_df), "gene_id")])
rownames(counts) <- counts_df$gene_id
stopifnot(all(counts >= 0), all(counts == round(counts)))
stopifnot(setequal(colnames(counts), samples$sample_id))

samples <- samples[match(colnames(counts), samples$sample_id), ]
rownames(samples) <- samples$sample_id
stopifnot(identical(colnames(counts), rownames(samples)))

dds <- DESeqDataSetFromMatrix(
  countData = counts,
  colData = samples,
  design = ~ batch + condition
)
keep <- rowSums(counts(dds) >= 10) >= 3
dds <- DESeq(dds[keep, ])

result_names <- resultsNames(dds)
condition_coef <- grep("^condition_", result_names, value = TRUE)[1]
if (is.na(condition_coef)) stop("No condition coefficient found; check factor levels.")

if (requireNamespace("apeglm", quietly = TRUE)) {
  res <- lfcShrink(dds, coef = condition_coef, type = "apeglm")
} else {
  res <- results(dds, name = condition_coef, independentFiltering = TRUE)
}

out <- as.data.frame(res[order(res$padj, na.last = TRUE), ])
out$gene_id <- rownames(out)
write.csv(out, "differential_expression_results.csv", row.names = FALSE)
writeLines(capture.output(sessionInfo()), "session_info.txt")
