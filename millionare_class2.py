import random

def add_a_question():
    user_question = input('Введите свой вопрос: ').capitalize()
    user_right_variant = input('Введите правильный ответ: ').title()
    user_wrong_variants = input('Введите неправильные 3 ответы: ').title()
    try:
        with open('questions.txt', 'a', encoding='utf-8') as add_question:
            all_question = user_question + '?' + user_right_variant + ',' + ','.join(user_wrong_variants.split())
            add_question.write(all_question + '\n')
            print('Вопрос добавлен!')
            first_question()
    except FileNotFoundError:
        print('Файла вопросов не существует!')
        exit()

def first_question():
    try:
        print('Вы хотите играть(1) или добавить вопрос(2)? ')
        user_first_question = input('Введите ответ по номеру: ')
        if int(user_first_question) == 1:
            pass
        elif int(user_first_question) == 2:
            add_a_question()
    except ValueError:
        print('Неправильный ввод!')
        exit()

class User:
    def __init__(self, name):
        self.name = name
        self.count = 0

class Question:
    def __init__(self, q, a):
        self.question = q
        self.answers = a
        self.right = self.answers[0]
    
def open_user():
    try: 
        with open('Документы/pro_users.txt', 'r', encoding='utf-8') as f:
            reader = f.read()
            return reader
    except FileNotFoundError:
        print('Файла юзеров не существует!')
        exit()

file = open_user()

def writer(name):
    try: 
        with open('Документы/pro_users.txt', 'a', encoding='utf-8') as f:
            f.write(f'\n{name.name}: {name.count}')
    except FileNotFoundError:
        print('Файла юзеров не существует!')
        exit()

def filter_name(name):
    try:
        f = file.split('\n')
        for user in f:
            n,count = user.split(':')
            if name.name == n:
                print('Это имя уже занято. Хотите оставить его (д/н)?')
                user_ans = input('Введите: ').lower().strip()
                if user_ans == 'д':
                    writer(name)
                    return
                elif user_ans == 'н':
                    exit()
                else:
                    print('Неправильный ввод!')
                    exit()
        writer(name)
    except ValueError:
        print('Файл поврежден!')
        exit()

def open_txt():
    try: 
        with open('Документы/questions.txt', 'r', encoding='utf-8') as f:
            read = f.read()
            return read
    except FileNotFoundError:
        print('Файла вопросов не существует!')
        exit()

file_txt = open_txt()

def filter_question():
    all_questions = []
    for row in file_txt.split('\n'):
        q, a = row.split('?')
        answers = a.split(',')
        questions = Question(q, answers)
        all_questions.append(questions)
    random.shuffle(all_questions)
    return all_questions[:25]

def first_help(obj1, obj2):
    random.shuffle(obj1.answers)
    for v, ans in enumerate(obj1.answers, 1):
        pr = random.randint(10, 70)
        print(f'{v}){ans} - {pr}%')
    user_help = input('Введите вариант по номеру: ')
    if obj1.answers[int(user_help) - 1] == obj1.right:
        print('Твой ответ верный!')
        obj2.count += 1
    else:
        print(f'Ответ неправильный. Правильный ответ {obj1.right}.')

def second_help(obj1, obj2):
    friend_help = random.choice(obj1.answers)
    print(f'Друг думает, что правильный ответ: {friend_help}')
    user_answer = input('Введите ответ: ').capitalize()
    if user_answer == obj1.right:
        print('Твой ответ верный!')
        obj2.count += 1
    else:
        print(f'Ответ неправильный. Правильный ответ {obj1.right}.')

def play(questions, user):
    print(questions.question + '?')
    random.shuffle(questions.answers)
    for idx, var in enumerate(questions.answers, 1):
        print(f'{idx}: {var}')
    user_answer = input('Введите ответ или (помощь): ').lower()
    try:
        if user_answer == 'помощь':
            print('1)Помощь зала\n2)Звонок другу')
            user_help = input('Введите ответ (1/2): ')
            if int(user_help) == 1:
                first_help(questions, user)
            elif int(user_help) == 2:
                second_help(questions, user)
        elif questions.answers[int(user_answer) - 1] == questions.right:
            print('Твой ответ верный!')
            user.count += 1
        else:
            print(f'Ответ неправильный. Правильный ответ {questions.right}.')
    except ValueError:
        print('Неправильный ввод!')
        exit()

def main():
    first_question()
    user_name = input('Введите ваше имя: ').capitalize()
    user = User(user_name)
    filter_name(user)
    questions = filter_question()
    for question in questions:
        play(question, user)
    print('Игра окончена!')
    print(f'Твой счет: {user.count}/25') 

main()