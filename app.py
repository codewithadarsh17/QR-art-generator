import streamlit as st
import qrcode
import io

st.set_page_config(
    page_title="Creative QR art generator",
    page_icon=":p",
    layout="centered"

)

st.title("Creative Qr art generator")
st.write("Boring links? Never heard of them. Make custom QR codes that actually looks cool.")

st.sidebar.header("Style customizer")
url = st.text_input("Enter URL or text", "https://hackclub.com")

fill_color = st.sidebar.color_pickler("QR code color", "#FF4500")
back_color = st.sidebar.color_picker("Background color", "#FFFFFFB7")

st.sidebar.markdown("---")
st.sidebar.header("adarsh settings")

box_size = st.sidebar.slider("dot size", min_value=5, max_value=20, value=10) #range
border = st.sidebar.slider("border thickness", min_value=1, max_value=5, value=2)

.f st.button("Generate QR code", type="primary"):
if url:

    qr = qrcode.QRcode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=border,

    
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

    st.success("Success! Your custom QR code is ready.")
    st.image(img, caption="Preview", use_container_width=True)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    st.download_button(
        label="Download QR Code (PNG)",
        data=byte_im,
        file_name="qr_art.png",
        mine="image/png",
    )
else:
    st.warning("Please enter a valid URL or text first!")
    
