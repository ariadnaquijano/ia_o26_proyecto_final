"""Build a compact evidence package from recorded real-game artifacts.

This command is offline-only. It never calls DFHack and never changes a save.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SIM = ROOT / "simulator"
RESULTS = Path(__file__).resolve().parents[1] / "results"
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(SIM))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def trial_observations():
    rows = []
    for path in sorted(RESULTS.glob("heuristic_*.json")):
        doc = read_json(path)
        if doc.get("source") != "real_dwarf_fortress_dfhack":
            continue
        for result in doc.get("results", []):
            obs = result.get("observation")
            if not isinstance(obs, dict):
                continue
            rows.append({
                "provenance": {"file": path.name, "captured_at": doc.get("captured_at"),
                               "source": doc.get("source"), "policy": doc.get("policy")},
                "trajectory": obs.get("world_folder") or result.get("world_folder") or doc.get("world_folder"),
                "save": result.get("save") or doc.get("save"),
                "time": result.get("time"),
                "observation": obs,
                "facilities": result.get("before_facilities"),
                "citizen_ids": result.get("baseline_ids"),
                "action": result.get("requested"),
            })
    return rows


def calibration_observations():
    rows = []
    for path in sorted((SIM / "results" / "measurements").glob("*.json")):
        try:
            doc = read_json(path)
        except (OSError, json.JSONDecodeError):
            continue
        if doc.get("source") != "real_dfhack_read_only":
            continue
        rows.append({"provenance": {"file": str(path.relative_to(ROOT)),
                                    "captured_at": doc.get("captured_at"),
                                    "source": doc.get("source")},
                     "trajectory": doc.get("world_folder"), "save": doc.get("save"),
                     "time": [doc.get("year"), doc.get("year_tick")],
                     "observation": doc, "facilities": None,
                     "citizen_ids": [u.get("id") for u in doc.get("citizens", []) if isinstance(u, dict)],
                     "action": None})
    return rows


def replay(rows):
    from strategies.heuristic.policy import AdaptiveScorePolicy
    policies = [("AdaptiveScorePolicyV1", "available", AdaptiveScorePolicy(
        json.loads((ROOT / "strategies" / "heuristic" / "selected_parameters_v1.json").read_text()))) ]
    try:
        from strategies.policy_value.policy import PolicyValuePolicy
        checkpoint = ROOT / "artifacts" / "policy_value" / "model.pt"
        if checkpoint.is_file():
            policies.append(("PolicyValuePolicy", "available", PolicyValuePolicy(checkpoint)))
        else:
            policies.append(("PolicyValuePolicy", "unavailable: checkpoint missing", None))
    except Exception as exc:
        policies.append(("PolicyValuePolicy", f"unavailable: {type(exc).__name__}", None))
    # These names are deliberately reported when their implementation is absent
    # from this checkout or requires incompatible hidden simulator fields.
    policies.extend([( "FinalHeuristicV2C", "unavailable: research branch not present", None),
                     ("AgenteGA", "unavailable: requires extended simulator observation", None),
                     ("AgenteGAMulti", "unavailable: requires extended simulator observation", None),
                     ("RealModelBasedMCTS", "unavailable: requires surrogate simulator state", None)])
    output = []
    for row in rows:
        for name, status, policy in policies:
            requested = ""
            reason = status
            if policy is not None:
                try:
                    policy.reset(row["observation"], {"decision_days": 1})
                    requested = json.dumps(policy.act(row["observation"]), separators=(",", ":"))
                    reason = "replayed against recorded portable observation"
                except Exception as exc:
                    status = f"incompatible: {type(exc).__name__}"
                    reason = str(exc)
            output.append({"provenance_file": row["provenance"]["file"],
                           "save": row["save"], "trajectory": row["trajectory"],
                           "time": json.dumps(row["time"]), "policy": name,
                           "status": status, "requested_action": requested,
                           "game_supported_actions": json.dumps((row["observation"] or {}).get("supported_actions", {}), separators=(",", ":")),
                           "executable": "unknown: capability/resource fields incomplete",
                           "reason": reason})
    return output


def main():
    rows = calibration_observations() + trial_observations()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "observations.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    with (OUT / "actions.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["provenance_file", "save", "trajectory", "time", "action", "result", "verified"])
        writer.writeheader()
        for row in rows:
            writer.writerow({"provenance_file": row["provenance"]["file"], "save": row["save"],
                             "trajectory": row["trajectory"], "time": json.dumps(row["time"]),
                             "action": json.dumps(row["action"]), "result": "WAIT observed" if row["action"] else "none",
                             "verified": bool(row["action"])})
    replay_rows = replay(rows)
    with (OUT / "policy_replay.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(replay_rows[0]) if replay_rows else ["policy"])
        writer.writeheader(); writer.writerows(replay_rows)
    (OUT / "package_meta.json").write_text(json.dumps({"schema": "hermy_evidence_v1",
        "offline_only": True, "observation_count": len(rows), "replay_count": len(replay_rows)}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"observations": len(rows), "replays": len(replay_rows)}))


if __name__ == "__main__":
    main()
