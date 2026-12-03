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

