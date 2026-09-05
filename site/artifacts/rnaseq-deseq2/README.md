# RNA-seq differential-expression workflow

This portfolio artifact demonstrates the structure of a reproducible bulk RNA-seq differential-expression analysis in R. It is designed for a raw integer count matrix and a sample table containing \`sample_id\`, \`condition\`, and \`batch\`.

## Analysis decisions

- Confirms that count columns and sample identifiers match exactly.
- Uses \`~ batch + condition\` so the experimental contrast is estimated after accounting for the recorded batch.
- Removes genes with insufficient information before model fitting.
- Reports log2 fold change, standard error, raw p-value, and adjusted p-value.
- Applies effect-size shrinkage when \`apeglm\` is available.
- Writes a session-information file for environment traceability.

## Required inputs

\`counts.csv\`: genes in rows, sample IDs in columns, first column named \`gene_id\`.

\`samples.csv\`: one row per sample with \`sample_id\`, \`condition\`, and \`batch\`.

This is a technical demonstration. A complete biological study would also document upstream alignment or quantification, organism and genome build, replicate structure, exclusion criteria, and validation of the study design.
