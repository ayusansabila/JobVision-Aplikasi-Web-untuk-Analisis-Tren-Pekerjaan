import streamlit as st

def app():
    # --- KONFIGURASI HALAMAN ---
    st.set_page_config(
        page_title="JobVision - Analisis Lowongan Kerja Indonesia",
        page_icon="💼",
        layout="wide"
    )

    # --- HEADER UTAMA ---
    st.markdown("""
        <div style="
            background: linear-gradient(90deg, #007bff 0%, #00b4d8 100%);
            padding: 60px; 
            border-radius: 18px; 
            text-align: center; 
            color: white; 
            box-shadow: 0px 4px 15px rgba(0,0,0,0.25);">
            <h1 style="font-size: 3em; margin-bottom: 0;">💼 JobVision</h1>
            <h4 style="font-weight: 400;">Web Crawling · Data Analytics · Insight Visualization</h4>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # --- DESKRIPSI UTAMA ---
    st.markdown("""
        <div style="background-color: #f8fbff; padding: 35px; border-radius: 12px;
                    border-left: 6px solid #007bff; box-shadow: 0px 4px 12px rgba(0,0,0,0.05);">
            <h3>✨ Tentang <b>JobVision</b></h3>
            <p style="text-align: justify; font-size: 16px;">
            <b>JobVision</b> adalah aplikasi web berbasis data yang memanfaatkan teknologi 
            <i>web crawling</i> untuk <b>mengumpulkan dan menganalisis ribuan data lowongan pekerjaan</b> 
            dari berbagai situs publik di Indonesia, seperti JobStreet, Indeed, dan LinkedIn.
            </p>
            <p style="text-align: justify; font-size: 16px;">
            Sistem ini secara otomatis mengumpulkan data pekerjaan dari beragam sumber, 
            sehingga pengguna dapat melihat <b>tren posisi yang paling banyak dicari</b>, 
            <b>perusahaan yang paling aktif merekrut</b>, serta <b>kisaran gaji rata-rata</b> di berbagai bidang pekerjaan.
            </p>
            <p style="text-align: justify; font-size: 16px;">
            Data hasil crawling disajikan secara interaktif dalam bentuk <b>tabel dinamis dan grafik visual</b> 
            yang menggambarkan persebaran lowongan berdasarkan <b>kategori pekerjaan dan kata kunci populer</b>.
            Dengan begitu, <b>JobVision</b> membantu pencari kerja, perusahaan, dan peneliti pasar tenaga kerja 
            memahami dinamika industri serta kebutuhan keterampilan terkini berbasis data nyata.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # --- FITUR UTAMA ---
    st.markdown("""
        <div style="text-align:center;">
            <h3>🔥 Fitur Unggulan JobVision</h3>
        </div>
        <br>
        <div style="display:flex; justify-content:space-around; text-align:center; flex-wrap:wrap;">
            <div style="width:30%; background:#f0f7ff; padding:25px; border-radius:10px; margin:10px; box-shadow:0px 2px 10px rgba(0,0,0,0.05);">
                <h4>🤖 Web Crawling Otomatis</h4>
                <p>Mengambil data lowongan pekerjaan dari berbagai situs publik secara real-time.</p>
            </div>
            <div style="width:30%; background:#f0f7ff; padding:25px; border-radius:10px; margin:10px; box-shadow:0px 2px 10px rgba(0,0,0,0.05);">
                <h4>📊 Analisis Tren</h4>
                <p>Menampilkan tren posisi, perusahaan aktif, dan rentang gaji dalam bentuk grafik interaktif.</p>
            </div>
            <div style="width:30%; background:#f0f7ff; padding:25px; border-radius:10px; margin:10px; box-shadow:0px 2px 10px rgba(0,0,0,0.05);">
                <h4>🔎 Pencarian Berdasarkan Kata Kunci</h4>
                <p>Temukan informasi lowongan berdasarkan kata kunci populer tanpa perlu memilih lokasi.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # --- CTA BUTTON ---
    st.markdown("""
        <div style="text-align:center;">
            <h4>Siap menjelajahi data lowongan kerja di Indonesia?</h4>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
    if st.button("🚀 Mulai Eksplorasi Sekarang", use_container_width=False):
        st.switch_page("pages/crawler_page.py")
    st.markdown("</div>", unsafe_allow_html=True)