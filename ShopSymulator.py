#import copy
# ======================== Модуль товаров ========================
class Product:
    def __init__(self, product_id, name, category, price, weight, description=""):
        self.id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __repr__(self):
        return f"{self.name} ({self.category}) - {self.price} руб., {self.weight} кг"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "weight": self.weight,
            "description": self.description,
        }


class Catalog:
    def __init__(self):
        self.products = []  # список словарей или объектов Product
        self.next_id = 1

    def add_product(self, name, category, price, weight, description=""):
        product = Product(self.next_id, name, category, price, weight, description)
        self.products.append(product)
        self.next_id += 1
        return product.id

    def edit_product(self, product_id, **kwargs):
        for product in self.products:
            if product.id == product_id:
                for key, value in kwargs.items():
                    if hasattr(product, key):
                        setattr(product, key, value)
                return True
        return False

    def remove_product(self, product_id):
        self.products = [p for p in self.products if p.id != product_id]

    def get_product_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def list_products(self):
        return self.products

# ======================== Модуль корзины ========================
class Cart:
    def __init__(self):
        self.items = []  # список товаров (могут повторяться)

    def add_item(self, product):
        self.items.append(product)

    def remove_item(self, product_id, occurrence=1):
        removed = 0
        new_items = []
        for item in self.items:
            if item.id == product_id and removed < occurrence:
                removed += 1
                continue
            new_items.append(item)
        self.items = new_items
        return removed

    def clear(self):
        self.items = []

    def get_items(self):
        return self.items

    def total_price(self, tax_rate=0.05, discount=0):
        """
        tax_rate: налог в долях (например 0.05 = 5%)
        discount: скидка в рублях (фиксированная)
        """
        subtotal = sum(item.price for item in self.items)
        tax = subtotal * tax_rate
        total = subtotal + tax - discount
        return max(0, total)

    def display(self):
        if not self.items:
            print("Корзина пуста.")
            return
        for idx, item in enumerate(self.items, 1):
            print(f"{idx}. {item}")
        print(f"Итого (без налога/скидки): {sum(i.price for i in self.items):.2f} руб.")


# ======================== Алгоритмы сортировки ========================
class SortAlgorithms:
    @staticmethod
    def bubble_sort(arr, key_func, reverse=False):
        n = len(arr)
        arr_sorted = arr[:]
        for i in range(n - 1):
            for j in range(n - 1 - i):
                a = key_func(arr_sorted[j])
                b = key_func(arr_sorted[j + 1])
                if (a > b and not reverse) or (a < b and reverse):
                    arr_sorted[j], arr_sorted[j + 1] = arr_sorted[j + 1], arr_sorted[j]
        return arr_sorted

    @staticmethod
    def insertion_sort(arr, key_func, reverse=False):
        arr_sorted = arr[:]
        for i in range(1, len(arr_sorted)):
            current = arr_sorted[i]
            j = i - 1
            while j >= 0 and ((key_func(current) < key_func(arr_sorted[j]) and not reverse) or
                              (key_func(current) > key_func(arr_sorted[j]) and reverse)):
                arr_sorted[j + 1] = arr_sorted[j]
                j -= 1
            arr_sorted[j + 1] = current
        return arr_sorted

    @staticmethod
    def quick_sort(arr, key_func, reverse=False):
        if len(arr) <= 1:
            return arr[:]
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if (key_func(x) < key_func(pivot) and not reverse) or
                (key_func(x) > key_func(pivot) and reverse)]
        middle = [x for x in arr if key_func(x) == key_func(pivot)]
        right = [x for x in arr if (key_func(x) > key_func(pivot) and not reverse) or
                 (key_func(x) < key_func(pivot) and reverse)]
        return SortAlgorithms.quick_sort(left, key_func, reverse) + middle + SortAlgorithms.quick_sort(right, key_func, reverse)

    @staticmethod
    def merge_sort(arr, key_func, reverse=False):
        if len(arr) <= 1:
            return arr[:]
        mid = len(arr) // 2
        left = SortAlgorithms.merge_sort(arr[:mid], key_func, reverse)
        right = SortAlgorithms.merge_sort(arr[mid:], key_func, reverse)
        return SortAlgorithms._merge(left, right, key_func, reverse)

    @staticmethod
    def _merge(left, right, key_func, reverse):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            a = key_func(left[i])
            b = key_func(right[j])
            if (a <= b and not reverse) or (a >= b and reverse):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result


# ======================== Пользовательский интерфейс (CLI) ========================
class StoreSimulator:
    def __init__(self):
        self.catalog = Catalog()
        self.cart = Cart()
        self.sort_algo = SortAlgorithms()
        self._populate_sample_data()

    def _populate_sample_data(self):
        self.catalog.add_product("Ноутбук", "Электроника", 50000, 2.5, "Игровой ноутбук")
        self.catalog.add_product("Мышь", "Электроника", 800, 0.1, "Беспроводная мышь")
        self.catalog.add_product("Книга", "Книги", 500, 0.5, "Python для начинающих")
        self.catalog.add_product("Футболка", "Одежда", 1200, 0.2, "Хлопок")
        self.catalog.add_product("Йогурт", "Продукты", 80, 0.15, "Питьевой")

    def display_catalog(self):
        print("\n=== Каталог товаров ===")
        for p in self.catalog.list_products():
            print(f"[{p.id}] {p.name} | {p.category} | {p.price} руб. | {p.weight} кг")

    def add_to_cart(self):
        self.display_catalog()
        try:
            pid = int(input("Введите ID товара для добавления: "))
            product = self.catalog.get_product_by_id(pid)
            if product:
                self.cart.add_item(product)
                print(f"Товар '{product.name}' добавлен в корзину.")
            else:
                print("Товар не найден.")
        except ValueError:
            print("Ошибка ввода.")

    def remove_from_cart(self):
        if not self.cart.get_items():
            print("Корзина пуста.")
            return
        self.cart.display()
        try:
            idx = int(input("Введите номер товара в корзине для удаления: "))
            if 1 <= idx <= len(self.cart.get_items()):
                removed_product = self.cart.get_items()[idx - 1]
                self.cart.remove_item(removed_product.id, occurrence=1)
                print(f"Товар '{removed_product.name}' удалён.")
            else:
                print("Неверный номер.")
        except ValueError:
            print("Ошибка ввода.")

    def sort_cart(self):
        if len(self.cart.get_items()) <= 1:
            print("В корзине недостаточно товаров для сортировки (нужно хотя бы 2).")
            return

        print("\nДоступные алгоритмы:")
        print("1. Пузырьковая сортировка (Bubble)")
        print("2. Сортировка вставками (Insertion)")
        print("3. Быстрая сортировка (Quick)")
        print("4. Сортировка слиянием (Merge)")
        algo_choice = input("Выберите алгоритм (1-4): ")

        print("Сортировать по:")
        print("1. Цена")
        print("2. Вес")
        print("3. Категория")
        crit_choice = input("Выберите критерий (1-3): ")

        print("Порядок:")
        print("1. По возрастанию")
        print("2. По убыванию")
        order_choice = input("Выберите порядок (1-2): ")

        # Определение ключевой функции
        if crit_choice == "1":
            key_func = lambda p: p.price
        elif crit_choice == "2":
            key_func = lambda p: p.weight
        else:
            key_func = lambda p: p.category

        reverse = (order_choice == "2")

        # Выбор алгоритма сортировки
        items_before = self.cart.get_items()
        if algo_choice == "1":
            sorted_items = self.sort_algo.bubble_sort(items_before, key_func, reverse)
        elif algo_choice == "2":
            sorted_items = self.sort_algo.insertion_sort(items_before, key_func, reverse)
        elif algo_choice == "3":
            sorted_items = self.sort_algo.quick_sort(items_before, key_func, reverse)
        elif algo_choice == "4":
            sorted_items = self.sort_algo.merge_sort(items_before, key_func, reverse)
        else:
            print("Неверный выбор алгоритма.")
            return

        self.cart.items = sorted_items
        print("Корзина отсортирована. Текущее содержимое:")
        self.cart.display()

    def show_total(self):
        if not self.cart.get_items():
            print("Корзина пуста. Общая стоимость 0 руб.")
            return
        try:
            tax = float(input("Введите ставку налога (в процентах, например 5): ")) / 100
            discount = float(input("Введите фиксированную скидку (в рублях): "))
        except ValueError:
            print("Ошибка ввода чисел. Использую налог 5% и скидку 0.")
            tax, discount = 0.05, 0
        total = self.cart.total_price(tax, discount)
        subtotal = sum(i.price for i in self.cart.get_items())
        print(f"\nСтоимость товаров без налога/скидки: {subtotal:.2f} руб.")
        print(f"Налог: {subtotal * tax:.2f} руб. Скидка: {discount:.2f} руб.")
        print(f"Итоговая стоимость: {total:.2f} руб.")

    def run(self):
        while True:
            print("\n===== СИМУЛЯТОР МАГАЗИНА =====")
            print("1. Просмотреть каталог")
            print("2. Добавить товар в корзину")
            print("3. Удалить товар из корзины")
            print("4. Показать корзину")
            print("5. Сортировать товары в корзине")
            print("6. Посчитать итоговую стоимость (с налогом/скидкой)")
            print("7. Выйти")

            choice = input("Ваш выбор: ")
            if choice == "1":
                self.display_catalog()
            elif choice == "2":
                self.add_to_cart()
            elif choice == "3":
                self.remove_from_cart()
            elif choice == "4":
                self.cart.display()
            elif choice == "5":
                self.sort_cart()
            elif choice == "6":
                self.show_total()
            elif choice == "7":
                print("До свидания!")
                break
            else:
                print("Неверная команда.")


if __name__ == "__main__":
    sim = StoreSimulator()
    sim.run()