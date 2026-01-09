# Spy Cat Agency API

Це тестовий проєкт для управління шпигунськими котами, їх місіями та цілями.

## Технології

- Python 3.11+
- FastAPI
- SQLAlchemy (SQLite)
- Pydantic
- Requests (для перевірки породи котів через TheCatAPI)

## Як запустити

1. Клонувати репозиторій:

git clone <repo_url>
cd spy_cat_agency

2. Створити та активувати віртуальне середовище:
   python -m venv venv
   source venv/bin/activate # Linux/Mac
   venv\Scripts\activate # Windows

3. Встановити залежності:
   pip install -r requirements.txt

4. Запустити сервер:

uvicorn main:app --reload

### Основні файли

main.py – точка запуску FastAPI

models.py – SQLAlchemy моделі

schemas.py – Pydantic схеми

database.py – підключення до SQLite

utils.py – допоміжні функції

Отже ми створили:
1️⃣ Схема котів, місій та цілей
Cat: Whiskers (cat_id = 1)
├─ Mission 1 (mission_id = 1, completed: false)
│ ├─ Target 1: Steal Secret Plans (France, completed: false)
│ └─ Target 2: Monitor CEO (Germany, completed: false)
├─ Mission 2 (mission_id = 2, completed: false)
│ ├─ Target 3: Steal Secret Plans (France, completed: false)
│ └─ Target 4: Monitor CEO (Germany, completed: false)
└─ Mission 3 (mission_id = 3, completed: false)
├─ Target 5: Steal Secret Plans (France, completed: false)
└─ Target 6: Monitor CEO (Germany, completed: false)

Cat: Shadow (cat_id = 2)
└─ Mission 4 (mission_id = 4, completed: false)
├─ Target 7: Spy on Warehouse (Italy, completed: false)
└─ Target 8: Secure the Documents (Germany, completed: false)

Cat: Mittens (cat_id = 3)
└─ Mission 5 (mission_id = 5, completed: false)
├─ Target 9: Monitor Bank (Spain, completed: false)
└─ Target 10: Retrieve Documents (Portugal, completed: false)

### Поточний стан місій і котів

Кіт 1 (cat_id = 1)
Mission ID Completed Targets
1 false Target 1 ✅ completed, Target 2 ❌ false
2 false Target 3 ❌ false, Target 4 ❌ false
3 false Target 5 ❌ false, Target 6 ❌ false
6 false Target 11 ❌ false, Target 12 ❌ false
7 false Target 13 ✅ completed, Target 14 ❌ false
Кіт 2 (cat_id = 2)
Mission ID Completed Targets
4 false Target 7 ❌ false, Target 8 ❌ false
Кіт 3 (cat_id = 3)
Mission ID Completed Targets
5 false Target 9 ❌ false, Target 10 ✅ completed

🔹 Що було зроблено під час тестування

Створено котів (Spy Cats)

Cat 1, Cat 2, Cat 3

Створено місії з цільовими завданнями

Місії 1–7

Для кожної місії 2–3 targets

Перевірено PATCH targets

Змінювала notes і completed для невиконаних цілей

Спроби змінити notes у completed = true → блоковано ✅

Перевірено PATCH assign

Спроби переназначити місію іншому коту

DELETE місії

Створено тестову місію без кота → DELETE пройшов успішно ✅
