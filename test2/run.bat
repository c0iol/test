@echo off
chcp 65001 >nul
title 🔮 魔法命运之球

echo ============================================
echo    🔮 魔法命运之球 — 一键启动
echo ============================================
echo.

where uv >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ❌ 未找到 uv，请先安装: pip install uv
    pause
    exit /b 1
)

echo ✨ 启动中，请稍候...
echo 🔗 浏览器打开后如果空白，请手动访问 http://localhost:8501
echo.
echo 💡 提示: 关闭本窗口即可停止程序
echo.

uv run streamlit run app.py

pause
