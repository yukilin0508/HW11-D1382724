student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("完整學號：", student_id)
print("末三碼：", tail, "資料參數 S：", S)
print("-" * 50)

# === 第三題原始資料 ===
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# === 測試一 ===
print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rid, status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rid, status)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rid, status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    cvr = None
                else:
                    cvr = orders / visits
                print(rid, status, "兌換次數:", orders, "單筆轉換率:", cvr)

print("分類筆數統計：", counts)
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
if total_visits == 0:
    overall_cvr = None
else:
    overall_cvr = total_orders / total_visits
print("加總轉換率：", overall_cvr)
print("-" * 50)

# === 測試二 ===
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rid, status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rid, status)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rid, status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    cvr = None
                else:
                    cvr = orders / visits
                print(rid, status, "兌換次數:", orders, "單筆轉換率:", cvr)

print("分類筆數統計：", counts)
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
if total_visits == 0:
    overall_cvr = None
else:
    overall_cvr = total_orders / total_visits
print("加總轉換率：", overall_cvr)
