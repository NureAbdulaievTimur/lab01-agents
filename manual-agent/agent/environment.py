"""Середовище предметної області: наративні структури та патерни у відеоіграх інтерактивної фікції.

Перевірені джерела:
- Sam Kabo Ashwell, "Standard Patterns in Choice-Based Games" (2015)
- Nick Montfort, "Twisty Little Passages" (2003)
- Emily Short, "Storylets: You Want Them" (2019)
- Chris Crawford, "On Interactive Storytelling" (2004)
"""

import re

NARRATIVE_PATTERNS: dict[str, str] = {
    "time-cave": (
        "Структура «печера часу» (Time Cave), де кожен вибір гравця розгалужує сюжет на нові незалежні гілки. "
        "Забезпечує високу свободу вибору, але призводить до експоненційного зростання обсягу тексту "
        "та короткої тривалості окремих проходжень."
    ),
    "gauntlet": (
        "Лінійна структура «смуга перешкод» (Gauntlet) із центральною сюжетною віссю та невеликими бічними відгалуженнями. "
        "Бічні гілки зазвичай швидко повертаються до основної лінії або завершуються ранньою поразкою гравця."
    ),
    "branch-and-bottleneck": (
        "Структура «розгалуження і вузьке горлечко» (Branch and Bottleneck), у якій сюжет розходиться на кілька "
        "альтернативних гілок, але періодично сходиться у спільних ключових вузлах. "
        "Дає змогу контролювати бюджет розробки, зберігаючи відчуття наслідків вибору через відстеження змінних стану."
    ),
    "loop-and-grow": (
        "Циклічна структура «петля і зростання» (Loop and Grow), де гравець багаторазово проходить повторюваний цикл подій, "
        "поступово накопичуючи ресурси, знання чи зміни стану. "
        "Нові варіанти дій відкриваються на наступних витках циклу, змінюючи доступні розв'язки."
    ),
    "sorting-hat": (
        "Структура «розподільний капелюх» (Sorting Hat), яка на початку гри пропонує серію визначальних виборів "
        "і спрямовує гравця на одну з кількох відносно незалежних сюжетних ліній. "
        "Забезпечує високу реіграбельність, але вимагає створення окремого контенту для кожної основної гілки."
    ),
    "storylets": (
        "Модульна наративна система (Storylets / Quality-Based Narrative), у якій сюжет складається з дискретних "
        "текстових фрагментів із передумовами доступу та ефектами на змінні стану світу. "
        "Замість жорсткого дерева виборів система динамічно формує список доступних сцен на основі поточного стану гравця."
    ),
    "parser-fiction": (
        "Класична парсерна інтерактивна фікція (Parser-based Interactive Fiction), де гравець взаємодіє зі світом "
        "через введення текстових команд природною мовою, а парсер інтерпретує дієслова й об'єкти. "
        "Опирається на модель світу з локаціями, інвентарем і станами предметів, на відміну від ігор із фіксованим меню виборів."
    ),
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Normalize a narrative pattern identifier by stripping, lowercasing, and replacing spaces/underscores with hyphens."""
    return re.sub(r"[\s_]+", "-", name.strip().lower())


def lookup_narrative_pattern(name: str) -> str:
    """Look up a verified description of an Interactive Fiction narrative pattern.

    Use this tool when the user asks about a specific narrative structure or pattern
    in Interactive Fiction videogames.

    Valid example identifiers:
    - "time-cave"
    - "gauntlet"
    - "branch-and-bottleneck"
    - "loop-and-grow"
    - "sorting-hat"
    - "storylets"
    - "parser-fiction"

    Argument format:
    - name: string identifier of the narrative pattern (e.g. "branch-and-bottleneck").
      Leading/trailing whitespace, uppercase letters, spaces, and underscores are normalized.

    Return format:
    - "<id>: <description>" when the pattern exists.
    - Starts with "NOT_FOUND" when the pattern is not in the knowledge base.
    """
    key = normalize_name(name)
    if key in NARRATIVE_PATTERNS:
        return f"{key}: {NARRATIVE_PATTERNS[key]}"
    return f"{NOT_FOUND}: narrative pattern '{name}' was not found. Available: {list_narrative_patterns()}"


def list_narrative_patterns() -> str:
    """Return a sorted comma-separated list of all known narrative pattern keys."""
    return ", ".join(sorted(NARRATIVE_PATTERNS.keys()))
