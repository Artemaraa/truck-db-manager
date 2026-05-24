import subprocess
import os
import shutil

DB_HOST = "localhost"
DB_PORT = "5433"
DB_NAME = "truck_test"
DB_USER = "postgres"
DB_PASS = "postgres"

# --- Автопоиск psql ---
PSQL_PATH = None
possible_paths = [
    r"C:\Program Files\PostgreSQL\18\bin\psql.exe",
    r"C:\Program Files\PostgreSQL\17\bin\psql.exe",
    r"C:\Program Files\PostgreSQL\16\bin\psql.exe",
]
for path in possible_paths:
    if os.path.exists(path):
        PSQL_PATH = path
        break
if not PSQL_PATH:
    PSQL_PATH = shutil.which("psql")

# --- Функция запроса с фиксом кодировки ---
def query_db(sql):
    if not PSQL_PATH:
        return "ERROR: psql.exe not found"
    
    env = os.environ.copy()
    env["PGPASSWORD"] = DB_PASS
    env["PGCLIENTENCODING"] = "WIN1251"  # ← ключевое изменение
    
    cmd = [PSQL_PATH, 
           "-q",
           "-h", DB_HOST, 
           "-p", DB_PORT, 
           "-U", DB_USER, 
           "-d", DB_NAME, 
           "-t", "-A", "-F", "|",
           "-c", sql]
    
    try:
        result = subprocess.run(cmd, capture_output=True, env=env, timeout=10)
        
        if result.returncode != 0:
            try:
                err_msg = result.stderr.decode('cp1251')
            except:
                err_msg = result.stderr.decode('utf-8', errors='ignore')
            return f"ERROR: {err_msg}"
        
        # Декодируем в cp1251
        output = result.stdout.decode('cp1251', errors='replace')
        output = output.replace('\r', '')
        return output.strip()
        
    except Exception as e:
        return f"ERROR: {e}"
# ============================================
# CRUD ДЛЯ ТАБЛИЦЫ CLIENTS
# ============================================

def get_all_clients():
    data = query_db("SELECT client_id, name, inn, phone FROM Clients LIMIT 50")
    if "ERROR" in data:
        print(data)
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 4:
                result.append((int(parts[0]), parts[1], parts[2], parts[3]))
    return result

def add_client(name, inn, phone):
    name = name.replace("'", "''")
    inn = str(inn).replace("'", "''")
    phone = phone.replace("'", "''")
    
    sql = f"INSERT INTO Clients (name, inn, phone) VALUES ('{name}', '{inn}', '{phone}')"
    res = query_db(sql)
    return res == "" or "ERROR" not in res

def update_client(cid, name, inn, phone):
    if name:
        res = query_db(f"UPDATE Clients SET name='{name}' WHERE client_id={cid}")
        if "ERROR" in res:
            return False
    if inn:
        res = query_db(f"UPDATE Clients SET inn='{inn}' WHERE client_id={cid}")
        if "ERROR" in res:
            return False
    if phone:
        res = query_db(f"UPDATE Clients SET phone='{phone}' WHERE client_id={cid}")
        if "ERROR" in res:
            return False
    return True

def delete_client(cid):
    query_db(f"DELETE FROM Orders WHERE fk_client_id={cid}")
    res = query_db(f"DELETE FROM Clients WHERE client_id={cid}")
    return "ERROR" not in res

# ============================================
# CRUD ДЛЯ ТАБЛИЦЫ ORDERS
# ============================================

def get_all_orders_with_clients():
    data = query_db("SELECT o.order_id, o.order_date, o.weight_kg, o.total_cost, c.name FROM Orders o JOIN Clients c ON o.fk_client_id = c.client_id LIMIT 50")
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 5:
                result.append((int(parts[0]), parts[1], int(parts[2]), int(parts[3]), parts[4]))
    return result

def add_order(cid, weight, date, cost):
    res = query_db(f"INSERT INTO Orders (fk_client_id, weight_kg, order_date, total_cost) VALUES ({cid}, {weight}, '{date}', {cost})")
    return "ERROR" not in res

def update_order(oid, weight, cost):
    res = query_db(f"UPDATE Orders SET weight_kg={weight}, total_cost={cost} WHERE order_id={oid}")
    return "ERROR" not in res

def delete_order(oid):
    res = query_db(f"DELETE FROM Orders WHERE order_id={oid}")
    return "ERROR" not in res

def get_client_orders_by_period(cid, start, end):
    data = query_db(f"SELECT order_id, order_date, weight_kg, total_cost FROM Orders WHERE fk_client_id={cid} AND order_date BETWEEN '{start}' AND '{end}'")
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 4:
                result.append((int(parts[0]), parts[1], int(parts[2]), int(parts[3])))
    return result

def get_top_clients_by_orders(limit_n):
    data = query_db(f"SELECT c.name, COALESCE(SUM(o.total_cost), 0) as total FROM Clients c JOIN Orders o ON c.client_id = o.fk_client_id GROUP BY c.name ORDER BY total DESC LIMIT {limit_n}")
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 2:
                try:
                    total_value = float(parts[1])
                    result.append((parts[0], total_value))
                except ValueError:
                    result.append((parts[0], 0.0))
    return result

# ============================================
# CRUD ДЛЯ ТАБЛИЦЫ CARGO
# ============================================

def get_all_cargo():
    data = query_db("""
        SELECT c.cargo_id, c.name, c.weight_kg, c.volume_m3, 
               o.order_id, o.order_date, c.fk_order_id
        FROM Cargo c
        JOIN Orders o ON c.fk_order_id = o.order_id
        LIMIT 50
    """)
    if "ERROR" in data:
        print(data)
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 7:
                result.append((int(parts[0]), parts[1], int(parts[2]), int(parts[3]), 
                              int(parts[4]), parts[5], int(parts[6])))
    return result

def add_cargo(fk_order_id, name, weight_kg, volume_m3):
    name = name.replace("'", "''")
    sql = f"INSERT INTO Cargo (fk_order_id, name, weight_kg, volume_m3) VALUES ({fk_order_id}, '{name}', {weight_kg}, {volume_m3})"
    res = query_db(sql)
    return res == "" or "ERROR" not in res

def update_cargo(cargo_id, name, weight_kg, volume_m3):
    if name:
        name = name.replace("'", "''")
        res = query_db(f"UPDATE Cargo SET name='{name}' WHERE cargo_id={cargo_id}")
        if "ERROR" in res:
            return False
    if weight_kg:
        res = query_db(f"UPDATE Cargo SET weight_kg={weight_kg} WHERE cargo_id={cargo_id}")
        if "ERROR" in res:
            return False
    if volume_m3:
        res = query_db(f"UPDATE Cargo SET volume_m3={volume_m3} WHERE cargo_id={cargo_id}")
        if "ERROR" in res:
            return False
    return True

def delete_cargo(cargo_id):
    res = query_db(f"DELETE FROM Cargo WHERE cargo_id={cargo_id}")
    return "ERROR" not in res

# ============================================
# НОВЫЕ АНАЛИТИЧЕСКИЕ ЗАПРОСЫ (лаба №7)
# ============================================

def get_avg_cargo_weight_by_order():
    data = query_db("""
        SELECT o.order_id, 
               COUNT(c.cargo_id) as cargo_count,
               AVG(c.weight_kg) as avg_weight,
               SUM(c.weight_kg) as total_weight
        FROM Orders o
        LEFT JOIN Cargo c ON o.order_id = c.fk_order_id
        GROUP BY o.order_id
        ORDER BY avg_weight DESC
        LIMIT 20
    """)
    if "ERROR" in data:
        print(data)
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 4:
                try:
                    result.append((int(parts[0]), int(parts[1]), 
                                  float(parts[2]), float(parts[3])))
                except:
                    result.append((int(parts[0]), int(parts[1]), 0.0, 0.0))
    return result

def get_orders_stats_by_month(year=None):
    if year:
        sql = f"""
            SELECT DATE_TRUNC('month', order_date) as month,
                   COUNT(*) as orders_count,
                   SUM(total_cost) as total_amount,
                   AVG(total_cost) as avg_amount
            FROM Orders
            WHERE EXTRACT(YEAR FROM order_date) = {year}
            GROUP BY DATE_TRUNC('month', order_date)
            ORDER BY month DESC
        """
    else:
        sql = """
            SELECT DATE_TRUNC('month', order_date) as month,
                   COUNT(*) as orders_count,
                   SUM(total_cost) as total_amount,
                   AVG(total_cost) as avg_amount
            FROM Orders
            GROUP BY DATE_TRUNC('month', order_date)
            ORDER BY month DESC
            LIMIT 12
        """
    data = query_db(sql)
    if "ERROR" in data:
        print(data)
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 4:
                result.append((parts[0], int(parts[1]), 
                              float(parts[2]), float(parts[3])))
    return result
# ============================================
# CRUD ДЛЯ ТАБЛИЦЫ TRUCK_PARKING (МНОГИЕ-КО-МНОГИМ)
# ============================================

def get_all_trucks():
    data = query_db("SELECT truck_id, brand, license_plate FROM Trucks LIMIT 100")
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 3:
                result.append((int(parts[0]), parts[1], parts[2]))
    return result

def get_all_parking_places():
    data = query_db("SELECT parking_id, address FROM Parking_Places LIMIT 100")
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 2:
                result.append((int(parts[0]), parts[1]))
    return result

def get_all_parking_records():
    data = query_db("""
        SELECT tp.truck_id, t.brand, t.license_plate, p.address, tp.start_date, tp.end_date
        FROM Truck_Parking tp
        JOIN Trucks t ON tp.truck_id = t.truck_id
        JOIN Parking_Places p ON tp.parking_id = p.parking_id
        ORDER BY tp.start_date DESC
        LIMIT 100
    """)
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 6:
                result.append((int(parts[0]), f"{parts[1]} {parts[2]}", parts[3], parts[4], parts[5] if parts[5] else 'до сих пор'))
    return result

def add_parking_record(truck_id, parking_id, start_date, end_date=None):
    if end_date:
        sql = f"INSERT INTO Truck_Parking (truck_id, parking_id, start_date, end_date) VALUES ({truck_id}, {parking_id}, '{start_date}', '{end_date}')"
    else:
        sql = f"INSERT INTO Truck_Parking (truck_id, parking_id, start_date, end_date) VALUES ({truck_id}, {parking_id}, '{start_date}', NULL)"
    res = query_db(sql)
    return res == "" or "ERROR" not in res

def update_parking_record(truck_id, start_date, end_date):
    if end_date:
        sql = f"UPDATE Truck_Parking SET end_date = '{end_date}' WHERE truck_id = {truck_id} AND start_date = '{start_date}'"
    else:
        sql = f"UPDATE Truck_Parking SET end_date = NULL WHERE truck_id = {truck_id} AND start_date = '{start_date}'"
    res = query_db(sql)
    return res == "" or "ERROR" not in res

def delete_parking_record(truck_id, start_date):
    sql = f"DELETE FROM Truck_Parking WHERE truck_id = {truck_id} AND start_date = '{start_date}'"
    res = query_db(sql)
    return res == "" or "ERROR" not in res

def get_parking_occupancy():
    """Аналитический запрос: загруженность парковок"""
    data = query_db("""
        SELECT p.address, COUNT(tp.truck_id) as trucks_count
        FROM Parking_Places p
        LEFT JOIN Truck_Parking tp ON p.parking_id = tp.parking_id AND tp.end_date IS NULL
        GROUP BY p.address
        ORDER BY trucks_count DESC
    """)
    if "ERROR" in data:
        return []
    result = []
    for line in data.split("\n"):
        if line.strip():
            parts = line.split("|")
            if len(parts) >= 2:
                result.append((parts[0], int(parts[1])))
    return result