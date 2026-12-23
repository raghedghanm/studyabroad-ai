from src.lang import detect_language, language_name


def test_french():
    assert detect_language("Quels documents faut-il pour Campus France ?") == "fr"


def test_english():
    assert detect_language("What is the age limit for the MEXT scholarship?") == "en"


def test_arabic():
    assert detect_language("ما هي شروط منحة الحكومة اليابانية؟") == "ar"


def test_language_name_fallback():
    assert language_name("fr") == "French"
    assert language_name("xx") == "English"
