import os
import sys
import io
import simple_db as db

# --- ФИКС КОДИРОВКИ ДЛЯ WINDOWS ---
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# ============================================
# ФУНКЦИИ ДЛЯ CARGO (ГРУЗЫ)
# ============================================

def show_cargo():
    """Показать все грузы (пункт 11)"""
    rows = db.get_all_cargo()
    if not rows:
        print("Нет данных")
        return
    print("\nID | Название | Вес(кг) | Объем(м3) | ID заказа | Дата заказа")
    print("-" * 70)
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]}")

def add_cargo():
    """Добавить груз (пункт 12)"""
    print("\n--- Добавление нового груза ---")
    
    orders = db.get_all_orders_with_clients()
    if not orders:
        print("Нет заказов! Сначала добавьте заказ.")
        return
    
    print("\nСписок заказов (ID | Клиент | Дата):")
    print("-" * 55)
    for order in orders:
        try:
            order_id = int(order[0])
            if order_id > 0:
                client_name = order[4].replace('\r', '').strip()
                print(f"  ID: {order_id} | Клиент: {client_name} | Дата: {order[1]}")
        except (ValueError, TypeError):
            pass
    print("-" * 55)
    
    try:
        fk_order_id = int(input("\nID заказа: "))
        
        # Проверяем, существует ли заказ
        order_exists = any(order[0] == fk_order_id for order in orders)
        
        if not order_exists:
            print(f"❌ Заказ с ID {fk_order_id} не найден! Выберите существующий ID.")
            return
        
        name = input("Название груза: ")
        weight_kg = int(input("Вес (кг): "))
        volume_m3 = int(input("Объем (м3): "))
        
        if db.add_cargo(fk_order_id, name, weight_kg, volume_m3):
            print("✅ Груз добавлен!")
        else:
            print("❌ Ошибка добавления")
    except ValueError:
        print("❌ Неверный формат данных")

def update_cargo():
    """Редактировать груз (пункт 13)"""
    show_cargo()
    try:
        cargo_id = int(input("\nID груза для редактирования: "))
        
        # Проверяем, существует ли груз
        cargos = db.get_all_cargo()
        cargo_exists = any(cargo[0] == cargo_id for cargo in cargos)
        
        if not cargo_exists:
            print(f"❌ Груз с ID {cargo_id} не найден! Выберите существующий ID.")
            return
        
        name = input("Новое название (Enter - пропустить): ")
        weight_kg = input("Новый вес (Enter - пропустить): ")
        volume_m3 = input("Новый объем (Enter - пропустить): ")
        
        weight_kg = int(weight_kg) if weight_kg else None
        volume_m3 = int(volume_m3) if volume_m3 else None
        
        if db.update_cargo(cargo_id, name, weight_kg, volume_m3):
            print("✅ Груз обновлен!")
        else:
            print("❌ Ошибка обновления")
    except ValueError:
        print("❌ Неверный формат")

def delete_cargo():
    """Удалить груз (пункт 14)"""
    show_cargo()
    try:
        cargo_id = int(input("\nID груза для удаления: "))
        
        # Проверяем, существует ли груз
        cargos = db.get_all_cargo()
        cargo_exists = any(cargo[0] == cargo_id for cargo in cargos)
        
        if not cargo_exists:
            print(f"❌ Груз с ID {cargo_id} не найден! Выберите существующий ID.")
            return
        
        confirm = input(f"Удалить груз {cargo_id}? (y/n): ")
        if confirm.lower() == 'y':
            if db.delete_cargo(cargo_id):
                print("✅ Груз удален!")
            else:
                print("❌ Ошибка удаления")
        else:
            print("❌ Удаление отменено")
    except ValueError:
        print("❌ Неверный ID")

# ============================================
# ФУНКЦИИ ДЛЯ TRUCK_PARKING (СТОЯНКИ)
# ============================================

def show_parking():
    """Показать все стоянки (пункт 17)"""
    rows = db.get_all_parking_records()
    if not rows:
        print("Нет данных")
        return
    print("\nГрузовик | Парковка | Дата начала | Дата конца")
    print("-" * 70)
    for r in rows:
        # record = (truck_id, truck_name, parking_name, start_date, end_date)
        print(f"{r[1]} | {r[2]} | {r[3]} | {r[4]}")

def add_parking():
    """Добавить стоянку (пункт 18)"""
    print("\n--- Добавление новой стоянки ---")
    
    trucks = db.get_all_trucks()
    if not trucks:
        print("Нет грузовиков! Сначала добавьте грузовик.")
        return
    
    parkings = db.get_all_parking_places()
    if not parkings:
        print("Нет парковок! Сначала добавьте парковку.")
        return
    
    print("\nСписок грузовиков:")
    for t in trucks:
        print(f"  ID: {t[0]} | {t[1]} {t[2]}")
    
    print("\nСписок парковок:")
    for p in parkings:
        print(f"  ID: {p[0]} | {p[1]}")
    
    try:
        truck_id = int(input("\nID грузовика: "))
        parking_id = int(input("ID парковки: "))
        start_date = input("Дата начала (ГГГГ-ММ-ДД): ")
        end_date = input("Дата конца (Enter - до сих пор): ") or None
        
        if db.add_parking_record(truck_id, parking_id, start_date, end_date):
            print("✅ Стоянка добавлена!")
        else:
            print("❌ Ошибка добавления")
    except ValueError:
        print("❌ Неверный формат данных")

def update_parking():
    """Редактировать стоянку (пункт 19)"""
    show_parking()
    try:
        truck_id = int(input("\nID грузовика для редактирования: "))
        start_date = input("Дата начала стоянки (ГГГГ-ММ-ДД): ")
        end_date = input("Новая дата конца (Enter - пусто): ") or None
        
        if db.update_parking_record(truck_id, start_date, end_date):
            print("✅ Стоянка обновлена!")
        else:
            print("❌ Ошибка обновления")
    except ValueError:
        print("❌ Неверный формат")

def delete_parking():
    """Удалить стоянку (пункт 20)"""
    show_parking()
    try:
        truck_id = int(input("\nID грузовика для удаления: "))
        start_date = input("Дата начала стоянки (ГГГГ-ММ-ДД): ")
        confirm = input(f"Удалить стоянку грузовика {truck_id} с {start_date}? (y/n): ")
        if confirm.lower() == 'y':
            if db.delete_parking_record(truck_id, start_date):
                print("✅ Стоянка удалена!")
            else:
                print("❌ Ошибка удаления")
        else:
            print("❌ Удаление отменено")
    except ValueError:
        print("❌ Неверный формат")

# ============================================
# НОВЫЕ АНАЛИТИЧЕСКИЕ ЗАПРОСЫ
# ============================================

def show_avg_cargo_weight():
    """Аналитика: Средний вес груза по заказам (пункт 15)"""
    rows = db.get_avg_cargo_weight_by_order()
    if not rows:
        print("Нет данных")
        return
    print("\n" + "=" * 70)
    print("Средний вес груза по заказам")
    print("-" * 70)
    print(f"{'ID заказа':<10} {'Кол-во грузов':<15} {'Средний вес':<15} {'Общий вес':<15}")
    print("-" * 70)
    for r in rows:
        print(f"{r[0]:<10} {r[1]:<15} {r[2]:<15.2f} {r[3]:<15.2f}")
    print("=" * 70)

def show_orders_by_month():
    """Аналитика: Статистика заказов по месяцам (пункт 16)"""
    year = input("\nВведите год (Enter - все данные): ").strip()
    if year:
        try:
            rows = db.get_orders_stats_by_month(int(year))
        except ValueError:
            print("❌ Неверный год")
            return
    else:
        rows = db.get_orders_stats_by_month()
    
    if not rows:
        print("Нет данных")
        return
    print("\n" + "=" * 80)
    print("Статистика заказов по месяцам")
    print("-" * 80)
    print(f"{'Месяц':<20} {'Кол-во заказов':<15} {'Общая сумма':<20} {'Средний чек':<15}")
    print("-" * 80)
    for r in rows:
        month_str = r[0][:10] if len(r[0]) > 10 else r[0]
        print(f"{month_str:<20} {r[1]:<15} {r[2]:<20.2f} {r[3]:<15.2f}")
    print("=" * 80)

def print_menu():
    print("\n" + "=" * 50)
    print("     CARGO DB MANAGER v2.0")
    print("=" * 50)
    print("\n--- КЛИЕНТЫ (Clients) ---")
    print("1. Показать всех клиентов")
    print("2. Добавить клиента")
    print("3. Редактировать клиента")
    print("4. Удалить клиента")
    print("\n--- ЗАКАЗЫ (Orders) ---")
    print("5. Показать все заказы (JOIN)")
    print("6. Добавить заказ")
    print("7. Редактировать заказ")
    print("8. Удалить заказ")
    print("\n--- ГРУЗЫ (Cargo) ---")
    print("11. Показать все грузы (JOIN)")
    print("12. Добавить груз")
    print("13. Редактировать груз")
    print("14. Удалить груз")
    print("\n--- СТОЯНКИ (Truck_Parking) ---")
    print("17. Показать все стоянки (JOIN)")
    print("18. Добавить стоянку")
    print("19. Редактировать стоянку")
    print("20. Удалить стоянку")
    print("\n--- АНАЛИТИКА ---")
    print("9. Топ-N клиентов по сумме заказов")
    print("10. Заказы клиента за период")
    print("15. Средний вес груза по заказам")
    print("16. Статистика заказов по месяцам")
    print("\n0. Выход")
    print("-" * 50)

def show_clients():
    rows = db.get_all_clients()
    if not rows:
        print("Нет данных")
        return
    print("\nID | Название | ИНН | Телефон")
    print("-" * 60)
    for r in rows:
        print(f"{r[0]} | {str(r[1])} | {str(r[2])} | {str(r[3])}")

def add_client():
    name = input("Название: ")
    inn = input("ИНН: ")
    phone = input("Телефон: ")
    if db.add_client(name, inn, phone):
        print("✅ Добавлено")
    else:
        print("❌ Ошибка")

def update_client():
    """Редактировать клиента (пункт 3)"""
    show_clients()
    try:
        cid = int(input("\nID клиента для редактирования: "))
        
        # Проверяем, существует ли клиент
        clients = db.get_all_clients()
        client_exists = any(client[0] == cid for client in clients)
        
        if not client_exists:
            print(f"❌ Клиент с ID {cid} не найден! Выберите существующий ID.")
            return
        
        name = input("Новое название (Enter - пропустить): ")
        inn = input("Новый ИНН (Enter - пропустить): ")
        phone = input("Телефон (Enter - пропустить): ")
        if db.update_client(cid, name, inn, phone):
            print("✅ Обновлено")
        else:
            print("❌ Ошибка обновления")
    except ValueError:
        print("❌ Неверный ID")

def delete_client():
    """Удалить клиента (пункт 4)"""
    show_clients()
    try:
        cid = int(input("\nID клиента для удаления: "))
        
        # Проверяем, существует ли клиент
        clients = db.get_all_clients()
        client_exists = any(client[0] == cid for client in clients)
        
        if not client_exists:
            print(f"❌ Клиент с ID {cid} не найден! Выберите существующий ID.")
            return
        
        confirm = input(f"Удалить клиента {cid} и все его заказы? (y/n): ")
        if confirm.lower() == 'y':
            if db.delete_client(cid):
                print("✅ Клиент удален!")
            else:
                print("❌ Ошибка удаления")
        else:
            print("❌ Удаление отменено")
    except ValueError:
        print("❌ Неверный ID")

def show_orders():
    rows = db.get_all_orders_with_clients()
    if not rows:
        print("Нет данных")
        return
    print("\nID | Дата | Вес(кг) | Стоимость | Клиент")
    for r in rows:
        client_name = r[4].replace('\r', '').strip()
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {client_name}")

def add_order():
    """Добавить заказ (пункт 6)"""
    show_clients()
    try:
        cid = int(input("\nID клиента: "))
        
        # Проверяем, существует ли клиент
        clients = db.get_all_clients()
        client_exists = any(client[0] == cid for client in clients)
        
        if not client_exists:
            print(f"❌ Клиент с ID {cid} не найден! Выберите существующий ID.")
            return
        
        weight = int(input("Вес (кг): "))
        date = input("Дата (ГГГГ-ММ-ДД): ")
        cost = int(input("Стоимость: "))
        if db.add_order(cid, weight, date, cost):
            print("✅ Заказ добавлен!")
        else:
            print("❌ Ошибка добавления")
    except ValueError:
        print("❌ Неверный формат данных")

def update_order():
    """Редактировать заказ (пункт 7)"""
    show_orders()
    try:
        oid = int(input("\nID заказа для редактирования: "))
        
        # Проверяем, существует ли заказ
        orders = db.get_all_orders_with_clients()
        order_exists = any(order[0] == oid for order in orders)
        
        if not order_exists:
            print(f"❌ Заказ с ID {oid} не найден! Выберите существующий ID.")
            return
        
        weight = int(input("Новый вес (кг): "))
        cost = int(input("Новая стоимость: "))
        if db.update_order(oid, weight, cost):
            print("✅ Заказ обновлен!")
        else:
            print("❌ Ошибка обновления")
    except ValueError:
        print("❌ Неверный формат")

def delete_order():
    """Удалить заказ (пункт 8)"""
    show_orders()
    try:
        oid = int(input("\nID заказа для удаления: "))
        
        # Проверяем, существует ли заказ
        orders = db.get_all_orders_with_clients()
        order_exists = any(order[0] == oid for order in orders)
        
        if not order_exists:
            print(f"❌ Заказ с ID {oid} не найден! Выберите существующий ID.")
            return
        
        confirm = input(f"Удалить заказ {oid}? (y/n): ")
        if confirm.lower() == 'y':
            if db.delete_order(oid):
                print("✅ Заказ удален!")
            else:
                print("❌ Ошибка удаления")
        else:
            print("❌ Удаление отменено")
    except ValueError:
        print("❌ Неверный ID")

def top_clients():
    n = int(input("Сколько топ: "))
    rows = db.get_top_clients_by_orders(n)
    if not rows:
        print("Нет данных")
        return
    for name, total in rows:
        print(f"{name}: {total:,.2f} руб.")

def orders_by_period():
    """Заказы клиента за период (пункт 10)"""
    show_clients()
    try:
        cid = int(input("\nID клиента: "))
        
        # Проверяем, существует ли клиент
        clients = db.get_all_clients()
        client_exists = any(client[0] == cid for client in clients)
        
        if not client_exists:
            print(f"❌ Клиент с ID {cid} не найден! Выберите существующий ID.")
            return
        
        start = input("Начальная дата (ГГГГ-ММ-ДД): ")
        end = input("Конечная дата (ГГГГ-ММ-ДД): ")
        rows = db.get_client_orders_by_period(cid, start, end)
        
        if not rows:
            print("Нет заказов за этот период")
            return
        
        print(f"\nЗаказы клиента за период {start} - {end}:")
        print("-" * 60)
        for r in rows:
            print(f"  Заказ {r[0]}, дата {r[1]}, вес {r[2]} кг, сумма {r[3]:,.2f} руб.")
        print("-" * 60)
    except ValueError:
        print("❌ Неверный формат")

def main():
    while True:
        print_menu()
        choice = input("Выбор: ")
        if choice == '1': show_clients()
        elif choice == '2': add_client()
        elif choice == '3': update_client()
        elif choice == '4': delete_client()
        elif choice == '5': show_orders()
        elif choice == '6': add_order()
        elif choice == '7': update_order()
        elif choice == '8': delete_order()
        elif choice == '9': top_clients()
        elif choice == '10': orders_by_period()
        elif choice == '11': show_cargo()
        elif choice == '12': add_cargo()
        elif choice == '13': update_cargo()
        elif choice == '14': delete_cargo()
        elif choice == '15': show_avg_cargo_weight()
        elif choice == '16': show_orders_by_month()
        elif choice == '17': show_parking()
        elif choice == '18': add_parking()
        elif choice == '19': update_parking()
        elif choice == '20': delete_parking()
        elif choice == '0':
            print("\n👋 До свидания!")
            break
        else:
            print("❌ Неверный выбор")
        input("\nНажмите Enter...")
        clear_screen()

if __name__ == "__main__":
    main()