# saucedemo-aqa

## Описание
Проект автоматизированного UI-тестирования авторизации сайта https://www.saucedemo.com.

Реализованы автотесты на Python с использованием Selenium и паттерна Page Object.  
Проект полностью готов к локальному запуску и запуску в Docker с формированием Allure-отчётов.

---

## Стек технологий
- Python 3.10
- Selenium WebDriver
- Pytest
- Page Object Model
- Allure
- Docker
- Chromium (headless)

---

## Проверяемые сценарии
1. Успешный логин (`standard_user / secret_sauce`)
2. Логин с неверным паролем
3. Логин заблокированного пользователя (`locked_out_user`)
4. Логин с пустыми полями
5. Логин пользователем `performance_glitch_user` с проверкой успешной загрузки страницы

---

## Запуск локально
```bash
pip install -r requirements.txt
pytest
