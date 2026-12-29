# QR Art Generator

A lightweight, interactive web app built with Python and Streamlit that turns standard black-and-white QR codes into custom-branded visual art. Built because standard QR codes look too plain and lack personality.

## What it does

- Custom Color Customization: Pick your own custom foreground (dot) and background colors instantly using sidebar color pickers.
- Fine-Tuned Controls: Adjust dot sizes and border thickness via interactive sliders.
- Circular Logo Badges: Upload any center logo or photo (png/jpg). It automatically gets resized using high-quality LANCZOS downsampling, cropped into a smooth circular mask, and placed on a clean white background backing so your QR code remains scannable.
- Instant PNG Download: Generate and download your high-res custom QR code right from your browser using an in-memory buffer. 

## Tech Stack

- Language: Python
- Framework: Streamlit
- Image Processing: Pillow (PIL.Image, PIL.ImageDraw)
- QR Engine: qrcode python library
- Hosting: Streamlit Community Cloud 

## Running Locally

Want to test or tweak it on your machine? Follow these quick steps:

1. Clone the repo:
   git clone [https://github.com/codewithadarsh17/QR-art-generator.git](https://github.com/codewithadarsh17/QR-art-generator.git)
   cd QR-art-generator
2. Install the required libraries:
   pip install -r requirements.txt
3. Launch the app:
   streamlit run app.py
