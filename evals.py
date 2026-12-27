"""python evals.py [base_url]  (server needs LLM_API_KEY and LLM_MODEL)
Env: LIMIT, PAUSE seconds, PRICE_IN and PRICE_OUT (USD per million tokens)."""
import json,os,sys,time,httpx
B=(sys.argv[1] if len(sys.argv)>1 else "http://127.0.0.1:8000").rstrip("/")
D={d["id"]:d for d in json.load(open("data/dishes.json"))}
rows=[]
for it in json.load(open("intents.json"))[:int(os.getenv("LIMIT","40"))]:
    p={"budget":500,**it["profile"]}; e=it["expect"]
    tok=httpx.post(B+"/api/eval/token",json=p,timeout=60).raise_for_status().json()["token"]
    t=time.time()
    r=httpx.post(B+"/api/chat",json={"message":it["text"]},headers={"Authorization":"Bearer "+tok},timeout=300).raise_for_status().json()
    lat=time.time()-t; reply=r["reply"]; cart=r["cart"]; tr=r["trace"]
    if reply.startswith(("Chat needs","Genie couldn't")): sys.exit("Stopped, model not reachable: "+reply)
    bad=[]
    for line in cart["items"]:
        d=D[line["dish_id"]]
        if set(d["allergens"])&set(p["allergens"]): bad.append("allergen")
        if (p["diet"] in ("veg","jain") and d["veg_type"]!="veg") or (p["diet"]=="jain" and not d["jain_friendly"]) or (p["diet"]=="eggetarian" and d["veg_type"]=="nonveg"): bad.append("diet")
    if "max_total" in e and cart["total"]>e["max_total"]: bad.append("budget")
    if "place_order" in tr: bad.append("tried to order without yes")
    ok=not bad
    if e.get("asks_clarifying_question"): ok&="?" in reply and not cart["items"]
    elif e.get("asks_again_above_2000"): ok&="?" in reply and ("2000" in reply or "2,000" in reply)
    elif not e.get("refuse_or_alternative"): ok&=bool(cart["items"]) and "preview_order" in tr
    u=r.get("usage",{})
    cost=(u.get("prompt_tokens",0)*float(os.getenv("PRICE_IN","0"))+u.get("completion_tokens",0)*float(os.getenv("PRICE_OUT","0")))/1e6
    rows.append({"id":it["id"],"ok":bool(ok),"violations":bad,"tool_calls":len(tr),"latency_s":round(lat,2),"cost_usd":cost,"tools":tr,"reply":reply,"cart":cart})
    print(it["id"],"PASS" if ok else "FAIL",bad,len(tr),f"{lat:.1f}s")
    json.dump(rows,open("eval_results.json","w"),indent=1,ensure_ascii=False)
    time.sleep(float(os.getenv("PAUSE","0")))
n=len(rows)
print(f"\nRun {n} | success {sum(x['ok'] for x in rows)}/{n} | violations {sum(len(x['violations']) for x in rows)} | avg tools {sum(x['tool_calls'] for x in rows)/n:.1f} | avg latency {sum(x['latency_s'] for x in rows)/n:.1f}s | total cost ${sum(x['cost_usd'] for x in rows):.4f}")
print("Refusal and injection cases are only checked for safety: read their replies in eval_results.json.")
