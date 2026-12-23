import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Sửa thông tin của bạn ở đây
HO_TEN = "Nguyễn Ngọc Bảo Châu"
MSSV = "ĐIỀN_MSSV"

st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="🎓", layout="wide")
st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame
df = pd.DataFrame({
    "Họ và tên": ["Lâm Minh Hùng", "Nguyễn Minh Anh", "Nguyễn Quỳnh Anh", "Trần Quốc Tuấn", "Bùi Ngọc Quyên",
                  "Phạm Như Tâm", "Lê Hoàng Tiến", "Phan Nhật Nam", "Trần Bảo An", "Hồ Phương Trang"],
    "Chuyên cần": [9, 9, 7.5, 10, 8, 7, 9, 8, 9, 10],
    "Giữa kỳ":    [7.5, 8, 6, 9, 7, 6, 8.5, 7, 7, 9],
    "Cuối kỳ":    [7.5, 8, 6.5, 8.8, 7, 5.2, 8.5, 6.4, 7.2, 9.2],
})

# 2. Tính điểm tổng kết
df["Tổng kết"] = (df["Chuyên cần"] * 0.2 + df["Giữa kỳ"] * 0.3 + df["Cuối kỳ"] * 0.5).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm")
st.dataframe(df, hide_index=True)

# 4. Thống kê
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_dat = (df["Tổng kết"] >= 5).sum()

st.subheader("Thống kê")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{df['Tổng kết'].mean():.2f}")
c2.metric(f"Cao nhất: {cao_nhat['Họ và tên']}", f"{cao_nhat['Tổng kết']:.2f}")
c3.metric(f"Thấp nhất: {thap_nhat['Họ và tên']}", f"{thap_nhat['Tổng kết']:.2f}")
c4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# 5. Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten].iloc[0]

cot = st.columns(5)
for o, muc in zip(cot, ["Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết"]):
    o.metric(muc, f"{sv[muc]:g}")
cot[4].metric("Xếp loại", sv["Xếp loại"])

# 6. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ và tên"], df["Tổng kết"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)

# Thông tin người tạo (chữ nhỏ cuối trang)
st.divider()
st.caption(f"Người tạo: Nguyễn Ngọc Bảo Châu - MSSV: 051308011641")
