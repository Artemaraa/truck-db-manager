import tkinter as tk
from tkinter import ttk, messagebox
import simple_db as db

class CargoDBApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CARGO DB MANAGER v3.0")
        self.root.geometry("1000x700")
        
        # Создаем вкладки
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Вкладки
        self.create_clients_tab()
        self.create_orders_tab()
        self.create_cargo_tab()
        self.create_parking_tab()  # Многие-ко-многим
        self.create_analytics_tab()
        
        # Загружаем данные
        self.refresh_clients()
        self.refresh_orders()
        self.refresh_cargo()
        self.refresh_parking()
    
    # ============================================
    # ВКЛАДКА КЛИЕНТЫ
    # ============================================
    def create_clients_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Клиенты")
        
        columns = ('ID', 'Название', 'ИНН', 'Телефон')
        self.clients_tree = ttk.Treeview(tab, columns=columns, show='headings')
        for col in columns:
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=180)
        self.clients_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Добавить", command=self.add_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Редактировать", command=self.edit_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.delete_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Обновить", command=self.refresh_clients).pack(side=tk.LEFT, padx=5)
    
    def refresh_clients(self):
        for row in self.clients_tree.get_children():
            self.clients_tree.delete(row)
        for client in db.get_all_clients():
            self.clients_tree.insert('', tk.END, values=client)
    
    def add_client(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить клиента")
        dialog.geometry("350x280")
        dialog.grab_set()
        
        tk.Label(dialog, text="Название:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=40)
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="ИНН:").pack(pady=5)
        inn_entry = tk.Entry(dialog, width=40)
        inn_entry.pack(pady=5)
        
        tk.Label(dialog, text="Телефон:").pack(pady=5)
        phone_entry = tk.Entry(dialog, width=40)
        phone_entry.pack(pady=5)
        
        def save():
            if name_entry.get().strip():
                if db.add_client(name_entry.get(), inn_entry.get(), phone_entry.get()):
                    messagebox.showinfo("Успех", "Клиент добавлен!")
                    dialog.destroy()
                    self.refresh_clients()
                else:
                    messagebox.showerror("Ошибка", "Не удалось добавить клиента")
            else:
                messagebox.showerror("Ошибка", "Название обязательно!")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def edit_client(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите клиента для редактирования")
            return
        client = self.clients_tree.item(selected[0])['values']
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Редактировать клиента")
        dialog.geometry("350x280")
        dialog.grab_set()
        
        tk.Label(dialog, text="Название:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=40)
        name_entry.insert(0, client[1])
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="ИНН:").pack(pady=5)
        inn_entry = tk.Entry(dialog, width=40)
        inn_entry.insert(0, client[2])
        inn_entry.pack(pady=5)
        
        tk.Label(dialog, text="Телефон:").pack(pady=5)
        phone_entry = tk.Entry(dialog, width=40)
        phone_entry.insert(0, client[3])
        phone_entry.pack(pady=5)
        
        def save():
            if db.update_client(client[0], name_entry.get(), inn_entry.get(), phone_entry.get()):
                messagebox.showinfo("Успех", "Клиент обновлен!")
                dialog.destroy()
                self.refresh_clients()
            else:
                messagebox.showerror("Ошибка", "Не удалось обновить клиента")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def delete_client(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите клиента для удаления")
            return
        client = self.clients_tree.item(selected[0])['values']
        if messagebox.askyesno("Подтверждение", f"Удалить клиента '{client[1]}' и все его заказы?"):
            if db.delete_client(client[0]):
                messagebox.showinfo("Успех", "Клиент удален!")
                self.refresh_clients()
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить клиента")
    
    # ============================================
    # ВКЛАДКА ЗАКАЗЫ
    # ============================================
    def create_orders_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Заказы")
        
        columns = ('ID', 'Дата', 'Вес(кг)', 'Стоимость', 'Клиент')
        self.orders_tree = ttk.Treeview(tab, columns=columns, show='headings')
        for col in columns:
            self.orders_tree.heading(col, text=col)
            self.orders_tree.column(col, width=150)
        self.orders_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Добавить", command=self.add_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Редактировать", command=self.edit_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.delete_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Обновить", command=self.refresh_orders).pack(side=tk.LEFT, padx=5)
    
    def refresh_orders(self):
        for row in self.orders_tree.get_children():
            self.orders_tree.delete(row)
        for order in db.get_all_orders_with_clients():
            self.orders_tree.insert('', tk.END, values=order)
    
    def add_order(self):
        clients = db.get_all_clients()
        if not clients:
            messagebox.showwarning("Предупреждение", "Сначала добавьте клиента!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить заказ")
        dialog.geometry("350x320")
        dialog.grab_set()
        
        tk.Label(dialog, text="Клиент:").pack(pady=5)
        client_var = tk.StringVar()
        client_combo = ttk.Combobox(dialog, textvariable=client_var, width=35)
        client_combo['values'] = [f"{c[1]} (ID:{c[0]})" for c in clients]
        client_combo.pack(pady=5)
        
        tk.Label(dialog, text="Вес (кг):").pack(pady=5)
        weight_entry = tk.Entry(dialog, width=30)
        weight_entry.pack(pady=5)
        
        tk.Label(dialog, text="Дата (ГГГГ-ММ-ДД):").pack(pady=5)
        date_entry = tk.Entry(dialog, width=30)
        date_entry.pack(pady=5)
        
        tk.Label(dialog, text="Стоимость:").pack(pady=5)
        cost_entry = tk.Entry(dialog, width=30)
        cost_entry.pack(pady=5)
        
        def save():
            if not client_combo.get():
                messagebox.showerror("Ошибка", "Выберите клиента")
                return
            client_id = int(client_combo.get().split("ID:")[1].rstrip(')'))
            try:
                weight = int(weight_entry.get())
                cost = int(cost_entry.get())
                if db.add_order(client_id, weight, date_entry.get(), cost):
                    messagebox.showinfo("Успех", "Заказ добавлен!")
                    dialog.destroy()
                    self.refresh_orders()
                else:
                    messagebox.showerror("Ошибка", "Не удалось добавить заказ")
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат веса или стоимости")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def edit_order(self):
        selected = self.orders_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите заказ для редактирования")
            return
        order = self.orders_tree.item(selected[0])['values']
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Редактировать заказ")
        dialog.geometry("350x220")
        dialog.grab_set()
        
        tk.Label(dialog, text="Вес (кг):").pack(pady=5)
        weight_entry = tk.Entry(dialog, width=30)
        weight_entry.insert(0, order[2])
        weight_entry.pack(pady=5)
        
        tk.Label(dialog, text="Стоимость:").pack(pady=5)
        cost_entry = tk.Entry(dialog, width=30)
        cost_entry.insert(0, order[3])
        cost_entry.pack(pady=5)
        
        def save():
            try:
                if db.update_order(order[0], int(weight_entry.get()), int(cost_entry.get())):
                    messagebox.showinfo("Успех", "Заказ обновлен!")
                    dialog.destroy()
                    self.refresh_orders()
                else:
                    messagebox.showerror("Ошибка", "Не удалось обновить заказ")
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def delete_order(self):
        selected = self.orders_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите заказ для удаления")
            return
        order = self.orders_tree.item(selected[0])['values']
        if messagebox.askyesno("Подтверждение", f"Удалить заказ №{order[0]}?"):
            if db.delete_order(order[0]):
                messagebox.showinfo("Успех", "Заказ удален!")
                self.refresh_orders()
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить заказ")
    
    # ============================================
    # ВКЛАДКА ГРУЗЫ
    # ============================================
    def create_cargo_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Грузы")
        
        columns = ('ID', 'Название', 'Вес(кг)', 'Объем(м3)', 'ID заказа', 'Дата заказа')
        self.cargo_tree = ttk.Treeview(tab, columns=columns, show='headings')
        for col in columns:
            self.cargo_tree.heading(col, text=col)
            self.cargo_tree.column(col, width=120)
        self.cargo_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Добавить", command=self.add_cargo).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Редактировать", command=self.edit_cargo).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.delete_cargo).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Обновить", command=self.refresh_cargo).pack(side=tk.LEFT, padx=5)
    
    def refresh_cargo(self):
        for row in self.cargo_tree.get_children():
            self.cargo_tree.delete(row)
        for cargo in db.get_all_cargo():
            self.cargo_tree.insert('', tk.END, values=cargo[:6])
    
    def add_cargo(self):
        orders = db.get_all_orders_with_clients()
        if not orders:
            messagebox.showwarning("Предупреждение", "Сначала добавьте заказ!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить груз")
        dialog.geometry("350x330")
        dialog.grab_set()
        
        tk.Label(dialog, text="Заказ:").pack(pady=5)
        order_var = tk.StringVar()
        order_combo = ttk.Combobox(dialog, textvariable=order_var, width=35)
        order_combo['values'] = [f"№{o[0]} | {o[4]} | {o[1]}" for o in orders]
        order_combo.pack(pady=5)
        
        tk.Label(dialog, text="Название груза:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=30)
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="Вес (кг):").pack(pady=5)
        weight_entry = tk.Entry(dialog, width=30)
        weight_entry.pack(pady=5)
        
        tk.Label(dialog, text="Объем (м3):").pack(pady=5)
        volume_entry = tk.Entry(dialog, width=30)
        volume_entry.pack(pady=5)
        
        def save():
            if not order_combo.get():
                messagebox.showerror("Ошибка", "Выберите заказ")
                return
            order_id = int(order_combo.get().split("№")[1].split("|")[0].strip())
            try:
                if db.add_cargo(order_id, name_entry.get(), int(weight_entry.get()), int(volume_entry.get())):
                    messagebox.showinfo("Успех", "Груз добавлен!")
                    dialog.destroy()
                    self.refresh_cargo()
                else:
                    messagebox.showerror("Ошибка", "Не удалось добавить груз")
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат веса или объема")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def edit_cargo(self):
        selected = self.cargo_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите груз для редактирования")
            return
        cargo = self.cargo_tree.item(selected[0])['values']
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Редактировать груз")
        dialog.geometry("350x280")
        dialog.grab_set()
        
        tk.Label(dialog, text="Название:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=30)
        name_entry.insert(0, cargo[1])
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="Вес (кг):").pack(pady=5)
        weight_entry = tk.Entry(dialog, width=30)
        weight_entry.insert(0, cargo[2])
        weight_entry.pack(pady=5)
        
        tk.Label(dialog, text="Объем (м3):").pack(pady=5)
        volume_entry = tk.Entry(dialog, width=30)
        volume_entry.insert(0, cargo[3])
        volume_entry.pack(pady=5)
        
        def save():
            try:
                if db.update_cargo(cargo[0], name_entry.get(), int(weight_entry.get()), int(volume_entry.get())):
                    messagebox.showinfo("Успех", "Груз обновлен!")
                    dialog.destroy()
                    self.refresh_cargo()
                else:
                    messagebox.showerror("Ошибка", "Не удалось обновить груз")
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def delete_cargo(self):
        selected = self.cargo_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите груз для удаления")
            return
        cargo = self.cargo_tree.item(selected[0])['values']
        if messagebox.askyesno("Подтверждение", f"Удалить груз '{cargo[1]}'?"):
            if db.delete_cargo(cargo[0]):
                messagebox.showinfo("Успех", "Груз удален!")
                self.refresh_cargo()
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить груз")
    
    # ============================================
    # ВКЛАДКА СТОЯНКИ (МНОГИЕ-КО-МНОГИМ)
    # ============================================
    def create_parking_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Стоянки")
        
        columns = ('Грузовик', 'Парковка', 'Дата начала', 'Дата конца')
        self.parking_tree = ttk.Treeview(tab, columns=columns, show='headings')
        for col in columns:
            self.parking_tree.heading(col, text=col)
            self.parking_tree.column(col, width=200)
        self.parking_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Добавить", command=self.add_parking).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Редактировать", command=self.edit_parking).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.delete_parking).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Обновить", command=self.refresh_parking).pack(side=tk.LEFT, padx=5)
    
    def refresh_parking(self):
        for row in self.parking_tree.get_children():
            self.parking_tree.delete(row)
        data = db.get_all_parking_records()
        for record in data:
            # record = (truck_id, truck_name, parking_name, start_date, end_date)
            self.parking_tree.insert('', tk.END, values=(record[1], record[2], record[3], record[4]))
    
    def add_parking(self):
        trucks = db.get_all_trucks()
        parkings = db.get_all_parking_places()
        
        if not trucks or not parkings:
            messagebox.showwarning("Предупреждение", "Сначала добавьте грузовики и парковки!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить стоянку")
        dialog.geometry("400x350")
        dialog.grab_set()
        
        tk.Label(dialog, text="Грузовик:").pack(pady=5)
        truck_var = tk.StringVar()
        truck_combo = ttk.Combobox(dialog, textvariable=truck_var, width=40)
        truck_combo['values'] = [f"{t[1]} {t[2]} (ID:{t[0]})" for t in trucks]
        truck_combo.pack(pady=5)
        
        tk.Label(dialog, text="Парковка:").pack(pady=5)
        parking_var = tk.StringVar()
        parking_combo = ttk.Combobox(dialog, textvariable=parking_var, width=40)
        parking_combo['values'] = [f"{p[1]} (ID:{p[0]})" for p in parkings]
        parking_combo.pack(pady=5)
        
        tk.Label(dialog, text="Дата начала (ГГГГ-ММ-ДД):").pack(pady=5)
        start_entry = tk.Entry(dialog, width=30)
        start_entry.pack(pady=5)
        
        tk.Label(dialog, text="Дата конца (ГГГГ-ММ-ДД, Enter - пусто):").pack(pady=5)
        end_entry = tk.Entry(dialog, width=30)
        end_entry.pack(pady=5)
        
        def save():
            if not truck_combo.get() or not parking_combo.get() or not start_entry.get():
                messagebox.showerror("Ошибка", "Заполните все обязательные поля")
                return
            truck_id = int(truck_combo.get().split("ID:")[1].rstrip(')'))
            parking_id = int(parking_combo.get().split("ID:")[1].rstrip(')'))
            end_date = end_entry.get() if end_entry.get() else None
            if db.add_parking_record(truck_id, parking_id, start_entry.get(), end_date):
                messagebox.showinfo("Успех", "Стоянка добавлена!")
                dialog.destroy()
                self.refresh_parking()
            else:
                messagebox.showerror("Ошибка", "Не удалось добавить стоянку")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def edit_parking(self):
        selected = self.parking_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите запись для редактирования")
            return
        record = self.parking_tree.item(selected[0])['values']
        # record = (Грузовик, Парковка, Дата начала, Дата конца)
        truck_name = record[0]
        start_date = record[2]
        current_end = record[3] if record[3] != 'до сих пор' else ''
        
        # Находим truck_id
        trucks = db.get_all_trucks()
        truck_id = None
        for t in trucks:
            if f"{t[1]} {t[2]}" == truck_name:
                truck_id = t[0]
                break
        
        if not truck_id:
            messagebox.showerror("Ошибка", "Грузовик не найден")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Редактировать стоянку")
        dialog.geometry("400x180")
        dialog.grab_set()
        
        tk.Label(dialog, text=f"Грузовик: {truck_name}").pack(pady=5)
        tk.Label(dialog, text=f"Дата начала: {start_date}").pack(pady=5)
        tk.Label(dialog, text="Дата конца (ГГГГ-ММ-ДД, Enter - пусто):").pack(pady=5)
        end_entry = tk.Entry(dialog, width=30)
        if current_end:
            end_entry.insert(0, current_end)
        end_entry.pack(pady=5)
        
        def save():
            end_date = end_entry.get() if end_entry.get() else None
            if db.update_parking_record(truck_id, start_date, end_date):
                messagebox.showinfo("Успех", "Стоянка обновлена!")
                dialog.destroy()
                self.refresh_parking()
            else:
                messagebox.showerror("Ошибка", "Не удалось обновить стоянку")
        
        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)
    
    def delete_parking(self):
        selected = self.parking_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите запись для удаления")
            return
        record = self.parking_tree.item(selected[0])['values']
        # record = (Грузовик, Парковка, Дата начала, Дата конца)
        truck_name = record[0]
        start_date = record[2]
        
        # Находим truck_id
        trucks = db.get_all_trucks()
        truck_id = None
        for t in trucks:
            if f"{t[1]} {t[2]}" == truck_name:
                truck_id = t[0]
                break
        
        if not truck_id:
            messagebox.showerror("Ошибка", "Грузовик не найден")
            return
        
        if messagebox.askyesno("Подтверждение", f"Удалить стоянку:\nГрузовик: {truck_name}\nДата начала: {start_date}?"):
            if db.delete_parking_record(truck_id, start_date):
                messagebox.showinfo("Успех", "Стоянка удалена!")
                self.refresh_parking()
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить стоянку")
    
    # ============================================
    # ВКЛАДКА АНАЛИТИКА
    # ============================================
    def create_analytics_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Аналитика")
        
        # Создаем Canvas с прокруткой
        canvas = tk.Canvas(tab)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Запрос 1: Топ-N клиентов
        frame1 = ttk.LabelFrame(scrollable_frame, text="1. Топ-N клиентов по сумме заказов")
        frame1.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(frame1, text="Количество:").pack(side=tk.LEFT, padx=5)
        self.top_n_entry = tk.Entry(frame1, width=10)
        self.top_n_entry.pack(side=tk.LEFT, padx=5)
        ttk.Button(frame1, text="Показать", command=self.show_top_clients).pack(side=tk.LEFT, padx=5)
        
        self.top_clients_text = tk.Text(frame1, height=8, width=90)
        self.top_clients_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Запрос 2: Заказы клиента за период
        frame2 = ttk.LabelFrame(scrollable_frame, text="2. Заказы клиента за период")
        frame2.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(frame2, text="ID клиента:").pack(side=tk.LEFT, padx=5)
        self.client_id_entry = tk.Entry(frame2, width=10)
        self.client_id_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(frame2, text="Начало (ГГГГ-ММ-ДД):").pack(side=tk.LEFT, padx=5)
        self.start_entry = tk.Entry(frame2, width=12)
        self.start_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(frame2, text="Конец (ГГГГ-ММ-ДД):").pack(side=tk.LEFT, padx=5)
        self.end_entry = tk.Entry(frame2, width=12)
        self.end_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(frame2, text="Показать", command=self.show_orders_by_period).pack(side=tk.LEFT, padx=5)
        
        self.orders_period_text = tk.Text(frame2, height=8, width=90)
        self.orders_period_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Запрос 3: Средний вес груза по заказам
        frame3 = ttk.LabelFrame(scrollable_frame, text="3. Средний вес груза по заказам")
        frame3.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(frame3, text="Показать", command=self.show_avg_cargo_weight).pack(side=tk.LEFT, padx=5)
        
        self.avg_cargo_text = tk.Text(frame3, height=8, width=90)
        self.avg_cargo_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Запрос 4: Статистика заказов по месяцам
        frame4 = ttk.LabelFrame(scrollable_frame, text="4. Статистика заказов по месяцам")
        frame4.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(frame4, text="Год (Enter - все данные):").pack(side=tk.LEFT, padx=5)
        self.year_entry = tk.Entry(frame4, width=10)
        self.year_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(frame4, text="Показать", command=self.show_orders_by_month).pack(side=tk.LEFT, padx=5)
        
        self.orders_month_text = tk.Text(frame4, height=8, width=90)
        self.orders_month_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Запрос 5: Загруженность парковок
        frame5 = ttk.LabelFrame(scrollable_frame, text="5. Загруженность парковок (активные стоянки)")
        frame5.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(frame5, text="Показать", command=self.show_parking_occupancy).pack(side=tk.LEFT, padx=5)
        
        self.parking_occupancy_text = tk.Text(frame5, height=6, width=90)
        self.parking_occupancy_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    
    # ============================================
    # МЕТОДЫ АНАЛИТИКИ
    # ============================================
    def show_top_clients(self):
        try:
            n = int(self.top_n_entry.get())
            rows = db.get_top_clients_by_orders(n)
            self.top_clients_text.delete(1.0, tk.END)
            if not rows:
                self.top_clients_text.insert(tk.END, "Нет данных")
                return
            for name, total in rows:
                self.top_clients_text.insert(tk.END, f"{name}: {total:,.2f} руб.\n")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите число")
    
    def show_orders_by_period(self):
        try:
            cid = int(self.client_id_entry.get())
            start = self.start_entry.get()
            end = self.end_entry.get()
            if not start or not end:
                messagebox.showerror("Ошибка", "Введите даты")
                return
            rows = db.get_client_orders_by_period(cid, start, end)
            self.orders_period_text.delete(1.0, tk.END)
            if not rows:
                self.orders_period_text.insert(tk.END, "Нет заказов за этот период")
                return
            for r in rows:
                self.orders_period_text.insert(tk.END, f"Заказ {r[0]}, дата {r[1]}, вес {r[2]} кг, сумма {r[3]:,.2f} руб.\n")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат ID клиента")
    
    def show_avg_cargo_weight(self):
        rows = db.get_avg_cargo_weight_by_order()
        self.avg_cargo_text.delete(1.0, tk.END)
        if not rows:
            self.avg_cargo_text.insert(tk.END, "Нет данных")
            return
        self.avg_cargo_text.insert(tk.END, f"{'ID заказа':<12} {'Кол-во грузов':<15} {'Средний вес':<15} {'Общий вес':<15}\n")
        self.avg_cargo_text.insert(tk.END, "-" * 60 + "\n")
        for r in rows:
            self.avg_cargo_text.insert(tk.END, f"{r[0]:<12} {r[1]:<15} {r[2]:<15.2f} {r[3]:<15.2f}\n")
    
    def show_orders_by_month(self):
        year = self.year_entry.get().strip()
        rows = db.get_orders_stats_by_month(int(year) if year else None)
        self.orders_month_text.delete(1.0, tk.END)
        if not rows:
            self.orders_month_text.insert(tk.END, "Нет данных")
            return
        self.orders_month_text.insert(tk.END, f"{'Месяц':<12} {'Кол-во заказов':<18} {'Общая сумма':<20} {'Средний чек':<15}\n")
        self.orders_month_text.insert(tk.END, "-" * 70 + "\n")
        for r in rows:
            self.orders_month_text.insert(tk.END, f"{r[0]:<12} {r[1]:<18} {r[2]:<20.2f} {r[3]:<15.2f}\n")
    
    def show_parking_occupancy(self):
        rows = db.get_parking_occupancy()
        self.parking_occupancy_text.delete(1.0, tk.END)
        if not rows:
            self.parking_occupancy_text.insert(tk.END, "Нет данных")
            return
        self.parking_occupancy_text.insert(tk.END, f"{'Парковка':<50} {'Текущих грузовиков':<20}\n")
        self.parking_occupancy_text.insert(tk.END, "-" * 70 + "\n")
        for r in rows:
            self.parking_occupancy_text.insert(tk.END, f"{r[0]:<50} {r[1]:<20}\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = CargoDBApp(root)
    root.mainloop()