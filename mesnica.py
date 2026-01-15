import streamlit as st
import pandas as pd

# Postavke stranice za 2026.
st.set_page_config(page_title="Kojundžić mesnica", page_icon="🥩", layout="wide")

# --- POPIS PROIZVODA ---
if 'proizvodi' not in st.session_state:
    st.session_state.proizvodi = [
        {"ime": "Kojundžić Kulen", "cijena": 32.00, "jedinica": "kg", "ikona": "🔴"},
        {"ime": "Domaća kobasica", "cijena": 13.00, "jedinica": "kg", "ikona": "🌭"},
        {"ime": "Slanina (špek)", "cijena": 16.50, "jedinica": "kg", "ikona": "🥓"},
        {"ime": "Domaći čvarci", "cijena": 22.00, "jedinica": "kg", "ikona": "🍿"},
        {"ime": "Juneći but b.k.", "cijena": 15.00, "jedinica": "kg", "ikona": "🥩"},
        {"ime": "Svinjski file", "cijena": 12.50, "jedinica": "kg", "ikona": "🍖"},
        {"ime": "Teleći kotleti", "cijena": 24.00, "jedinica": "kg", "ikona": "🦴"},
        {"ime": "Mljeveno meso", "cijena": 10.00, "jedinica": "kg", "ikona": "🥘"},
        {"ime": "Domaća mast", "cijena": 7.00, "jedinica": "kom", "ikona": "🍯"},
        {"ime": "Suha rebra", "cijena": 12.00, "jedinica": "kg", "ikona": "🥓"},
        {"ime": "Krvavice", "cijena": 9.00, "jedinica": "kg", "ikona": "🩸"},
        {"ime": "Pečenice", "cijena": 11.00, "jedinica": "kg", "ikona": "🔥"},
        {"ime": "Juneći biftek", "cijena": 50.00, "jedinica": "kg", "ikona": "🥩"},
        {"ime": "Dimljeni buncek", "cijena": 10.50, "jedinica": "kg", "ikona": "🍖"},
        {"ime": "Poklon paket Kojundžić", "cijena": 60.00, "jedinica": "kom", "ikona": "🎁"},
    ]

if 'cart' not in st.session_state:
    st.session_state.cart = []

# --- IZBORNIK ---
st.sidebar.title("🥩 Kojundžić Meni")
izbor = st.sidebar.radio("Navigacija:", ["Trgovina", "Dobavljači", "Higijena", "O nama", "Kontakt"])

if izbor == "Trgovina":
    st.title("🥩 Kojundžić Online Trgovina")
    st.info("Odaberite minimalno 1 kg ili 1 komad proizvoda.")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        c = st.columns(2)
        for i, p in enumerate(st.session_state.proizvodi):
            with c[i % 2]:
                st.markdown(f"### {p['ikona']} {p['ime']}")
                st.write(f"Cijena: **{p['cijena']:.2f} € / {p['jedinica']}**")
                
                if p["jedinica"] == "kg":
                    qty = st.number_input(f"Količina (kg)", min_value=0.0, step=1.0, key=f"q{i}")
                else:
                    qty = st.number_input(f"Količina (kom)", min_value=0, step=1, key=f"q{i}")
                
                if st.button(f"Dodaj u košaricu", key=f"b{i}"):
                    if qty >= 1:
                        st.session_state.cart.append({"naziv": p["ime"], "qty": qty, "unit": p["jedinica"], "price": qty * p["cijena"]})
                        st.toast(f"Dodano: {p['ime']}", icon="✅")
                    else:
                        st.error("Minimalna količina je 1")
    
    with col2:
        st.header("🛒 Vaša košarica")
        total = 0
        for item in st.session_state.cart:
            st.write(f"**{item['naziv']}** ({item['qty']} {item['unit']}) - {item['price']:.2f} €")
            total += item['price']
        
        st.write("---")
        st.subheader(f"Ukupno: {total:.2f} €")
        
        if total > 0:
            if st.button("🗑️ Isprazni košaricu"):
                st.session_state.cart = []
                st.rerun()
                
            with st.form("dostava"):
                st.write("🚚 **Podaci za dostavu**")
                ime = st.text_input("Ime i Prezime*")
                adr = st.text_input("Adresa (Ulica, Grad)*")
                tel = st.text_input("Broj telefona*")
                nacin = st.selectbox("Plaćanje", ["Pouzećem", "Internet bankarstvo"])
                
                if st.form_submit_button("POŠALJI NARUDŽBU"):
                    if ime and adr and tel:
                        st.balloons()
                        st.success(f"HVALA NA KUPOVINI, {ime}!")
                        st.write("Vaša narudžba je zaprimljena. Kontaktirat ćemo Vas na broj:", tel)
                        st.session_state.cart = []
                    else:
                        st.error("Molimo ispunite sva polja označena zvjezdicom (*).")

elif izbor == "Dobavljači":
    st.title("🚜 Naši Dobavljači")
    st.write("Svu stoku kupujemo na malim obiteljskim gospodarstvima u okolici Siska. Podržavamo domaće!")

elif izbor == "Higijena":
    st.title("🛡️ Higijena i Sigurnost")
    st.write("U 2026. primjenjujemo najstrože HACCP standarde i garantirano svježu dostavu.")

elif izbor == "O nama":
    st.title("📖 O nama")
    st.write("Obiteljska tradicija Kojundžić - meso s domaćim okusom.")

elif izbor == "Kontakt":
    st.title("📞 Kontakt")
    st.write("📍 Adresa: Trg branitelja 1, Sisak")
    st.write("📞 Telefon: 091 xxx xxxx")
    map_data = pd.DataFrame({'lat': [45.485], 'lon': [16.373]})
    st.map(map_data)
