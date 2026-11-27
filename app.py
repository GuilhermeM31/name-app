import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Para você ❤️", layout="centered")

html_code = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  body {
    margin: 0;
    padding: 16px 0;
    background: transparent;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: sans-serif;
    color: #ffffff;
  }

  .emoji-top {
    font-size: 36px;
    margin-bottom: 8px;
  }

  svg {
    width: 280px;
    height: 280px;
    overflow: visible;
  }

  .heart-path {
    fill: #ff1e42;
    fill-opacity: 0;
    stroke: #ff1e42;
    stroke-width: 5;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 900;
    stroke-dashoffset: 900;
    animation: drawStroke 2.6s ease-in-out forwards, fillHeart 0.8s ease forwards 2.5s;
  }

  .mensagem {
    margin-top: 14px;
    font-size: 24px;
    font-weight: 700;
    text-align: center;
    opacity: 0;
    transform: translateY(8px);
    animation: showText 0.7s ease forwards 3.1s;
  }

  @keyframes drawStroke {
    to {
      stroke-dashoffset: 0;
    }
  }

  @keyframes fillHeart {
    to {
      fill-opacity: 1;
    }
  }

  @keyframes showText {
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }
</style>
</head>
<body>
  <div class="emoji-top">❤️</div>

  <svg viewBox="-20 -18 40 36">
    <path class="heart-path" d="
      M 0 -5
      C 0 -11, -10 -14, -14 -7
      C -18 -1, -12 7, 0 14
      C 12 7, 18 -1, 14 -7
      C 10 -14, 0 -11, 0 -5
      Z
    " />
  </svg>

  <div class="mensagem">Eu te amo mil milhões</div>
</body>
</html>
"""

components.html(html_code, height=410)
