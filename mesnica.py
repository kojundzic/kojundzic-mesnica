import streamlit as st
import pandas as pd

# Postavke stranice
st.set_page_config(page_title="Kojundžić mesnica", page_icon="🥩", layout="wide")

# --- POPIS PROIZVODA ---
if 'proizvodi' not in st.session_state:
    st.session_state.proizvodi = [
        {"ime": "Kojundžić Kulen", "cijena": 32.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Domaća kobasica", "cijena": 13.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Slanina (špek)", "cijena": 16.50, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Domaći čvarci", "cijena": 22.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Juneći but b.k.", "cijena": 15.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Svinjski file", "cijena": 12.50, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Teleći kotleti", "cijena": 24.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Mljeveno meso", "cijena": 10.00, "jedinica": "kg", "slika": "picsum.photos"},
        {"ime": "Domaća mast", "cijena": 7.00, "jedinica": "kom", "slika": "picsum.photos"},
        {"ime": "Suha rebra", "cijena": 12.00, "jedinica": "kg", "slika": "picsum.photos0"},
        {"ime": "Krvavice", "cijena": 9.00, "jedinica": "kg", "slika": "picsum.photos1"},
        {"ime": "Pečenice", "cijena": 11.00, "jedinica": "kg", "slika": "picsum.photos2"},
        {"ime": "Juneći biftek", "cijena": 50.00, "jedinica": "kg", "slika": "picsum.photos3"},
        {"ime": "Dimljeni buncek", "cijena": 10.50, "jedinica": "kg", "slika": "picsum.photos4"},
        {"ime": "Poklon paket Kojundžić", "cijena": 60.00, "jedinica": "kom", "slika": "picsum.photos5"},
    ]

if 'cart' not in st.session_state:
    st.session_state.cart = []

# --- IZBORNIK ---
st.sidebar.title("Kojundžić Mesnica")
izbor = st.sidebar.radio("Navigacija:", ["Trgovina", "Dobavljači", "Higijena", "O nama", "Kontakt"])

if izbor == "Trgovina":
    st.title("🥩 Kojundžić Online Trgovina")
    col1, col2 = st.columns([2, 1])
    with col1:
        c = st.columns(2)
        for i, p in enumerate(st.session_state.proizvodi):
            with c[i % 2]:
                st.image(p["slika"], use_container_width=True)
                st.subheader(p["ime"])
                st.write(f"{p['cijena']:.2f} € / {p['jedinica']}")
                qty = st.number_input(f"Količina ({p['jedinica']})", min_value=0.0, step=1.0, key=f"q{i}")
                if st.button(f"Dodaj u košaricu", key=f"b{i}"):
                    if qty >= 1:
                        st.session_state.cart.append({"naziv": p["ime"], "qty": qty, "unit": p["jedinica"], "price": qty * p["cijena"]})
                        st.toast(f"Dodano: {p['ime']}")
    with col2:
        st.header("🛒 Košarica")
        total = 0
        for item in st.session_state.cart:
            st.write(f"{item['naziv']} ({item['qty']} {item['unit']}) - {item['price']:.2f} €")
            total += item['price']
        st.subheader(f"Ukupno: {total:.2f} €")
        if total > 0:
            with st.form("dostava"):
                ime = st.text_input("Ime i Prezime")
                adr = st.text_input("Adresa")
                tel = st.text_input("Telefon")
                if st.form_submit_button("NARUČI"):
                    if ime and adr and tel:
                        st.balloons()
                        st.success(f"Hvala na kupovini, {ime}! Kontaktirat ćemo Vas.")
                        st.session_state.cart = []

elif izbor == "Dobavljači":
    st.title("🚜 Naši Dobavljači")
    st.write("Svu stoku kupujemo na malim obiteljskim gospodarstvima u okolici Siska.")

elif izbor == "Higijena":
    st.title("🛡️ Higijena i Sigurnost")
    st.write("Primjenjujemo najviše standarde čistoće u 2026. godini.")

elif izbor == "O nama":
    st.title("📖 O nama")
    st.write("Obiteljska tradicija i domaći okusi.")

elif izbor == "Kontakt":
    st.title("📞 Kontakt")
    st.write("📍 Adresa: Sisak | 📞 Telefon: 091 xxx xxxx")
    map_data = pd.DataFrame({'lat': [45.485], 'lon': [16.373]})
    st.map(map_data)
