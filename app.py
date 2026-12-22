import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu DataFrame
data = {
    'Họ và tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
    'Giữa kỳ': [7.5, 8.0, 6.0, 8.5, 7.0, 5.5, 8.0, 6.5, 7.0, 9.0],
    'Cuối kỳ': [7.5, 8.0, 6.5, 9.0, 6.5, 5.5, 8.5, 6.5, 7.5, 9.0]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tổng kết'] = (df['Chuyên cần'] * 0.2 + df['Giữa kỳ'] * 0.3 + df['Cuối kỳ'] * 0.5).round(2)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5: return 'Giỏi'
    elif diem >= 7.0: return 'Khá'
    elif diem >= 5.0: return 'Trung bình'
    else: return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Hiển thị thống kê
st.subheader("2. Thống kê chung")
diem_tb = df['Tổng kết'].mean()
sv_cao_nhat = df.loc[df['Tổng kết'].idxmax()]
sv_thap_nhat = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
    st.write(f"**Cao nhất:** {sv_cao_nhat['Họ và tên']} ({sv_cao_nhat['Tổng kết']} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")
    st.write(f"**Thấp nhất:** {sv_thap_nhat['Họ và tên']} ({sv_thap_nhat['Tổng kết']} điểm)")

# 5. Selectbox tra cứu sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df['Họ và tên'].tolist())
sv = df[df['Họ và tên'] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv['Chuyên cần'])
c2.metric("Giữa kỳ", sv['Giữa kỳ'])
c3.metric("Cuối kỳ", sv['Cuối kỳ'])
c4.metric("Tổng kết", sv['Tổng kết'])
c5.metric("Xếp loại", sv['Xếp loại'])

# 6. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(df['Họ và tên'], df['Tổng kết'], color='#4DA6FF')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Sinh viên')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.6)

for index, value in enumerate(df['Tổng kết']):
    ax.text(value + 0.1, index, str(value), va='center')

st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng (chữ nhỏ ở cuối trang)
st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Thị Kim Chi | MSSV: 044308005221")
