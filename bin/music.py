#!/usr/bin/env python3

"""
Главный скрипт программы "Музыкальная коллекция".
Запуск: music.py <команда> [аргументы]
"""

import argparse
import json

from music_collection import Track, Playlist

def load_data_from_json(filepath):
    """
    Загружает данные из JSON файла

    :param filepath: Путь к JSON файлу
    :return: Словарь с данными
    """
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def create_playlist_from_data(data):
    """
    Создаёт плейлист из данных JSON

    :param data: Словарь с данными плейлиста
    :return: Объект Playlist
    """
    playlist = Playlist(data.get('name', 'Новый плейлист'))
    for track_data in data.get('tracks', []):
        track = Track(
            title = track_data['title'],
            artist = track_data['artist'],
            duration = track_data['duration']
        )
        playlist.add_track(track)
    return playlist

def cmd_add_track(cli_args):
    """
    Обработчик команды add: добавляет новый трек в плейлист из data.json

    :param cli_args: Аргументы командной строки (title, artist, duration, data)
    :return: Ничего не возвращает, выводит результат в консоль
    """
    try:
        data = load_data_from_json(cli_args.data)
        playlist = create_playlist_from_data(data)
        new_track = Track(cli_args.title, cli_args.artist, cli_args.duration)
        playlist.add_track(new_track)

        print(f"Трек '{cli_args.title}' исполнителя '{cli_args.artist}' успешно добавлен в плейлист '{playlist.name}'!")
        print(f"Всего треков в плейлисте: {playlist.get_track_count()}")
    except Exception as e:
        print(f"Ошибка! {e}")

def cmd_create_playlist(cli_args):
    """
    Обработчик команды create: создаёт новый пустой плейлист

    :param cli_args: Аргументы командной строки (name)
    :return: Ничего не возвращает, выводит результат в консоль
    """
    try:
        playlist = Playlist(cli_args.name)
        print(f"Плейлист '{playlist.name}' успешно создан!!")
    except Exception as e:
        print(f"Ошибка! {e}")

def cmd_search(cli_args):
    """
    Обработчик команды search: ищет треки по имени исполнителя в data.json

    :param cli_args: Аргументы командной строки (artist, data)
    :return: Ничего не возвращает, выводит найденные треки в консоль
    """
    try:
        data = load_data_from_json(cli_args.data)
        playlist = create_playlist_from_data(data)
        found_tracks = playlist.search_by_artist(cli_args.artist)

        if found_tracks:
            print(f"Найдено треков исполнителя '{cli_args.artist}': {len(found_tracks)}")
            for i, track in enumerate(found_tracks, 1):
                print(f"  {i}. {track}")
        else:
            print(f"Треки исполнителя '{cli_args.artist}' не найдены")
    except Exception as e:
        print(f"Ошибка! {e}")

def cmd_shuffle(cli_args):
    """
    Обработчик команды shuffle: перемешивает треки в плейлисте из data.json

    :param cli_args: Аргументы командной строки (data)
    :return: Ничего не возвращает, выводит перемешанный плейлист в консоль
    """
    try:
        data = load_data_from_json(cli_args.data)
        playlist = create_playlist_from_data(data)
        playlist.shuffle()
        print(f"Плейлист '{playlist.name}' перемешан!")
        print("Текущий порядок треков:")
        for i, track in enumerate(playlist.tracks, 1):
            print(f"  {i}. {track}")
    except Exception as e:
        print(f"Ошибка: {e}")

def cmd_remove(cli_args):
    """
    Обработчик команды remove: удаляет трек из плейлиста по индексу или по названию/исполнителю

    :param cli_args: Аргументы командной строки (index или title+artist, data)
    :return: Ничего не возвращает, выводит результат удаления в консоль
    """
    try:
        data = load_data_from_json(cli_args.data)
        playlist = create_playlist_from_data(data)
        if cli_args.index:
            if playlist.remove_track_by_index(cli_args.index):
                print(f"Трек под номером {cli_args.index} удалён из списка!")
            else:
                print(f"Трек под номером {cli_args.index} не найден!")
        elif cli_args.title and cli_args.artist:
            track_to_remove = None
            for track in playlist.tracks:
                if track.title == cli_args.title and track.artist.lower() == cli_args.artist.lower():
                    track_to_remove = track
                    break

            if track_to_remove is not None and playlist.remove_track(track_to_remove):
                print(f"Трек '{cli_args.title}' исполнителя '{cli_args.artist}' удалён.")
            else:
                print(f"Трек '{cli_args.title}' исполнителя '{cli_args.artist}' не найден в плейлисте.")
        else:
            print("Укажите либо --index, либо --title и --artist.")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog = 'music.py',
        description= 'Программа для управления музыкальной коллекцией и плейлистами',
        epilog = 'Спасибо за использование!'
    )
    subparsers = parser.add_subparsers(dest='command', help="Доступные команды")
    parser_add = subparsers.add_parser("add", help ="Добавить трек в плейлист")
    parser_add.add_argument(
        "--title",
        type= str,
        required= True,
        help = 'Название трека'
    )
    parser_add.add_argument(
        "--artist",
        type= str,
        required= True,
        help = 'Имя исполнителя'
    )
    parser_add.add_argument(
        "--duration",
        type= int,
        required= True,
        help = 'Длительность трека в секундах'
    )
    parser_add.add_argument(
        "--data",
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )
    parser_create = subparsers.add_parser("create", help ='Создать новый плейлист')
    parser_create.add_argument(
        "--name",
        type= str,
        required= True,
        help = 'Название плейлиста'
    )
    parser_search = subparsers.add_parser('search', help = 'Поиск треков по исполнителю')
    parser_search.add_argument(
        '--artist',
        type= str,
        required= True,
        help = 'Имя исполнителя для поиска'
    )
    parser_search.add_argument(
        '--data',
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )
    parser_shuffle = subparsers.add_parser("shuffle", help = "Перемешать плейлист")
    parser_shuffle.add_argument(
        "--data",
        type= str,
        required= True,
        help = "Путь к файлу data.json"
    )
    parser_remove = subparsers.add_parser("remove", help = 'Удалить трек из плейлиста')
    parser_remove.add_argument(
        '--index',
        type= int,
        help = "Индекс трека для удаления (начинается с 1)"
    )
    parser_remove.add_argument(
        '--title',
        type= str,
        help = 'Название трека для удаления'
    )
    parser_remove.add_argument(
        '--artist',
        type= str,
        help = 'Имя исполнителя трека для удаления'
    )
    parser_remove.add_argument(
        "--data",
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )

    args = parser.parse_args()

    if args.command == "add":
        cmd_add_track(args)
    elif args.command == "create":
        cmd_create_playlist(args)
    elif args.command == "search":
        cmd_search(args)
    elif args.command == "shuffle":
        cmd_shuffle(args)
    elif args.command == "remove":
        cmd_remove(args)
    else:
        parser.print_help()

