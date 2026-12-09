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
