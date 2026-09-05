# Donor-aware single-cell workflow

This Python artifact demonstrates an auditable Scanpy and scVI analysis structure for an AnnData object. Expected observation fields are \`donor\`, \`batch\`, and \`condition\`.

## Workflow

1. Calculate per-cell and mitochondrial quality-control measures.
2. Apply explicit filtering thresholds that should be justified for the tissue and chemistry.
3. Preserve raw counts in a layer before normalization used for visualization.
4. Train scVI with batch recorded as a technical covariate and donor/condition retained as categorical covariates.
5. Build neighbors and clusters in the learned latent space.
6. Save the processed AnnData object, fitted model, and run parameters.

A study using this template should evaluate sensitivity to QC thresholds, donor composition, batch correction, clustering resolution, and annotation choices. Statistical testing should treat biological replicates—not cells—as the independent units where appropriate.
