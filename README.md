## Добавление отчета
1. Создать файл с нужным отчетом в папке ```reports/``
2. Унаследоваться от класса ```BaseReport```
3. Указать slug и имя колонки отчета
4. Реализовать работу с записями в функции ```calculate```
5. Добавить отчет в словарь ```REPORTS``` в файле ```register.py```

## Pytest Coverage
![](images/coverage.png)

## Примеры запуска
1. ```uv run python3 main.py --files test_files/math.csv test_files/physics.csv test_files/programming.csv --report median-coffee```

![alt text](images/median-coffee.png)

2. ```uv run python3 main.py --files test_files/math.csv test_files/physics.csv test_files/programming.csv --report mode-mood```

![alt text](images/mode-mood.png)

P.S. Вывод на картинках 'pretty' для того, чтобы уместился в скрин, а так изменен на 'grid' как в тестовом