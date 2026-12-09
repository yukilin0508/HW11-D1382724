測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
N = 100 + 724
CPA_LIMIT = 80 + 724
CTR_MIN = 0.02
ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,     "spend": 0,                 "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N,   "clicks": 2*N,   "spend": CPA_LIMIT,         "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N,   "clicks": 2*N,   "spend": 2*CPA_LIMIT,       "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N,   "clicks": N*(1+S%2), "spend": CPA_LIMIT,                    "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N,   "clicks": 3*N,       "spend": 2*CPA_LIMIT + 2*(S%3-1),       "orders": 2},
]
print("門檻", CTR_MIN, CPA_LIMIT)
for ad in ads:
    print(ad)

print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
# 作答格：修正後的程式碼
for ad in ads:
    # 1. 先處理曝光數為 0 的情況，避免除以零錯誤
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        # 計算 CPA，若無訂單則 CPA 為 None
        if ad["orders"] == 0:
            cpa = None
        else:
            cpa = ad["spend"] / ad["orders"]
        
        # 2. 判斷決策：使用短路 and 避免除以零，並優先判斷加碼條件
        if ctr >= CTR_MIN and ad["orders"] > 0 and (ad["spend"] / ad["orders"]) <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"
            print(ad["id"], f"CTR: {ctr}", f"CPA: {cpa}", decision)
            
    CTR_MIN = 0.025
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
# TODO：貼上測試一的完整解題流程，執行並保留輸出。

            
    
