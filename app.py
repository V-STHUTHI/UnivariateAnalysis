import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Harry Potter Univariate Analysis", page_icon="⚡", layout="wide")

st.title("⚡ Harry Potter Univariate Analysis")
st.write("Explore the statistical distributions of the Harry Potter dataset.")

# Load Data
base_dir = os.path.dirname(os.path.abspath(__file__))
df_path = os.path.join(base_dir, "harry_potter_master_data.csv")

@st.cache_data
def load_data():
    return pd.read_csv(df_path)

try:
    df = load_data()
    st.subheader("Data Preview")
    st.dataframe(df.head(10))
    
    st.divider()
    
    st.subheader("Visualizations")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("#### 📊 Seaborn Countplot")
        fig, ax = plt.subplots()
        sns.countplot(x=df['entity_type'], ax=ax)
        plt.title("Seaborn Countplot")
        st.pyplot(fig)
        
        st.write("#### 🍕 Pandas Pie Chart")
        fig, ax = plt.subplots()
        df['entity_type'].value_counts().plot(kind='pie', autopct='%.2f', ax=ax)
        plt.title("Pandas Pie Chart")
        st.pyplot(fig)

    with col2:
        st.write("#### 📈 Pandas Bar Chart")
        fig, ax = plt.subplots()
        df['entity_type'].value_counts().plot(kind='bar', ax=ax)
        plt.title("Pandas Bar Chart")
        st.pyplot(fig)

        st.write("#### 📦 Boxplot (Encoded Categorical Data)")
        fig, ax = plt.subplots()
        sns.boxplot(x=df['entity_type'].astype('category').cat.codes, ax=ax)
        plt.title("Boxplot of Entity Categories (Encoded)")
        plt.xlabel("Category Code (0:Books, 1:Characters, etc.)")
        st.pyplot(fig)

    st.write("#### 📊 Matplotlib Histogram")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(df['entity_type'], bins=5)
    plt.title("Matplotlib Histogram")
    st.pyplot(fig)

except Exception as e:
    st.error(f"Error loading or plotting data: {e}")
