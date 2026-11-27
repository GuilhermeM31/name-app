import time
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="Para você ❤️", layout="centered")
st.title("❤️")

placeholder = st.empty()

t_full = np.linspace(0, 2 * np.pi, 200)
x_full = 16 * np.sin(t_full) ** 3
y_full = (
    13 * np.cos(t_full)
    - 5 * np.cos(2 * t_full)
    - 2 * np.cos(3 * t_full)
    - np.cos(4 * t_full)
)

passos = 25
for i in range(2, passos + 1):
    idx = int(len(t_full) * (i / passos))
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(x_full[:idx], y_full[:idx], color="red", linewidth=3)
    ax.fill(x_full[:idx], y_full[:idx], color="red", alpha=0.85)
    ax.set_xlim(-20, 20)
    ax.set_ylim(-18, 15)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_alpha(0.0)

    with placeholder.container():
        st.pyplot(fig, transparent=True)
    plt.close(fig)
    time.sleep(0.08)

st.markdown(
    "<h3 style='text-align: center;'>Eu te amo mil milhões</h3>",
    unsafe_allow_html=True,
)
