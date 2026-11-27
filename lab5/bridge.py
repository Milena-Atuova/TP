from abc import ABC, abstractmethod


class TrainingMethod(ABC):
    @abstractmethod
    def conduct(self, exercises):
        pass


class WithTrainer(TrainingMethod):
    def conduct(self, exercises):
        print("Тренировка с тренером")

        for exercise in exercises:
            print(f"Тренер контролирует: {exercise}")


class Independent(TrainingMethod):
    def conduct(self, exercises):
        print("Самостоятельная тренировка")

        for exercise in exercises:
            print(f"Самостоятельное выполнение: {exercise}")


class Training(ABC):
    def __init__(self, method):
        self._method = method

    @abstractmethod
    def start(self):
        pass


class StrengthTraining(Training):
    def start(self):
        print("Силовая тренировка")

        exercises = [
            "Приседания",
            "Жим лежа"
        ]

        self._method.conduct(exercises)


class CardioTraining(Training):
    def start(self):
        print("Кардиотренировка")

        exercises = [
            "Беговая дорожка",
            "Велотренажер"
        ]

        self._method.conduct(exercises)
