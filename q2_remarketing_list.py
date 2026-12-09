student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("完整學號：", student_id)
print("末三碼：", tail, "資料參數 S：", S)
print("-" * 50)

# === 第二題原始資料 ===
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,        "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,        "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,         "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                "unsubscribed": False},
]

# === 測試一 ===
MAX_SENDS = 3
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]

    i += 1
    checked += 1

    if pid in sent_ids:
        status = "重複"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif unsub:
        status = "已退訂"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif cost > remaining:
        status = "預算不足"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    else:
        status = "已發送"
        remaining -= cost
        sent_ids.append(pid)
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

print("成功 ID 清單：", sent_ids)
print("總花費：", BUDGET - remaining)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - checked)
print("-" * 50)

# === 測試二 ===
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]

    i += 1
    checked += 1

    if pid in sent_ids:
        status = "重複"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif unsub:
        status = "已退訂"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif cost > remaining:
        status = "預算不足"
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    else:
        status = "已發送"
        remaining -= cost
        sent_ids.append(pid)
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

print("成功 ID 清單：", sent_ids)
print("總花費：", BUDGET - remaining)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - checked)
