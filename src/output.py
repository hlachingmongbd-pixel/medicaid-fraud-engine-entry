import json
from datetime import datetime

def generate_report(flagged_providers, total_scanned, signal_counts):
    """
    Generate final fraud_signals.json compliant with the competition schema.
    """
    report = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "tool_version": "1.0.0-polars-rust",
        "total_providers_scanned": total_scanned,
        "total_providers_flagged": len(flagged_providers),
        "signal_counts": signal_counts,
        "flagged_providers": flagged_providers
    }
    
    with open("fraud_signals.json", "w") as f:
        json.dump(report, f, indent=2)

def map_severity(signal_type, evidence):
    # Rule: Signal 1 is always critical
    if signal_type == "excluded_provider":
        return "critical"
    
    # Rule: Specific thresholds for 'high'
    if signal_type == "billing_outlier" and evidence.get("ratio", 0) > 5:
        return "high"
    if signal_type == "rapid_escalation" and evidence.get("peak_growth", 0) > 500:
        return "high"
    if signal_type == "workforce_impossibility":
        return "high"
    
    return "medium"

def map_statute(signal_type):
    mapping = {
        "excluded_provider": "31 U.S.C. section 3729(a)(1)(A)",
        "billing_outlier": "31 U.S.C. section 3729(a)(1)(A)",
        "rapid_escalation": "31 U.S.C. section 3729(a)(1)(A)",
        "workforce_impossibility": "31 U.S.C. section 3729(a)(1)(B)",
        "shared_official": "31 U.S.C. section 3729(a)(1)(C)",
        "geographic_implausibility": "31 U.S.C. section 3729(a)(1)(G)"
    }
    return mapping.get(signal_type, "31 U.S.C. section 3729(a)(1)(A)")
