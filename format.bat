@echo off

echo [*] Formatting source code with yapf...
yapf -i -r src/

if %errorlevel% equ 0 (
    echo [+] Formatting complete
) else (
    echo [-] Formatting failed
)

echo.