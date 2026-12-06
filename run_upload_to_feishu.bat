@echo off
chcp 65001 >nul
echo ========================================
echo   飞书简报上传工具（发布已暂停）
echo ========================================
echo.

REM 2026-12-06 苏老师决定：飞书发布（云文档/机器人/邮件）全局暂停。
REM 凭证一律从环境变量读取，公开仓库严禁硬编码（原脚本含明文 App Secret，已清除）。
if /I not "%OCEAN_CHANNELS%"=="on" (
  echo 飞书发布已暂停，未执行上传。
  echo 恢复须显式指令：设置 OCEAN_CHANNELS=on，并先轮换飞书 App Secret。
  exit /b 0
)

if "%FEISHU_APP_ID%"=="" (
  echo 缺少 FEISHU_APP_ID，未执行上传。
  exit /b 1
)
if "%FEISHU_APP_SECRET%"=="" (
  echo 缺少 FEISHU_APP_SECRET，未执行上传。
  exit /b 1
)

echo 环境变量已就绪，开始上传到飞书...
echo.
python upload_to_feishu.py

echo.
echo ========================================
echo   按任意键退出...
echo ========================================
pause >nul
