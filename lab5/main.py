
from proxy import FitnessClub, ClubProxy
from adapter import OldClothingSystem, SizeAdapter
from bridge import WithTrainer, Independent
from bridge import StrengthTraining, CardioTraining


def demo_proxy():
    print("=== Proxy ===")

    club = FitnessClub()
    proxy = ClubProxy(club, 2)

    proxy.visit()
    proxy.visit()
    proxy.visit()


def demo_adapter():
    print("=== Adapter ===")

    old_system = OldClothingSystem()
    adapter = SizeAdapter(old_system)

    for size in ["S", "M", "L", "XL"]:
        quantity = adapter.get_stock(size)
        print(f"Размер {size}: {quantity} шт.")


def demo_bridge():
    print("=== Bridge ===")

    trainer = WithTrainer()
    independent = Independent()

    StrengthTraining(trainer).start()
    print()

    StrengthTraining(independent).start()
    print()

    CardioTraining(trainer).start()
    print()

    CardioTraining(independent).start()


if __name__ == "__main__":
    demo_proxy()
    print()

    demo_adapter()
    print()

    demo_bridge()
