# Data acquisition and provenance

Download through official publishers after reviewing their dataset terms. Preserve files in a dedicated local release directory such as data/raw/ton-iot/original. Keep archives and extracted files separately so the audited content can be related to the original archive. Save a local copy of the terms and record release version, source URL, acquisition date and archive lineage. See [feasibility](../docs/feasibility.md) for access observations and the comparison. The TON_IoT project asks researchers to cite its eight listed works when using the dataset.

From an installed checkout:

```powershell
py -3.12 -m unseen_ids.provenance inventory data/raw/ton-iot/original --dataset ton-iot --release documented-release --acquired 2026-11-29 --out data/manifests/ton-iot.json
py -3.12 -m unseen_ids.provenance verify data/raw/ton-iot/original data/manifests/ton-iot.json
```

Replace the example version and date with verified acquisition records. Store manifests locally, outside the inventoried directory. Inventory checks file bytes and relative paths without unpacking, executing or modifying originals. Publish only reviewed aggregate outputs. The initial tool does not ingest the dataset into model-ready tables.

Inspect a verified CSV with py -3.12 -m unseen_ids.schema <file> (use --headerless-columns with the publisher's verified column list when needed).
