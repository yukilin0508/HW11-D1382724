 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]
print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)

print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
# 作答格：補完 while 主體，保留下列初始化。
remaining = BUDGET
sent_ids = []
i = 0
checked = 0
# TODO：while、索引更新、break、continue、判斷與輸出。
# TODO：最後輸出成功 ID、總花費、剩餘、已檢查、未檢查筆數。

MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
# TODO：貼上測試一的完整解題流程，執行並保留輸出。
