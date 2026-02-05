import streamlit as st
import urllib.parse

# Sayfa Ayarları
st.set_page_config(page_title="Fiyat Radarı | Ultimate Asistan", page_icon="💎", layout="wide")

# --- GELİŞMİŞ UI TASARIMI ---
st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at top right, #1a2a6c, #b21f1f, #fdbb2d);
        background-attachment: fixed;
    }
    .main-card {
        background: rgba(0, 0, 0, 0.6);
        padding: 30px;
        border-radius: 25px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(15px);
        color: white;
    }
    .stat-box {
        background: rgba(255, 255, 255, 0.1);
        padding: 15px;
        border-radius: 15px;
        text-align: center;
        border: 1px solid #60A5FA;
    }
    div.stButton > button {
        background: linear-gradient(45deg, #00c6ff, #0072ff);
        color: white; border: none; font-weight: bold; border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- YAN PANEL (GELİŞMİŞ ÖZELLİKLER) ---
with st.sidebar:
    st.title("🛡️ Asistan Paneli")
    search_query = st.text_input("🔍 Ürün Ara", placeholder="Örn: Samsung S24 Ultra")

    st.divider()

    st.subheader("💰 Döviz Hesaplayıcı")
    usd_rate = st.number_input("Anlık Dolar Kuru (Tahmini)", value=34.50)
    st.info(f"Yurt dışı 1000$ olan ürün: **{(1000 * usd_rate):,.0f} TL**")

    st.divider()

    st.subheader("🚀 Hızlı Filtreler")
    if st.button("📱 Sadece Telefonlar"):
        search_query = "Akıllı Telefon"
    if st.button("💻 Oyuncu Laptopları"):
        search_query = "RTX Laptop"

    st.divider()
    st.write("📌 **Not:** Fiyatları karşılaştırırken kargo ücretlerini kontrol etmeyi unutmayın.")

# --- ANA EKRAN ---
if not search_query:
    st.markdown("""
        <div style='text-align: center; padding: 50px;'>
            <h1 style='font-size: 60px; color: white; text-shadow: 2px 2px 10px rgba(0,0,0,0.5);'>FİYAT RADARI <span style='color: #60A5FA;'>ULTIMATE</span></h1>
            <p style='font-size: 20px; color: #ddd;'>Türkiye'nin en kapsamlı pazar yeri tarayıcısı yayında!</p>
        </div>
    """, unsafe_allow_html=True)

    # Tanıtım Özellikleri
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("<div class='stat-box'><h3>8+ Mağaza</h3><p>Trendyol'dan Amazon'a her yer.</p></div>",
                    unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='stat-box'><h3>Sıfır Manipülasyon</h3><p>Doğrudan kaynağa gidin.</p></div>",
                    unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='stat-box'><h3>Ücretsiz</h3><p>Her zaman açık ve hızlı.</p></div>",
                    unsafe_allow_html=True)

else:
    st.markdown(f"<h2 style='color: white;'>🔎 '{search_query}' İçin Sonuçlar</h2>", unsafe_allow_html=True)

    encoded_query = urllib.parse.quote(search_query)

    # Mağaza Verileri (Kategorize Edilmiş)
    stores = {
        "Popüler": {
            "Trendyol": f"https://www.trendyol.com/sr?q={encoded_query}",
            "Hepsiburada": f"https://www.hepsiburada.com/ara?q={encoded_query}",
            "Amazon TR": f"https://www.amazon.com.tr/s?k={encoded_query}",
            "N11": f"https://www.n11.com/arama?q={encoded_query}"
        },
        "Alternatif": {
            "Pazarama": f"https://www.pazarama.com/arama?q={encoded_query}",
            "Çiçeksepeti": f"https://www.ciceksepeti.com/arama?query={encoded_query}",
            "PTTAVM": f"https://www.pttavm.com/arama?q={encoded_query}"
        },
        "Karşılaştırma": {
            "Akakçe": f"https://www.akakce.com/arama/?q={encoded_query}",
            "Cimri": f"https://www.cimri.com/arama?q={encoded_query}"
        }
    }

    # Tab yapısı ile daha temiz bir görünüm
    t1, t2, t3 = st.tabs(["🔥 En Çok Tercih Edilenler", "🏢 Diğer Mağazalar", "📊 Karşılaştırma Siteleri"])

    with t1:
        cols = st.columns(4)
        for i, (name, url) in enumerate(stores["Popüler"].items()):
            with cols[i]:
                st.markdown(f"<div class='stat-box'><b>{name}</b></div>", unsafe_allow_html=True)
                st.link_button("Mağazaya Git", url)

    with t2:
        cols = st.columns(3)
        for i, (name, url) in enumerate(stores["Alternatif"].items()):
            with cols[i]:
                st.markdown(f"<div class='stat-box'><b>{name}</b></div>", unsafe_allow_html=True)
                st.link_button("Hemen İncele", url)

    with t3:
        c1, c2 = st.columns(2)
        with c1:
            st.warning("Akakçe tüm siteleri tek yerde listeler.")
            st.link_button("Akakçe'de En Ucuzu Bul", stores["Karşılaştırma"]["Akakçe"])
        with c2:
            st.info("Cimri grafiklerle fiyat analizi sunar.")
            st.link_button("Cimri Analizine Bak", stores["Karşılaştırma"]["Cimri"])

    # EKSTRA ÖZELLİK: Vergi Hesaplama Notu
    st.divider()
    with st.expander("🛡️ Güvenli Alışveriş İpuçları"):
        st.write("""
        - **Satıcı Puanı:** Sadece fiyat değil, satıcı puanına da bakın.
        - **Gümrük:** Yurt dışı (Amazon Global vb.) alımlarda 30 Euro sınırını unutmayın.
        - **Yorumlar:** Görsel içeren kullanıcı yorumları en dürüst bilgiyi verir.
        """)

# Alt Bilgi
st.markdown(
    "<p style='text-align: center; color: white; opacity: 0.6;'><br>Fiyat Radarı V3.0 | 2026 | Gerçek ve Dürüst Veri</p>",
    unsafe_allow_html=True)