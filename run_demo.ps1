# PowerShell скрипт для демонстрації всіх програм у Docker контейнері

Write-Host "ЛАБОРАТОРНА РОБОТА #3 - Демонстрація в Docker контейнері" -ForegroundColor Cyan
Write-Host "Студент: Muliarchuk" -ForegroundColor Cyan
Write-Host "Контейнер: muliarchuk (Python 3.12)" -ForegroundColor Cyan
Write-Host "Робоча директорія: /muliarchuk" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1] Інформація про контейнер" -ForegroundColor Green
docker run -it --rm muliarchuk bash -c "echo 'Container: muliarchuk' && echo 'Directory:' && pwd && python --version && echo '---' && cat translator_package/__init__.py"
Write-Host ""

Write-Host "[2] Виконання gtrans4.py (googletrans 4.0.x)" -ForegroundColor Green
docker run -it --rm muliarchuk python gtrans4.py
Write-Host ""

Write-Host "[3] Виконання gtrans3.py (перевірка Python >= 3.13)" -ForegroundColor Green
docker run -it --rm muliarchuk bash -c "python gtrans3.py 2>&1 | head -25"
Write-Host ""

Write-Host "[4] Виконання deeptr.py" -ForegroundColor Green
docker run -it --rm muliarchuk bash -c "python deeptr.py 2>&1 | head -30"
Write-Host ""

Write-Host "[5] Виконання filetr.py" -ForegroundColor Green
docker run -it --rm muliarchuk python filetr.py
Write-Host ""

Write-Host "Демонстрація завершена!" -ForegroundColor Cyan

