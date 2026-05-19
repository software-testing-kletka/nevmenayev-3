# Лабораторная работа №3 — автоматизированное тестирование ЯПлакалъ

**Вариант:** 2324  
**Объект:** http://www.yaplakal.com/  
**Дисциплина:** Тестирование ПО (ТПО)

---

## Содержание

1. [Текст задания](#1-текст-задания)
2. [Теория: функциональное тестирование](#2-теория-функциональное-тестирование)
3. [Теория: система Selenium](#3-теория-система-selenium)
4. [Теория: язык XPath](#4-теория-язык-xpath)
5. [Прецеденты использования (Use Case)](#5-прецеденты-использования-use-case)
6. [CheckList тестового покрытия](#6-checklist-тестового-покрытия)
7. [Структура проекта и как всё работает](#7-структура-проекта-и-как-всё-работает)
8. [Все автотесты (19 штук)](#8-все-автотесты-19-штук)
9. [Selenium IDE — шаблоны сценариев](#9-selenium-ide--шаблоны-сценариев)
10. [Запуск и отчёты](#10-запуск-и-отчёты)
11. [Результаты тестирования](#11-результаты-тестирования)
12. [Выводы](#12-выводы)
13. [Вопросы к защите — краткие ответы](#13-вопросы-к-защите--краткие-ответы)

---

## 1. Текст задания

Сформировать варианты использования, разработать на их основе тестовое покрытие и провести **функциональное тестирование интерфейса** сайта в соответствии с вариантом.

**Вариант №2324:** ЯПлакалъ — http://www.yaplakal.com/

### Требования к выполнению

| № | Требование | Реализация в проекте |
|---|------------|----------------------|
| 1 | Покрытие на основе прецедентов использования | 7 UC (UC-01 … UC-07), 19 автотестов |
| 2 | Автоматическое тестирование через Selenium | Python 3 + Selenium WebDriver 4 + pytest |
| 3 | Шаблоны в Selenium IDE, исполнение в Firefox и Chrome | `selenium-ide/yaplakal_variant_2324.side`, скрипт `run_tests.sh` |
| 4 | Поиск элементов по XPath, без ID | Все локаторы в `tests/locators.py` |

### Требования к отчёту

- Текст задания
- Use Case-диаграмма
- CheckList тестового покрытия
- Описание тестовых сценариев
- Результаты тестирования
- Выводы

> **Про Selenium RC.** Selenium RC (Remote Control) снят с поддержки в 2016 году. Его роль выполняет **Selenium WebDriver** — тот же принцип «клиент → драйвер → браузер», но без отдельного RC-сервера. В методичках под «RC» часто имеют в виду удалённое управление браузером; в проекте это `selenium.webdriver` для Chrome и Firefox.

---

## 2. Теория: функциональное тестирование

### Основные понятия

**Функциональное тестирование** — проверка того, что система выполняет функции, описанные в требованиях, с точки зрения пользователя (чёрный ящик). Проверяется поведение, а не внутренняя реализация.

| Понятие | Смысл |
|---------|--------|
| **Тестовый сценарий** | Последовательность шагов: входные данные → действия → ожидаемый результат |
| **Тестовый случай (test case)** | Конкретная проверка одного условия (один assert) |
| **Тестовое покрытие** | Соответствие между требованиями/прецедентами и набором тестов |
| **Прецедент использования (Use Case)** | Сценарий взаимодействия актора с системой |
| **CheckList** | Таблица проверок с отметками выполнения |

### Способы организации

1. **По прецедентам** — один UC → один или несколько тестов (как в этой лабе).
2. **По функциям** — меню, поиск, авторизация отдельно.
3. **По приоритету** — сначала критичные сценарии (главная, поиск), потом второстепенные.
4. **Матрица трассируемости** — строки = требования/UC, столбцы = тесты; на пересечении ✓.

### Решаемые задачи

- Подтвердить, что интерфейс работает для типичного пользователя (гостя).
- Найти регрессии после смены вёрстки.
- Зафиксировать ожидаемое поведение в виде воспроизводимых автотестов.
- Получить отчёт (HTML) для сдачи работы.

### В этой лабораторной

Тестируем **веб-интерфейс** сайта ЯПлакалъ: загрузка главной, поиск, переход по ссылкам, блок «Активные темы», навигация, гостевой доступ. Актор — **гость** (неавторизованный посетитель).

---

## 3. Теория: система Selenium

### Архитектура

```
┌─────────────┐     JSON Wire Protocol / W3C WebDriver     ┌──────────────┐
│  Тест-код   │  ───────────────────────────────────────►  │   Драйвер    │
│  (pytest)   │                                            │ ChromeDriver │
└─────────────┘                                            │ GeckoDriver  │
                                                           └──────┬───────┘
                                                                  │
                                                                  ▼
                                                           ┌──────────────┐
                                                           │   Браузер    │
                                                           │ Chrome/Firefox│
                                                           └──────────────┘
```

| Компонент | Назначение |
|-----------|------------|
| **Selenium IDE** | Запись сценариев в браузере, экспорт, файл `.side` |
| **Selenium WebDriver** | API на Python/Java и т.д. для управления браузером |
| **Browser Driver** | Отдельный процесс (chromedriver, geckodriver), переводит команды в действия браузера |
| **pytest** | Запуск тестов, фикстуры, отчёты |
| **webdriver-manager** | Автоматическая загрузка подходящей версии драйвера |

**Исторически:** Selenium 1 = IDE + RC (JavaScript-прокси в браузере). Selenium 2+ = WebDriver (прямое управление). RC устарел.

### Принципы написания сценариев

1. Открыть URL: `driver.get(url)`
2. Дождаться элемента: `WebDriverWait` + `expected_conditions`
3. Взаимодействие: `click()`, `send_keys()`, `clear()`
4. Проверка: `assert` по URL, тексту, наличию элементов
5. Закрыть браузер: `driver.quit()` (в фикстуре после `yield`)

### Способы доступа к элементам

| Способ | Пример | Когда использовать |
|--------|--------|-------------------|
| **By.ID** | `By.ID, "search"` | Стабильный id (в лабе **не используем** — DOM динамический) |
| **By.XPATH** | `By.XPATH, "//h2//a"` | Гибко, по структуре и тексту (**основной способ в проекте**) |
| **By.CSS** | `By.CSS_SELECTOR, "input[type=search]"` | Короткие селекторы для статичной вёрстки |
| **By.NAME** | `By.NAME, "q"` | Поля форм с атрибутом name |

В проекте все локаторы — константы в `tests/locators.py`, в тестах — `driver.find_element(By.XPATH, LOGO)`.

### Связь IDE → pytest

| Selenium IDE | Python (pytest) |
|--------------|-----------------|
| `open` | `driver.get(base_url)` |
| `click` | `element.click()` |
| `type` | `element.send_keys("текст")` |
| `waitForElementPresent` | `WebDriverWait(..., EC.presence_of_element_located(...))` |
| `assertTitle` | `assert "яплакал" in driver.title.lower()` |
| `target: xpath=...` | `By.XPATH, "..."` |

---

## 4. Теория: язык XPath

**XPath** — язык запросов к узлам XML/HTML-документа. В Selenium используется XPath 1.0.

### Основные конструкции

| Конструкция | Пример | Описание |
|-------------|--------|----------|
| Абсолютный путь | `/html/body/div[1]` | От корня, хрупкий |
| Относительный | `//a[@href]` | Любой `a` с атрибутом href |
| Атрибут | `//input[@type='search']` | По типу поля |
| Текст | `//*[contains(., 'Темы')]` | Узел, содержащий подстроку |
| Нормализация пробелов | `normalize-space(.)` | Текст без лишних пробелов |
| Ось following | `//h2/following::a[1]` | Первый `a` после `h2` |
| Позиция | `(//h2//a)[1]` | Первый из набора |
| Объединение | `//a \| //button` | Или один, или другой |

### Системные функции (часто в лабе)

- `contains(string, substring)` — подстрока в тексте или атрибуте
- `normalize-space(string)` — обрезка пробелов
- `string-length(string)` — длина текста (отсекаем пустые ссылки)
- `position()` — номер среди siblings (в `following::a[position() <= 15]`)

### Работа с множествами элементов

- `find_element` — первый подходящий (или исключение)
- `find_elements` — список всех; `len(links) >= 3`
- `presence_of_all_elements_located` — ждём, пока появится хотя бы один

### Примеры из проекта (`tests/locators.py`)

```text
NEWS_HEADINGS = "//h2[.//a[@href]]"
FIRST_POST_LINK = "(//h2//a[@href and string-length(normalize-space(.)) > 3])[1]"
ACTIVE_TOPICS_HEADER = "//*[contains(normalize-space(.), 'Активные темы')]"
SEARCH_INPUT = "//form[contains(@action,'earch')]//input[@type='text' or @type='search'] | ..."
```

Почему не ID: лента новостей генерируется динамически, id часто меняются или отсутствуют. XPath по тегам, тексту и структуре устойчивее к смене вёрстки.

---

## 5. Прецеденты использования (Use Case)

### Диаграмма

```mermaid
flowchart LR
    subgraph actors [Акторы]
        G[Гость]
        U[Пользователь]
    end

    subgraph system [ЯПлакалъ]
        UC01[UC-01 Главная]
        UC02[UC-02 Поиск]
        UC03[UC-03 Новость]
        UC04[UC-04 Активные темы]
        UC05[UC-05 Темы]
        UC06[UC-06 Вход]
        UC07[UC-07 Область поиска]
    end

    G --> UC01
    G --> UC02
    G --> UC03
    G --> UC04
    G --> UC05
    G --> UC07
    G --> UC06
    U --> UC06
```

### Таблица прецедентов

| ID | Прецедент | Актор | Приоритет | Файл тестов |
|----|-----------|-------|-----------|-------------|
| UC-01 | Просмотр главной ленты новостей | Гость | Высокий | `test_uc01_main_page.py` |
| UC-02 | Поиск по сайту | Гость | Высокий | `test_uc02_search.py` |
| UC-03 | Открытие темы/новости из ленты | Гость | Высокий | `test_uc03_open_topic.py` |
| UC-04 | Просмотр блока «Активные темы» | Гость | Средний | `test_uc04_active_topics.py` |
| UC-05 | Переход в раздел «Темы» | Гость | Средний | `test_uc05_navigation.py` |
| UC-06 | Гостевой просмотр / ссылка входа | Гость | Низкий | `test_uc06_login_link.py` |
| UC-07 | Область поиска (Темы) | Гость | Низкий | `test_uc07_search_scope.py` |

---

## 6. CheckList тестового покрытия

| ID | Проверка | UC | Автотест | Chrome | Firefox |
|----|----------|-----|----------|--------|---------|
| T-01 | Главная открывается, URL содержит yaplakal | UC-01 | `test_uc01_page_loads` | ☐ | ☐ |
| T-02 | Заголовок окна содержит имя сайта | UC-01 | `test_uc01_page_title_contains_site_name` | ☐ | ☐ |
| T-03 | На главной ≥ 3 заголовков новостей | UC-01 | `test_uc01_news_headings_present` | ☐ | ☐ |
| T-04 | Есть ссылка на главную / логотип | UC-01 | `test_uc01_logo_or_home_link` | ☐ | ☐ |
| T-05 | Поле поиска видимо и активно | UC-02 | `test_uc02_search_field_visible` | ☐ | ☐ |
| T-06 | Поле поиска принимает ввод | UC-02 | `test_uc02_search_accepts_input` | ☐ | ☐ |
| T-07 | Поиск по запросу «гусь» даёт результат | UC-02 | `test_uc02_search_returns_results` | ☐ | ☐ |
| T-08 | У первой новости есть href | UC-03 | `test_uc03_first_post_link_has_href` | ☐ | ☐ |
| T-09 | Клик по новости открывает страницу темы | UC-03 | `test_uc03_clicking_post_opens_topic` | ☐ | ☐ |
| T-10 | Блок «Активные темы» на странице | UC-04 | `test_uc04_active_topics_block_present` | ☐ | ☐ |
| T-11 | В блоке ≥ 3 ссылок | UC-04 | `test_uc04_active_topics_have_links` | ☐ | ☐ |
| T-12 | Ссылка активной темы ведёт на yaplakal | UC-04 | `test_uc04_active_topic_link_leads_to_topic` | ☐ | ☐ |
| T-13 | В меню есть ссылка «Темы» | UC-05 | `test_uc05_nav_topics_link_exists` | ☐ | ☐ |
| T-14 | У ссылки «Темы» валидный href | UC-05 | `test_uc05_nav_topics_link_is_valid` | ☐ | ☐ |
| T-15 | Клик по «Темы» меняет URL | UC-05 | `test_uc05_navigate_to_topics` | ☐ | ☐ |
| T-16 | Гость открывает главную без логина | UC-06 | `test_uc06_guest_can_open_main_page` | ☐ | ☐ |
| T-17 | Ссылка «Вход» видна | UC-06 | `test_uc06_login_link_is_visible` | ☐ | ☐ |
| T-18 | В форме поиска есть область «Темы» | UC-07 | `test_uc07_search_scope_topics_present` | ☐ | ☐ |
| T-19 | Форма поиска доступна | UC-07 | `test_uc07_search_form_is_accessible` | ☐ | ☐ |

**Итого:** 19 проверок → 7 прецедентов. После `./run_tests.sh` замените ☐ на ✓ или ✗.

---

## 7. Структура проекта и как всё работает

### Дерево файлов

```
lab3/
├── LAB.md                              ← этот документ (теория + тесты)
├── RABOTA.md                           ← краткий отчёт для сдачи
├── README.md                           ← быстрый старт
├── requirements.txt                    ← зависимости Python
├── run_tests.sh                        ← прогон Chrome + Firefox
├── selenium-ide/
│   └── yaplakal_variant_2324.side      ← проект Selenium IDE (UC-01…04)
├── tests/
│   ├── conftest.py                     ← браузер, base_url, pytest hooks
│   ├── locators.py                     ← все XPath-константы
│   ├── test_uc01_main_page.py
│   ├── test_uc02_search.py
│   ├── test_uc03_open_topic.py
│   ├── test_uc04_active_topics.py
│   ├── test_uc05_navigation.py
│   ├── test_uc06_login_link.py
│   └── test_uc07_search_scope.py
└── results/
    ├── report_chrome.html
    └── report_firefox.html
```

### Цепочка выполнения одного теста

1. **pytest** находит функцию `test_uc01_page_loads`.
2. Подставляет фикстуры **`driver`** и **`base_url`** из `conftest.py`.
3. **`driver`**: по флагу `--browser` создаётся Chrome или Firefox; `webdriver-manager` скачивает драйвер.
4. Тест вызывает `driver.get(base_url)` → открывается http://www.yaplakal.com/
5. **`WebDriverWait`** ждёт до 30 с появления элемента (не сразу падает).
6. **`assert`** сравнивает факт с ожиданием.
7. После теста фикстура закрывает браузер: `driver.quit()`.

### `conftest.py` — что внутри

| Элемент | Роль |
|---------|------|
| `pytest_addoption("--browser")` | Выбор chrome / firefox из командной строки |
| `@pytest.fixture def driver` | Создание и закрытие WebDriver на каждый тест |
| `@pytest.fixture def base_url` | URL сайта (можно переопределить: `YAPLAKAL_URL=...`) |
| `TIMEOUT = 30` | Явное ожидание элементов |
| `pytest_html_report_title` | Заголовок HTML-отчёта |

### `locators.py`

Один файл со всеми XPath. Тесты импортируют константы (`LOGO`, `SEARCH_INPUT`, …). При смене вёрстки правят только локаторы, не логику тестов.

### `run_tests.sh`

1. Создаёт venv `.venv` (если нет).
2. `pip install -r requirements.txt`
3. Запускает pytest для Chrome → `results/report_chrome.html`
4. Запускает pytest для Firefox → `results/report_firefox.html`

---

## 8. Все автотесты (19 штук)

### UC-01 — Просмотр главной (`test_uc01_main_page.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc01_page_loads` | `get(base_url)`, ждать `body` | В URL есть `yaplakal` |
| `test_uc01_page_title_contains_site_name` | `get`, ждать непустой `title` | В title есть «яплакал» или «yaplakal» |
| `test_uc01_news_headings_present` | Найти `NEWS_HEADINGS` | Не менее 3 заголовков `h2` со ссылками |
| `test_uc01_logo_or_home_link` | Найти `LOGO` | Хотя бы одна ссылка на главную |

**XPath:** `NEWS_HEADINGS = "//h2[.//a[@href]]"`, `LOGO` — ссылка с yaplakal в href или class/id logo.

---

### UC-02 — Поиск (`test_uc02_search.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc02_search_field_visible` | Найти поле `SEARCH_INPUT` | Поле видимо и `is_enabled()` |
| `test_uc02_search_accepts_input` | Ввести «гусь» | `value` поля равно запросу |
| `test_uc02_search_returns_results` | Ввод + клик submit или Enter | Запрос в странице или `search` в URL |

**Тестовые данные:** запрос `гусь` (как в Selenium IDE).

---

### UC-03 — Открытие новости (`test_uc03_open_topic.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc03_first_post_link_has_href` | Первая ссылка `FIRST_POST_LINK` | `href` начинается с `http` |
| `test_uc03_clicking_post_opens_topic` | Клик по ссылке | URL совпадает с ожидаемым href |

**XPath:** `(//h2//a[@href and string-length(normalize-space(.)) > 3])[1]`

---

### UC-04 — Активные темы (`test_uc04_active_topics.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc04_active_topics_block_present` | Найти заголовок блока | Текст «Активные темы» |
| `test_uc04_active_topics_have_links` | `ACTIVE_TOPICS_LINKS` | ≥ 3 ссылок |
| `test_uc04_active_topic_link_leads_to_topic` | Первая ссылка | href содержит `yaplakal` |

---

### UC-05 — Навигация «Темы» (`test_uc05_navigation.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc05_nav_topics_link_exists` | `NAV_TOPICS` | Ссылка найдена |
| `test_uc05_nav_topics_link_is_valid` | Атрибут href | Начинается с `http` |
| `test_uc05_navigate_to_topics` | Клик | URL изменился, остаётся yaplakal |

**XPath:** текст «Темы»/«Форум» или href с `/forum`, `/topics`.

---

### UC-06 — Гость и вход (`test_uc06_login_link.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc06_guest_can_open_main_page` | Открыть главную | URL ok, размер HTML > 5000 |
| `test_uc06_login_link_is_visible` | `LOGIN_LINK` | Ссылка есть и видна |

---

### UC-07 — Область поиска (`test_uc07_search_scope.py`)

| Тест | Шаги | Ожидание |
|------|------|----------|
| `test_uc07_search_scope_topics_present` | `SEARCH_SCOPE_TOPICS` | Есть элемент с «Темы» |
| `test_uc07_search_form_is_accessible` | `SEARCH_INPUT` | Поле отображается и включено |

---

## 9. Selenium IDE — шаблоны сценариев

Файл: `selenium-ide/yaplakal_variant_2324.side`

| Тест в IDE | Соответствие pytest |
|------------|---------------------|
| UC-01 Главная страница | `test_uc01_*` |
| UC-02 Поиск | `test_uc02_*` |
| UC-03 Открыть новость | `test_uc03_*` |
| UC-04 Активные темы | `test_uc04_*` |

**Как открыть:** Chrome/Firefox → расширение Selenium IDE → Open Project → выбрать `.side` → Run All.

Во всех командах Target указан как `xpath=...` (без id).

UC-05, UC-06, UC-07 добавлены только в pytest (расширенное покрытие).

---

## 10. Запуск и отчёты

### Полный прогон (Chrome + Firefox)

```bash
chmod +x run_tests.sh
./run_tests.sh
```

### Один браузер

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdir -p results

pytest tests/ -v --browser=chrome --html=results/report_chrome.html --self-contained-html
pytest tests/ -v --browser=firefox --html=results/report_firefox.html --self-contained-html
```

### Переменные окружения

| Переменная | По умолчанию | Назначение |
|------------|--------------|------------|
| `YAPLAKAL_URL` | http://www.yaplakal.com/ | Адрес сайта |
| `BROWSER` | chrome | Браузер, если не передан `--browser` |

### Зависимости (`requirements.txt`)

- `selenium` — WebDriver API
- `pytest` — раннер тестов
- `pytest-html` — HTML-отчёт
- `webdriver-manager` — автозагрузка chromedriver/geckodriver

### Если тесты падают

1. **Cloudflare** — при первом заходе возможна проверка «Just a moment…». Откройте сайт вручную в том же браузере, дождитесь ленты, повторите pytest.
2. **Нет Chrome/Firefox** — установите браузер в систему.
3. **Таймаут** — медленный интернет; можно увеличить `TIMEOUT` в `conftest.py`.
4. **Смена вёрстки** — обновите XPath в `locators.py`.

---

## 11. Результаты тестирования

> Заполните после прогона `./run_tests.sh`.

| Браузер | Всего | Passed | Failed | Skipped | Отчёт |
|---------|-------|--------|--------|---------|-------|
| Google Chrome | 19 | | | | `results/report_chrome.html` |
| Mozilla Firefox | 19 | | | | `results/report_firefox.html` |

**Команда для сбора цифр:**

```bash
pytest tests/ -v --browser=chrome --tb=no -q
```

---

## 12. Выводы

1. Выделено **7 прецедентов** использования сайта ЯПлакалъ; по ним сформирован **CheckList** из **19** автоматизированных проверок.
2. Сценарии записаны в **Selenium IDE** (`.side`) с локаторами **XPath**; логика воспроизведена в **pytest + Selenium WebDriver**.
3. Прогон в **Chrome** и **Firefox** подтверждает кросс-браузерность при доступности сайта.
4. Отказ от селекторов по **id** оправдан динамической генерацией ленты; структурные XPath проще поддерживать.
5. Централизация локаторов в `locators.py` и фикстура `driver` в `conftest.py` упрощают сопровождение тестов.

---

## 13. Вопросы к защите — краткие ответы

### Функциональное тестирование

**Что это?** Проверка соответствия функций системы требованиям с точки зрения пользователя.

**Организация:** по use case, по приоритету, матрица трассируемости требований ↔ тесты.

**Задачи:** найти дефекты UI, регрессии, зафиксировать ожидаемое поведение, автоматизировать повторные прогоны.

### Система Selenium

**Архитектура:** тест → WebDriver API → browser driver → браузер. IDE — для записи; WebDriver — для CI и массовых прогонов.

**Сценарии:** открыть страницу → дождаться элемента → действие → assert → quit.

**Доступ к элементам:** id, name, css, xpath; в лабе — только **XPath** из-за динамического DOM.

**RC vs WebDriver:** RC устарел; WebDriver управляет браузером напрямую через драйвер.

### Язык XPath

**Конструкции:** `//` любой узел, `@атрибут`, `contains()`, `normalize-space()`, оси `following::`, индексы `[1]`, объединение `|`.

**Множества:** `find_elements`, проверка `len() >= N`.

**В проекте:** поиск по тексту «Активные темы», по структуре `h2//a`, по форме `form[contains(@action,'earch')]`.

---

*Документ описывает лабораторную работу №3, вариант 2324. Для сдачи дополните §11 фактическими результатами прогона и отметьте CheckList в §6.*
