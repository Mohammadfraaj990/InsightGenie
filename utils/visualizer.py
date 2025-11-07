import streamlit as st
import plotly.express as px

def generate_chart(df, chart_type):
    columns = df.columns.tolist()
    x_col = st.selectbox("Select X-axis", columns)
    y_col = st.selectbox("Select Y-axis", columns)

    if chart_type == "Bar":
        fig = px.bar(df, x=x_col, y=y_col, color=x_col, template="plotly_dark")
    elif chart_type == "Line":
        fig = px.line(df, x=x_col, y=y_col, template="plotly_dark")
    elif chart_type == "Scatter":
        fig = px.scatter(df, x=x_col, y=y_col, color=y_col, template="plotly_dark")
    elif chart_type == "Pie":
        fig = px.pie(df, names=x_col, values=y_col, template="plotly_dark")
    else:
        st.warning("Select a valid chart type.")
        return

    st.plotly_chart(fig, use_container_width=True)
