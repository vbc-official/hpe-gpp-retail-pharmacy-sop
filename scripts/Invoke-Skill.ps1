<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-gpp-retail-pharmacy-sop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-gpp-retail-pharmacy-sop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '356'
$SkillSlug = 'hpe-gpp-retail-pharmacy-sop'
$RepoUrl = 'https://github.com/vbc-official/hpe-gpp-retail-pharmacy-sop.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin nhân sự & Chứng chỉ hành nghề'; Detail = 'Chứng chỉ hành nghề dược của Dược sĩ phụ trách chuyên môn và bằng cấp chuyên môn của toàn bộ nhân viên bán thuốc.' },
    @{ Field = 'Mặt bằng & Trang thiết bị nhà thuốc'; Detail = 'Sơ đồ mặt bằng (tối thiểu 10m2), khu vực trưng bày, khu vực ra lẻ, máy lạnh, nhiệt ẩm kế tự ghi, máy tính kết nối mạng.' },
    @{ Field = 'Danh mục nhóm thuốc kinh doanh'; Detail = 'Xác định nhà thuốc có kinh doanh thuốc phải kiểm soát đặc biệt (gây nghiện, hướng thần, tiền chất, thuốc độc, phóng xạ) hay không.' },
    @{ Field = 'Phần mềm quản lý nhà thuốc'; Detail = 'Thông tin phần mềm quản lý đã tích hợp API liên thông với Cơ sở dữ liệu Dược quốc gia.' }
)
$Checklist = @(
    'Bộ 10 Quy trình thao tác chuẩn (SOP) GPP kèm đầy đủ biểu mẫu, sổ theo dõi chuẩn hóa.',
    'Sơ đồ bố trí mặt bằng nhà thuốc và danh mục trang thiết bị (nhiệt ẩm kế, máy lạnh, phần mềm).',
    'Bảng tự chấm điểm thẩm định GPP theo Phụ lục II Thông tư 02/2018/TT-BYT.',
    'Tài liệu hướng dẫn nhân sự bán thuốc quy trình tiếp nhận đơn điện tử và liên thông Dược quốc gia.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn hóa bộ SOP vận hành Nhà thuốc đạt chuẩn Thực hành tốt (GPP)'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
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
