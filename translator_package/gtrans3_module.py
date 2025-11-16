import sys
from deep_translator import GoogleTranslator
from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES
from typing import Optional


def _check_python_version():
    if sys.version_info < (3, 13):
        raise RuntimeError(f"This module requires Python >= 3.13, current version: {sys.version}")


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        _check_python_version()
        
        # Convert language names to codes if needed
        src_code = scr.lower()
        if scr.lower() != 'auto':
            if scr.lower() in GOOGLE_LANGUAGES_TO_CODES.values():
                src_code = scr.lower()
            elif scr.lower() in GOOGLE_LANGUAGES_TO_CODES:
                src_code = GOOGLE_LANGUAGES_TO_CODES[scr.lower()]
            else:
                return f"Error: Source language '{scr}' not found"
        
        dest_code = dest.lower()
        if dest.lower() in GOOGLE_LANGUAGES_TO_CODES.values():
            dest_code = dest.lower()
        elif dest.lower() in GOOGLE_LANGUAGES_TO_CODES:
            dest_code = GOOGLE_LANGUAGES_TO_CODES[dest.lower()]
        else:
            return f"Error: Destination language '{dest}' not found"
        
        translator = GoogleTranslator(source=src_code, target=dest_code)
        result = translator.translate(text)
        return result
    except RuntimeError as e:
        return str(e)
    except Exception as e:
        return f"Error: {str(e)}"


def LangDetect(text: str, set: str = "all") -> str:
    try:
        _check_python_version()
        
        translator = GoogleTranslator(source='auto', target='en')
        # Translate to get detected language
        translator.translate(text)
        detected_lang = translator.source
        confidence = 1.0  # deep_translator doesn't provide confidence
        
        if set == "lang":
            return detected_lang
        elif set == "confidence":
            return str(confidence)
        elif set == "all":
            return f"Language: {detected_lang}, Confidence: {confidence}"
        else:
            return f"Error: Invalid set parameter '{set}'"
    except RuntimeError as e:
        return str(e)
    except Exception as e:
        return f"Error: {str(e)}"


def CodeLang(lang: str) -> str:
    try:
        _check_python_version()
        
        lang_lower = lang.lower()
        
        # Check if it's a code
        if lang_lower in GOOGLE_LANGUAGES_TO_CODES.values():
            # Find name by code
            for name, code in GOOGLE_LANGUAGES_TO_CODES.items():
                if code == lang_lower:
                    return name
        
        # Check if it's a name
        if lang_lower in GOOGLE_LANGUAGES_TO_CODES:
            return GOOGLE_LANGUAGES_TO_CODES[lang_lower]
        
        return f"Error: Language '{lang}' not found"
    except RuntimeError as e:
        return str(e)
    except Exception as e:
        return f"Error: {str(e)}"


def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        _check_python_version()
        
        # Prepare table data
        table_lines = []
        
        # Header
        if text:
            header = f"{'N':<5} {'Language':<15} {'ISO-639 code':<15} {'Text'}"
            table_lines.append(header)
            table_lines.append("=" * 80)
        else:
            header = f"{'N':<5} {'Language':<15} {'ISO-639 code':<15}"
            table_lines.append(header)
            table_lines.append("=" * 50)
        
        # Data rows
        for i, (name, code) in enumerate(GOOGLE_LANGUAGES_TO_CODES.items(), 1):
            if text:
                try:
                    translator = GoogleTranslator(source='auto', target=code)
                    translated = translator.translate(text)
                    row = f"{i:<5} {name.capitalize():<15} {code:<15} {translated}"
                except:
                    row = f"{i:<5} {name.capitalize():<15} {code:<15} [Translation error]"
            else:
                row = f"{i:<5} {name.capitalize():<15} {code:<15}"
            table_lines.append(row)
        
        # Output
        if out == "screen":
            for line in table_lines:
                print(line)
        elif out == "file":
            with open("language_list.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(table_lines))
        else:
            return f"Error: Invalid output parameter '{out}'"
        
        return "Ok"
    except RuntimeError as e:
        return str(e)
    except Exception as e:
        return f"Error: {str(e)}"
