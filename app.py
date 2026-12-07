import streamlit as st

# --- Page setup ---
st.set_page_config(page_title="Robot Motion App", layout="wide")

# --- HTML + CSS + JS ---
st.markdown("""
    <style>
    body {
        margin: 0;
        overflow: hidden;
        background-color: #0b0c10;
    }

    .robot-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        z-index: -1;
    }

    #robot {
        position: absolute;
        transition: transform 0.3s ease-out;
        width: 150px;
        opacity: 0.8;
        filter: drop-shadow(0 0 10px #00ffff);
        animation: float 4s ease-in-out infinite;
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    </style>

    <div class="robot-bg">
        <img src="https://upload.wikimedia.org/wikipedia/commons/3/3a/Robot_icon.svg" id="robot" alt="AI Robot">
    </div>

    <script>
    document.addEventListener('mousemove', (e) => {
        const robot = document.getElementById('robot');
        const x = (e.clientX / window.innerWidth - 0.5) * 30;
        const y = (e.clientY / window.innerHeight - 0.5) * 30;
        robot.style.transform = `translate(${x}px, ${y}px) rotate(${x/2}deg)`;
    });
    </script>
""", unsafe_allow_html=True)
 
# --- App content ---
st.markdown("""
<div style='position:relative;z-index:1;padding:24px;color:#E6EEF3'>
    <h1 style='margin:0 0 8px 0;'>Robot Motion App</h1>
    <p style='margin:0 0 12px 0;opacity:0.85'>Interactive demo showing a floating robot that follows the cursor.</p>
</div>
""", unsafe_allow_html=True)

# Sidebar controls to adjust the robot
size = st.sidebar.slider("Robot size (px)", 50, 400, 150)
opacity = st.sidebar.slider("Robot opacity", 0.1, 1.0, 0.8)
speed = st.sidebar.slider("Float speed (s)", 1.0, 8.0, 4.0)

st.markdown(f"""
<style>
    #robot {{ width: {size}px; opacity: {opacity}; animation-duration: {speed}s; }}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.write("Use the sliders above to change the robot appearance.")

