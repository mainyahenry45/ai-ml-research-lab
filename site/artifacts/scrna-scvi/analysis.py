from pathlib import Path
import json
import scanpy as sc
import scvi

INPUT = Path("input.h5ad")
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

adata = sc.read_h5ad(INPUT)
required = {"donor", "batch", "condition"}
missing = required.difference(adata.obs.columns)
if missing:
    raise ValueError(f"Missing observation fields: {sorted(missing)}")

adata.var["mt"] = adata.var_names.str.upper().str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True)
adata = adata[
    (adata.obs.n_genes_by_counts >= 200)
    & (adata.obs.pct_counts_mt < 15)
].copy()
adata.layers["counts"] = adata.X.copy()

sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=3000,
    batch_key="batch",
    subset=True,
)

scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    categorical_covariate_keys=["donor", "condition"],
)
model = scvi.model.SCVI(adata, n_latent=20, gene_likelihood="nb")
model.train(early_stopping=True)
adata.obsm["X_scVI"] = model.get_latent_representation()

sc.pp.neighbors(adata, use_rep="X_scVI")
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="leiden_scvi", resolution=0.6)
sc.tl.rank_genes_groups(adata, groupby="leiden_scvi", method="wilcoxon")

model.save(OUTPUT / "scvi_model", overwrite=True)
adata.write_h5ad(OUTPUT / "analysis.h5ad")
(OUTPUT / "run_parameters.json").write_text(
    json.dumps(
        {"n_latent": 20, "hvg": 3000, "leiden_resolution": 0.6},
        indent=2,
    )
)
