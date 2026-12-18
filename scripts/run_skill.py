#!/usr/bin/env python3
"""Python runner and input validator for gro-referral-program-incentive-math."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "336",
  "slug": "gro-referral-program-incentive-math",
  "title": "Modeling Two-Sided Referral Incentives Without Margin Erosion",
  "description": "Models two-sided referral program economics, reward structures, and anti-fraud controls so referral acquisition stays profitable below target CAC.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Unit Economics Baseline",
      "detail": "AOV or ARPU, Gross Margin %, current Paid CAC, and 12-month LTV."
    },
    {
      "field": "Repeat Purchase / Retention Rate",
      "detail": "How often referred customers reorder or how long they stay subscribed."
    },
    {
      "field": "Proposed Reward Structure",
      "detail": "Candidate referrer and referee incentives (e.g., $20 credit, 20% off, free month)."
    },
    {
      "field": "Fraud & Abuse History",
      "detail": "Known risks such as self-referrals, coupon-site scraping, or multi-account farming."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Calculate True Referral Cost per Acquired Customer",
      "actions": [
        "Compute net COGS cost of the referrer reward + referee discount (e.g., $20 store credit at 60% gross margin costs $8 in COGS, assuming no cash-out).",
        "Compare Effective Referral CAC against Paid Social/Search CAC and target payback period."
      ]
    },
    {
      "stepTitle": "Design Double-Sided Incentive Mechanics",
      "actions": [
        "Structure asymmetric or symmetric rewards that motivate both sharing (altruism + reward) and first-time conversion.",
        "Require a minimum order value (MOV) for the referee discount so low-AOV orders do not go margin-negative."
      ]
    },
    {
      "stepTitle": "Place High-Intent Referral Triggers",
      "actions": [
        "Prompt for referrals at peak satisfaction moments: immediately post-purchase, after a 5-star NPS/review, or upon milestone completion.",
        "Provide 1-click unique referral links with native share sheets (SMS, WhatsApp, email, copy link)."
      ]
    },
    {
      "stepTitle": "Implement Anti-Fraud Guardrails",
      "actions": [
        "Block self-referrals via IP, device fingerprint, payment method, and shipping address matching.",
        "Hold referrer reward payout until the return/refund window closes or the first paid billing cycle clears."
      ]
    },
    {
      "stepTitle": "Test and Track Cohort Quality",
      "actions": [
        "Compare 90-day LTV and repeat rate of referred customers vs. paid-acquired customers.",
        "A/B test reward framing (e.g., '$25 off' vs. '25% off' vs. 'Free Gift') to maximize net margin per referred user."
      ]
    }
  ],
  "rules": [
    "Effective Referral CAC (Credit Model) = (Referrer Credit x (1 - Margin%)) + (Referee Discount x (1 - Margin%)) + Platform Fee.",
    "Minimum Order Value (MOV) >= (Referee Discount + Shipping/Fulfillment Cost) / Gross Margin %.",
    "Max Referral CAC Guardrail: Must be <= 50-70% of blended Paid CAC."
  ],
  "pitfalls": [
    "Offering cash payouts that attract professional coupon-site spam and low-retention bargain hunters.",
    "Crediting the referrer immediately upon signup or unverified order before fraud/refund checks clear.",
    "Hiding the referral link in the website footer instead of triggering it at peak customer delight."
  ],
  "checklist": [
    "Referral unit economics spreadsheet modeling 3 reward scenarios vs. Paid CAC.",
    "Minimum order value and gross-margin floor specification.",
    "Anti-fraud and payout-delay ruleset.",
    "Post-purchase and NPS-triggered referral placement plan."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
