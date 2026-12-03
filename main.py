# 1. Публичный

class Drink:
    def __init__(self, name, price):
        self.name = name
        self.price = price 

    def __str__(self):
        return f"Название: {self.name}, Цена: {self.price} сом."

    def get_name(self):
        return self.name

    def get_price(self):
        return self.price

    def show_info(self):
        print(f"Название: {self.name}, Цена: {self.price} сом.")

drink = Drink("Late", 240)

print(drink)
print("Название:", drink.get_name())
print("Цена:", drink.get_price())

drink.show_info()

print()

# 2. Защищённый

class Map:
    def __init__(self, river, mountain):
        self._river = river
        self._mountain = mountain

    def __str__(self):
        return f"Река: {self._river}, Гора: {self._mountain}"

    def get_mountain(self):
        return self._mountain

    def set_river(self, new_river):
        self._river = new_river

map = Map("Lena", "Evereest")

print(map)
print("Гора:", map.get_mountain())
print("Река:", map._river)

print("Изменяем реку...")
map.set_river("Nil")
print("Новая река:", map._river)

print()

# 3. Приватный

class SecretDiary:
    def __init__(self, owner, password):
        self.__owner = owner
        self.__password = password
        self.__notes = []

    def get_owner(self):
        return self.__owner

    def add_note(self, password, note):
        if password == self.__password:
            self.__notes.append(note)
            print("Запись добавлена.")
        else:
            print("Неверный пароль.")

    def show_notes(self, password):
        if password == self.__password:
            print("Записи:", self.__notes)
        else:
            print("Доступ запрещен.")

    def change_password(self, old_password, new_password):
        if old_password == self.__password:
            self.__password = new_password
            print("Пароль изменен.")

secret_diary = SecretDiary ("Alice", "1011")

print("Владелец:", secret_diary.get_owner())

print("\n---Добавление записей---")
secret_diary.add_note("1011", "Сегодня был хороший день.")
secret_diary.add_note("1011", "Я изучаю Python.")

print("\n---Просмотр записей---")
secret_diary.show_notes("1011")

print("\n---Проверка неправильного пвроля---")
secret_diary.show_notes("0029")

print("\n---Изменение пароля---")
secret_diary.change_password("1011", "2022")

print("\n---Проверка нового пароля---")
secret_diary.show_notes("2022")


