import streamlit as st
from datetime import datetime

# Sayfa Ayarları (Şirin bir başlık ve emoji)
st.set_page_config(page_title="Bulut Planlayıcım", page_icon="☁️")

# Özel Tasarım (CSS) - Şirinlik katıyoruz
st.markdown("""
    <style>
    .stApp {
        background-color: #FFF0F5;
    }
    h1 {
        color: #FF69B4;
        font-family: 'Comic Sans MS', cursive;
    }
    .stButton>button {
        background-color: #FFB6C1;
        border-radius: 20px;
        border: none;
        color: white;
    }
    </style>
    """, unsafe_content_type=True)

st.title("🌸 Günlük Şirin Planlayıcım")
st.write(f"Bugün: **{datetime.now().strftime('%d %B %Y')}** - Harika bir gün olacak!")

# Görev Ekleme Alanı
with st.container():
    yeni_gorev = st.text_input("Bugün ne yapmayı planlıyorsun?", placeholder="Örn: Kitap oku...")
    zaman = st.time_input("Saat kaçta hatırlatayım?")
    ekle_butonu = st.button("Listeye Ekle ✨")

# Veri Saklama (Tarayıcı hafızasında tutar)
if 'gorevler' not in st.session_state:
    st.session_state.gorevler = []

if ekle_butonu and yeni_gorev:
    st.session_state.gorevler.append({"gorev": yeni_gorev, "saat": zaman.strftime("%H:%M"), "tamam": False})
    st.balloons() # Şirin bir kutlama efekti!

# Görevleri Listeleme
st.subheader("🎀 Görevlerin")
for i, g in enumerate(st.session_state.gorevler):
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.write(f"⏰ **{g['saat']}** - {g['gorev']}")
    with col2:
        if st.checkbox("Bitti!", key=f"chk_{i}"):
            st.write("🌟")

if not st.session_state.gorevler:
    st.info("Henüz bir görev eklemedin. Hadi başlayalım! ✨")
