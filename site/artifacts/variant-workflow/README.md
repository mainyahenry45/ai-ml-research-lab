# Germline variant workflow architecture

This Snakemake artifact demonstrates how to separate workflow logic from configuration for a small germline cohort. The Snakefile covers per-sample GVCF generation, cohort combination, joint genotyping, and hard filtering.

## Reproducibility decisions

- Reference and resource paths live in \`config.yaml\`, not in rule bodies.
- Each command writes a single declared output and uses a consistent reference.
- Per-sample calling is separated from cohort-level genotyping.
- Temporary intermediate files are marked explicitly.
- The workflow is suitable for extension with read validation, BAM preprocessing, VQSR, annotation, containers, benchmark resources, and automated tests.

The hard-filter expression is illustrative rather than a universal clinical threshold. A real project must select filters based on assay type, cohort size, truth resources, genome build, and validation requirements.
