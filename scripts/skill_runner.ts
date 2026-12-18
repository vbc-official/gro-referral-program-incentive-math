import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
