from abc import ABC, abstractmethod


class Club(ABC):
    @abstractmethod
    def visit(self):
        pass


class FitnessClub(Club):
    def visit(self):
        print("Посещение фитнес-клуба разрешено")


class ClubProxy(Club):
    def __init__(self, club, visits):
        self._club = club
        self._visits = visits

    def visit(self):
        if self._visits > 0:
            self._club.visit()
            self._visits -= 1
            print(f"Осталось посещений: {self._visits}")
        else:
            print("Посещения по абонементу закончились")
