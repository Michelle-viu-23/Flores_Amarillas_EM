import streamlit as st
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import io, random, datetime

st.set_page_config(page_title="Flores Amarillas 🌼", page_icon="🌼", layout="centered")
st.markdown(
    '''
    <style>
    .stApp {background: linear-gradient(180deg, #FFF7D6 0%, #FFF2B2 100%);}
    .title {text-align:center; font-size: 2.4rem; color:#7a4b00; font-weight:700;}
    .subtitle {text-align:center; color:#805300;}
    .box {background:white; padding:1rem 1.25rem; border-radius:16px; box-shadow:0 8px 20px rgba(0,0,0,.08);}
    </style>
    ''',
    unsafe_allow_html=True
)

st.markdown('<div class="title">💛 Día de las Flores Amarillas 💛</div>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Cada flor trae un mensaje para ti 🌼</p>', unsafe_allow_html=True)

flower_path = Path(__file__).parent / "assets" / "flower.png"
flower = Image.open(flower_path)

mensajes = [
    "Eres mi felicidad 💛",
    "Contigo florezco 🌼",
    "Siempre serás mi sol 🌞",
    "Gracias por existir 💕",
    "Qué bonito es coincidir contigo 💛",
    "Te quiero más que ayer y menos que mañana 🌼",
    "Mi lugar favorito siempre serás tú 💛",
    "Bonito día, amor 🌼",
    "Toma agüita y piensa en mí 💛",
    "Eres mi razón para sonreír 🌼"
]

with st.container():
    st.image(flower, width=220)
    st.caption("Hecho con amor y código — por ti 💛")

st.divider()

with st.container():
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Tu flor con mensaje")
    col1, col2 = st.columns([1,1])
    with col1:
        nombre = st.text_input("Nombre de tu persona especial (opcional)", value="amor")
    with col2:
        extra = st.text_input("Mensaje adicional (opcional)", placeholder="Ej. Hoy florecemos juntos 🌼")

    if st.button("Recibir tu flor 🌼"):
        base = random.choice(mensajes)
        base = base.replace("amor", nombre) if nombre else base
        if extra:
            final_msg = f"{base}  |  {extra}"
        else:
            final_msg = base

        st.success(final_msg)
        st.balloons()

        # Generar una tarjetita descargable
        def make_card(text):
            W, H = 1080, 1350
            card = Image.new("RGB", (W, H), "#FFF7D6")
            draw = ImageDraw.Draw(card)
            # paste flower
            f = flower.resize((620, 620))
            card.paste(f, (W//2 - 310, 140), f)

            # title
            try:
                font_big = ImageFont.truetype("arial.ttf", 64)
                font_small = ImageFont.truetype("arial.ttf", 34)
            except:
                font_big = ImageFont.load_default()
                font_small = ImageFont.load_default()

            title = "Día de las Flores Amarillas"
            tw, th = draw.textsize(title, font=font_big)
            draw.text(((W - tw)//2, 40), title, fill="#7a4b00", font=font_big)

            # text message (wrap manually)
            def wrap_text(txt, max_chars=26):
                out = []
                line = ""
                for word in txt.split():
                    if len(line) + len(word) + 1 <= max_chars:
                        line = (line + " " + word).strip()
                    else:
                        out.append(line)
                        line = word
                if line:
                    out.append(line)
                return out

            lines = wrap_text(text, 28)
            y0 = 820
            for ln in lines:
                lw, lh = draw.textsize(ln, font=font_small)
                draw.text(((W - lw)//2, y0), ln, fill="#7a4b00", font=font_small)
                y0 += lh + 10

            # footer date
            today = datetime.date.today().strftime("%d %b %Y")
            ft = f"Hecho con 💛 — {today}"
            fw, fh = draw.textsize(ft, font=font_small)
            draw.text(((W - fw)//2, H - fh - 40), ft, fill="#a06a00", font=font_small)
            return card

        card = make_card(final_msg)
        buf = io.BytesIO()
        card.save(buf, format="PNG")
        st.download_button("Descargar tarjeta 🌼", data=buf.getvalue(), file_name="tarjeta_flores_amarillas.png", mime="image/png")

    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
with st.expander("Personaliza más"):
    st.write("- Edita el archivo `app.py` para agregar más mensajes.")
    st.write("- Cambia la imagen en `assets/flower.png` por la tuya.")
    st.write("- Sube el proyecto a GitHub y despliega en Streamlit Community Cloud.")