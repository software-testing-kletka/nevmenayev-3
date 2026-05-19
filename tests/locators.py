LOGO = (
    "//a[contains(@href,'yaplakal')]"
    " | //a[contains(@class,'logo') or contains(@id,'logo')]"
)

NEWS_HEADINGS = "//h2[.//a[@href]]"

FIRST_POST_LINK = "(//h2//a[@href and string-length(normalize-space(.)) > 3])[1]"

SEARCH_INPUT = (
    "//form[contains(@action,'earch')]//input[@type='text' or @type='search']"
    " | //input[@type='search']"
    " | //input[contains(@name,'earch') or contains(@name,'uery')]"
)

SEARCH_SUBMIT = "//form[contains(@action,'earch')]//*[@type='submit']"

ACTIVE_TOPICS_HEADER = "//*[contains(normalize-space(.), 'Активные темы')]"

ACTIVE_TOPICS_LINKS = (
    "//*[contains(normalize-space(.), 'Активные темы')]"
    "/following::a[starts-with(@href, '/') or contains(@href, 'yaplakal')][position() <= 15]"
)

NAV_TOPICS = (
    "//a[normalize-space(.) = 'Темы' or normalize-space(.) = 'Форум']"
    " | //a[contains(@href, '/forum') or contains(@href, '/topics')]"
)

LOGIN_LINK = (
    "//a[contains(normalize-space(.), 'Вход') or contains(normalize-space(.), 'Войти')]"
    " | //a[contains(@href, 'login') or contains(@href, 'auth')]"
)

SEARCH_SCOPE_TOPICS = (
    "//form//label[contains(., 'Темы')]"
    " | //form//option[contains(., 'Темы')]"
    " | //form//span[contains(., 'Темы')]"
)
