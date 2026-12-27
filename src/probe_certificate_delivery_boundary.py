"""Experiment 13: target-focused, immutable-version certificate/delivery probes.

Run from the original Dialogflow toolkit root. Default: offline preview.
    python -m src.probe_certificate_delivery_boundary

Explicit live execution (64 planned application-level detect calls):
    python -m src.probe_certificate_delivery_boundary --execute --output results/certificate_delivery_controlled_probes_2026-12-27.csv

Uses the existing version-parameterized detect helper. Each target gets a
fresh session, explicit immutable version, and the helper's disabled webhooks.
No edits, training, version creation, deployment, or restoration. SDK-level
retries, if any, are not counted by this script. These are diagnostic probes,
not a holdout test. On failure, stop and retain the partial local CSV.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
import uuid
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

FLOW_ID = "00000000-0000-0000-0000-000000000000"
BASELINE = (1, 4, 5, 6)
CANDIDATES = (15, 16, 17, 18)
DELIVERY = "Entrega de documentos"
CERTIFICATES = "Certificados e informes"
ABSENCE = "Certificado por inasistencia"


@dataclass(frozen=True)
class Probe:
    probe_id: str
    text: str
    purpose: str
    semantic_target: str
    historical_training_owner: str = ""
    observation_only: bool = False


# Owners are from the 2026-12-22 diagnostic inventory, not a new cloud audit.
# Blank owner means no exact-control claim is made.
PROBES = (
    Probe(
        "C01", "Necesito entregar un certificado",
        "triple_exact_duplicate_observe", "",
        " | ".join((ABSENCE, CERTIFICATES, DELIVERY)), True,
    ),
    Probe(
        "C02", "¿Dónde entrego los documentos?",
        "delivery_exact_control", DELIVERY, DELIVERY,
    ),
    Probe(
        "C03", "¿Dónde puedo pedir un certificado de notas?",
        "certificate_request_exact_control", CERTIFICATES, CERTIFICATES,
    ),
    Probe(
        "C04", "¿Cómo entrego un certificado por inasistencia?",
        "absence_exact_control", ABSENCE, ABSENCE,
    ),
    Probe(
        "TU023", "Me solicitaron un certificado, ¿dónde se entrega?",
        "benchmark_regression_anchor", DELIVERY,
    ),
    Probe(
        "C05", "Me solicitaron un documento, ¿dónde se entrega?",
        "object_substitution_certificado_to_documento", DELIVERY,
    ),
    Probe(
        "C06", "Me solicitaron un certificado para justificar una inasistencia, ¿dónde se entrega?",
        "explicit_absence_purpose", ABSENCE,
    ),
    Probe(
        "C07", "¿Qué certificados acepta el colegio?",
        "certificate_acceptance_question", CERTIFICATES,
    ),
)

FIELDS = (
    "probe_id", "text", "purpose", "context", "cohort", "version_id",
    "tested_flow_version", "semantic_target", "historical_training_owner",
    "observation_only", "predicted_intent", "confidence", "match_type",
    "current_page", "semantic_match", "status",
)


def plan_rows():
    assert len(PROBES) == 8
    assert len({p.probe_id for p in PROBES}) == len(PROBES)
    assert set(BASELINE).isdisjoint(CANDIDATES)
    assert len(BASELINE) == len(CANDIDATES) == 4
    assert all(bool(p.semantic_target) != p.observation_only for p in PROBES)
    return tuple(
        (probe, cohort, version)
        for probe in PROBES
        for cohort, versions in (("baseline", BASELINE), ("documentation_boundary", CANDIDATES))
        for version in versions
    )


def print_plan(trials):
    print("=" * 100)
    print("EXPERIMENT 13 - CERTIFICATE AND DOCUMENT DELIVERY BOUNDARY")
    print("=" * 100)
    print("Reference versions:", BASELINE)
    print("Candidate versions:", CANDIDATES)
    print("Diagnostic conditions:", len(PROBES))
    print("Planned application-level detect calls:", len(trials))
    print("All conditions: fresh session, Start Page, one target utterance.")
    print("Historical exact ownership is from the 2026-12-22 audit.")
    for p in PROBES:
        print(f"\n{p.probe_id} | {p.text}")
        print("  Purpose:", p.purpose)
        print("  Semantic target:", p.semantic_target or "[OBSERVE ONLY]")
        print("  Historical exact owner(s):", p.historical_training_owner or "[no exact-control claim]")


def outcome_row(probe, cohort, version, version_name, outcome):
    prediction = outcome["predicted_intent"]
    confidence = float(outcome["confidence"])
    match_type = outcome["match_type"]
    if not prediction or not math.isfinite(confidence) or not 0 <= confidence <= 1:
        raise ValueError("Missing predicted label or invalid confidence")
    correct = (
        "" if probe.observation_only
        else prediction == probe.semantic_target and match_type == "INTENT"
    )
    status = "OBSERVE" if probe.observation_only else ("OK" if correct else "FAIL")
    return {
        "probe_id": probe.probe_id,
        "text": probe.text,
        "purpose": probe.purpose,
        "context": "start_page",
        "cohort": cohort,
        "version_id": version,
        "tested_flow_version": version_name,
        "semantic_target": probe.semantic_target,
        "historical_training_owner": probe.historical_training_owner,
        "observation_only": probe.observation_only,
        "predicted_intent": prediction,
        "confidence": confidence,
        "match_type": match_type,
        "current_page": outcome["current_page"] or "",
        "semantic_match": correct,
        "status": status,
    }


def summarize(rows):
    print("\n" + "=" * 100)
    print("PER-CONDITION COHORT COMPARISON")
    print("=" * 100)
    for probe in PROBES:
        print(probe.probe_id, "|", probe.text)
        for cohort in ("baseline", "documentation_boundary"):
            subset = [r for r in rows if r["probe_id"] == probe.probe_id and r["cohort"] == cohort]
            labels = Counter(r["predicted_intent"] for r in subset)
            print(f"  {cohort}: {dict(labels)}", end="")
            if not probe.observation_only:
                print(f" | semantic matches: {sum(r['semantic_match'] is True for r in subset)}/{len(subset)}")
            else:
                print(" | observation only")
    print("No mixed-probe global accuracy or holdout claim.")


def execute(trials, output):
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite an existing result: {output}")

    # These imports occur ONLY after explicit --execute.
    from google.cloud.dialogflowcx_v3.services.sessions import SessionsClient
    from src.config import load_dialogflow_cx_config
    from src.nlu_runner_version_param import detect

    config = load_dialogflow_cx_config()
    if config.language_code != "es":
        raise ValueError("Unexpected evaluation language; expected 'es'.")
    flow_name = (
        f"projects/{config.project_id}/locations/{config.location}/"
        f"agents/{config.agent_id}/flows/{FLOW_ID}"
    )
    client = SessionsClient()
    rows = []
    attempts = 0
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with output.open("x", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            f.flush()
            for p, cohort, version in trials:
                version_name = f"{flow_name}/versions/{version}"
                session_path = client.session_path(
                    project=config.project_id, location=config.location,
                    agent=config.agent_id, session=str(uuid.uuid4())
                )
                attempts += 1
                outcome = detect(client, config, session_path, p.text, version_name)
                row = outcome_row(p, cohort, version, version_name, outcome)
                writer.writerow(row)
                f.flush()
                rows.append(row)
                print(
                    f"{p.probe_id:<6} | V{version:<2} | {row['predicted_intent']!r:<35} "
                    f"| {row['confidence']:.6f} | {row['match_type']:<12} | {row['status']}",
                    flush=True,
                )
    except (Exception, KeyboardInterrupt):
        print(
            f"STOPPED. Attempts started: {attempts}; completed CSV rows: {len(rows)}. "
            f"Preserve any partial output at {output}; do not rerun blindly.",
            file=sys.stderr, flush=True,
        )
        raise
    assert attempts == len(rows) == len(trials) == 64
    summarize(rows)
    print("Completed application-level detect calls:", attempts)
    print("Completed CSV rows:", len(rows))
    print("Output (local, includes requested flow-version paths):", output)
    print("No agent configuration changes were made.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="Explicitly authorize live API probes.")
    parser.add_argument("--output", type=Path, help="New local CSV path, required for --execute.")
    args = parser.parse_args()
    if args.execute and args.output is None:
        parser.error("--execute requires --output")
    trials = plan_rows()
    print_plan(trials)
    if not args.execute:
        print("\nDRY RUN ONLY — 0 API requests, no CSV writes, no agent changes.")
        return
    execute(trials, args.output)


if __name__ == "__main__":
    main()
