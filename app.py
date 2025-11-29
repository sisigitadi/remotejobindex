import streamlit as st
import pandas as pd

# 1. Konfigurasi Halaman (Wajib paling atas)
st.set_page_config(
    page_title="Global Remote Job Index",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Fungsi Load Data
@st.cache_data
def load_data():
    # Membaca file CSV lokal
    try:
        df = pd.read_csv("jobs.csv")
        # Pastikan kolom Tags dibaca sebagai string agar tidak error saat search
        df['Tags'] = df['Tags'].astype(str)
        return df
    except FileNotFoundError:
        st.error("File 'jobs.csv' tidak ditemukan. Pastikan sudah diupload ke GitHub.")
        return pd.DataFrame()

# Load Data
df = load_data()

# 3. Sidebar (Filter Area)
st.sidebar.header("🔍 Filter Pekerjaan")

# Filter A: Tipe Perusahaan
if not df.empty:
    all_types = df['Type'].unique().tolist()
    selected_types = st.sidebar.multiselect(
        "Tipe Perusahaan",
        all_types,
        default=all_types
    )
    
    # Filter B: Kategori / Roles (Pencarian Cerdas)
    search_query = st.sidebar.text_input(
        "Cari Posisi / Skill",
        placeholder="Contoh: AI, Writer, Engineering..."
    )
    
    st.sidebar.markdown("---")
    st.sidebar.info("Database ini dikurasi secara manual untuk memastikan keamanan pelamar.")

# 4. Logika Filtering
if not df.empty:
    # Filter by Type
    filtered_df = df[df['Type'].isin(selected_types)]
    
    # Filter by Search Text (Case Insensitive)
    if search_query:
        filtered_df = filtered_df[
            filtered_df['Tags'].str.contains(search_query, case=False) | 
            filtered_df['Company'].str.contains(search_query, case=False)
        ]

    # 5. Tampilan Utama (Main Content)
    st.title("🌍 Global Remote Job Index")
    st.markdown(f"""
    Menampilkan **{len(filtered_df)}** peluang kerja remote dari total **{len(df)}** database terverifikasi.
    """)
    st.divider()

    # Loop untuk menampilkan Kartu Perusahaan
    for index, row in filtered_df.iterrows():
        # Membuat Container Kartu
        with st.container():
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.subheader(f"🏢 {row['Company']}")
                st.caption(f"Type: {row['Type']}")
                st.markdown(f"**Tentang:** {row['Description']}")
                
                # Menampilkan Tags sebagai 'Badges' (Opsional: styling sederhana)
                tags = row['Tags'].split(',') if ',' in row['Tags'] else [row['Tags']]
                st.markdown(f"**Posisi:** `{'` `'.join(tags)}`")
                
                with st.expander("💡 Tips Melamar"):
                    st.write(row['Instruction'])
            
            with col2:
                # Tombol Link Eksternal
                st.markdown("<br>", unsafe_allow_html=True) # Spacer
                st.link_button("Apply Now 🚀", row['Website URL'])
            
            st.divider()

else:
    st.warning("Data belum siap.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: grey;">
    Built with Python & Streamlit by AI Specialist | © 2025
</div>
""", unsafe_allow_html=True)