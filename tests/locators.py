"""XPath-локаторы (без ID) для динамического DOM ЯПлакалъ."""

# UC-01: главная страница
XPATH_PAGE_LOGO_OR_HOME = (
    "//a[contains(@href,'yaplakal.com') and "
    "(contains(translate(@title,'ЯПЛАКАЛЪ','яплакалъ'),'яп') or "
    "contains(translate(normalize-space(.),'ЯПЛАКАЛЪ','яплакалъ'),'яп'))]"
)
XPATH_MAIN_HEADINGS = "//h2[.//a or normalize-space(.)!='']"
XPATH_BODY_HAS_CONTENT = "//body"

# UC-02: поиск
XPATH_SEARCH_INPUT = (
    "//input[@type='search' or @type='text']["
    "contains(translate(@placeholder,'НАЙТИ','найти'),'найти') or "
    "contains(translate(@name,'SEARCH','search'),'search') or "
    "contains(translate(@name,'QUERY','query'),'query') or "
    "contains(translate(@aria-label,'НАЙТИ','найти'),'найти') or "
    "ancestor::form[contains(translate(@action,'SEARCH','search'),'search')]"
    "]"
)
XPATH_SEARCH_SUBMIT = (
    "//button[@type='submit' or contains(translate(normalize-space(.),'НАЙТИ','найти'),'найти')] | "
    "//input[@type='submit' and contains(translate(@value,'НАЙТИ','найти'),'найти')]"
)

# UC-03: переход к теме
XPATH_FIRST_NEWS_LINK = (
    "(//h2//a[contains(@href,'/') and string-length(normalize-space(.))>5]"
    " | //article//h2//a"
    " | //h2/following-sibling::a[1]"
    " | //h2/a)[1]"
)

# UC-04: активные темы
XPATH_ACTIVE_TOPICS_HEADER = (
    "//*[self::h4 or self::h3 or self::h2 or self::div or self::span]"
    "[contains(normalize-space(.), 'Активные темы')]"
)
XPATH_ACTIVE_TOPIC_LINKS = (
    "//*[contains(normalize-space(.), 'Активные темы')]"
    "/following::a[contains(@href,'/')][position()<=10]"
)

# UC-05: навигация «Темы»
XPATH_NAV_TOPICS = (
    "//a[contains(normalize-space(.), 'Темы') or contains(@href,'forum') or "
    "contains(@href,'topics')]"
)

# UC-06: форма входа (ссылка)
XPATH_LOGIN_LINK = (
    "//a[contains(translate(normalize-space(.),'ВХОД','вход'),'вход') or "
    "contains(translate(normalize-space(.),'LOGIN','login'),'login') or "
    "contains(@href,'login') or contains(@href,'auth')]"
)

# UC-07: область поиска (везде / темы / комментарии)
XPATH_SEARCH_SCOPE_TOPICS = (
    "//*[self::label or self::span or self::a or self::option]"
    "[contains(normalize-space(.), 'Темы')]"
)
