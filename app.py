import streamlit as st
from datetime import datetime

# Sayfa Ayarları
st.set_page_config(page_title="Bulut Planlayıcım", page_icon="☁️")

# Güncellenmiş Şirinlik Ayarı (Hata veren kısmı düzelttim)
st.markdown("""
    <style>
    .stApp {
        background-color: #FFF0F5;
    }
    h1 {
        color: #FF69B4;
    }
    .stButton>button {
        background-color: #FFB6C1;
        border-radius: 20px;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🌸 Günlük Şirin Planlayıcım")
st.write(f"Bugün: **{datetime.now().strftime('%d %B %Y')}**")

# Görev Ekleme Alanı
yeni_gorev = st.text_input("Bugün ne yapıyoruz?", placeholder="Örn: Kahve iç...")
zaman = st.time_input("Saat kaçta?")
ekle_butonu = st.button("Listeye Ekle ✨")

# Veri Saklama
if 'gorevler' not in st.session_state:
    st.session_state.gorevler = []

if ekle_butonu and yeni_gorev:
    st.session_state.gorevler.append({"gorev": yeni_gorev, "saat": zaman.strftime("%H:%M"), "tamam": False})
    st.balloons()

# Görevleri Listeleme
st.subheader("🎀 Görevlerin")
for i, g in enumerate(st.session_state.gorevler):
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.write(f"⏰ **{g['saat']}** - {g['gorev']}")
    with col2:
        if st.checkbox("Bitti!", key=f"chk_{i}"):
            st.write("🌟")
