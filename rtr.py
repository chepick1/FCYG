import telebot
import logging
from telebot import types

#создание экземпляра бота
bot = telebot.TeleBot(token='8677955634:AAHXiOz0KZv9jeZZFKSBbug6AaAyJRLcYvk')
#настройки логирования
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
#
#обработчик команды старт
@bot.message_handler(commands=['start'])
def start_command(message):
    try:
    #
    logger.info("получена команда старт от пользователя %s",message.chat.id)

    bot.reply_to(message,"Привет!Чем могу помочь?")
#создание клавиатуры с двумя кнопками в страке
    keybord = types.InlineKeyboardMarkup(row_width=2)
    #создание кнопки с каллбэк данными
    but1 = types.InlineKeyboardButton('кнопка1',callback_date='data1')
    but2 = types.InlineKeyboardButton('кнопка2',callback_date='data2')
    #добавляем кнопки на клавиатуру
    keybord.add(but1,but2)
    #отправляем сообщение с клавиатуры
    bot.send_message(message.chat.id,"выберете опцию",reply_markup=keybord)

@bot.message_handler(commands=['start'])
def start_command(message):
    try:
        #пытаемся отправить приветствие пользавотелю
        bot.send_message(message.chat.id,"добро пожаловать")
    except telebot.apihelper.ApiException as e:
        #
        logger.error("ошибка при получении сообщения:%s,e")
        #обрабатываем исключения если произошла ошибка при взаимодействии
        print(f"ошибка при отправке сообщения:{e}")
        bot.send_message(message.chat.id,"произошла ошибка при отправке сообщения Попробуй позже")
    except Exception as e:
        #Обрабатываем все остальные возможные исключения
        logger.exception("неизвестная ошибка:%s,e")
        print(f"неизвестная ошибка: {e}")
        bot.send_message(message.chat.id,"произошла неизвестная ошибка напиши мне потом")
    else:
        #выполняется если искл не произошло
        logger.info("сообщение отправлено молодец%s",message.chat.id)
        print('сообщение отправлено молодец')
    finally:
        #выполняется в любом случае
        logger.info("завершение обработки команды старт %s",message.chat.id)
        print("завершение обработки комонды старт")

#обработчик келбэк запросов
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    #проверяем кэлбэк данные и отправляем ответ
    if call.data == 'data1':
        bot.send_message(call.message.chat.id,"вы нажали на кнопку1")
    elif call.data == 'data2':
        bot.send_message(call.message.chat.id,"вы нажали на кнопку2")

#обработчик текстовых сообщений
@bot.message_handler(content_types=['text'])
def handle_text(message):
    #проверяем текс сообщений и отправляем ответ
    if message.text =='Кнопка1':
        bot.send_message(message.chat.id,"вы нажали кнопку1")
    elif message.text == 'Кнопка2':
        bot.send_message(message.chat.id,"вы нажали на кнопку2")
#обработчик команды хелп
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message,"Раздел помощи.Информации о боте")
#обработка функции текста который написал пользавотель
@bot.message_handler(content_types=['text'])
def handle_text(message):
    response = f"Вы написали: {message.text}"
    bot.send_message(message.chat.id,response)
#обработка фото
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    with open("recelied_image.png", "wb") as file:
        file.write(downloaded_file)

    bot.reply_to(message,"Изображение получено и сохранено")
#Щбработка отправки фото
@bot.message_handler(commands=['sendphoto'])
def send_photo(message):
    photo = open('path_to_your_image.jpg', 'rb')
    bot.send_photo(message.chat.id,photo)
#Oбработка видео
@bot.message_handler(content_types=['video'])
def handle_video(message):
    file_info = bot.get_file(message.video.file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open("recelied_video.mp4", "wb") as file:
        file.write(downloaded_file)
    bot.reply_to(message,"Видео получено и сохранено")
#отправка видео
@bot.message_handler(content_types=['sendvideo'])
def send_video(message):
    video = open('path_to_your_video.mp4', 'rb')
    bot.send_video(message.chat.id,video)
#обработка документов
@bot.message_handler(content_types=['document'])
def handle_document(message):
    file = bot.get_file(message.document.file_id)
    do_file = bot.download_file(file.file_path)

    with open(message.document.file_name,'wb') as new_file:
        new_file.write(do_file)

    bot.reply_to(message, "документ получен и сохранен")
#отправка видео
@bot.message_handler(commands=['senddocument'])
def send_doc(message):
    document = open('path_to_your_document.pdf')
    bot.send_document(message.chat.id,document)
#запуск бота
bot.polling()