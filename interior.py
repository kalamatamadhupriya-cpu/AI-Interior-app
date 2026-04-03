import streamlit as st

# 🔹 ADDED ML (imports)
from sklearn.linear_model import LinearRegression
import numpy as np

# Page config
st.set_page_config(page_title="🏡  Interior Designer", layout="wide")
st.title("🏡 AI Interior Designer")
st.write("Welcome to the AI Interior Designer! This tool generates personalized interior design suggestions based on your preferences.")

# Divider
st.markdown("---")

# BACKGROUND IMAGE + TEXT STYLING
st.markdown("""
<style>

/* Background Image with Overlay */
[data-testid="stAppViewContainer"] {
    background-image: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), 
    url("https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?ixlib=rb-4.0.3&auto=format&fit=crop&w=1600&q=80");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* All text white for visibility */
h1, h2, h3, h4, h5, h6, p, label, span, div {
    color: white !important;
}

/* Specific fix for Sidebar and Inputs */
input, textarea {
    color: white !important;
    background-color: rgba(255, 255, 255, 0.1) !important;
    border: 1px solid white !important;
}

/* Button styling */
.stButton>button {
    background-color: white;
    color: black;
    font-weight: bold;
    border-radius: 8px;
}

/* Vertical line color */
div[data-testid="column"]:nth-of-type(1) {
    border-right: 2px solid rgba(255, 255, 255, 0.3);
}

</style>
""", unsafe_allow_html=True)

# 2 columns
col1, col2 = st.columns([1, 1])

# LEFT SIDE
with col1:
    st.header("Enter Details")

    name = st.text_input("Enter your name")
    area = st.number_input("Enter house size (in square feet)", min_value=0)
    style = st.multiselect(
        "Choose Interior Style",
        ["Modern", "Traditional", "Minimalist", "Luxury"]
    )
    budget = st.number_input("Enter your budget (in Rupees)", min_value=0)
    color = st.multiselect("Preferred Color", ["White", "Blue", "Green", "Brown", "Grey","yellow", "Custom"])

# RIGHT SIDE
with col2:
    st.header("Preferences")

    rooms = st.slider("Number of Rooms", 1, 10)
    floors = st.slider("Number of Floors", 1, 5)

# Vertical line
st.markdown("""
<style>
div[data-testid="column"]:nth-of-type(1) {
    border-right: 3px solid white;
}
</style>
""", unsafe_allow_html=True)

st.markdown("---")

# SIMPLE ML LOGIC
def suggest_design(area, budget, style, rooms, floors):
    if budget > 1000000:
        return f"Luxury {style} design with premium furniture, smart lighting and spacious layout."
    elif budget > 500000:
        return f"{style} design with balanced furniture, good lighting and optimized space."
    else:
        return f"Simple {style} design with minimal furniture and budget-friendly decor."

# 🔹 ADDED ML (model training)
X = np.array([
    [500, 2, 1],
    [1000, 3, 1],
    [1500, 4, 2],
    [2000, 5, 2],
    [2500, 6, 3]
])

y = np.array([1, 2, 3, 4, 5])

ml_model = LinearRegression()
ml_model.fit(X, y)

# Button
if st.button("Get AI Suggestion"):

    suggestion = suggest_design(area, budget, style, rooms, floors)

    # Area division
    if rooms > 0:
        area_per_room = area / rooms
    else:
        area_per_room = 0

    st.subheader("✨ AI Suggestions")
    st.write(f"Hello {name}, based on your inputs:")

    st.success(suggestion)

    st.markdown("### 📐 Room Planning Suggestions")
    st.write(f"• Total Area: {area} sq.ft")
    st.write(f"• Total Rooms: {rooms}")
    st.write(f"• Each room approx: {round(area_per_room, 2)} sq.ft")

    if area_per_room < 100:
        st.warning("• Rooms are compact → Use space-saving furniture")
    elif area_per_room < 200:
        st.info("• Medium size rooms → Balanced furniture layout")
    else:
        st.success("• Spacious rooms → You can add luxury interiors")

    if "Modern" in style:
        st.write("• Use LED lighting and modular furniture")
    if "Traditional" in style:
        st.write("• Use wooden textures and warm colors")
    if "Minimalist" in style:
        st.write("• Keep less furniture and clean design")
    if "Luxury" in style:
        st.write("• Add chandeliers and premium materials")

    st.subheader("🏡 Suggested Design Image")

    if "Modern" in style:
        st.image("https://images.unsplash.com/photo-1600585154340-be6161a56a0c")
    elif "Traditional" in style:
        st.image("https://images.unsplash.com/photo-1613977257363-707ba9348227")
    elif "Minimalist" in style:
        st.image("https://images.unsplash.com/photo-1505693416388-ac5ce068fe85")
    elif "Luxury" in style:
        st.image("https://images.unsplash.com/photo-1600607687939-ce8a6c25118c")
    else:
        st.image("https://images.unsplash.com/photo-1618221195710-dd6b41faaea6")

    st.success(suggestion)

    # 🔹 ADDED ML (prediction output)
    input_data = np.array([[area, rooms, floors]])
    prediction = ml_model.predict(input_data)[0]

    st.markdown("### 🤖 ML Suggestion")

    if prediction < 2:
        st.write("Basic Interior Design Recommended")
    elif prediction < 4:
        st.write("Standard Interior Design Recommended")
    else:
        st.write("Luxury Interior Design Recommended")