# Игры разума (Python)

[![hexlet-check](https://github.com/PanfilovYE/fullstack-python-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/PanfilovYE/fullstack-python-project-49/actions)

Набор из пяти консольных игр для тренировки мозга: проверка на чётность, калькулятор, НОД, пропущенное число в прогрессии и проверка на простое число. Каждая игра задаёт три вопроса, за правильные ответы — поздравление, за ошибку — правильный ответ и предложение попробовать снова.

Учебный проект Хекслета: https://ru.hexlet.io/programs/fullstack-python

## Стек

- Python
- uv
- ruff

## Установка

```bash
git clone https://github.com/PanfilovYE/fullstack-python-project-49.git
cd fullstack-python-project-49
uv sync
```

## Использование

Запуск игр:

```bash
uv run brain-even
uv run brain-calc
uv run brain-gcd
uv run brain-progression
uv run brain-prime
```

Или через Makefile:

```bash
make brain-even
make brain-calc
make brain-gcd
make brain-progression
make brain-prime
```

Линтер:

```bash
make lint
```

## Демонстрация

### brain-even

[![asciicast](https://asciinema.org/a/gSIcj6vmfg02Dmzm.svg)](https://asciinema.org/a/gSIcj6vmfg02Dmzm)

### brain-calc

[![asciicast](https://asciinema.org/a/KydRwldmTc1fqrIZ.svg)](https://asciinema.org/a/KydRwldmTc1fqrIZ)

### brain-gcd

[![asciicast](https://asciinema.org/a/wDx5vkiquwtbwKR8.svg)](https://asciinema.org/a/wDx5vkiquwtbwKR8)

### brain-progression

[![asciicast](https://asciinema.org/a/S4PnY2jP6AC8By8m.svg)](https://asciinema.org/a/S4PnY2jP6AC8By8m)

### brain-prime

[![asciicast](https://asciinema.org/a/3n4BOYib9OGmd1U6.svg)](https://asciinema.org/a/3n4BOYib9OGmd1U6)

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.