import streamlit as st
from PIL import Image

def convert_to_grayscale(img, method="average"):
    """
    Mengonversi citra RGB ke Grayscale secara manual.
    """
    img = img.convert("RGB")
    width, height = img.size
    
    gray_img = Image.new('L', (width, height))
    pixels_input = img.load()
    pixels_output = gray_img.load()

    for y in range(height):
        for x in range(width):
            r, g, b = pixels_input[x, y]
            
            if method == "Average":
                gray_val = (r + g + b) / 3
                
            elif method == "Weighting (BT.709)":
                gray_val = (0.2126 * r) + (0.7152 * g) + (0.0722 * b)
                
            elif method == "Desaturation":
                gray_val = (max(r, g, b) + min(r, g, b)) / 2
                
            elif method == "Decomposition (Max)":
                gray_val = max(r, g, b)
                
            elif method == "Decomposition (Min)":
                gray_val = min(r, g, b)
                
            elif method == "Single Channel (Red)":
                gray_val = r
                
            elif method == "Single Channel (Green)":
                gray_val = g
                
            elif method == "Single Channel (Blue)":
                gray_val = b
                
            else:
                gray_val = (r + g + b) / 3
            
            gray_val = max(0, min(255, int(gray_val)))
            pixels_output[x, y] = gray_val

    return gray_img

# ==========================================
# STREAMLIT INTERFACE
# ==========================================
def main():
    st.set_page_config(page_title="Grayscale Studio", layout="wide")

    st.markdown("""
        <style>
        /* Mengubah font utama */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        /* Container Header yang Elegan */
        .hero-section {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            padding: 40px 20px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            text-align: center;
            margin-bottom: 10px;
            border-bottom: 4px solid #38bdf8;
        }
        
        .hero-title {
            color: #f8fafc !important;
            font-size: 40px !important;
            font-weight: 700 !important;
            letter-spacing: -0.5px;
            margin-bottom: 8px !important;
        }
        
        .hero-subtitle {
            color: #94a3b8 !important;
            font-size: 16px !important;
            font-weight: 400;
        }

        .user-info {
            background-color: #f1f5f9;
            padding: 15px;
            border-left: 5px solid #1e293b;
            border-radius: 5px;
            margin-bottom: 25px;
        }
        
        /* Card styling untuk gambar */
        .img-card {
            border-radius: 10px;
            overflow: hidden;
            border: 1px solid #e2e8f0;
        }
        </style>
        
        <div class="hero-section">
            <h1 class="hero-title">Tugas Aplikasi Color to Grey</h1>
            <p class="hero-subtitle">Implementasi Algoritma Pengolahan Citra Digital (Point-based Processing)</p>
        </div>
    """, unsafe_allow_html=True)

    with st.container():
        st.markdown("""
            <div class="user-info">
                <span style="color: #475569; font-size: 0.9em;">STUDENT IDENTITY</span><br>
                <b style="color: #1e293b; font-size: 1.1em;">Fadhila Latsa Tsabita</b><br>
                <span style="color: #64748b;">NPM: 140810230005</span>
            </div>
        """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Upload image to begin processing", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        original_image = Image.open(uploaded_file)
        
        st.markdown("### 🖼️ Gambar Asli")
        col_main1, _, _ = st.columns([1, 1, 1])
        with col_main1:
            st.image(original_image, use_container_width=True)
        
        st.write("")
        st.markdown("### ⚙️ Hasil Konversi Grayscale (Semua Metode")
        
        methods = [
            "Average", "Weighting (BT.709)", "Desaturation", 
            "Decomposition (Max)", "Decomposition (Min)", 
            "Single Channel (Red)", "Single Channel (Green)", "Single Channel (Blue)"
        ]

        cols = st.columns(3)
        for i, method_name in enumerate(methods):
            with st.spinner(f'Processing {method_name}...'):
                result_img = convert_to_grayscale(original_image, method=method_name)
            
            with cols[i % 3]:
                st.image(result_img, caption=f"Method: {method_name}", use_container_width=True)
                st.write("") 

if __name__ == "__main__":
    main()