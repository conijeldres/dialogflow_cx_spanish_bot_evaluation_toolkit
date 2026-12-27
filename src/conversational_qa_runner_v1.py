"""Experiment 15: frozen textual conversational QA script (V1).
Default: offline validation. --sdk-check tests local SDK message handling
without credentials or requests. --execute requires the approved plan SHA-256
and an unused output CSV. No webhooks, actions, training or deployment.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import uuid
from collections import Counter
from pathlib import Path

DATE = "2026-12-27"
PLAN = Path(f"data/evaluation/conversational_qa_v1_{DATE}.csv")
RUBRIC = Path(f"data/evaluation/conversational_qa_rubric_{DATE}.es.md")
INVENTORY = Path(f"backups/holdout_reference_inventory_{DATE}.json")
PLAN_SHA = "5086d2e859b2e119d1b52c9c68b1aff3036ef94c5beb518a2c7a27fc3b9961a5"
RUBRIC_SHA = "a336ac2f0e7245754edbea3a12aa2638a6a76d8e5ed550569fef550e206f38d3"
INVENTORY_SHA = "ac5e3b34e41a2bfbd20ec89b73a40324f8a504786a6c44b5c49122347c50fcaa"
CONFIG_SHA = "4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5"
FLOW_ID = "00000000-0000-0000-0000-000000000000"
FIELDS = ("scenario_id", "family", "scenario_goal", "turn", "user_text",
          "reference_intent", "reference_page", "human_guidance_required", "required_behavior")
EXTRA = ("plan_sha256", "rubric_sha256", "reference_inventory_sha256", "requested_flow_version",
         "webhooks_disabled", "execution_status", "skip_reason", "previous_reported_page",
         "predicted_intent", "match_type", "confidence", "current_page", "current_flow",
         "intent_check", "page_check", "response_message_count", "response_messages_json",
         "response_text", "terminal_signal", "application_detect_calls")
TERMINAL = {"live_agent_handoff", "telephony_transfer_call", "end_interaction"}


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(plan_path=PLAN, rubric_path=RUBRIC, inventory_path=INVENTORY):
    need(sha(plan_path) == PLAN_SHA, "Plan SHA-256 mismatch; do not bypass or edit the frozen plan.")
    need(sha(rubric_path) == RUBRIC_SHA, "Rubric SHA-256 mismatch; do not bypass or edit the frozen rubric.")
    need(sha(inventory_path) == INVENTORY_SHA, "Archived V1 inventory SHA-256 mismatch.")
    with inventory_path.open(encoding="utf-8-sig") as f:
        reference = json.load(f)["reference"]
    need(reference["version_id"] == 1 and reference["configuration_sha256"] == CONFIG_SHA,
         "Wrong V1 configuration inventory.")
    with plan_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        need(tuple(reader.fieldnames or ()) == FIELDS, "Unexpected plan schema.")
        rows = list(reader)
    need(len(rows) == 27 and all(None not in r and all(v is not None for v in r.values()) for r in rows),
         "Wrong plan row count or malformed CSV.")
    scenarios = {}
    for row in rows:
        sid = row["scenario_id"]
        scenario = scenarios.setdefault(sid, [])
        need(int(row["turn"]) == len(scenario)+1, "Turn order invalid.")
        need(not scenario or all(row[k] == scenario[0][k] for k in ("family", "scenario_goal")),
             "Scenario metadata inconsistent.")
        need(row["user_text"].strip() and row["required_behavior"].strip(), "Empty user text or behavior criterion.")
        need(row["human_guidance_required"] in ("True","False"), "Bad escalation flag.")
        label, page = row["reference_intent"], row["reference_page"]
        need(label in reference["intents"] or label in ("","NO_MATCH"), "Unknown diagnostic intent.")
        if page:
            need(label in reference["intents"] and any(
                rt["target_page"] == page for rt in reference["intents"][label]["direct_routes"]),
                "Page not supported by reference direct routes.")
        scenario.append(row)
    need(list(scenarios)==[f"CQ{i:02}" for i in range(1,14)], "Wrong scenario IDs/order.")
    need([r["scenario_id"] for r in rows]==[s for s,group in scenarios.items() for _ in group],
         "Scenarios not contiguous.")
    need(sum(r["human_guidance_required"]=="True" for r in rows)==8, "Unexpected human-guidance count.")
    print("EXPERIMENT 15 - CONVERSATIONAL QA OFFLINE VALIDATION")
    print("Pinned requested version: 1")
    print("Plan SHA-256:",PLAN_SHA)
    print("Rubric SHA-256:",RUBRIC_SHA)
    print("Private reference inventory SHA-256:",INVENTORY_SHA)
    print("Scenarios:",len(scenarios),"| Planned turns:",len(rows),"| Max application-level detect calls:",len(rows))
    print("Human guidance required turns:",sum(r["human_guidance_required"]=="True" for r in rows))
    print("Intent references:",sum(bool(r["reference_intent"]) for r in rows),
          "| Page references:",sum(bool(r["reference_page"]) for r in rows))
    print("Family counts (turns):",dict(Counter(r["family"] for r in rows)))
    print("Scripted diagnostic conversations, not an independent holdout.")
    return scenarios


def build_request(session, session_path, version_name, user_text, language_code):
    return session.DetectIntentRequest(
        session=session_path,
        query_input=session.QueryInput(text=session.TextInput(text=user_text), language_code=language_code),
        query_params=session.QueryParameters(flow_versions=[version_name], disable_webhook=True),
    )


def capture_messages(messages):
    """Preserve exact agent text and structured payload locally; never act on it.
    Other messages retain type/channel only, avoiding metadata/audio/phone details.
    """
    from google.protobuf.json_format import MessageToDict
    captured = []
    for msg in messages:
        pb = type(msg).pb(msg)
        kind = pb.WhichOneof("message") or "unknown"
        entry = {"type": kind, "channel": getattr(msg,"channel","") or ""}
        if kind == "text":
            entry["text"] = list(msg.text.text)
        elif kind == "payload":
            entry["payload"] = MessageToDict(pb.payload, preserving_proto_field_name=True)
        captured.append(entry)
    return captured


def extract_result(response):
    q = response.query_result
    match = q.match
    kind = match.match_type.name
    label = match.intent.display_name if kind == "INTENT" and match.intent else ("NO_MATCH" if kind=="NO_MATCH" else "")
    messages = capture_messages(q.response_messages)
    texts = [segment for msg in messages if msg["type"]=="text" for segment in msg["text"]]
    c = float(match.confidence)
    need(math.isfinite(c) and 0 <= c <= 1, "Unexpected confidence value.")
    return {"predicted_intent": label, "match_type": kind, "confidence": c,
            "current_page": q.current_page.display_name if q.current_page else "",
            "current_flow": getattr(getattr(q,"current_flow",None),"display_name","") or "",
            "response_message_count":len(messages),
            "response_messages_json":json.dumps(messages,ensure_ascii=False,separators=(",",":")),
            "response_text":"\n".join(texts),
            "terminal_signal":"|".join(m["type"] for m in messages if m["type"] in TERMINAL)}


def diagnostic_checks(row, actual):
    label, page = row["reference_intent"], row["reference_page"]
    if not label:
        intent = "OBSERVE"
    else:
        expected_kind = "NO_MATCH" if label == "NO_MATCH" else "INTENT"
        intent = "PASS" if (actual["match_type"] == expected_kind and
                            actual["predicted_intent"] == label) else "FAIL"
    check_page = "OBSERVE" if not page else ("PASS" if actual["current_page"] == page else "FAIL")
    return {"intent_check":intent,"page_check":check_page}


def base_result(row, version_name, preceding_page):
    return {**row,"plan_sha256":PLAN_SHA,"rubric_sha256":RUBRIC_SHA,
            "reference_inventory_sha256":INVENTORY_SHA,"requested_flow_version":version_name,
            "webhooks_disabled":True,"previous_reported_page":preceding_page}


def run_scenario(rows, version_name, detect_one):
    """Detect callback binds exactly one fresh session; yield each row immediately.
    Continue scripted next turns on intent mismatch; stop only for terminal signal.
    """
    preceding_page, stop = "", ""
    for row in rows:
        result = base_result(row, version_name, preceding_page)
        if stop:
            result.update(execution_status="SKIPPED_TERMINAL",skip_reason=stop,
                          intent_check="NOT_RUN",page_check="NOT_RUN",application_detect_calls=0)
        else:
            actual = detect_one(row["user_text"])
            result.update(actual,**diagnostic_checks(row,actual),
                          execution_status="EXECUTED",skip_reason="",application_detect_calls=1)
            preceding_page = actual["current_page"]
            stop = actual["terminal_signal"]
        yield result


def sdk_check():
    # Only constructs protobuf objects. No SessionsClient, credentials or API.
    from google.cloud.dialogflowcx_v3.types import session, ResponseMessage
    from google.protobuf.struct_pb2 import Struct
    p = Struct()
    p.update({"richContent":[[{"type":"chips","options":[{"text":"Documento de prueba"}]}]]})
    records = capture_messages([
        ResponseMessage(text=ResponseMessage.Text(text=["Texto de prueba"])),
        ResponseMessage(payload=p),
        ResponseMessage(live_agent_handoff=ResponseMessage.LiveAgentHandoff()),
        ResponseMessage(end_interaction=ResponseMessage.EndInteraction()),
    ])
    need([r["type"] for r in records]==["text","payload","live_agent_handoff","end_interaction"],
         "Local SDK message capture differs from expected fields.")
    need(records[0]["text"]==["Texto de prueba"] and records[1]["payload"]["richContent"][0][0]["options"][0]["text"]=="Documento de prueba",
         "Local SDK text/payload capture mismatch.")
    prefix=f"projects/qa-test/locations/global/agents/agent-test/flows/{FLOW_ID}/versions/1"
    req=build_request(session,"projects/qa-test/locations/global/agents/agent-test/sessions/test",prefix,"Texto de prueba","es")
    need(list(req.query_params.flow_versions)==[prefix] and req.query_params.disable_webhook and req.query_input.text.text=="Texto de prueba","Local SDK request mismatch.")
    print("LOCAL SDK CHECK: PASS (message kinds, text, payload, terminal signals, request version/webhook fields).")


def main():
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8",errors="backslashreplace")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk-check",action="store_true")
    parser.add_argument("--execute",action="store_true")
    parser.add_argument("--approved-sha256",default="")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    scenarios=validate()
    if not args.execute:
        need(args.output is None and not args.approved_sha256,"Remove execution-only arguments.")
        if args.sdk_check:
            sdk_check()
        print("DRY RUN ONLY: 0 API requests, no CSV writes, no configuration changes.")
        return
    need(not args.sdk_check,"Run --sdk-check separately before execution.")
    need(args.approved_sha256==PLAN_SHA and args.output is not None,"Explicit approved plan hash and output are required.")
    path=args.output
    partial=path.with_suffix(".partial.csv")
    need(path.suffix.lower()==".csv" and not path.exists() and not partial.exists(),"Use an unused CSV/partial filename.")
    sdk_check()
    from google.cloud.dialogflowcx_v3.services.sessions import SessionsClient
    from google.cloud.dialogflowcx_v3.types import session
    from src.config import load_dialogflow_cx_config
    config=load_dialogflow_cx_config()
    need(config.language_code=="es","Expected agent language es.")
    version_name=(f"projects/{config.project_id}/locations/{config.location}/agents/{config.agent_id}"
                  f"/flows/{FLOW_ID}/versions/1")
    client=SessionsClient()
    print("Requested flow version:",version_name)
    results=[]
    path.parent.mkdir(parents=True,exist_ok=True)
    try:
        with partial.open("x",encoding="utf-8-sig",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=[*FIELDS,*EXTRA])
            writer.writeheader();f.flush()
            for sid,rows in scenarios.items():
                session_path=client.session_path(project=config.project_id,location=config.location,
                                                 agent=config.agent_id,session=str(uuid.uuid4()))
                def detect_one(user_text):
                    request=build_request(session,session_path,version_name,user_text,config.language_code)
                    response=client.detect_intent(request=request,retry=None,timeout=45.0)
                    q=response.query_result
                    flow_name=getattr(getattr(q,"current_flow",None),"name","") or ""
                    if flow_name:
                        expected=version_name.rsplit("/versions/",1)[0]
                        need(flow_name==expected,"Unexpected reported flow; stop rather than test an unpinned flow.")
                    return extract_result(response)
                for result in run_scenario(rows,version_name,detect_one):
                    writer.writerow(result);f.flush();results.append(result)
                    print(f"{sid} / {result['turn']} | {result['execution_status']} | match={result.get('match_type','')} | "
                          f"intent={result.get('predicted_intent','')!r} | messages={result.get('response_message_count','')} | "
                          f"terminal={result.get('terminal_signal','')}",flush=True)
        need(not path.exists(),"Output now exists; retaining partial.")
        partial.rename(path)
    except Exception:
        print("STOP: interrupted execution. Do not retry automatically. Inspect private partial file:",partial,file=sys.stderr)
        raise
    counts=Counter(r["execution_status"] for r in results)
    print("EXECUTION SUMMARY (not manual QA scores)")
    print("Scenarios:",len(scenarios),"| Planned rows:",len(results),"| Executed:",counts["EXECUTED"],
          "| Skipped due to terminal signal:",counts["SKIPPED_TERMINAL"])
    print("Application-level detect calls:",sum(r["application_detect_calls"] for r in results))
    print("No configuration changes, training, webhook calls or real handoff actions requested.")
    print("Private local transcript:",path)
    print("Inspect all text and structured payloads for private identifiers before sharing or public export.")
    print("Manual QA scoring is a separate step using the frozen rubric.")


if __name__=="__main__":
    main()
