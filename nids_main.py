import pandas as pd
import numpy as np
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="AI-Based Network Intrusion Detection System",
                   layout="wide")

st.title("🔐 AI-Based Network Intrusion Detection System")
st.markdown("### Machine Learning Powered Network Security Tool")

# -------------------------------
# DATA LOADING FUNCTION
# -------------------------------
def load_data(simulation=True):
    if simulation:
        np.random.seed(42)
        data = {
            "packet_size": np.random.randint(20, 1500, 1000),
            "duration": np.random.rand(1000) * 10,
            "src_bytes": np.random.randint(0, 50000, 1000),
            "dst_bytes": np.random.randint(0, 50000, 1000),
            "label": np.random.choice([0, 1], 1000, p=[0.7, 0.3])
        }
        return pd.DataFrame(data)
    else:
        return pd.read_csv("Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv")

# -------------------------------
# SIDEBAR CONTROLS
# -------------------------------
st.sidebar.header("⚙️ Control Panel")

mode = st.sidebar.radio(
    "Select Data Mode",
    ("Simulation Mode", "Real Dataset Mode")
)

train_model = st.sidebar.button("🚀 Train Model Now")

# -------------------------------
# LOAD DATA
# -------------------------------
df = load_data(simulation=(mode == "Simulation Mode"))

st.subheader("📊 Dataset Preview")
st.dataframe(df.head())

# -------------------------------
# MODEL TRAINING
# -------------------------------
if train_model:
    X = df.drop("label", axis=1)
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100, random_state=42
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    st.success(f"✅ Model Trained Successfully | Accuracy: {acc:.2f}")

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots()
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    st.pyplot(fig)

    st.session_state["model"] = model

# -------------------------------
# LIVE TRAFFIC SIMULATOR
# -------------------------------
st.subheader("🌐 Live Traffic Simulator")

packet_size = st.slider("Packet Size (bytes)", 20, 1500, 500)
duration = st.slider("Duration (seconds)", 0.0, 10.0, 1.2)
src_bytes = st.slider("Source Bytes", 0, 50000, 1000)
dst_bytes = st.slider("Destination Bytes", 0, 50000, 800)

if st.button("🔍 Detect Intrusion"):
    if "model" not in st.session_state:
        st.warning("⚠️ Please train the model first!")
    else:
        sample = np.array([[packet_size, duration, src_bytes, dst_bytes]])
        prediction = st.session_state["model"].predict(sample)

        if prediction[0] == 1:
            st.error("🚨 Intrusion Detected!")
        else:
            st.success("✅ Normal Traffic")
