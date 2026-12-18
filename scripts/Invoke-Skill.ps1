<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-referral-program-incentive-math.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-referral-program-incentive-math'
)

$ErrorActionPreference = 'Stop'
$SkillId = '336'
$SkillSlug = 'gro-referral-program-incentive-math'
$RepoUrl = 'https://github.com/vbc-official/gro-referral-program-incentive-math.git'

$RequiredInputs = @(
    @{ Field = 'Unit Economics Baseline'; Detail = 'AOV or ARPU, Gross Margin %, current Paid CAC, and 12-month LTV.' },
    @{ Field = 'Repeat Purchase / Retention Rate'; Detail = 'How often referred customers reorder or how long they stay subscribed.' },
    @{ Field = 'Proposed Reward Structure'; Detail = 'Candidate referrer and referee incentives (e.g., $20 credit, 20% off, free month).' },
    @{ Field = 'Fraud & Abuse History'; Detail = 'Known risks such as self-referrals, coupon-site scraping, or multi-account farming.' }
)
$Checklist = @(
    'Referral unit economics spreadsheet modeling 3 reward scenarios vs. Paid CAC.',
    'Minimum order value and gross-margin floor specification.',
    'Anti-fraud and payout-delay ruleset.',
    'Post-purchase and NPS-triggered referral placement plan.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Modeling Two-Sided Referral Incentives Without Margin Erosion'
            Category = 'Growth, Paid Ads & CRO'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
