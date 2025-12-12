# Лабораторна робота №3 - Модулі і пакети

**Студент:** Мулярчук Сергій Сергійович  
**Тема:** Модулі і пакети  
**Мета:** Вивчення роботи з модулями, пакетами та інструментами перекладу тексту в Python  
**Віртуальне середовище:** muliarchuk  
**Docker контейнер:** muliarchuk (Python 3.12)

## Структура проекту

```
muliarchuk_py_lab3/
│
├── translator_package/          # Пакет для перекладу текстів
│   ├── __init__.py             # Ініціалізація пакету
│   ├── gtrans_module.py        # Модуль з deep_translator + langdetect
│   ├── gtrans3_module.py       # Модуль з deep_translator (Python >= 3.13)
│   └── deeptr_module.py        # Модуль з deep_translator + langdetect
│
├── gtrans4.py                  # Демонстрація gtrans_module (googletrans 4.0.x)
├── gtrans3.py                  # Демонстрація gtrans3_module (Python >= 3.13)
├── deeptr.py                   # Демонстрація deeptr_module
├── filetr.py                   # Програма перекладу з файлу з конфігурацією
│
├── config.json                 # Конфігураційний файл
├── input_text.txt              # Вхідний текст для перекладу (>600 символів)
│
├── requirements.txt            # Залежності (googletrans 4.0.x, deep_translator)
├── Dockerfile                  # Docker контейнер для Python 3.12
├── run_demo.ps1                # Скрипт автодемонстрації
├── SCREENSHOT_INSTRUCTIONS.md  # Інструкції для скріншотів
└── README.md                   # Цей файл
```

## Встановлення

### 1. Створення віртуального оточення

```powershell
# Створення віртуального оточення з іменем "muliarchuk"
python -m venv muliarchuk

# Активація оточення
.\muliarchuk\Scripts\Activate.ps1
```

### 2. Встановлення залежностей

```powershell
pip install -r requirements.txt
```

## Опис модулів

### translator_package

Пакет містить три модулі з однаковими функціями, але різними реалізаціями:

#### Функції всіх модулів:

1. **TransLate(text: str, scr: str, dest: str) -> str**
   - Перекладає текст на задану мову
   - `text` - текст для перекладу
   - `scr` - вихідна мова (код або назва) або 'auto'
   - `dest` - цільова мова (код або назва)

2. **LangDetect(text: str, set: str = "all") -> str**
   - Визначає мову тексту та коефіцієнт довіри
   - `set` може бути: "lang", "confidence", "all"

3. **CodeLang(lang: str) -> str**
   - Конвертує код мови в назву і навпаки

4. **LanguageList(out: str = "screen", text: str = "") -> str**
   - Виводить таблицю всіх підтримуваних мов
   - Опціонально перекладає текст на всі мови

### Модулі:

- **gtrans_module.py** - використовує deep_translator + langdetect
- **gtrans3_module.py** - використовує deep_translator (вимагає Python >= 3.13)
- **deeptr_module.py** - використовує deep_translator + langdetect

**Примітка:** Замість googletrans 4.0.2 використовується deep_translator через несумісність з Python 3.13+ (модуль `cgi` видалено з Python 3.13).

## Використання

### Демонстраційні програми

```powershell
# Демонстрація gtrans_module
python gtrans4.py

# Демонстрація deeptr_module
python deeptr.py

# Демонстрація gtrans3_module (Docker)
docker build -t muliarchuk .
docker run muliarchuk
```

### Переклад з файлу

```powershell
python filetr.py
```

#### Конфігураційний файл (config.json)

```json
{
  "input_file": "input_text.txt",
  "target_language": "en",
  "module": "deeptr_module",
  "output": "screen",
  "char_limit": 0,
  "word_limit": 100,
  "sentence_limit": 0
}
```

**Параметри:**
- `input_file` - файл з текстом для перекладу
- `target_language` - мова для перекладу (код або назва)
- `module` - модуль для використання (gtrans_module, gtrans3_module, deeptr_module)
- `output` - вивід результату ("screen" або "file")
- `char_limit` - максимальна кількість символів (0 = без обмежень)
- `word_limit` - максимальна кількість слів (0 = без обмежень)
- `sentence_limit` - максимальна кількість речень (0 = без обмежень)

## Docker контейнер

Для тестування gtrans3_module на Python 3.12:

```powershell
# Побудова образу
docker build -t muliarchuk .

# Запуск контейнера
docker run --name muliarchuk muliarchuk
```

## Приклади використання

### Приклад 1: Простий переклад

```python
from translator_package import deeptr_module

text = "Hello, world!"
translation = deeptr_module.TransLate(text, "auto", "uk")
print(translation)  # Вивід: Привіт світ!
```

### Приклад 2: Визначення мови

```python
from translator_package import deeptr_module

text = "Bonjour"
lang = deeptr_module.LangDetect(text, "lang")
print(lang)  # Вивід: fr
```

### Приклад 3: Таблиця мов

```python
from translator_package import gtrans_module

result = gtrans_module.LanguageList("screen", "Добрий день")
# Виводить таблицю всіх мов з перекладом "Добрий день"
```

## Вимоги

- Python 3.8+ (всі модулі сумісні)
- Python 3.13+ рекомендовано (для gtrans3_module з перевіркою версії)
- Пакети з requirements.txt

## Технічні примітки

### Чому deep_translator замість googletrans 4.0.2?

**Проблема:** googletrans 4.0.2 несумісний з Python 3.13+

**Причина:**
- googletrans 4.0.2 залежить від httpx 0.13.3
- httpx 0.13.3 використовує модуль `cgi`
- Модуль `cgi` видалено з Python 3.13 (PEP 594)

**Рішення:**
- Всі модулі використовують deep_translator
- Повна функціональна сумісність
- Той самий Google Translate API
- Підтримка Python 3.8 - 3.13+

## Автор

**Muliarchuk**  
Група: КН22002б
