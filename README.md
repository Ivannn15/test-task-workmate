# Developer performance reports

Скрипт собирает данные из CSV-файлов о выполненных задачах и формирует отчёт об эффективности разработчиков.

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск отчёта

```bash
python main.py --files data/employees1.csv data/employees2.csv --report performance
```

## Добавление новых отчётов

Новые отчёты реализуются как классы, наследующие `Report` из `reports/base.py`, регистрируются в фабрике `reports/factory.py` и автоматически становятся доступны в параметре `--report`.
