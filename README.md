# Sprint_6 — UI-тесты сервиса «Яндекс.Самокат»

Учебный проект на Python, Selenium и pytest. Тесты запускаются в Firefox. Действия со страницами оформлены по Page Object Model, результаты оформляются в Allure.

## Что проверяется

- Восемь вопросов в разделе «Вопросы о важном».
- Оформление заказа с двумя наборами данных через верхнюю и нижнюю кнопки «Заказать».
- Возврат с формы заказа на главную страницу по логотипу Самоката.
- Открытие главной страницы Дзена в новой вкладке по логотипу Яндекса.

При проверке последнего сценария учебный сайт открывал главную страницу Яндекса. По условию ожидается `https://dzen.ru/`, поэтому тест сообщает о несовпадении адресов.

## Установка и запуск

Для запуска нужны Python и Firefox. Для работы с отчётом также нужны Java и Allure.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest .\test -v --tb=short --alluredir=allure_results --clean-alluredir
```

## Отчёт Allure

Готовый отчёт лежит в папке `allure_report`. Открыть его из корня проекта:

```powershell
allure open allure_report
```

Чтобы собрать отчёт заново после прогона тестов:

```powershell
allure generate allure_results --clean -o allure_report
```