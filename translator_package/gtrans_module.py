from googletrans import Translator, LANGUAGES
from typing import Optional


def TransLate(text: str, scr: str, dest: str) -> str:
    """
    Translate text using googletrans 4.0.x
    text - text to translate
    scr - source language code or name (or 'auto')
    dest - destination language code or name
    """
    try:
        translator = Translator()
        
        # Convert language names to codes if needed
        src_code = scr.lower()
        if src_code != 'auto':
            if src_code in LANGUAGES:
                src_code = src_code
            else:
                # Try to find by name
                found = False
                for code, name in LANGUAGES.items():
                    if name.lower() == src_code:
                        src_code = code
                        found = True
                        break
                if not found:
                    return f"Error: Source language '{scr}' not found"
        
        dest_code = dest.lower()
        if dest_code in LANGUAGES:
            dest_code = dest_code
        else:
            # Try to find by name
            found = False
            for code, name in LANGUAGES.items():
                if name.lower() == dest_code:
                    dest_code = code
                    found = True
                    break
            if not found:
                return f"Error: Destination language '{dest}' not found"
        
        result = translator.translate(text, src=src_code, dest=dest_code)
        return result.text
    except Exception as e:
        return f"Error: {str(e)}"


def LangDetect(text: str, set: str = "all") -> str:
    """
    Detect language of text using googletrans 4.0.x
    text - text to analyze
    set - "lang", "confidence", or "all"
    """
    try:
        translator = Translator()
        detected = translator.detect(text)
        
        lang = detected.lang
        confidence = detected.confidence
        
        if set == "lang":
            return lang
        elif set == "confidence":
            return str(confidence)
        elif set == "all":
            return f"Language: {lang}, Confidence: {confidence}"
        else:
            return f"Error: Invalid set parameter '{set}'"
    except Exception as e:
        return f"Error: {str(e)}"


def CodeLang(lang: str) -> str:
    """
    Convert language name to code or code to name
    lang - language name or code
    """
    try:
        lang_lower = lang.lower()
        
        # Check if it's a code
        if lang_lower in LANGUAGES:
            return LANGUAGES[lang_lower]
        
        # Check if it's a name
        for code, name in LANGUAGES.items():
            if name.lower() == lang_lower:
                return code
        
        return f"Error: Language '{lang}' not found"
    except Exception as e:
        return f"Error: {str(e)}"


def LanguageList(out: str = "screen", text: str = "") -> str:
    """
    Display or save list of all supported languages
    out - "screen" or "file"
    text - optional text to translate to each language
    """
    try:
        translator = Translator()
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
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            if text:
                try:
                    result = translator.translate(text, dest=code)
                    translated = result.text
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
    except Exception as e:
        return f"Error: {str(e)}"
