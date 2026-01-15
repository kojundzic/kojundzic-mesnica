echo "# kojundzic-mesnica" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/kojundzic/kojundzic-mesnica.git
git push -u origin mainecho "# kojundzic-mesnica" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/kojundzic/kojundzic-mesnica.git
git push -u origin mainimport streamlit as st
import pandas as pd

# Postavke stranice za 2026. godinu
st.set_page_config(
    page_title="Kojundžić mesnica i prerada mesa", 
    page_icon="🥩", 
    layout="wide"
)

# --- DIZAJN I STIL ---
st.markdown("""
    <style>
    .main { background-color: #fcfcfc; }
    .stButton>button { width: 100%; border-radius: 8px; height: 3em; background-color: #9e1a1a; color: white; font-weight: bold; }
    h1, h2, h3 { color: #9e1a1a; font-family: 'Arial'; }
    .stNumberInput { border: 1px solid #9e1a1a; }
    </style>
    """, unsafe_allow_index=True)

# --- POPIS 15 PROIZVODA ---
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

# Inicijalizacija košarice
if 'cart' not in st.session_state:
    st.session_state.cart = []

# --- BOČNI IZBORNIK ---
st.sidebar.title("Kojundžić Mesnica")
izbor = st.sidebar.radio("Navigacija:", 
    ["Trgovina & Narudžba", "Dobavljači", "Higijena i Sigurnost", "O nama", "Lokacija i Kontakt"])

# --- 1. STRANICA: TRGOVINA ---
if izbor == "Trgovina & Narudžba":
    st.title("🥩 Kojundžić Online Trgovina")
    st.markdown("#### *Tradicionalna kvaliteta iz okolice Siska na Vašem stolu.*")
    
    col_proizvodi, col_kosarica = st.columns([2, 1])
    
    with col_proizvodi:
        cols = st.columns(2)
        for i, p in enumerate(st.session_state.proizvodi):
            with cols[i % 2]:
                st.image(p["slika"], use_container_width=True)
                st.subheader(p["ime"])
                st.write(f"Cijena: **{p['cijena']:.2f} € / {p['jedinica']}**")
                
                if p["jedinica"] == "kg":
                    qty = st.number_input(f"Količina (kg) - {p['ime']}", min_value=0.0, step=0.5, key=f"qty_{i}")
                else:
                    qty = st.number_input(f"Količina (kom) - {p['ime']}", min_value=0, step=1, key=f"qty_{i}")
                
                if st.button(f"Dodaj u košaricu", key=f"btn_{i}"):
                    if qty >= 1:
                        st.session_state.cart.append({
                            "naziv": p["ime"], 
                            "kolicina": qty, 
                            "jedinica": p["jedinica"], 
                            "iznos": qty * p["cijena"]
                        })
                        st.toast(f"Dodano: {p['ime']}", icon="✅")
                    else:
                        st.error("Minimalna količina je 1!")

    with col_kosarica:
        st.header("🛒 Vaša košarica")
        if not st.session_state.cart:
            st.write("Košarica je prazna.")
        else:
            suma = 0
            for stavka in st.session_state.cart:
                st.write(f"**{stavka['naziv']}** ({stavka['kolicina']} {stavka['jedinica']})")
                st.write(f"{stavka['iznos']:.2f} €")
                suma += stavka['iznos']
            st.divider()
            st.subheader(f"UKUPNO: {suma:.2f} €")
            
            if st.button("🗑️ Isprazni košaricu"):
                st.session_state.cart = []
                st.rerun()

            st.write("---")
            st.subheader("🚚 Podaci za dostavu")
            with st.form("dostava_forma"):
                ime_prezime = st.text_input("Ime i Prezime*")
                adresa_stanovanja = st.text_input("Adresa i grad*")
                broj_tel = st.text_input("Broj telefona*")
                nacin_placanja = st.radio("Plaćanje", ["Pouzećem", "Internet bankarstvo"])
                
                potvrdi = st.form_submit_button("POŠALJI NARUDŽBU")
                
                if potvrdi:
                    if ime_prezime and adresa_stanovanja and broj_tel:
                        # EFEKT ZAHVALE
                        st.balloons()
                        st.success(f"✅ HVALA NA KUPOVINI, {ime_prezime}!")
                        st.markdown(f"""
                        ### Vaša narudžba je uspješno zaprimljena! 🥩
                        
                        **Što dalje?**
                        * Naš mesar upravo priprema Vaše proizvode.
                        * Kontaktirat ćemo Vas na broj **{broj_tel}** radi potvrde dostave.
                        * Dostava stiže na adresu: **{adresa_stanovanja}**.
                        
                        Hvala Vam što podržavate lokalnu proizvodnju iz **okolice Siska**!
                        """)
                        st.session_state.cart = [] # Resetiranje košarice
                    else:
                        st.warning("Molimo ispunite polja označena sa *.")

# --- 2. STRANICA: DOBAVLJAČI ---
elif izbor == "Dobavljači":
    st.title("🚜 Naši Dobavljači")
    st.write("""
    ### Od malih OPG-ova do Vašeg stola
    U Mesnici Kojundžić vjerujemo u lokalno. Svu stoku nabavljamo isključivo na:
    * **Malim obiteljskim gospodarstvima u okolici Siska.**
    * Pašnjacima sisačke Posavine gdje životinje borave na otvorenom.
    
    Time osiguravamo vrhunski okus mesa i podržavamo naše domaće poljoprivrednike.
    """)
    st.image("picsum.photos", use_container_width=True)

# --- 3. STRANICA: HIGIJENA ---
elif izbor == "Higijena i Sigurnost":
    st.title("🛡️ Higijena i Sigurnost")
    st.write("""
    Vaša sigurnost nam je na prvom mjestu. 
    * **Standardi 2026:** Primjenjujemo najnovije HACCP protokole.
    * **Čistoća:** Naša prerada se dezinficira svakodnevno.
    * **Svježina:** Meso se reže i pakira tek nakon što primimo Vašu narudžbu.
    * **Hladni lanac:** Dostava se vrši u rashladnim torbama kako bi meso ostalo savršeno.
    """)
    st.info("Kvaliteta potvrđena redovitim inspekcijama i laboratorijskim nalazima.")

# --- 4. STRANICA: O NAMA ---
elif izbor == "O nama":
    st.title("📖 O nama")
    st.write("""
    **Mesnica i prerada mesa Kojundžić** obiteljski je obrt s dugom tradicijom. 
    Naš cilj je sačuvati stare okuse kulena, kobasice i špeka, onako kako su to radili naši stari – uz prirodni dim bukovog drveta i domaću sol.
    """)
    st.image("picsum.photos", use_container_width=True)

# --- 5. STRANICA: LOKACIJA ---
elif izbor == "Lokacija i Kontakt":
    st.title("📞 Kontakt i Lokacija")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Gdje se nalazimo?")
        st.write("📍 **Adresa:** Trg branitelja 1, 44000 Sisak")
        st.write("📞 **Telefon:** 09x xxx xxxx")
        st.write("✉️ **Email:** info@mesnica-kojundzic.hr")
        st.write("⏰ **Radno vrijeme:** Pon-Sub: 07:00 - 15:00")
    with col2:
        # Prikaz mape Siska
        sisak_map = pd.DataFrame({'lat': [45.485], 'lon': [16.373]})
        st.map(sisak_map)

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 Kojundžić Mesnica | Sisak")
