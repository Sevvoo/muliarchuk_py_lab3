@echo off
REM Скрипт для демонстрації всіх програм у Docker контейнері
echo ===============================================================
echo ЛАБОРАТОРНА РОБОТА #3 - Демонстрація в Docker контейнері
echo Студент: Muliarchuk
echo Контейнер: muliarchuk (Python 3.12)
echo Робоча директорія: /muliarchuk
echo ===============================================================
echo.

echo [1] Інформація про контейнер
docker run -it --rm muliarchuk bash -c "echo 'Container name: muliarchuk' && echo 'Working directory:' && pwd && echo 'Python version:' && python --version && echo 'Files:' && ls -la"
echo.

echo [2] Виконання gtrans4.py (googletrans 4.0.x)
docker run -it --rm muliarchuk python gtrans4.py
echo.

echo [3] Виконання gtrans3.py (перевірка Python >= 3.13)
docker run -it --rm muliarchuk python gtrans3.py
echo.

echo [4] Виконання deeptr.py (deep_translator + langdetect)
docker run -it --rm muliarchuk python deeptr.py
echo.

echo [5] Виконання filetr.py (переклад з файлу)
docker run -it --rm muliarchuk python filetr.py
echo.

echo ===============================================================
echo Демонстрація завершена!
echo ===============================================================
pause
