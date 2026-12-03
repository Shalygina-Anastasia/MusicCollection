#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name='music_collection',
    version='0.0.1',
    packages=find_packages("."),
    scripts=['bin/music.py'],
    url='https://github.com/Shalygina-Anastasia/MusicCollection/',
    license='Apache-2',
    author='Анастасия Шалыгина',
    author_email='shalygina.as@edu.spbstu.ru',
    description='Курсовая работа "Музыкальная коллекция"',
    include_package_data=True,
    package_data={'music_collection': ['data.json']},
    install_requires=[],
)
