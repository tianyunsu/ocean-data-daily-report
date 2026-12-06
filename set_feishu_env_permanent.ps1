# 永久设置飞书环境变量（交互输入，不写入明文凭证）
# 2026-12-06 苏老师决定：飞书发布全局暂停，本脚本仅供恢复时手动使用。
# 公开仓库严禁硬编码凭证（原脚本含明文 App Secret，已清除）。

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  永久设置飞书环境变量（交互式）" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "提示：飞书发布自 2026-12-06 起暂停，恢复前须先轮换 App Secret。" -ForegroundColor Yellow
Write-Host ""

$confirm = Read-Host "确认继续设置环境变量？输入 yes 继续，其他任意键取消"
if ($confirm -ne "yes") {
    Write-Host "操作已取消" -ForegroundColor Yellow
    exit
}

$appId = Read-Host "请输入 App ID（格式 cli_...）"
$secretSecure = Read-Host "请输入 App Secret" -AsSecureString
$secret = [System.Net.NetworkCredential]::new("", $secretSecure).Password

if (-not $appId -or -not $secret) {
    Write-Host "App ID / App Secret 不能为空，未做任何设置。" -ForegroundColor Red
    exit 1
}

try {
    [System.Environment]::SetEnvironmentVariable("FEISHU_APP_ID", $appId, "User")
    [System.Environment]::SetEnvironmentVariable("FEISHU_APP_SECRET", $secret, "User")
    Write-Host "环境变量已设置（不回显凭证）。" -ForegroundColor Green
    Write-Host "新的环境变量将在新打开的终端窗口中生效。" -ForegroundColor Cyan
    Write-Host "恢复推送仍需显式设置 OCEAN_CHANNELS=on。" -ForegroundColor Yellow
} catch {
    Write-Host "设置环境变量失败：" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
}
