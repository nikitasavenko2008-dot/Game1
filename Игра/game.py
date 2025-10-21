import random

player = {
    "name": "",
    "health": 100,
    "inventory": [],
    "location": "пляж"
}

locations = {
    "пляж": {"description": "Вы на песчаном пляже. Волны накатывают на берег.", "exits": ["джунгли", "пещера"]},
    "джунгли": {"description": "Густые тропические джунгли. Слышны странные звуки.", "exits": ["пляж", "руины"]},
    "пещера": {"description": "Темная пещера. Нужен источник света.", "exits": ["пляж"]},
    "руины": {"description": "Древние каменные руины. Видны загадочные символы.", "exits": ["джунгли", "храм"]},
    "храм": {"description": "Заброшенный храм. В центре стоит сундук с сокровищами!", "exits": ["руины"]}
}

items = {
    "факел": {"description": "Горящий факел для освещения темных мест", "usable_in": ["пещера"]},
    "ключ": {"description": "Старый ржавый ключ", "usable_in": ["храм"]},
    "карта": {"description": "Карта острова с отметками", "usable_in": ["джунгли", "руины"]},
    "компас": {"description": "Магнитный компас для навигации", "usable_in": ["джунгли"]}
}

level1_riddles = [
    {"question": "Что имеет ключ, но не может открыть замок?", "answer": "карта"},
    {"question": "Что идет вверх и вниз, но не двигается с места?", "answer": "лестница"},
    {"question": "Чем больше берешь, тем больше становится. Что это?", "answer": "яма"}
]

level2_puzzle = {
    "sequence": ["1","7","1","0"],
    "hint": "Какие годы считаются использованием Весёлого Роджера?"
}

def show_status():
    print(f"\n--- Здоровье: {player['health']}% ---")
    print(f"Местоположение: {player['location']}")
    print(f"Инвентарь: {', '.join(player['inventory']) if player['inventory'] else 'пусто'}")
    print(f"Описание: {locations[player['location']]['description']}")
    print(f"Выходы: {', '.join(locations[player['location']]['exits'])}")

def move_location(destination):
    if destination in locations[player['location']]['exits']:
        player['location'] = destination
        print(f"Вы переместились в {destination}.")
        
        if destination == "пещера" and "факел" not in player['inventory']:
            print("В пещере слишком темно без факела! Вы возвращаетесь на пляж.")
            player['location'] = "пляж"
            player['health'] -= 10
        elif destination == "храм" and "ключ" not in player['inventory']:
            print("Сундук заперт! Нужен ключ.")
    else:
        print("Вы не можете пойти туда отсюда.")

def use_item(item_name):
    if item_name in player['inventory']:
        if player['location'] in items[item_name]['usable_in']:
            print(f"Вы использовали {item_name}: {items[item_name]['description']}")
            
            if item_name == "факел" and player['location'] == "пещера":
                print("Факел освещает пещеру! Вы находите ключ!")
                if "ключ" not in player['inventory']:
                    player['inventory'].append("ключ")
            elif item_name == "ключ" and player['location'] == "храм":
                print("Ключ подошел! Сундук открыт!")
                return True
        else:
            print(f"Здесь нельзя использовать {item_name}.")
    else:
        print(f"У вас нет {item_name}.")
    return False

def level1():
    print("\n=== УРОВЕНЬ 1: Загадка Старого Пирата ===")
    print("Старый пират блокирует ваш путь! Ответьте на его загадку:")
    
    riddle = random.choice(level1_riddles)
    print(f"\nЗагадка: {riddle['question']}")
    
    attempts = 3
    while attempts > 0:
        answer = input("Ваш ответ: ").lower().strip()
        
        if answer == riddle['answer']:
            print("Правильно! Пират пропускает вас и дает компас!")
            player['inventory'].append("компас")
            return True
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Неверно! Осталось попыток: {attempts}")
            else:
                print("Вы не смогли разгадать загадку! Пират атакует!")
                player['health'] -= 30
                return False

def level2():
    print("\n=== УРОВЕНЬ 2: Последовательность Сокровищ ===")
    print("Чтобы открыть сундук, нужно ввести правильную последовательность чисел.")
    print("Подсказка:", level2_puzzle['hint'])
    
    print("\nВведите 4 числа через пробел (например: 1 2 3 4):")
    
    try:
        user_input = input("Ваш ответ: ").strip().split()
        if user_input == level2_puzzle['sequence']:
            print("Поздравляем! Указан правильный год! Сундук открыт!")
            return True
        else:
            print("Указан неверный год! Срабатывает ловушка!")
            player['health'] -= 20
            return False
    except:
        print("Ошибка ввода! Попробуйте еще раз.")
        return False

def explore_location():
    current_loc = player['location']
    
    if current_loc == "пляж" and "карта" not in player['inventory']:
        if random.random() < 0.3:  
            print("Вы нашли карту на пляже!")
            player['inventory'].append("карта")
    
    elif current_loc == "джунгли" and "факел" not in player['inventory']:
        if random.random() < 0.4:  
            print("Вы нашли факел в джунглях!")
            player['inventory'].append("факел")
    
    elif current_loc == "руины" and "компас" in player['inventory']:
        print("Компас указывает на скрытый проход в храм!")
        if "храм" not in locations["руины"]["exits"]:
            locations["руины"]["exits"].append("храм")


def main():
    print("=== ПОИСК СОКРОВИЩ НА ПИРАТСКОМ ОСТРОВЕ ===")
    player["name"] = input("Введите имя вашего пирата: ")
    
    print(f"\nДобро пожаловать, {player['name']}!")
    print("Ваша цель - найти сокровища в древнем храме.")
    print("Исследуйте остров, собирайте предметы и решайте загадки!")
    
    level1_completed = False
    game_won = False
    
    while player['health'] > 0 and not game_won:
        show_status()
        
        if not level1_completed and player['location'] == "джунгли":
            level1_completed = level1()
            continue
        
        if level1_completed and player['location'] == "храм" and "ключ" in player['inventory']:
            if use_item("ключ"):
                game_won = level2()
                if game_won:
                    break
            continue
        
        command = input("\nЧто вы хотите сделать? (идти/использовать/исследовать/статус/выход): ").lower()
        
        if command == "выход":
            print("Игра завершена.")
            break
        elif command == "статус":
            continue
        elif command == "идти":
            destination = input("Куда идти? ").lower()
            move_location(destination)
        elif command == "использовать":
            if player['inventory']:
                item = input(f"Что использовать? ({', '.join(player['inventory'])}): ").lower()
                use_item(item)
            else:
                print("Инвентарь пуст")
        elif command == "исследовать":
            explore_location()
        else:
            print("Неизвестная команда.")
        
        if random.random() < 0.2: 
            events = [
                "На вас напала обезьяна! -10 здоровья",
                "Вы поскользнулись на мокрых камнях. -5 здоровья", 
                "Вы нашли аптечку! +15 здоровья"
            ]
            event = random.choice(events)
            print(f"\n*** Событие: {event} ***")
            
            if "обезьяна" in event:
                player['health'] -= 10
            elif "камнях" in event:
                player['health'] -= 5
            elif "травы" in event:
                player['health'] = min(100, player['health'] + 15)
    
    if game_won:
        print(f"\n Поздравляем, {player['name']}! ")
        print("Вы нашли легендарные сокровища пиратов!")
        print("Теперь вы самый богатый искатель приключений!")
    elif player['health'] <= 0:
        print(f"\n Игра окончена, {player['name']}!")
        print("Вы не смогли найти сокровища...")
        print("Попробуйте еще раз!")

if __name__ == "__main__":
    main()