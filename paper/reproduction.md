# Reproducing the transfer results

The paper uses the UQ NetFlow v3 derivatives NF-UNSW-NB15-v3 and
NF-ToN-IoT-v3. Obtain the two releases from the publisher, check the
embedded BagIt manifests, and keep both CSVs outside version control.
The expected data row counts are 2,365,424 and 27,520,260. See
[dataset notes](../data/README.md) and [acquisition history](../PROJECT_STATUS.md).

The recorded environment is Python 3.12.0 with
[package pins](requirements-replay.txt). From the repository root in
PowerShell, set the two paths to the extracted CSVs. The commands below
write new outputs to a dedicated scratch directory.

```powershell
$scratch = Join-Path ([System.IO.Path]::GetTempPath()) ('unseen-ids-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $scratch | Out-Null
py -3.12 -m venv "$scratch/venv"
$python = Join-Path $scratch 'venv/Scripts/python.exe'
& $python -m pip install -r paper/requirements-replay.txt
$unsw = 'PATH_TO_NF-UNSW-NB15-v3.csv'
$ton = 'PATH_TO_NF-ToN-IoT-v3.csv'

# Verify the extracted bytes before fitting any model.
$expected = @{
    $unsw = '4ebb97bd74412d566137d95a6fc3ffd8f374f1cf8cfe204d007848e7a668f9b5'
    $ton = '53ec8f468a43ede9b1536fabc0390af2fa33ab4312b23ce4d864f186a4651f78'
}
foreach ($inputPath in $expected.Keys) {
    $observed = (Get-FileHash -LiteralPath $inputPath -Algorithm SHA256 -ErrorAction Stop).Hash
    if ($observed -ine $expected[$inputPath]) {
        throw "Unexpected dataset bytes in $inputPath"
    }
}

& $python -B scripts/matched_transfer.py $unsw $ton (Join-Path $scratch 'uq-matched-transfer.json')
& $python -B scripts/strict_unknown_transfer.py $unsw $ton (Join-Path $scratch 'uq-strict-unknown-transfer.json')
& $python -B scripts/strict_unknown_transfer.py $unsw $ton (Join-Path $scratch 'uq-strict-unknown-transfer-benign-distance.json') --score distance
```

Regenerate both tables directly from the scratch directory. Each renderer
prints Markdown to stdout and defaults to the ignored repository run
directory when the option is omitted.

```powershell
py -3.12 -B paper/render_matched_transfer.py --runs $scratch
py -3.12 -B paper/render_strict_unknown.py --runs $scratch
```

Check audit counts, split endpoints, seed identifiers and confusion
counts exactly. Compare floating-point scores and metrics with an
explicit absolute tolerance. The per-direction estimates describe the
two release contexts. The [group eligibility criteria](../docs/protocol.md#confirmatory-group-eligibility)
apply before using the data to test the primary confirmatory hypothesis.

## Clean-environment temporal smoke test

This command was exercised after installing the pinned Windows wheels
in a fresh Python 3.12.0 environment on the same host. Dependency
validation and 17 repository tests passed. All 22 shared substantive
fields matched the historical seed-17 reference. The scope text changed
and the current script records the dataset name in a separate field.

```powershell
& $python -m pip check
$env:PYTHONPATH = 'src'
& $python -B -m unittest discover -s tests -q
& $python -B scripts/temporal_pilot.py $unsw (Join-Path $scratch 'temporal.json') --deduplicate --source-calibration
```

The same fresh environment was also used for all 30 transfer records.
The aggregates matched the historical results within absolute tolerance
1e-12 after accounting for the optional model-variant and score-name
metadata. Both regenerated Markdown tables matched exactly. This exercise
used the same host and input releases.

## Evidence available for replication

| Result | Verified here | Requirements for external replication |
| --- | --- | --- |
| UNSW temporal pilot | Fresh environment on the original Windows host. Seed 17 and 22 substantive fields matched. | Verified UNSW v3 CSV, package pins and the temporal command above. |
| Binary transfer table | Six folds replayed from both full releases in the fresh environment. Both directions and all seeds matched. | Both verified v3 CSVs, matched-transfer command and renderer above. |
| Strict UNKNOWN table | Twenty-four folds replayed in the fresh environment. Both scores, directions and held-out labels matched. | Both verified v3 CSVs, both strict UNKNOWN commands and the paired renderer above. |
| Group-aware primary comparison | Group eligibility remains unverified. No confirmatory result. | Release-specific capture and event lineage, independently documented benign groups, sufficient support and a frozen group split. |

The replay checks compare with previously generated local aggregates. A
separate-host reproduction of the same benchmark would verify portability.
Testing the research hypothesis on independent capture groups requires
additional lineage and data support.

## Alert burden figure

Use Python 3.11 with Matplotlib 3.10.0 to regenerate the SVG from the
matched-transfer aggregate. The figure uses only the destination confusion
counts and test sizes from that output.

```powershell
py -3.11 -B paper/render_alert_burden.py --runs $scratch
```

To regenerate the two-panel figure at common hypothetical attack
prevalences from the same aggregate:

```powershell
py -3.11 -B paper/render_alert_burden.py --runs $scratch --common-prevalence
```

To regenerate the source and destination comparison with uniform alerts:

```powershell
py -3.11 -B paper/render_alert_burden.py --runs $scratch --uniform-reference
```

## Strict UNKNOWN comparison figure

With the same Python 3.11 and Matplotlib 3.10.0 plotting environment,
generate the paired score comparison from both strict UNKNOWN aggregates.

```powershell
py -3.11 -B paper/render_strict_unknown_figure.py --runs $scratch
```

To regenerate the within-seed difference figure with observed ranges:

```powershell
py -3.11 -B paper/render_strict_unknown_figure.py --runs $scratch --paired
```

To regenerate the false-alert category breakdown per 1,000 benign flows:

```powershell
py -3.11 -B paper/render_strict_unknown_figure.py --runs $scratch --benign-routing
```

## Paired decision transitions

Re-run both novelty scores on each ordered target sample and aggregate
the decision changes immediately. The local JSON contains matrices and
metrics only. Each matrix orders both axes as benign, known attack and
UNKNOWN. Rows are MSP outcomes and columns are benign-distance outcomes.
Run the two regular strict UNKNOWN commands first so that the renderer
can verify both sets of margins and the replayed metrics.

```powershell
& $python -B scripts/strict_unknown_transfer.py $unsw $ton (Join-Path $scratch 'uq-strict-unknown-paired.json') --paired-transitions
& $python -B paper/render_strict_unknown_transitions.py (Join-Path $scratch 'uq-strict-unknown-paired.json') --runs $scratch
```

Generate the cohort-normalized transition figure after producing the paired
aggregate above. Use Python 3.11 and Matplotlib 3.10.0.

```powershell
py -3.11 -B paper/render_strict_unknown_transition_figure.py (Join-Path $scratch 'uq-strict-unknown-paired.json') --runs $scratch
```

Generate the operating-point comparison from the same paired aggregate.

```powershell
py -3.11 -B paper/render_strict_unknown_transition_figure.py (Join-Path $scratch 'uq-strict-unknown-paired.json') --runs $scratch --combinations
```

## Single-feature ablation table

Run the matched transfer with single-feature removal enabled, then
render paired differences using the full-feature reruns in that output.

```powershell
& $python -B scripts/matched_transfer.py $unsw $ton (Join-Path $scratch 'uq-matched-transfer-ablation.json') --ablate-one
& $python -B paper/render_transfer_ablation.py --runs $scratch
```

Render Figure 9 from the same ablation aggregate using Python 3.11 and
Matplotlib 3.10.0.

```powershell
py -3.11 -B paper/render_transfer_ablation_figure.py --runs $scratch
```

### Ablation replay result

The complete local releases were replayed on the same host with Python
3.12.0, NumPy 2.5.5, SciPy 1.18.1 and scikit-learn 1.7.2. All 36-run
aggregate fields matched the reference, with zero observed absolute
floating-point difference. The renderer reproduced the published table
line for line. Python 3.11 and Matplotlib 3.10.0 reproduced the published
SVG byte for byte. The replay output was written to a temporary directory.
