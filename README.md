## Добавление отчета
1. Если нужны еще колонки, то расширить класс 'CountryData'
2. Если расширен класс 'CountryData', то добавить добавленные поля в функцию 'process_file'
3. Добавить новую функцию в словарь 'OPS'

## Примеры запуска
1. ```uv run python3 main.py --files test_files/economic1.csv test_files/economic2.csv --report average-gdp```

![alt text](images/image1.png)

2. ```uv run python3 main.py --files test_files/economic1.csv --report average-gdp```

![alt text](images/image2.png)

3. ```uv run python3 main.py --files test_files/economic1.csv test_files/economic2.csv --report sum-unemployment```

![alt text](images/image3.png)