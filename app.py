import streamlit as st
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).parent
IMG = BASE / "images"

st.set_page_config(page_title="Srishylam Biryani Point", page_icon="🍗", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;500;600;700;800&family=Poppins:wght@400;600;700;800&display=swap');
html,body,[class*="css"]{font-family:'Noto Sans Telugu','Poppins',sans-serif}
.stApp{background:#fff8f0}
.block-container{max-width:1450px;padding-top:1.3rem}
.hero{background:linear-gradient(115deg,#210d08,#6e2416 65%,#a84720);padding:34px;border-radius:22px;color:#fff;border:1px solid #d79b4e}
.hero h1{font-size:clamp(27px,4vw,46px);line-height:1.25;color:#fff5e6}
.hero p{color:#ffe1b2;font-size:17px}
.pill{display:inline-block;background:#f5bd55;color:#35180d;border-radius:25px;padding:7px 13px;font-weight:800}
.heading{font-size:27px;font-weight:800;color:#542417;margin:20px 0 4px}
.note{color:#856b5e;margin-bottom:14px}
div[data-testid="stVerticalBlockBorderWrapper"]{background:white;border:1px solid #ead6c4;border-radius:17px;box-shadow:0 5px 17px #4a24110d}
div[data-testid="stVerticalBlockBorderWrapper"] img{border-radius:12px;object-fit:cover}
.itemname{font-size:18px;font-weight:800;color:#3c2117;min-height:48px;padding-top:7px}
.price{font-size:23px;font-weight:800;color:#b6381d}
.label{font-size:12px;color:#876d5d;font-weight:700}
.stButton>button,.stLinkButton>a{border-radius:11px;font-weight:800;min-height:42px}
.footer{background:#29140f;color:#ffeedb;text-align:center;padding:22px;border-radius:18px;margin-top:25px}
</style>
""", unsafe_allow_html=True)

MENU = [
 {"id":"bir_plate","name":"చికెన్ బిర్యానీ ప్లేట్","cat":"బిర్యానీ","price":140,"img":"food_01_chicken_biryani_plate.jpg"},
 {"id":"bir_small","name":"చికెన్ బిర్యానీ స్మాల్","cat":"బిర్యానీ","price":280,"img":"food_02_chicken_biryani_small.jpg"},
 {"id":"bir_family","name":"చికెన్ బిర్యానీ ఫ్యామిలీ ప్యాక్","cat":"బిర్యానీ","price":560,"img":"food_03_chicken_biryani_family.jpg"},
 {"id":"veg_rice","name":"వెజ్ ఫ్రైడ్ రైస్","cat":"ఫ్రైడ్ రైస్","price":70,"half":100,"img":"food_04_veg_fried_rice.jpg"},
 {"id":"egg_rice","name":"ఎగ్ ఫ్రైడ్ రైస్","cat":"ఫ్రైడ్ రైస్","price":80,"half":100,"img":"food_05_egg_fried_rice.jpg"},
 {"id":"chicken_rice","name":"చికెన్ ఫ్రైడ్ రైస్","cat":"ఫ్రైడ్ రైస్","price":90,"half":120,"img":"food_06_chicken_fried_rice.jpg"},
 {"id":"veg_noodles","name":"వెజ్ నూడుల్స్","cat":"నూడుల్స్","price":70,"half":100,"img":"food_07_veg_noodles.jpg"},
 {"id":"egg_noodles","name":"ఎగ్ నూడుల్స్","cat":"నూడుల్స్","price":80,"half":100,"img":"food_08_egg_noodles.jpg"},
 {"id":"chicken_noodles","name":"చికెన్ నూడుల్స్","cat":"నూడుల్స్","price":90,"half":120,"img":"food_09_chicken_noodles.jpg"},
 {"id":"veg_manch","name":"వెజ్ మంచూరియా","cat":"మంచూరియా","price":100,"half":120,"img":"food_10_veg_manchurian.jpg"},
 {"id":"chicken_manch","name":"చికెన్ మంచూరియా","cat":"మంచూరియా","price":150,"half":170,"img":"food_11_chicken_manchurian.jpg"},
]
WA = "917416360622"
if "cart" not in st.session_state: st.session_state.cart = {}

def add(item, size, price):
    key = item["id"] + "|" + size
    if key not in st.session_state.cart:
        st.session_state.cart[key] = {"name":item["name"],"size":size,"price":price,"qty":0}
    st.session_state.cart[key]["qty"] += 1

st.markdown("""
<div class="hero">
 <span class="pill">🍽️ FRESH • HOT • TASTY</span>
 <h1>శ్రీశైలం ఫ్రెండ్లీ & ఫ్యామిలీ<br>బిర్యానీ పాయింట్ & ఫాస్ట్ ఫుడ్ సెంటర్</h1>
 <p><b>రుచి మాది… మజా మీది!</b></p>
 <p>📍 జమ్మికుంట &nbsp; | &nbsp; 📞 7416360622</p>
</div>""", unsafe_allow_html=True)

a,b,c=st.columns(3)
a.metric("🍗 బిర్యానీ","స్పెషల్")
b.metric("🍜 ఫాస్ట్ ఫుడ్","ఫ్రెష్‌గా")
c.metric("📍 లొకేషన్","జమ్మికుంట")

st.markdown('<div class="heading">🍴 మా ఫుడ్ మెనూ</div>',unsafe_allow_html=True)
st.markdown('<div class="note">ప్రతి వంటకానికి ప్రత్యేక ఫోటో, స్పష్టమైన ధరలు. మీకు నచ్చిన ఐటమ్‌ను కార్ట్‌లో చేర్చండి.</div>',unsafe_allow_html=True)
cats=["అన్ని"]+list(dict.fromkeys(x["cat"] for x in MENU))
f1,f2=st.columns([1,2])
with f1: chosen=st.selectbox("కేటగిరీ ఎంచుకోండి",cats)
with f2: search=st.text_input("🔎 వంటకం వెతకండి",placeholder="ఉదా: చికెన్ బిర్యానీ")
items=[x for x in MENU if (chosen=="అన్ని" or x["cat"]==chosen) and search.strip().lower() in x["name"].lower()]
if not items: st.info("వంటకం కనిపించలేదు. మరో పేరు ప్రయత్నించండి.")

for start in range(0,len(items),3):
    row=st.columns(3,gap="large")
    for col,item in zip(row,items[start:start+3]):
        with col:
            with st.container(border=True):
                p=IMG/item["img"]
                if p.exists(): st.image(str(p),use_container_width=True)
                else: st.error("చిత్రం దొరకలేదు: "+item["img"])
                st.markdown(f'<div class="itemname">{item["name"]}</div>',unsafe_allow_html=True)
                st.caption("🍽️ "+item["cat"])
                st.divider()
                if "half" in item:
                    x,y=st.columns(2)
                    with x:
                        st.markdown('<div class="label">ఫుల్ ప్లేట్</div>',unsafe_allow_html=True)
                        st.markdown(f'<div class="price">₹{item["price"]}</div>',unsafe_allow_html=True)
                        if st.button("＋ ఫుల్ చేర్చు",key="f_"+item["id"],use_container_width=True):
                            add(item,"ఫుల్",item["price"]); st.toast("ఫుల్ ప్లేట్ కార్ట్‌లో చేరింది")
                    with y:
                        st.markdown('<div class="label">హాఫ్ ప్లేట్</div>',unsafe_allow_html=True)
                        st.markdown(f'<div class="price">₹{item["half"]}</div>',unsafe_allow_html=True)
                        if st.button("＋ హాఫ్ చేర్చు",key="h_"+item["id"],use_container_width=True):
                            add(item,"హాఫ్",item["half"]); st.toast("హాఫ్ ప్లేట్ కార్ట్‌లో చేరింది")
                else:
                    st.markdown('<div class="label">ధర</div>',unsafe_allow_html=True)
                    st.markdown(f'<div class="price">₹{item["price"]}</div>',unsafe_allow_html=True)
                    if st.button("＋ కార్ట్‌లో చేర్చు",key="a_"+item["id"],use_container_width=True):
                        add(item,"ప్యాక్",item["price"]); st.toast("కార్ట్‌లో చేరింది")

st.divider()
st.markdown('<div class="heading">🛒 మీ ఆర్డర్ కార్ట్</div>',unsafe_allow_html=True)
if st.session_state.cart:
    total=sum(v["price"]*v["qty"] for v in st.session_state.cart.values())
    for key,v in list(st.session_state.cart.items()):
        c1,c2,c3=st.columns([5,2,1])
        c1.write(f"**{v['name']} ({v['size']})**")
        c2.write(f"₹{v['price']} × {v['qty']} = **₹{v['price']*v['qty']}**")
        if c3.button("తొలగించు",key="rm_"+key):
            del st.session_state.cart[key]; st.rerun()
    st.subheader(f"మొత్తం బిల్లు: ₹{total}")
    customer=st.text_input("మీ పేరు (ఐచ్ఛికం)")
    notes=st.text_area("ప్రత్యేక సూచనలు (ఐచ్ఛికం)")
    lines=[f"{v['name']} ({v['size']}) x {v['qty']} = ₹{v['price']*v['qty']}" for v in st.session_state.cart.values()]
    msg="నమస్కారం! నా ఆర్డర్:\n"+"\n".join(lines)+f"\nమొత్తం: ₹{total}\nపేరు: {customer or '-'}\nసూచనలు: {notes or '-'}"
    st.link_button("📲 WhatsApp ద్వారా ఆర్డర్ పంపండి",f"https://wa.me/{WA}?text={quote(msg)}",use_container_width=True)
    if st.button("కార్ట్ ఖాళీ చేయండి"):
        st.session_state.cart={}; st.rerun()
else:
    st.info("మెనూలో మీకు నచ్చిన వంటకాన్ని కార్ట్‌లో చేర్చండి.")

st.markdown("""
<div class="footer">
 <b style="font-size:20px">శ్రీశైలం ఫ్రెండ్లీ & ఫ్యామిలీ బిర్యానీ పాయింట్</b><br>
 ఫాస్ట్ ఫుడ్ సెంటర్ • జమ్మికుంట<br>
 📞 7416360622 &nbsp; | &nbsp; రుచి మాది… మజా మీది!
</div>""",unsafe_allow_html=True)
with st.expander("ధరల గురించి గమనిక"):
    st.write("మీరు ఇచ్చిన ధరలనే మెనూలో చేర్చాం. ప్రచురించే ముందు ధరలను ఒకసారి నిర్ధారించండి.")
