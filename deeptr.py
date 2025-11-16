from translator_package import deeptr_module

def main():
    print("=" * 60)
    print("Demonstration of deeptr_module (deep_translator + langdetect)")
    print("=" * 60)
    print()
    
    # Test 1: TransLate function
    print("1. Testing TransLate function")
    print("-" * 60)
    text = "Hello, how are you?"
    print(f"Original text: {text}")
    translation = deeptr_module.TransLate(text, "auto", "uk")
    print(f"Translation to Ukrainian: {translation}")
    print()
    
    text2 = "Добрий день"
    print(f"Original text: {text2}")
    translation2 = deeptr_module.TransLate(text2, "uk", "en")
    print(f"Translation to English: {translation2}")
    print()
    
    # Test 2: LangDetect function (using langdetect)
    print("2. Testing LangDetect function (using langdetect)")
    print("-" * 60)
    test_text = "Bonjour, comment allez-vous?"
    print(f"Text: {test_text}")
    print(f"Language only: {deeptr_module.LangDetect(test_text, 'lang')}")
    print(f"Confidence only: {deeptr_module.LangDetect(test_text, 'confidence')}")
    print(f"Both: {deeptr_module.LangDetect(test_text, 'all')}")
    print()
    
    test_text2 = "Це українська мова"
    print(f"Text: {test_text2}")
    print(f"Detection: {deeptr_module.LangDetect(test_text2, 'all')}")
    print()
    
    # Test 3: CodeLang function
    print("3. Testing CodeLang function")
    print("-" * 60)
    print(f"Code 'uk' -> {deeptr_module.CodeLang('uk')}")
    print(f"Name 'english' -> {deeptr_module.CodeLang('english')}")
    print(f"Code 'fr' -> {deeptr_module.CodeLang('fr')}")
    print(f"Name 'ukrainian' -> {deeptr_module.CodeLang('ukrainian')}")
    print()
    
    # Test 4: LanguageList function
    print("4. Testing LanguageList function")
    print("-" * 60)
    print("Displaying all languages with translation:")
    result = deeptr_module.LanguageList("screen", "Добрий день")
    print(f"\nFunction result: {result}")
    print()
    
    # Test 5: Save to file
    print("5. Saving language list to file")
    print("-" * 60)
    result = deeptr_module.LanguageList("file", "Hello")
    print(f"Result: {result}")
    if result == "Ok":
        print("Language list saved to 'language_list.txt'")
    print()
    
    print("=" * 60)
    print("Demonstration completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()
