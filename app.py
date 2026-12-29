import streamlit as st
import qrcode
import io

from PIL import Image, ImageDraw

st.set_page_config(
    page_title="Creative QR art generator",
    page_icon=":p",
    layout="centered"
)

st.title("Creative QR art generator")
st.write("Boring links? Never heard of them. Make custom QR codes that actually look cool.")

st.sidebar.header("Style customizer")
url = st.text_input("Enter URL or text", "https://hackclub.com")

fill_color = st.sidebar.color_picker("QR code color", "#FF4500")
back_color = st.sidebar.color_picker("Background color", "#FFFFFF")

st.sidebar.markdown("---")
st.sidebar.header("advanced settings")

box_size = st.sidebar.slider("dot size", min_value=5, max_value=20, value=10) #range 
border = st.sidebar.slider("border thickness", min_value=1, max_value=5, value=2)

st.sidebar.markdown("---")
st.sidebar.header(" center logo (Optional)")
uploaded_logo = st.sidebar.file_uploader("Upload a center logo (PNG/JPG)", type=["png", "jpg"])

if st.button("Generate QR Code", type="primary"):
    if url:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

        if uploaded_logo is not None:
            try:
                logo = Image.open(uploaded_logo).convert("RGBA")
                base_width = img.size[0] // 5
                w_percent = (base_width / float(logo.size[0]))
                h_size = int((float(logo.size[1]) * float(w_percent)))
                logo = logo.resize((base_width, h_size), Image.Resampling.LANCZOS) #centerdone

#masking
                mask = Image.new("L", logo.size, 0)
                draw = ImageDraw.Draw(mask)
                draw.ellipse((0.0, logo.size[0], logo.size[1]), fill=255)

                bg = Image.new("RGBA", logo.size, (255, 255, 255, 255))
                bg_mask = Image.new("L", logo.size, 0)
                bg_draw = ImageDraw.Draw(bg_mask)
                bg_draw.ellipse((0, 0, logo.size[0], logo.size[1]), fill=255)

                final_logo = Image.composite(logo, bg, mask)


                pos = ((img.size[0] - final_logo.size[0]) // 2, (img.size[1] - final_logo.size[1]) // 2)
                img.paste(final_logo, pos, final_logo)
            except Exception as e:
                st.error(f"Error loading logo: {e}")


        st.success("Success! Your custom QR code is ready.")
        st.image(img, caption="Preview", use_container_width=True)

        buf = io.BytesIO()
        img.save(buf, format="PNG")
        byte_im = buf.getvalue()
        st.download_button(
            label="Download QR Code (PNG)",
            data=byte_im,
            file_name="qr_art.png",
            mime="image/png",
        )
    else:
        st.warning("Please enter a valid URL or text first!")
                   