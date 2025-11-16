import json
import os
from translator_package import gtrans_module, gtrans3_module, deeptr_module


def read_config(config_file: str = "config.json") -> dict:
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error reading config file: {e}")
        return None


def count_sentences(text: str) -> int:
    sentence_endings = ['.', '!', '?', '...']
    count = 0
    for ending in sentence_endings:
        count += text.count(ending)
    return max(count, 1)  # At least 1 sentence


def get_file_info(filename: str) -> dict:
    try:
        if not os.path.exists(filename):
            return {"error": f"File '{filename}' not found"}
        
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        file_size = os.path.getsize(filename)
        char_count = len(content)
        word_count = len(content.split())
        sentence_count = count_sentences(content)
        
        lang_info = deeptr_module.LangDetect(content[:500], "lang")
        
        return {
            "filename": filename,
            "size": file_size,
            "characters": char_count,
            "words": word_count,
            "sentences": sentence_count,
            "language": lang_info,
            "content": content
        }
    except Exception as e:
        return {"error": str(e)}


def read_text_with_limits(content: str, char_limit: int, word_limit: int, sentence_limit: int) -> str:
    result = ""
    char_count = 0
    word_count = 0
    sentence_count = 0
    
    words = content.split()
    
    for word in words:
        new_char_count = char_count + len(word) + 1
        new_word_count = word_count + 1
        
        temp_result = result + " " + word if result else word
        new_sentence_count = count_sentences(temp_result)
        

        if char_limit > 0 and new_char_count > char_limit:
            break
        if word_limit > 0 and new_word_count > word_limit:
            break
        if sentence_limit > 0 and new_sentence_count > sentence_limit:
            if word.endswith(('.', '!', '?')):
                result = temp_result
            break
        
        result = temp_result
        char_count = new_char_count
        word_count = new_word_count
    
    return result


def get_module_by_name(module_name: str):
    modules = {
        'gtrans_module': gtrans_module,
        'gtrans3_module': gtrans3_module,
        'deeptr_module': deeptr_module
    }
    return modules.get(module_name)


def main():
    print("=" * 70)
    print("FILE TRANSLATION PROGRAM")
    print("="  * 70)
    print()
    
    config = read_config("config.json")
    if not config:
        print("Failed to read configuration file!")
        return
    
    input_file = config.get("input_file", "")
    target_lang = config.get("target_language", "en")
    module_name = config.get("module", "deeptr_module")
    output_type = config.get("output", "screen")
    char_limit = config.get("char_limit", 0)
    word_limit = config.get("word_limit", 0)
    sentence_limit = config.get("sentence_limit", 0)
    
    print("I. FILE INFORMATION")
    print("-" * 70)
    file_info = get_file_info(input_file)
    
    if "error" in file_info:
        print(f"Error: {file_info['error']}")
        return
    
    print(f"Filename: {file_info['filename']}")
    print(f"File size: {file_info['size']} bytes")
    print(f"Characters: {file_info['characters']}")
    print(f"Words: {file_info['words']}")
    print(f"Sentences: {file_info['sentences']}")
    print(f"Detected language: {file_info['language']}")
    print()
    
    print("II. READING TEXT WITH LIMITS")
    print("-" * 70)
    print(f"Character limit: {char_limit if char_limit > 0 else 'None'}")
    print(f"Word limit: {word_limit if word_limit > 0 else 'None'}")
    print(f"Sentence limit: {sentence_limit if sentence_limit > 0 else 'None'}")
    print()
    
    text_to_translate = read_text_with_limits(
        file_info['content'],
        char_limit,
        word_limit,
        sentence_limit
    )
    
    if not text_to_translate:
        text_to_translate = file_info['content']
    
    print(f"Text length to translate: {len(text_to_translate)} characters")
    print()
    
    print("III. TRANSLATING TEXT")
    print("-" * 70)
    module = get_module_by_name(module_name)
    if not module:
        print(f"Error: Module '{module_name}' not found")
        return
    
    print(f"Using module: {module_name}")
    print(f"Target language: {target_lang}")
    print("Translating...")
    print()
    
    translated_text = module.TransLate(text_to_translate, "auto", target_lang)
    
    if translated_text.startswith("Error"):
        print(f"Translation failed: {translated_text}")
        return
    
    if output_type == "screen":
        print("IV. OUTPUT TO SCREEN")
        print("-" * 70)
        print(f"Target language: {target_lang}")
        print(f"Module used: {module_name}")
        print()
        print("Translated text:")
        print("-" * 70)
        print(translated_text)
        print("-" * 70)
    elif output_type == "file":
        print("V. OUTPUT TO FILE")
        print("-" * 70)
        base_name = os.path.splitext(input_file)[0]
        ext = os.path.splitext(input_file)[1]
        output_file = f"{base_name}_{target_lang}{ext}"
        
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(translated_text)
            print("Ok")
            print(f"Translation saved to: {output_file}")
        except Exception as e:
            print(f"Error writing to file: {e}")
    
    print()
    print("=" * 70)
    print("TRANSLATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()
