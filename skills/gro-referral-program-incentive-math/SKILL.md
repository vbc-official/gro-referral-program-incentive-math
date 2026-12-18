---
name: gro-referral-program-incentive-math
description: >-
  Use when: Launching or revamping a customer referral program ('Give $X, Get $Y'). Models two-sided referral program economics, reward structures, and anti-fraud controls so referral acquisition stays profitable below target CAC. Produces: Referral unit economics spreadsheet modeling 3 reward scenarios vs. Paid CAC. | Kích hoạt khi cần: Mô hình hóa ưu đãi giới thiệu hai chiều không bào mòn biên lợi nhuận - Tính toán kinh tế học chương trình giới thiệu hai chiều, cấu trúc phần thưởng và cơ chế chống gian lận để chi phí thu hút khách hàng mới luôn thấp hơn mức CAC mục tiêu..
---

# Modeling Two-Sided Referral Incentives Without Margin Erosion (Mô hình hóa ưu đãi giới thiệu hai chiều không bào mòn biên lợi nhuận)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-referral-program-incentive-math`
> **VI Summary:** Tính toán kinh tế học chương trình giới thiệu hai chiều, cấu trúc phần thưởng và cơ chế chống gian lận để chi phí thu hút khách hàng mới luôn thấp hơn mức CAC mục tiêu.

## 1. When to Use / Khi nào kích hoạt
- Launching or revamping a customer referral program ('Give $X, Get $Y').
- Finance raises concerns that referral discounts or cash payouts are eroding gross margins or attracting deal hunters.
- Deciding between account credits, percentage discounts, cash/gift cards, or tiered milestone rewards.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Referral CAC (Referrer Reward + Referee Discount + Ops Cost) must remain well below paid channel CAC.
- Prefer non-cash, high-perceived-value rewards (store credit, free months, feature upgrades) that cost you COGS rather than face value.
- Release referrer rewards only after the referred friend completes a qualified, non-refunded transaction.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Unit Economics Baseline** | AOV or ARPU, Gross Margin %, current Paid CAC, and 12-month LTV. |
| **Repeat Purchase / Retention Rate** | How often referred customers reorder or how long they stay subscribed. |
| **Proposed Reward Structure** | Candidate referrer and referee incentives (e.g., $20 credit, 20% off, free month). |
| **Fraud & Abuse History** | Known risks such as self-referrals, coupon-site scraping, or multi-account farming. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Calculate True Referral Cost per Acquired Customer
  - Compute net COGS cost of the referrer reward + referee discount (e.g., $20 store credit at 60% gross margin costs $8 in COGS, assuming no cash-out).
  - Compare Effective Referral CAC against Paid Social/Search CAC and target payback period.

### Step 2: Design Double-Sided Incentive Mechanics
  - Structure asymmetric or symmetric rewards that motivate both sharing (altruism + reward) and first-time conversion.
  - Require a minimum order value (MOV) for the referee discount so low-AOV orders do not go margin-negative.

### Step 3: Place High-Intent Referral Triggers
  - Prompt for referrals at peak satisfaction moments: immediately post-purchase, after a 5-star NPS/review, or upon milestone completion.
  - Provide 1-click unique referral links with native share sheets (SMS, WhatsApp, email, copy link).

### Step 4: Implement Anti-Fraud Guardrails
  - Block self-referrals via IP, device fingerprint, payment method, and shipping address matching.
  - Hold referrer reward payout until the return/refund window closes or the first paid billing cycle clears.

### Step 5: Test and Track Cohort Quality
  - Compare 90-day LTV and repeat rate of referred customers vs. paid-acquired customers.
  - A/B test reward framing (e.g., '$25 off' vs. '25% off' vs. 'Free Gift') to maximize net margin per referred user.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Effective Referral CAC (Credit Model) = (Referrer Credit x (1 - Margin%)) + (Referee Discount x (1 - Margin%)) + Platform Fee.
- Minimum Order Value (MOV) >= (Referee Discount + Shipping/Fulfillment Cost) / Gross Margin %.
- Max Referral CAC Guardrail: Must be <= 50-70% of blended Paid CAC.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Offering cash payouts that attract professional coupon-site spam and low-retention bargain hunters.
- [!] Crediting the referrer immediately upon signup or unverified order before fraud/refund checks clear.
- [!] Hiding the referral link in the website footer instead of triggering it at peak customer delight.

### Verification Checklist
- [ ] Referral unit economics spreadsheet modeling 3 reward scenarios vs. Paid CAC.
- [ ] Minimum order value and gross-margin floor specification.
- [ ] Anti-fraud and payout-delay ruleset.
- [ ] Post-purchase and NPS-triggered referral placement plan.
