# запуск через терминал, командой - python leng.py

import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

duration = 5  # секунды записи
sample_rate = 44100 

max_error = 3
score = 0
errors = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]}

print ("Добро пожаловать в игру!")

print ("Выбери уровень сложности")

level = input(">>>").strip().lower()

while level not in words_by_level:
    print("Уровень не найден")
    print("Попоробуйте еще раз")
    level = input(">>>").strip().lower()

word_list = words_by_level[level]

random.shuffle(word_list)

print(f"\n Уровень сложности {level}")

time.sleep(2)

recognizer = sr.Recognizer()

translator = Translator()

for word in word_list:
    print(f"\n Слово: {word}")
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="ru-RU")
        print("Ты сказал:", text)
        
        translator = Translator()
        translated = translator.translate(text, dest='en')  # здесь 'en' — это английский
        print("🌍 Перевод на английский:", translated.text)

        if recognizer == translated:
            score += 1
            print("Верно")
        else:
            errors += 1
            print('Неверно')
        
        if errors >= max_error:
            print ("Игра окончена!")
            break
     
    except sr.UnknownValueError:
        errors += 1             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")

        if errors >= max_error:
            print ("Игра окончена!")
            break

    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
        break

print(f"\n Game over! {score}")
