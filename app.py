import streamlit as st
import pandas as pd
import math

st.set_page_config(
    page_title="Textile Color Matcher & RGB/HEX Viewer",
    page_icon="🎨",
    layout="wide",
)

st.title("🎨 Textile Color Matcher & RGB/HEX Viewer")
st.caption("AI234 Capstone Project | Roll No. 25TE043 | Department of Textile Engineering | MUET Jamshoro")

st.write(
    "Choose two fabric colours with the colour pickers. View them side by side, "
    "inspect their RGB and HEX values, and calculate a basic colour difference score."
)

def hex_to_rgb(hex_color: str):
    value = hex_color.lstrip("#")
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))

def rgb_distance(rgb1, rgb2):
    """Euclidean distance in 8-bit RGB space; maximum possible value is sqrt(3*255^2)."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(rgb1, rgb2)))

def difference_label(distance):
    # Normalize Euclidean RGB distance to a 0–100 scale.
    score = (distance / math.sqrt(3 * 255**2)) * 100
    if score < 10:
        label = "Very similar"
    elif score < 25:
        label = "Similar"
    elif score < 45:
        label = "Moderately different"
    elif score < 70:
        label = "Different"
    else:
        label = "Very different"
    return score, label

left, right = st.columns(2)
with left:
    st.subheader("Fabric Colour 1")
    color1 = st.color_picker("Choose first fabric colour", "#2E86AB", key="color1")
with right:
    st.subheader("Fabric Colour 2")
    color2 = st.color_picker("Choose second fabric colour", "#F6AE2D", key="color2")

rgb1 = hex_to_rgb(color1)
rgb2 = hex_to_rgb(color2)
distance = rgb_distance(rgb1, rgb2)
score, label = difference_label(distance)

st.divider()
st.subheader("Side-by-side colour comparison")
swatch1, swatch2 = st.columns(2)
with swatch1:
    st.markdown(
        f'<div style="background:{color1};height:145px;border-radius:12px;border:1px solid #bbb;"></div>',
        unsafe_allow_html=True,
    )
    st.markdown(f"**Colour 1 — {color1.upper()}**")
with swatch2:
    st.markdown(
        f'<div style="background:{color2};height:145px;border-radius:12px;border:1px solid #bbb;"></div>',
        unsafe_allow_html=True,
    )
    st.markdown(f"**Colour 2 — {color2.upper()}**")

st.subheader("RGB and HEX values")
values = pd.DataFrame(
    [
        {"Colour": "Colour 1", "HEX": color1.upper(), "Red (R)": rgb1[0], "Green (G)": rgb1[1], "Blue (B)": rgb1[2]},
        {"Colour": "Colour 2", "HEX": color2.upper(), "Red (R)": rgb2[0], "Green (G)": rgb2[1], "Blue (B)": rgb2[2]},
    ]
)
st.dataframe(values, use_container_width=True, hide_index=True)

st.subheader("Basic colour difference")
m1, m2, m3 = st.columns(3)
m1.metric("RGB distance", f"{distance:.2f}")
m2.metric("Normalized difference", f"{score:.1f}/100")
m3.metric("Comparison", label)

st.progress(min(score / 100, 1.0))
st.caption(
    "Interpretation: 0 means identical RGB values; larger values indicate a greater numerical "
    "difference in RGB space."
)

with st.expander("How is the difference calculated?"):
    st.write(
        "The app calculates the Euclidean distance between the two RGB colour points: "
        "√[(R₁−R₂)² + (G₁−G₂)² + (B₁−B₂)²]. "
        "The result is also normalized to a 0–100 scale using the maximum possible 8-bit RGB distance."
    )
    st.info(
        "This is a basic RGB comparison, not a perceptually uniform colour-difference formula such as CIEDE2000. "
        "Actual fabric appearance can also change with lighting, surface texture, dyeing, finishing and measurement conditions."
    )

st.download_button(
    "⬇️ Download colour comparison as CSV",
    data=values.to_csv(index=False).encode("utf-8"),
    file_name="25TE043_colour_comparison.csv",
    mime="text/csv",
)

with st.expander("Limitations & Responsible Use"):
    st.write(
        "This educational application compares digital RGB values selected on a screen. "
        "Screen calibration, lighting, fabric texture and viewing conditions can affect perceived colour. "
        "The RGB distance is a simple numerical indicator and must not be treated as an official "
        "textile colour-matching or quality-control result. For industrial decisions, use calibrated "
        "measurement equipment and an appropriate standardized colour-difference method."
    )

st.caption("Prepared for AI234 | Roll No. 25TE043 | Textile Engineering | MUET Jamshoro")
