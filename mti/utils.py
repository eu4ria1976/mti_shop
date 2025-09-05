from django.utils.text import slugify
import unidecode

# Full Ukrainian + unidecode slugifier
UA_MAP = {
    "Є": "Ye", "є": "ie", "Ї": "Yi", "ї": "i",
    "Й": "Y", "й": "i", "Ю": "Yu", "ю": "iu",
    "Я": "Ya", "я": "ia",
    "Г": "H", "г": "h", "І": "I", "і": "i",
    "ґ": "g",
    # Add other Ukrainian letters if needed
}

def ukrainian_slugify(value, allow_unicode=False):
    # Step 1: Replace Ukrainian letters
    for cyr, lat in UA_MAP.items():
        value = value.replace(cyr, lat)
    # Step 2: Transliterate the rest (English, accents, etc.)
    value = unidecode.unidecode(value)
    # Step 3: Apply standard Django slugify
    return slugify(value, allow_unicode=allow_unicode)
