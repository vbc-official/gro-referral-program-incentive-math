#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="336"
SKILL_SLUG="gro-referral-program-incentive-math"
REPO_URL="https://github.com/vbc-official/gro-referral-program-incentive-math.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Unit Economics Baseline" "AOV or ARPU, Gross Margin %, current Paid CAC, and 12-month LTV."
  printf '  - %s: %s\n' "Repeat Purchase / Retention Rate" "How often referred customers reorder or how long they stay subscribed."
  printf '  - %s: %s\n' "Proposed Reward Structure" "Candidate referrer and referee incentives (e.g., $20 credit, 20% off, free month)."
  printf '  - %s: %s\n' "Fraud & Abuse History" "Known risks such as self-referrals, coupon-site scraping, or multi-account farming."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Referral unit economics spreadsheet modeling 3 reward scenarios vs. Paid CAC."
  printf '%s\n' "2. [ ] Minimum order value and gross-margin floor specification."
  printf '%s\n' "3. [ ] Anti-fraud and payout-delay ruleset."
  printf '%s\n' "4. [ ] Post-purchase and NPS-triggered referral placement plan."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
