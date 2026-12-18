#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="FRUIT BEAUTV SHOP",
    page_icon="🎟️"
)

#กำหนดราคาตั๋ว
prices = {
    "แอปเปิ้ล":30,
    "ส้ม":25,
    "สตรอเบอร์รี่":50
}

#แสดงหัวข้อเว็บไซต์
st.title("🎟️FRUIT BEAUTV SHOP")
st.write("ระบบจำหน่ายผลไม้ออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทผลไม้")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("แอปเปิ้ล")
  st.write("30 บาท")

with col2:
  st.info("ส้ม")
  st.write("25 บาท")

with col3:
  st.info("สตรอเบอร์รี่")
  st.write("50 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทผลไม้",
    ["แอปเปิ้ล","ส้ม","สตรอเบอร์รี่"]
)
quantity = st.number_input(
    "จำนวนผลไม้",
    min_value =1,
    max_value =20,
    value =1
)

#คำนวณราคา
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อชิ้น: ",price,"บาท")
st.write("จำนวน: ",quantity,"ชิ้น")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อผลไม้เรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทผลไม้:",ticket)
    st.write("จำนวน:",quantity,"ชิ้น")
    st.write("ราคาต่อชิ้น:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("FRUIT BEAUTV SHOP")
