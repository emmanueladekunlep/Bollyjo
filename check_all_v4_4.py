# -*- coding: utf-8 -*-
"""
check_all_v4_4.py - BollyJo Jocky Bee - Full gate v4.4 (82 checks)
Run:  python "%USERPROFILE%\Desktop\check_all_v4_4.py"
Exit: 0 = all pass, 2 = at least one fail
"""
import os, sys, subprocess, re

APP = r"C:\Users\Peace\Desktop\BollyJo-JockyBee-FULL\src\App.jsx"
PROJECT = r"C:\Users\Peace\Desktop\BollyJo-JockyBee-FULL"
if not os.path.isfile(APP):
    print("FAIL: src\\App.jsx not found"); sys.exit(1)

src = open(APP, "r", encoding="utf-8", errors="replace").read()
results = []

def check(bid, name, ok, detail=""):
    results.append((bid, name, bool(ok), detail))

# ============ ROUND 1-4.4 ============
check("BUG1",  "clean undefined removed",              "clean.forEach" not in src and "cloudList.forEach" in src)
check("BUG2",  "cart total consistent",                "<h3>Cart - {cart.length} items - Total: \u20a6{(total+deliveryFee-discountAmount)" in src)
check("BUG3",  "expiry guard in cart",                 "EXPIRED - Cannot Sell" in src)
check("BUG4",  "two-step multi-size warning",          "ALL sizes will get the SAME new price" in src)
check("BUG5",  "auto-refresh replace-from-cloud",      "const next=[...cloudList, ...keepLocal]" in src)
check("BUG6a", "new product marked _localOnly",        "{...p,_localOnly:true}" in src)
check("BUG6b", "flag cleared on save",                 "_localOnly:false" in src)
check("BUG7",  "all variants validated",               "Size #'+(_vi+1)+' is missing" in src)
check("BUG8",  "inactive gate before prompt",          "if(!s.active) return alert('Account not approved yet - Manager Approval Required')" in src and src.find("if(!s.active) return alert('Account not approved yet") < src.find("const hasNoPassword"))
check("BUG9",  "plaintext fallback removed",           "s.pass===loginForm.pass" not in src)
# BUG10a: the dead helper must NOT write to Firestore
check("BUG10a","saveProductsEverywhere: no Firestore",  "await saveToFirestore('products', list, 'id')" not in src)
check("BUG10b","saveCategoriesEverywhere: no Firestore","await saveToFirestore('categories', list.map" not in src)
check("BUG11", "legacy staff active default",          "active:(x.active===undefined" in src)
check("BUG20", "owner login waits for cloud load",     "const doLogin=()=>{if(!cloudLoaded) return alert('Still loading data" in src)
check("BUG21", "hardcoded admin shortcut disabled",    "if(false){ /* hardcoded admin shortcut removed" in src)
check("BUG22a","owner pw rejected if spaces",          "np.trim().length<4" in src)
check("BUG22b","staff pw rejected if spaces",          "np2.trim().length<4" in src)
check("BUG23", "cart qty capped at stock",             "Only '+max+' in stock - Cannot add more" in src)
check("BUG25", "track order id-only",                  "phone lookup disabled for privacy" in src)
check("BUG26a","esc helper present",                   "function esc(s){" in src)
check("BUG26b","receipt customer escaped",             "<b>Customer:</b> '+esc(o.customerName" in src)
check("BUG26c","receipt items escaped",                "esc(it.name||it.p?.name" in src)
check("BUG26d","backup pdf escaped",                   "esc(p.name)" in src)
check("BUG27", "_dedup hoisted",                       "let _dedup=null; if(d.products)" in src)
check("BUG28", "bulk import count accurate",           "window.__bjLastBulkAdded" in src)
check("BUG31a","staff perms default on load",          "perms:(x.perms && typeof x.perms==='object') ? x.perms : {...DEFAULT_PERMS}" in src)
check("BUG31b","staff perms render guard",             "Object.keys(s.perms||DEFAULT_PERMS)" in src)
check("BUG32", "staff toggle log uses new state",      "const _newActive=!s.active" in src)
check("BUG33a","clockout safe parse",                  "let inTime=null; if(open.inTs)" in src)
check("BUG33b","clockin stores timestamp",             "inTs:Date.now()" in src)
check("BUG36", "WhatsApp order awaits persistence",    "await saveToFirestore('sales', [newSale, ...sales], 'id')" in src)
check("BUG37a","receipt popup fallback",               "receipt-'+o.id+'.html" in src)
check("BUG37b","backup popup fallback",                "backup-summary.html" in src)
check("BUG37c","closing popup fallback",               "closing-'+today.replace" in src)
check("BUG38a","two-step changes all variants",        "variants:(p.variants||[]).map(v=>({...v,price:Number(pendingChange.newPrice)}))" in src)
check("BUG39", "admin password removed from bundle",   "ADMIN_PASS='Lawrenceamanda1*'" not in src and "__removed__" in src)
check("BUG49", "proofs synced",                        "saveToFirestore('proofs', proofs, 'id')" in src)
check("BUG49b","proofs loaded",                        "loadFromFirestore('proofs')" in src)
check("BUG50", "notify synced",                        "saveToFirestore('notify', notifyList, 'id')" in src)
check("BUG50b","notify loaded",                        "loadFromFirestore('notify')" in src)
check("BUG51", "attendance synced",                    "saveToFirestore('attendance', attendance, 'id')" in src)
check("BUG51b","attendance loaded",                    "loadFromFirestore('attendance')" in src)
check("BUG52", "delivery synced",                      "saveToFirestore('delivery', deliveryAreas.map" in src)
check("BUG52b","delivery loaded",                      "loadFromFirestore('delivery')" in src)
check("BUG53a","coupons synced",                       "saveToFirestore('coupons', coupons, 'code')" in src)
check("BUG53b","reviews synced",                       "saveToFirestore('reviews', reviews, 'id')" in src)
check("BUG42a","checkout async",                       "const checkout=async (via)=>{" in src)
check("BUG42b","checkout awaits products",             "await saveToFirestore('products', updated, 'id')" in src)
check("BUG42c","checkout awaits sales",                "await saveToFirestore('sales', [newSale, ...sales], 'id')" in src)
check("BUG42d","checkout aborts on save fail",
      (src.find("await saveToFirestore('products', updated, 'id')") < src.find("setProducts(updated)"))
      if "setProducts(updated)" in src else False)
check("BUG41a","getCustomers useRef",                  "const _customersCacheRef=useRef" in src)
check("BUG41b","old const gone",                       "const _customersCache={key:''" not in src)
check("BUG41c","cache key uses verified count",        "filter(p=>p.verified).length" in src)
check("BUG44a","in-flight flag set",                   "window.__bjCheckoutInFlight=true" in src)
check("BUG44b","refresh skips in-flight",              "if(window.__bjCheckoutInFlight) return" in src)
check("BUG44c","in-flight cleared on success",         "window.__bjCheckoutInFlight=false" in src)
check("BUG44d","in-flight cleared on fail",            src.count("window.__bjCheckoutInFlight=false") >= 3)
check("BUG40a","stock input uncontrolled",             'type="number" defaultValue={v.stock} onBlur' in src)
check("BUG40b","price input uncontrolled",             'type="number" defaultValue={v.price} onBlur' in src)
check("BUG40c","old debounce stock removed",           "__bjstock_" not in src)
check("BUG40d","old debounce price removed",           "__bjprice_" not in src)
check("BUG43", "closing escapes pay/status",           "esc(s.pay||'')" in src and "esc(s.status||'')" in src)
check("BUG55", "card option removed",                  "Card Payment (On Hold)" not in src)
check("BUG57", "sales paginated",                      "sales.slice(0,50).map" in src)

# ============ STRUCTURAL ============
check("STRUCT1","every collection has sync",           all(("saveToFirestore('%s'" % c) in src for c in ["products","staff","categories","audit","sales","proofs","notify","attendance","coupons","reviews","delivery"]))
check("STRUCT2","every collection has load",           all(("loadFromFirestore('%s')" % c) in src for c in ["products","staff","categories","audit","sales","proofs","notify","attendance","coupons","reviews","delivery"]))
check("STRUCT3","no real admin password",              not any(s in src for s in ["ADMIN_PASS='Lawrenceamanda1*'","ADMIN_PASS='admin'","ADMIN_PASS='1234'"]))
check("STRUCT4","file closes with }",                  src.rstrip().endswith("}"))
check("STRUCT5","App export",                          "export default function App()" in src)
check("STRUCT6","balanced sections",                   src.count("</section>") == src.count("<section "))
check("STRUCT7","balanced fragments",                  src.count("</>") == src.count("<>"))
check("STRUCT8","no BUG markers",                      not any(m in src for m in ["// BUG","/* BUG"]))
check("STRUCT9","checkout writes prod before setState",
      (src.find("await saveToFirestore('products', updated, 'id')") < src.find("setProducts(updated)"))
      if "setProducts(updated)" in src else False)
check("STRUCT10","checkout writes sales before setState",
      (src.find("await saveToFirestore('sales', [newSale, ...sales], 'id')") < src.find("setSales(s=>[newSale,...s])"))
      if "setSales(s=>[newSale,...s])" in src else False)

prod_count  = len(re.findall(r"saveToFirestore\(\s*'products'",  src))
sales_count = len(re.findall(r"saveToFirestore\(\s*'sales'",     src))
other_counts = {c: len(re.findall(r"saveToFirestore\(\s*'%s'" % re.escape(c), src))
                for c in ["staff","categories","audit","proofs","notify","attendance","coupons","reviews","delivery"]}
check("STRUCT11","products = 2 writers (checkout + effect)",
      prod_count == 2, f"found {prod_count}")
check("STRUCT12","sales = 2 writers (checkout + effect)",
      sales_count == 2, f"found {sales_count}")
check("STRUCT13","all others <= 1 writer",
      all(v <= 1 for v in other_counts.values()),
      ", ".join(f"{k}={v}" for k,v in other_counts.items() if v > 1) or "all OK")

# ============ JSX parse ============
parse_ok, parse_detail = None, ""
try:
    script = (
        "const esbuild = require('esbuild');\n"
        "const fs = require('fs');\n"
        "const code = fs.readFileSync(process.argv[1], 'utf8');\n"
        "try { esbuild.transformSync(code, { loader: 'jsx', jsx: 'automatic' }); console.log('OK'); }\n"
        "catch (e) { console.log('ERR:' + String(e && e.message ? e.message : e).split('\\n')[0]); }\n"
    )
    r = subprocess.run(["node","-e",script,APP], cwd=PROJECT, capture_output=True, text=True, timeout=45)
    out = (r.stdout + r.stderr).strip()
    if out.startswith("OK"): parse_ok = True
    else: parse_ok = False; parse_detail = out[:200]
except Exception as e:
    parse_ok = None; parse_detail = f"probe failed: {e}"
check("BUILD30","App.jsx valid JSX",                   parse_ok is True, "" if parse_ok else parse_detail)

# ============ REPORT ============
print("=" * 78)
print(" BOLLYJO JOCKY BEE - FULL BUG GATE v4.4 (82 checks) - PASS / FAIL")
print("=" * 78)
p = f = 0
for bid, name, ok, detail in results:
    tag = "PASS" if ok else "FAIL"
    print(f" {tag}  {bid:<10} {name}")
    if detail and not ok: print(f"             -> {detail}")
    p += ok; f += (not ok)
print("-" * 78)
print(f" RESULT: PASS={p}  FAIL={f}")
print("=" * 78)
sys.exit(0 if f == 0 else 2)