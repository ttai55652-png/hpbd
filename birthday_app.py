import streamlit as st
from datetime import datetime
import time
import os
import base64

# --- CẤU HÌNH TRANG ---
st.set_page_config(page_title="Sinh Nhật Gà Con 2026", page_icon="🎂", layout="centered")

def get_image_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# --- QUẢN LÝ TRẠNG THÁI ---
if 'stage' not in st.session_state:
    st.session_state.stage = 'login' # login -> cake -> reveal

# ==============================================
# GIAI ĐOẠN 1: ĐĂNG NHẬP (GIỮ NGUYÊN VÌ ĐÃ ĐẸP)
# ==============================================
if st.session_state.stage == 'login':
    st.markdown("""
        <style>
        .stApp { background-color: #FFF0F5; }
        .login-card {
            background: white; padding: 40px; border-radius: 30px;
            box-shadow: 0 15px 35px rgba(255,105,180,0.2); text-align: center; border: 4px solid #FF69B4;
        }
        h1 { color: #C71585 !important; } 
        p { color: #333 !important; font-weight: bold; }
        .stTextInput input { color: black !important; font-weight: bold !important; background-color: #FFF !important; border: 2px solid #FF69B4 !important;}
        .stTextInput label { color: #C71585 !important; font-weight: bold !important; font-size: 18px !important; }
        .stButton button {
            background-color: #FF1493 !important; color: white !important;
            font-weight: bold; border-radius: 25px; height: 50px; border: none;
            box-shadow: 0 5px 15px rgba(255,20,147,0.4);
        }
        .stButton button:hover { background-color: #FF69B4 !important; }
        </style>
    """, unsafe_allow_html=True)

    st.write("\n\n")
    st.markdown("<div class='login-card'><h1>💝 TRẠM KÝ ỨC 💝</h1><p>Nhập mã để đến buổi tiệc của Gà Con</p></div>", unsafe_allow_html=True)
    
    pwd = st.text_input("Gợi ý: Ngày chúng mình yêu nha (ddmm)", type="password")
    if st.button("VÀO BUỔI TIỆC ✨"):
        if pwd == "2411":
            st.session_state.stage = 'cake'
            st.rerun()
        else:
            st.error("Sai mã rồi ní ơi! 🥺")

# ==============================================
# GIAI ĐOẠN 2: BÁNH KEM CUTE (TỰ VẼ BẰNG CODE)
# ==============================================
elif st.session_state.stage == 'cake':
    # CSS VẼ BÁNH KEM SIÊU CẤP VŨ TRỤ
    st.markdown("""
        <style>
        .stApp { background-color: #FFF0F5; }
        h2 { color: #FF1493; text-align: center; font-family: 'Arial Black'; font-size: 28px; }
        
        /* Khung chứa bánh */
        .cake-stage {
            position: relative; height: 250px; width: 100%;
            display: flex; justify-content: center; align-items: flex-end; margin-top: 30px;
        }
        /* Thân bánh 2 tầng */
        .cake-body-bottom {
            width: 260px; height: 80px; background: #f8c3d6; /* Hồng phấn */
            border-radius: 20px 20px 10px 10px; position: absolute; bottom: 0;
            box-shadow: inset 0 -10px 0 #eaa4b8;
        }
        .cake-body-top {
            width: 200px; height: 70px; background: #ffdae6; /* Hồng nhạt hơn */
            border-radius: 20px 20px 10px 10px; position: absolute; bottom: 80px;
            box-shadow: inset 0 -10px 0 #f0c0d0;
            z-index: 2;
        }
        /* Lớp kem phủ màu trắng chảy xuống */
        .icing {
            position: absolute; top: 0; left: 0; width: 100%; height: 35px;
            background: #fff; border-radius: 20px 20px 30px 30px; z-index: 3;
        }
        /* Trang trí chấm bi */
        .decor {
            position: absolute; width: 10px; height: 10px; background: #FF69B4; border-radius: 50%;
        }
        
        /* Nến và Lửa */
        .candles-group {
            position: absolute; bottom: 150px; display: flex; gap: 15px; z-index: 4;
        }
        .candle {
            width: 12px; height: 45px;
            /* Nến sọc chéo cute */
            background: repeating-linear-gradient(45deg, #FF1493, #FF1493 5px, #fff 5px, #fff 10px);
            border-radius: 4px; position: relative;
        }
        .flame {
            width: 14px; height: 22px;
            background: #FFD700; /* Vàng */
            border-radius: 50% 50% 20% 20%;
            position: absolute; top: -20px; left: -1px;
            box-shadow: 0 0 10px #FF4500, 0 0 20px #FFD700; /* Hào quang cam vàng */
            animation: flicker 0.8s infinite alternate; /* Hiệu ứng lung linh */
        }
        @keyframes flicker {
            0% {transform: scale(1) rotate(-2deg); opacity: 0.9;}
            100% {transform: scale(1.1) rotate(2deg); opacity: 1;}
        }

        /* Nút thổi nến */
        .stButton button {
            background: white !important; color: #FF1493 !important;
            border: 3px solid #FF1493 !important; font-weight: bold; border-radius: 30px;
            padding: 10px 30px; font-size: 20px; margin-top: 40px;
        }
        .stButton button:hover { background: #FF1493 !important; color: white !important; }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2>🎂 Ước một điều và thổi nến đi Gà Con! 🕯️</h2>", unsafe_allow_html=True)
    
    # VẼ BÁNH KEM BẰNG HTML
    st.markdown("""
        <div class="cake-stage">
            <div class="cake-body-bottom">
                 <div class="decor" style="top: 50%; left: 10%;"></div><div class="decor" style="top: 60%; left: 30%;"></div><div class="decor" style="top: 50%; left: 50%;"></div><div class="decor" style="top: 60%; left: 70%;"></div><div class="decor" style="top: 50%; left: 90%;"></div>
            </div>
            <div class="cake-body-top">
                <div class="icing"></div>
                <div class="decor" style="top: 40%; left: 20%; background:#fff;"></div><div class="decor" style="top: 50%; left: 45%; background:#fff;"></div><div class="decor" style="top: 40%; left: 75%; background:#fff;"></div>
            </div>
            <div class="candles-group">
                <div class="candle"><div class="flame"></div></div>
                <div class="candle"><div class="flame"></div></div>
                <div class="candle"><div class="flame"></div></div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("🌬️ PHÙUUUU... (BẤM ĐỂ THỔI)"):
            with st.spinner("Đang biến điều ước thành hiện thực... ✨"):
                time.sleep(2.0)
            st.session_state.stage = 'reveal'
            st.rerun()

# ==============================================
# GIAI ĐOẠN 3: BÙNG NỔ CẢM XÚC (GIỮ NGUYÊN)
# ==============================================
else:
    st.balloons()
    st.markdown("""
        <style>
        .stApp { background: #fff5f7; }
        .hpbd-title { text-align: center; color: #FF1493; font-size: 50px; font-family: 'Arial Black'; text-shadow: 2px 2px #FFC0CB; }
        .heart { font-size: 80px; color: red; animation: beat 0.8s infinite; display: inline-block; }
        @keyframes beat { 0% {transform: scale(1);} 50% {transform: scale(1.15);} 100% {transform: scale(1);} }
        .wish-box { background: white; padding: 25px; border-radius: 25px; border: 3px solid #FF69B4; text-align: center; font-size: 19px; color: #333; }
        .days-text { font-size:24px; font-weight:bold; color:#C71585; }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<div class='hpbd-title'>01-01-2026<br>HAPPY BIRTHDAY!</div>", unsafe_allow_html=True)

    d_start = datetime(2024, 11, 24)
    d_diff = (datetime.now() - d_start).days
    st.markdown(f"""
        <div style="text-align:center;">
            <div class="heart">❤️</div>
            <div class="days-text">Chúng mình đã bên nhau {d_diff} ngày</div>
        </div>
    """, unsafe_allow_html=True)

    if os.path.exists("nhac_nen.mp3"):
        st.audio("nhac_nen.mp3", format="audio/mp3", autoplay=True)

    st.write("---")
    tags = ""
    for i in range(1, 11):
        name = f"photo{i}.jpg"
        if os.path.exists(name):
            b64 = get_image_base64(name)
            tags += f'<div class="mySlides fade"><img src="data:image/jpeg;base64,{b64}" style="width:100%; border-radius:20px; border: 4px solid #FFC0CB;"></div>'
    
    if tags:
        html = f"""
        <div style="max-width: 450px; margin: auto; overflow: hidden; box-shadow: 0 10px 30px rgba(255,182,193,0.5); border-radius: 25px;">
            {tags}
        </div>
        <script>
            let idx = 0;
            function run() {{
                let s = document.getElementsByClassName("mySlides");
                for (let i=0; i<s.length; i++) s[i].style.display = "none";
                idx++; if (idx > s.length) idx = 1;
                s[idx-1].style.display = "block";
                setTimeout(run, 2800);
            }}
            run();
        </script>
        <style>.fade {{ animation: f 1.5s; }} @keyframes f {{ from {{opacity: .4}} to {{opacity: 1}} }}</style>
        """
        st.components.v1.html(html, height=500)

    st.write("\n")
    st.markdown(f"""
        <div class="wish-box">
            <b>Hôm nay là ngày đặc biệt á,</b><br>
            Anh không có gì hơn, hmmm em đừng chê nha,<br>
            Anh làm cái này cho em á,<br>
            Nhân dịp <b>Bé Iuuu</b> của anh ra đời nè,<br><br>
            Anh chúc em ngày càng xinh đẹp, dễ thương,<br>
            Yêu anh thật nhiều,<br><br>
            <b>Hmmm yêu em lắm á! ❤️</b>
        </div>
    """, unsafe_allow_html=True)

    if st.button("Quay lại từ đầu 🔄"):
        st.session_state.stage = 'login'
        st.rerun()