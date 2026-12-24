#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 17:56:39 2026

@author: mariaassuntaiacovo
"""
import base64
from pathlib import Path
# Aggiungi questa riga in cima, subito dopo "from pathlib import Path"
BASE_DIR = Path(__file__).parent

def img_to_base64(path):
    data = (BASE_DIR / path).read_bytes()
    ext = Path(path).suffix.lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode()}"
import streamlit as st

st.set_page_config(
    page_title="Ciao Luci, ecco alcuni ricordi del nostro 'turbolento😬' ma bellissimo 2026!!😎",
    page_icon="💖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def img_to_base64(path):
    data = Path(path).read_bytes()
    ext = Path(path).suffix.lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode()}"

# Gestione del cambio pagina (pagina 1 = ricordi 2026, pagina 2 = sorpresa 2027)
if "pagina" not in st.session_state:
    st.session_state.pagina = 1

st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #fff5f7 0%, #f3e8ff 100%); }
    .block-container { padding-top: 3.5rem; padding-bottom: 2.5rem; }
    h1 { text-align: center; color: #be185d; font-weight: 900; margin-bottom: 0.2rem; }
    h2 { text-align: center; color: #7e22ce; font-weight: 800; line-height: 1.4; }
    p.sub { text-align: center; color: #6b7280; margin-bottom: 1.2rem; font-weight: 500; }
    div.stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #ec4899, #8b5cf6);
        color: white;
        font-weight: 800;
        font-size: 1.1rem;
        padding: 0.85rem 1.5rem;
        border-radius: 16px;
        border: none;
        box-shadow: 0 6px 15px rgba(139, 92, 246, 0.3);
    }
    div.stButton > button:hover {
        color: white;
        opacity: 0.92;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- PAGINA 1: I RICORDI DEL 2026 ----------------
if st.session_state.pagina == 1:
    cards = [
        {"titolo": "CALABRIA EDITION", "sottotitolo": "in preda alle crisi d'amore🫠 ma comunque pazzesche!", "foto": "/Users/mariaassuntaiacovo/Desktop/regalo luci/IMG_7516.jpeg", "colore": "linear-gradient(135deg, #ff9a9e, #fad0c4)"},
        {"titolo": "PAZZE AD IBIZAAAAAA", "sottotitolo": "serate pazze nella isla bonita🌴🍒", "foto": "/Users/mariaassuntaiacovo/Desktop/regalo luci/IMG_9335.jpeg", "colore": "linear-gradient(135deg, #a18cd1, #fbc2eb)"},
        {"titolo": "IN GIRO PER LA CAPITALE🏛️", "sottotitolo": "un maritozzo grazieeeeee", "foto": "/Users/mariaassuntaiacovo/Desktop/regalo luci/IMG_0399.jpeg", "colore": "linear-gradient(135deg, #84fab0, #8fd3f4)"},
        {"titolo": "GITA IN QUEL DI PONTE DI 🪵", "sottotitolo": "al freddo ma sempre con stile!", "foto": "/Users/mariaassuntaiacovo/Desktop/regalo luci/IMG_0646.jpeg", "colore": "linear-gradient(135deg, #fccb90, #d57eeb)"},
    ]

    st.markdown("<h1>I nostri ricordi del 2026 🤪💝</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub'>Tocca ogni card per girarla e scoprire la foto!</p>", unsafe_allow_html=True)

    cards_html = ""
    for c in cards:
        try:
            src = img_to_base64(c["foto"])
            back_content = f'<img src="{src}" alt="{c["titolo"]}">'
        except FileNotFoundError:
            back_content = f'<div class="missing">Aggiungi il file<br><b>{c["foto"]}</b></div>'

        cards_html += f"""
        <div class="flip-card" onclick="this.classList.toggle('flipped')">
          <div class="flip-card-inner">
            <div class="flip-card-front" style="background: {c['colore']};">
              <div class="card-title">{c['titolo']}</div>
              <div class="card-sub">{c['sottotitolo']}</div>
            </div>
            <div class="flip-card-back">
              {back_content}
            </div>
          </div>
        </div>
        """

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        margin: 0;
        padding: 8px;
        background: transparent;
      }}
      .grid {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 14px;
        max-width: 600px;
        margin: 0 auto;
      }}
      @media (max-width: 420px) {{
        .grid {{
          grid-template-columns: 1fr;
        }}
      }}
      .flip-card {{
        background-color: transparent;
        width: 100%;
        height: 260px;
        perspective: 1000px;
        cursor: pointer;
        -webkit-tap-highlight-color: transparent;
      }}
      .flip-card-inner {{
        position: relative;
        width: 100%;
        height: 100%;
        text-align: center;
        transition: transform 0.7s cubic-bezier(0.4, 0.2, 0.2, 1);
        transform-style: preserve-3d;
      }}
      .flip-card.flipped .flip-card-inner {{
        transform: rotateY(180deg);
      }}
      .flip-card-front, .flip-card-back {{
        position: absolute;
        width: 100%;
        height: 100%;
        -webkit-backface-visibility: hidden;
        backface-visibility: hidden;
        border-radius: 18px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.12);
        overflow: hidden;
      }}
      .flip-card-front {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: white;
        padding: 16px;
        box-sizing: border-box;
      }}
      .card-title {{
        font-size: 1.5rem;
        font-weight: 800;
        text-shadow: 0 2px 6px rgba(0,0,0,0.15);
      }}
      .card-sub {{
        margin-top: 8px;
        font-size: 0.95rem;
        font-weight: 600;
        opacity: 0.95;
      }}
      .flip-card-back {{
        background-color: #ffffff;
        transform: rotateY(180deg);
        display: flex;
      }}
      .flip-card-back img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
      }}
      .missing {{
        margin: auto;
        color: #6b7280;
        font-size: 1rem;
      }}
    </style>
    </head>
    <body>
      <div class="grid">
        {cards_html}
      </div>
    </body>
    </html>
    """

    st.iframe(html_code, height=600)

    if st.button("Pronta per il 2027? Clicca qui! ✨"):
        st.session_state.pagina = 2
        st.rerun()

# ---------------- PAGINA 2: SORPRESA 2027 ----------------
elif st.session_state.pagina == 2:
    st.balloons()
    st.markdown(
        "<h2>anche nel 2027 ci saranno sicuramente esperienze pazze da fare insieme, iniziamo cooooon...</h2>",
        unsafe_allow_html=True
    )
    st.markdown("<p class='sub'>Tocca la card per scoprire la sorpresa! 🎁</p>", unsafe_allow_html=True)

    # Sostituisci "finale2027.jpeg" con il nome esatto della tua immagine finale
    foto_finale = "/Users/mariaassuntaiacovo/Desktop/regalo luci/finale2027.jpeg"
    try:
        src_finale = img_to_base64(foto_finale)
        back_finale = f'<img src="{src_finale}" alt="Sorpresa 2027">'
    except FileNotFoundError:
        back_finale = f'<div class="missing">Aggiungi il file<br><b>{foto_finale}</b></div>'

    html_finale = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        margin: 0;
        padding: 12px;
        background: transparent;
        display: flex;
        justify-content: center;
      }}
      .flip-card {{
        background-color: transparent;
        width: 100%;
        max-width: 360px;
        height: 400px;
        perspective: 1000px;
        cursor: pointer;
        -webkit-tap-highlight-color: transparent;
      }}
      .flip-card-inner {{
        position: relative;
        width: 100%;
        height: 100%;
        text-align: center;
        transition: transform 0.8s cubic-bezier(0.4, 0.2, 0.2, 1);
        transform-style: preserve-3d;
      }}
      .flip-card.flipped .flip-card-inner {{
        transform: rotateY(180deg);
      }}
      .flip-card-front, .flip-card-back {{
        position: absolute;
        width: 100%;
        height: 100%;
        -webkit-backface-visibility: hidden;
        backface-visibility: hidden;
        border-radius: 22px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.16);
        overflow: hidden;
      }}
      .flip-card-front {{
        background: linear-gradient(135deg, #f43f5e, #a855f7);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: white;
        padding: 20px;
        box-sizing: border-box;
      }}
      .card-title {{
        font-size: 2rem;
        font-weight: 900;
        text-shadow: 0 2px 8px rgba(0,0,0,0.2);
      }}
      .card-sub {{
        margin-top: 12px;
        font-size: 1.05rem;
        font-weight: 600;
      }}
      .flip-card-back {{
        background-color: #ffffff;
        transform: rotateY(180deg);
        display: flex;
      }}
      .flip-card-back img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
      }}
      .missing {{
        margin: auto;
        color: #6b7280;
        font-size: 1rem;
      }}
    </style>
    </head>
    <body>
      <div class="flip-card" onclick="this.classList.toggle('flipped')">
        <div class="flip-card-inner">
          <div class="flip-card-front">
            <div class="card-title">SORPRESA 2027 🎉</div>
            <div class="card-sub">Tocca per scoprire!</div>
          </div>
          <div class="flip-card-back">
            {back_finale}
          </div>
        </div>
      </div>
    </body>
    </html>
    """

    st.iframe(html_finale, height=440)

    if st.button("← Torna ai ricordi del 2026"):
        st.session_state.pagina = 1
        st.rerun()