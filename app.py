import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="Para você ❤️", page_centered=True)

st.title("❤️")

# Equação paramétrica clássica do coração
t = np.linspace(0, 2 * np.pi, 400)
x = 16 * np.sin(t) ** 3
y = (
    13 * np.cos(t)
    - 5 * np.cos(2 * t)
    - 2 * np.cos(3 * t)
    - np.cos(4 * t)
)

fig, ax = plt.subplots(figsize=(5, 5))
ax.fill(x, y, color="red")
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_alpha(0.0)

st.pyplot(fig, transparent=True)
st.markdown(
    "<h3 style='text-align: center;'>Eu te amo mil milhões</h3>",
    unsafe_allow_html=True,
)
