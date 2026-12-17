# Public evaluation evidence

Exported from the local historical evidence inventory using `scripts/export_public_nlu_results.py`. The exporter checks source SHA-256 hashes, case counts and intent correctness.

- nlu_predictions.csv: 3,380 file-case rows across 65 unflagged source CSVs. Four mislabelled V2/V3 runs and one mutable local artifact excluded. Not independent observations.
- nlu_run_summary.csv: source names, hashes and metrics.
- cross_version_case_comparison.csv: correct-version counts for three four-version cohorts, one run per version, after checking repeat-run prediction agreement.
- duplicate_group_members.csv / duplicate_probes.csv: allowlisted metadata and prediction results for the duplication audit.

Full original utterances, session and resource paths, raw agent snapshots, parameter values and credentials are not exported. Version IDs are local flow version numbers, not global identifiers. Case IDs map to the contextualized test plan when that plan is included. Blank version or mode values in historical files do not identify a verified version. The original CSVs remain local.

The export does not independently establish absence of personal information in user-defined intent or page labels; review those fields before public release. See the bilingual experiment documentation for scope, methodology and limitations.
