import pandas as pd
import streamlit as st
import plotly.express as px

# Load dataset
df = pd.read_csv("data.csv")

# Clean data
df = df[df['Calories'] > 0]
df['Protein per Calorie'] = df['Protein'] / df['Calories']

st.set_page_config(page_title="McDonald's MacroMatch", layout="wide")

# Title and description
st.title("🍔 McDonald's MacroMatch – Find the Perfect Meal for Your Goal")
st.markdown("""
Get **personalized McDonald's menu suggestions** based on your fitness goal.
We analyze **Protein, Carbs, and Fat** to recommend the best options for:
- 💪 Bulk
- ✂️ Cut
- ⚖️ Maintenance
""")

goal = st.selectbox("Choose your goal", ["bulk", "cut", "maintenance"])

# Suggestion logic
def suggest_items(goal):
    if goal == "bulk":
        return df[(df['Protein'] >= 20) & (df['Carbohydrates'] >= 30) & (df['Total Fat'] >= 15)] \
            .sort_values(['Protein', 'Carbohydrates', 'Total Fat'], ascending=False).head(10)
    elif goal == "cut":
        return df[(df['Protein'] >= 20) & (df['Carbohydrates'] <= 30) & (df['Total Fat'] <= 15)] \
            .sort_values('Protein per Calorie', ascending=False).head(10)
    elif goal == "maintenance":
        return df[(df['Protein'] >= 15) & (df['Carbohydrates'].between(20, 50)) & (df['Total Fat'].between(10, 20))] \
            .sort_values('Protein per Calorie', ascending=False).head(10)

# Get recommendations
recommended = suggest_items(goal)

# Show table
st.subheader(f"Recommended Items for **{goal.capitalize()}**")
st.dataframe(recommended[['Item', 'Calories', 'Protein', 'Carbohydrates', 'Total Fat']])

# Plot
st.subheader("📊 Nutrition Breakdown")
st.markdown("This chart shows **Protein, Carbs, and Fat content** for each recommended item.")

melted = recommended.melt(id_vars=["Item"], value_vars=["Protein", "Carbohydrates", "Total Fat"], var_name="Nutrient", value_name="Grams")
fig = px.bar(melted, x="Item", y="Grams", color="Nutrient", barmode="group", title=f"{goal.capitalize()} Goal - Nutrient Comparison")
st.plotly_chart(fig, use_container_width=True)
