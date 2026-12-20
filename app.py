
# ==========================================
# QUẢN LÝ ĐIỂM SINH VIÊN - STREAMLIT
# ==========================================

# #1 Import thư viện

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# #2 Cấu hình trang web

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)


# #3 Tạo DataFrame

data = {
    "Ho_ten": [
        "Nguyễn Minh Hoàng",
        "Trần Gia Bảo",
        "Lê Ngọc Khánh",
        "Phạm Đức Anh",
        "Võ Thanh Tùng",
        "Đặng Thùy Linh",
        "Bùi Quốc Huy",
        "Hoàng Nhật Nam",
        "Đỗ Phương Thảo",
        "Huỳnh Minh Quân"
    ],

    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 10, 8, 9],
    "Giua_ky": [7, 10, 9, 8, 8, 10, 7, 9, 10, 8],
    "Cuoi_ky": [9, 8, 10, 7, 9, 10, 8, 7, 8, 10]
}

df = pd.DataFrame(data)


# #4 Tính điểm tổng kết

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)


# #5 Xếp loại sinh viên

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)


# #6 Tiêu đề ứng 

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")

st.markdown("---")


# #7 Hiển thị bảng điểm

st.subheader("1. Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True,
    hide_index=True
)


# #8 Thống kê kết quả học tập

st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()

sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]

so_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Điểm trung bình", f"{diem_tb:.2f}")

with col2:
    st.metric("Số sinh viên đạt", f"{so_dat}/10")

with col3:
    st.metric("Sĩ số lớp", len(df))


# #9 Sinh viên cao nhất và sinh viên thấp nhất

col4, col5 = st.columns(2)

with col4:
    st.success(
        f"Sinh viên cao nhất: {sv_max['Ho_ten']} "
        f"({sv_max['Tong_ket']:.2f} điểm)"
    )

with col5:
    st.warning(
        f"Sinh viên thấp nhất: {sv_min['Ho_ten']} "
        f"({sv_min['Tong_ket']:.2f} điểm)"
    )


st.markdown("---")


# #8.10 Selectbox chọn sinh viên

st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"].tolist()
)

# Tìm thông tin sinh viên được chọn

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write(f"### Thông tin sinh viên: {ten_sv}")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Chuyên cần", sv["Chuyen_can"])

with col2:
    st.metric("Giữa kỳ", sv["Giua_ky"])

with col3:
    st.metric("Cuối kỳ", sv["Cuoi_ky"])

with col4:
    st.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")

st.info(f"Xếp loại: {sv['Xep_loai']}")


st.markdown("---")


# #11 Biểu đồ điểm tổng kết

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))

ax.barh(
    df["Ho_ten"],
    df["Tong_ket"],
    color="cornflowerblue"
)

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")

ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# #12 Thông tin người tạo ứng dụng

st.markdown("---")

st.caption("Người thực hiện: [NGUYỄN HUỲNH LY NA]")

st.caption("MSSV: [051408004338]")
