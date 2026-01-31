class OnlineSalesRegisterCollector:
    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {
            "чипсы": 50,
            "кола": 100,
            "печенье": 45,
            "молоко": 55,
            "кефир": 70,
        }
        self.__tax_rate = {
            "чипсы": 20,
            "кола": 20,
            "печенье": 20,
            "молоко": 10,
            "кефир": 10,
        }

    @property
    def item_price(self):
        return self.__item_price

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError(
                "Нельзя добавить товар, если в его названии нет символов или их больше 40"
            )
        if name not in self.__item_price:
            raise NameError("Позиция отсутствует в товарном справочнике")
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError("Позиция отсутствует в чеке")
        self.__name_items.remove(name)
        self.__number_items -= 1

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        amount = sum(total)
        if self.__number_items > 10:
            amount *= 0.9
        return amount

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])
        tax_sum = sum(total) * 0.2
        if self.__number_items > 10:
            tax_sum *= 0.9
        return tax_sum

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])
        tax_sum = sum(total) * 0.1
        if self.__number_items > 10:
            tax_sum *= 0.9
        return tax_sum

    def total_tax(self):
        return (
            self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        )

    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, (int, str)):
            raise ValueError("Необходимо ввести цифры")
        str_number = str(telephone_number)
        if not str_number.isdigit():
            raise ValueError("Необходимо ввести цифры")
        if len(str_number) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f"+7{str_number}"


import textwrap

if __name__ == "__main__":
    register = OnlineSalesRegisterCollector()

    items = []
    total = 0
    tax_20 = 0
    tax_10 = 0
    total_tax = 0

    print("=" * 40)
    print("      КАССОВЫЙ ЧЕК")
    print("=" * 40)

    print("ПОЗИЦИИ:")
    try:
        for name in ["чипсы", "кола", "печенье"]:
            register.add_item_to_cheque(name)
            price = register.item_price[name]
            items.append((name, price))
            print(f"  {name:<15} {price:>10} руб.")
    except (ValueError, NameError) as e:
        print(f"  ✗ Ошибка: {e}")

    print("-" * 40)
    total = register.check_amount()
    tax_20 = register.twenty_percent_tax_calculation()
    tax_10 = register.ten_percent_tax_calculation()
    total_tax = register.total_tax()

    print(f"СУММА ПО ЧЕКУ:    {total:>10.2f} руб.")
    print(f"НДС (20%):        {tax_20:>10.2f} руб.")
    print(f"НДС (10%):        {tax_10:>10.2f} руб.")
    print(f"ОБЩИЙ НДС:        {total_tax:>10.2f} руб.")
    print("-" * 40)

    print("УДАЛЕНИЕ:")
    try:
        register.delete_item_from_check("печенье")
        print("  ✓ Товар 'печенье' удалён")
        items = [(name, price) for name, price in items if name != "печенье"]
        total = register.check_amount()
        tax_20 = register.twenty_percent_tax_calculation()
        tax_10 = register.ten_percent_tax_calculation()
        total_tax = register.total_tax()
    except NameError as e:
        print(f"  ✗ Ошибка: {e}")

    print("\nИТОГОВЫЕ ПОЗИЦИИ:")
    if items:
        for name, price in items:
            print(f"  {name:<15} {price:>10} руб.")
    else:
        print("  Чек пуст")
    print("-" * 40)
    print(f"ИТОГ:            {total:>10.2f} руб.")
    print(f"НДС:            {total_tax:>10.2f} руб.")
    print(f"К ОПЛАТЕ:        {total + total_tax:>10.2f} руб.")  # Сумма + НДС

    print("\nКОНТРАКТНЫЙ НОМЕР:")
    try:
        phone = register.get_telephone_number(9200000000)
        print(f"  ✓ {phone}")
    except ValueError as e:
        print(f"  ✗ Ошибка: {e}")

    print("\n" + "=" * 38)
    print("ПРИМЕЧАНИЯ (ошибки):")
    try:
        register.add_item_to_cheque("")
    except ValueError as e:
        lines = textwrap.wrap(str(e), width=37)
        print(f"  ✗ {lines[0]}")
        for line in lines[1:]:
            print(f"    {line}")
    try:
        register.add_item_to_cheque("пицца")
    except NameError as e:
        lines = textwrap.wrap(str(e), width=37)
        print(f"  ✗ {lines[0]}")
        for line in lines[1:]:
            print(f"    {line}")
    try:
        register.get_telephone_number("abc")
    except ValueError as e:
        lines = textwrap.wrap(str(e), width=37)
        print(f"  ✗ {lines[0]}")
        for line in lines[1:]:
            print(f"    {line}")

    print("=" * 40)
    print("СПАСИБО ЗА ПОКУПКУ!")
    print("=" * 40)
