#!/bin/bash
# Тестовый скрипт курсовой работы "Музыкальная коллекция"

echo "Тест 1: справка по командам"
music.py --help

echo "Тест 2: поиск треков по исполнителю"
music.py search --artist "Сергей Лазарев" --data tests/data.json

echo "Тест 3: создание плейлиста"
music.py create --name "Тестовый плейлист"

echo "Тест 4: перемешивание плейлиста"
music.py shuffle --data tests/data.json

echo "Тест 5: добавление трека"
music.py add --title "Тестовая песня" --artist "Тест" --duration 180 --data tests/data.json

echo "Тест 6: удаление трека по индексу"
music.py remove --index 1 --data tests/data.json

echo "Тест 7: удаление трека по названию и исполнителю"
music.py remove --title "По полюшку" --artist "Любовь Успенская" --data tests/data.json

echo "Все тесты завершены!"