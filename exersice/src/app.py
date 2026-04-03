import streamlit as st
from database import ChemDB
from generator import solve_synthesis

# Cấu hình giao diện
st.set_page_config(page_title="Hệ chuyên gia Hóa học", layout="wide")

st.title("🧪 Hệ Chuyên Gia Điều Chế Hóa Học")
st.markdown("---")

# Khởi tạo kết nối DB
db = ChemDB()
all_reactions = db.get_all_reactions()

# Sidebar: Nhập dữ liệu đầu vào
st.sidebar.header("📥 Cấu hình bài toán")
input_raw = st.sidebar.text_input("Nhập các chất bạn có (cách nhau bởi dấu phẩy):", "NaCl, H2O, S, O2")
target_substance = st.sidebar.text_input("Nhập chất mục tiêu cần điều chế:", "Na2SO4")

if st.sidebar.button("Bắt đầu Suy diễn"):
    initial_substances = [s.strip() for s in input_raw.split(",")]
    
    st.subheader(f"🔍 Lộ trình điều chế mục tiêu: {target_substance}")
    
    # Thực hiện Suy diễn tiến (Forward Chaining)
    with st.spinner('Đang quét Cơ sở tri thức...'):
        result_path = solve_synthesis(initial_substances, target_substance, all_reactions)
    
    if result_path:
        st.success(f"Tìm thấy giải pháp! Cần {len(result_path)} bước phản ứng.")
        
        # Hiển thị chuỗi phản ứng dưới dạng các thẻ (Cards)
        for i, step in enumerate(result_path, 1):
            with st.expander(f"Bước {i}: {step}", expanded=True):
                st.write(f"Sử dụng các luật dẫn từ Database để tạo ra sản phẩm trung gian.")
    else:
        st.error("Thất bại: Không tìm thấy lộ trình điều chế từ tri thức hiện có.")
        st.info("Gợi ý: Kiểm tra lại các chất đầu vào hoặc nạp thêm phản ứng vào Database.")

# Phần hiển thị Cơ sở tri thức hiện có (Kiểm tra tính nhất quán)
if st.checkbox("Xem toàn bộ Cơ sở tri thức (Rules)"):
    st.write("Dữ liệu được trích xuất từ PostgreSQL:")
    st.table(all_reactions)