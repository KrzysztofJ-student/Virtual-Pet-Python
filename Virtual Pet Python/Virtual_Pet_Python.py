
import time

# Klasa opisuj¹ca jedzenie
class Food:
    def __init__(self, name, hunger_restore):
        self.name = name
        self.hunger_restore = hunger_restore  # ile g³odu zmniejsza


# Klasa opisuj¹ca zabawkê
class Toy:
    def __init__(self, name, fun_restore):
        self.name = name
        self.fun_restore = fun_restore  # ile zabawy dodaje


# Klasa opisuj¹ca statystyki zwierzaka
class Status:
    def __init__(self):
        self.hunger = 50   # 0 = najedzony, 100 = bardzo g³odny
        self.fun = 50      # 0 = szczêœliwy, 100 = bardzo znudzony
        self.energy = 50   # 0 = wyczerpany, 100 = pe³en energii

    def show(self):
        print("--- STATUS ZWIERZAKA ---")
        print("G³ód:", self.hunger)
        print("Zabawa:", self.fun)
        print("Energia:", self.energy)
        print("------------------------")


# Klasa g³ówna – zwierz¹tko
class Pet:
    def __init__(self, name):
        self.name = name
        self.status = Status()

    def feed(self, food):
        # karmienie zmniejsza g³ód
        print(self.name, "je:", food.name)
        self.status.hunger -= food.hunger_restore
        if self.status.hunger < 0:
            self.status.hunger = 0

    def play(self, toy):
        # zabawa zwiêksza fun, ale zmniejsza energiê
        print(self.name, "bawi siê:", toy.name)
        self.status.fun -= toy.fun_restore
        if self.status.fun < 0:
            self.status.fun = 0

        self.status.energy += 10
        if self.status.energy > 100:
            self.status.energy = 100

    def time_passes(self):
        # Up³yw czasu – statystyki siê pogarszaj¹
        # To jest trudniejsza czêœæ, bo kilka rzeczy zmienia siê naraz
        self.status.hunger += 5
        self.status.fun += 5
        self.status.energy -= 5

        # ograniczenia
        if self.status.hunger > 100:
            self.status.hunger = 100
        if self.status.fun > 100:
            self.status.fun = 100
        if self.status.energy < 0:
            self.status.energy = 0


# Tworzymy obiekty
pet = Pet("Burek")
food = Food("Koœæ", 20)
toy = Toy("Pi³ka", 20)

# Prosta pêtla gry
while True:
    pet.status.show()
    print("Co chcesz zrobiæ?")
    print("1. Nakarm")
    print("2. Pobaw siê")
    print("3. Poczekaj (up³yw czasu)")
    print("4. Wyjœcie z programu")

    choice = input("> ")

    if choice == "1":
        pet.feed(food)
    elif choice == "2":
        pet.play(toy)
    elif choice == "3":
        pet.time_passes()
    elif choice == "4":
        break
    else:
        print("Nie ma takiej opcji!")

    time.sleep(1)
