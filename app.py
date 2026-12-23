import streamlit as st
import plotly.graph_objects as go
import numpy as np
import base64
import os

# ==========================================
# IMPORT FEATURES (opsional jika file sudah ada)
# ==========================================
try:
    from main.vector_operations import vector_operations_page
    from main.geometric_transformations import geometric_transformations_page
    HAS_PAGES = True
except ImportError:
    HAS_PAGES = False


# ==========================================
# FUNGSI PEMBACA FOTO (SUPPORT WEBP, PNG, JPG)
# ==========================================
def get_image_base64(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")
        ext = path.split(".")[-1].lower()
        if ext == "png":
            mime = "png"
        elif ext == "webp":
            mime = "webp"
        else:
            mime = "jpeg"
        return f"data:image/{mime};base64,{data}"
    return None


# ==========================================
# PAGE CONFIG (TANPA SIDEBAR)
# ==========================================
st.set_page_config(
    page_title="LINÉRA | Linear Algebra Interactive Canvas",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# GLOBAL CSS (TOP NAVBAR, HERO, EXPLORE, TEAM, GUIDE)
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,500;0,600;1,500;1,600&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Sembunyikan sidebar sepenuhnya & buat header transparan */
[data-testid="stSidebar"] { display: none !important; }
[data-testid="collapsedControl"] { display: none !important; }
header[data-testid="stHeader"] {
    background-color: transparent !important;
    height: 0.5rem !important;
}
div[data-testid="stToolbar"] { visibility: hidden; }
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }

.stApp {
    background-color: #F4F7FC;
    color: #0F172A;
}

.block-container {
    padding: 0 3.2rem 3.5rem 3.2rem !important;
    max-width: 1400px !important;
    margin: 0 auto !important;
}

/* ==========================================
   TOP NAVBAR
   ========================================== */
.navbar-bg {
    background: #FFFFFF;
    margin: 0 -3.2rem 2.2rem -3.2rem;
    padding: 14px 3.2rem;
    border-bottom: 1px solid #E2E8F0;
    box-shadow: 0 2px 12px rgba(15, 23, 42, 0.03);
}

.nav-brand {
    display: flex;
    align-items: center;
    gap: 10px;
}

.nav-brand-title {
    font-size: 20px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: 0.6px;
    line-height: 1;
}

.nav-brand-badge {
    font-size: 9px;
    font-weight: 700;
    color: #475569;
    background: #F1F5F9;
    padding: 3px 7px;
    border-radius: 5px;
    letter-spacing: 0.7px;
    margin-left: 4px;
}

.nav-right {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 12px;
    padding-top: 4px;
}

.badge-live {
    background: #EAF2FF;
    color: #1D4ED8;
    font-size: 12px;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 20px;
    border: 1px solid #BFDBFE;
}

/* Styling khusus tombol di dalam top navbar */
div[data-testid="stHorizontalBlock"]:first-of-type button[kind="primary"] {
    background-color: #EAF2FF !important;
    color: #1D4ED8 !important;
    border: 1px solid #BFDBFE !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    white-space: nowrap !important;
}

div[data-testid="stHorizontalBlock"]:first-of-type button[kind="tertiary"] {
    color: #475569 !important;
    font-weight: 500 !important;
    white-space: nowrap !important;
}

/* ==========================================
   BUTTONS
   ========================================== */
div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    font-size: 13.5px;
    padding: 8px 14px;
    transition: all 0.2s ease;
}

button[kind="primary"] {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    border: none !important;
}

button[kind="primary"]:hover {
    background-color: #1E3A8A !important;
}

button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #1D4ED8 !important;
    border: 1.5px solid #93C5FD !important;
}

button[kind="secondary"]:hover {
    background-color: #EFF6FF !important;
    border-color: #1D4ED8 !important;
}

button[kind="tertiary"] {
    background-color: transparent !important;
    color: #475569 !important;
    border: none !important;
    font-weight: 600 !important;
}

button[kind="tertiary"]:hover {
    background-color: #F1F5F9 !important;
    color: #1E3A8A !important;
}

/* ==========================================
   CONTAINER BORDER -> KARTU PUTIH RAPI
   ========================================== */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 20px !important;
    padding: 18px 20px 14px 20px !important;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.04);
}

/* ==========================================
   HERO SECTION
   ========================================== */
.hero-sans {
    font-family: 'DM Sans', sans-serif;
    font-size: 62px;
    font-weight: 800;
    color: #0F172A;
    line-height: 1.02;
    letter-spacing: -2px;
    margin: 0;
}

.hero-serif {
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-weight: 500;
    font-size: 66px;
    color: #1E40AF;
    line-height: 1.08;
    letter-spacing: -1px;
    margin: 0 0 18px 0;
}

.hero-desc {
    color: #475569;
    font-size: 16px;
    line-height: 1.65;
    max-width: 390px;
    margin-bottom: 22px;
}

.hero-pill {
    display: inline-block;
    background: #EAF2FF;
    color: #1D4ED8;
    font-size: 12px;
    font-weight: 600;
    padding: 9px 16px;
    border-radius: 10px;
    border: 1px solid #BFDBFE;
}

.canvas-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 10px;
    margin-top: 6px;
    border-top: 1px solid #F1F5F9;
}

.canvas-hint {
    font-size: 12px;
    color: #64748B;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 6px 12px;
    border-radius: 8px;
    font-weight: 500;
}

.view-pills {
    display: flex;
    gap: 6px;
    align-items: center;
}

.pill {
    font-size: 12px;
    padding: 5px 10px;
    border-radius: 7px;
    color: #475569;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    font-weight: 600;
}

.pill.active {
    background: #EAF2FF;
    color: #1D4ED8;
    border-color: #BFDBFE;
}

/* ==========================================
   EXPLORE LINÉRA SECTION
   ========================================== */
.explore-header {
    text-align: center;
    margin: 78px 0 36px 0;
}

.explore-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: #1D4ED8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.explore-title {
    font-size: 38px;
    font-weight: 800;
    color: #0F172A;
    margin: 0;
    letter-spacing: -0.8px;
}

.explore-underline {
    width: 52px;
    height: 3px;
    background: #2563EB;
    margin: 14px auto 16px auto;
    border-radius: 2px;
}

.explore-subtitle {
    color: #64748B;
    font-size: 15px;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.6;
}

.feature-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.04);
    margin-bottom: 12px;
    min-height: 235px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.feature-top {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 18px;
}

.feature-badge-icon {
    width: 40px;
    height: 40px;
    border-radius: 10px;
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.feature-badge-icon.cyan {
    background: #ECFEFF;
    border-color: #CFFAFE;
}

.feature-label {
    font-size: 11.5px;
    font-weight: 800;
    color: #1D4ED8;
    letter-spacing: 1px;
}

.feature-label.cyan {
    color: #0284C7;
}

.feature-body {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}

.feature-text h3 {
    font-size: 21px;
    font-weight: 800;
    color: #0F172A;
    margin: 0 0 10px 0;
}

.feature-text p {
    font-size: 14px;
    color: #475569;
    line-height: 1.65;
    margin: 0;
}

.feature-mini-graphic {
    width: 110px;
    height: 110px;
    min-width: 110px;
    border-radius: 14px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    display: flex;
    align-items: center;
    justify-content: center;
}

/* ==========================================
   PROJECT TEAM SECTION (GROUP 5)
   ========================================== */
.team-header {
    margin: 82px 0 28px 0;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    flex-wrap: wrap;
    gap: 16px;
}

.team-eyebrow {
    font-size: 11px;
    font-weight: 800;
    color: #1D4ED8;
    letter-spacing: 1.4px;
    margin-bottom: 6px;
    font-family: monospace;
}

.team-title-row {
    display: flex;
    align-items: center;
    gap: 12px;
}

.team-title {
    font-size: 34px;
    font-weight: 800;
    color: #0F172A;
    margin: 0;
    letter-spacing: -0.6px;
}

.team-group-pill {
    background: #EAF2FF;
    color: #1D4ED8;
    font-size: 12px;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 20px;
    border: 1px solid #BFDBFE;
}

.team-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3.5px solid #1D4ED8;
    border-radius: 18px;
    padding: 28px 22px 20px 22px;
    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.04);
    text-align: center;
    height: 100%;
}

.team-role-badge {
    background: #1D4ED8;
    color: #FFFFFF;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.8px;
    padding: 5px 12px;
    border-radius: 20px;
}

.team-role-badge.light {
    background: #FFFFFF;
    color: #1E3A8A;
    border: 1px solid #CBD5E1;
}

.team-name {
    font-size: 17px;
    font-weight: 800;
    color: #0F172A;
    margin: 0 0 10px 0;
    line-height: 1.3;
    min-height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.team-id-pill {
    display: inline-block;
    background: #EAF2FF;
    color: #1D4ED8;
    font-size: 11.5px;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 20px;
    border: 1px solid #BFDBFE;
    margin-bottom: 18px;
}

.team-meta-box {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 10px 12px;
    text-align: left;
    margin-bottom: 10px;
}

.team-meta-label {
    font-size: 10px;
    font-weight: 700;
    color: #64748B;
    letter-spacing: 0.8px;
}

.team-meta-value {
    font-size: 13px;
    font-weight: 700;
    color: #0F172A;
    margin-top: 2px;
}

.team-meta-row {
    display: flex;
    gap: 10px;
}

.team-meta-half {
    flex: 1;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 11.5px;
    color: #475569;
}

.team-meta-half b {
    color: #0F172A;
}

.team-footer-role {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid #F1F5F9;
    font-size: 11.5px;
    color: #64748B;
    font-weight: 500;
}

/* ==========================================
   USER GUIDE PAGE (ENGLISH)
   ========================================== */
.guide-eyebrow {
    color: #1D4ED8;
    font-size: 11.5px;
    font-weight: 800;
    letter-spacing: 1.6px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.guide-title {
    font-size: 38px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.8px;
    margin: 0 0 10px 0;
    line-height: 1.15;
}

.guide-underline {
    width: 44px;
    height: 3.5px;
    background: #2563EB;
    border-radius: 4px;
    margin-bottom: 14px;
}

.guide-subtitle {
    color: #64748B;
    font-size: 15.5px;
    margin-bottom: 28px;
    line-height: 1.6;
}

.guide-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 18px;
    padding: 26px 24px 22px 24px;
    box-shadow: 0 10px 26px rgba(15, 23, 42, 0.04);
    min-height: 285px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.guide-card-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 22px;
}

.guide-icon-box {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.guide-icon-box.cyan {
    background: #ECFEFF;
    border-color: #CFFAFE;
}

.guide-step-badge {
    background: #EAF2FF;
    color: #1D4ED8;
    font-size: 12px;
    font-weight: 800;
    padding: 4px 10px;
    border-radius: 20px;
    border: 1px solid #BFDBFE;
}

.guide-card h3 {
    font-size: 20px;
    font-weight: 800;
    color: #0F172A;
    margin: 0 0 10px 0;
}

.guide-card p {
    font-size: 14px;
    color: #475569;
    line-height: 1.65;
    margin: 0 0 22px 0;
}

.guide-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.guide-tag {
    background: #F1F5F9;
    color: #1E3A8A;
    font-size: 11.5px;
    font-weight: 700;
    padding: 5px 11px;
    border-radius: 20px;
    border: 1px solid #E2E8F0;
}

.guide-tip {
    background: #EAF2FF;
    border: 1px solid #BFDBFE;
    border-left: 5px solid #1D4ED8;
    border-radius: 14px;
    padding: 16px 20px;
    margin-top: 24px;
    color: #1E293B;
    font-size: 14px;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNGSI VISUALISASI 3D INTERAKTIF
# ==========================================
def create_3d_canvas(vx, vy, vz, mode="Isometric"):
    fig = go.Figure()

    u = np.linspace(-2.5, 2.5, 2)
    v = np.linspace(-2.5, 2.5, 2)
    U, V = np.meshgrid(u, v)

    planes = [
        (U, V, 0.35 * U - 0.25 * V, "rgba(37, 99, 235, 0.30)", "#1D4ED8"),
        (U, 0.3 * U + 0.4 * V, V, "rgba(14, 165, 233, 0.26)", "#0284C7"),
        (0.4 * U - 0.3 * V, U, V, "rgba(79, 70, 229, 0.24)", "#4338CA"),
    ]

    for X, Y, Z, fill_col, line_col in planes:
        fig.add_trace(go.Surface(
            x=X, y=Y, z=Z,
            showscale=False,
            opacity=0.68,
            colorscale=[[0, fill_col], [1, fill_col]],
            hoverinfo="skip",
            contours=dict(
                x=dict(show=True, color=line_col, width=2),
                y=dict(show=True, color=line_col, width=2),
                z=dict(show=False)
            )
        ))

    vectors = [
        (vx, vy, vz, "#1D4ED8", "v₁"),
        (1.2, -1.8, 1.4, "#0284C7", "v₂"),
        (-1.4, 1.0, -1.2, "#2563EB", "v₃"),
    ]

    for x, y, z, color, label in vectors:
        fig.add_trace(go.Scatter3d(
            x=[0, x], y=[0, y], z=[0, z],
            mode="lines+markers+text",
            line=dict(color=color, width=6),
            marker=dict(size=[3, 6], color=color),
            text=["", label],
            textposition="top center",
            textfont=dict(size=14, color="#1E3A8A", family="DM Sans"),
            hovertemplate=f"<b>{label}</b>: ({x:.1f}, {y:.1f}, {z:.1f})<extra></extra>",
            showlegend=False
        ))

    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[0],
        mode="markers",
        marker=dict(size=5, color="#0F172A"),
        showlegend=False,
        hoverinfo="skip"
    ))

    projection_type = "orthographic" if mode == "Isometric" else "perspective"

    fig.update_layout(
        height=440,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        scene=dict(
            xaxis=dict(range=[-3, 3], title="X", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1", zerolinecolor="#334155"),
            yaxis=dict(range=[-3, 3], title="Y", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1", zerolinecolor="#334155"),
            zaxis=dict(range=[-3, 3], title="Z", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1", zerolinecolor="#334155"),
            camera=dict(
                eye=dict(x=1.6, y=1.6, z=1.3),
                projection=dict(type=projection_type)
            ),
            aspectmode="cube"
        )
    )
    return fig


# ==========================================
# SESSION STATE
# ==========================================
if "page" not in st.session_state:
    st.session_state.page = "Home"


# ==========================================
# TOP NAVBAR FULL-WIDTH (LINÉRA - TANPA EMOJI & BERSIH)
# ==========================================
st.markdown('<div class="navbar-bg">', unsafe_allow_html=True)
nav_left, nav_mid, nav_right = st.columns([2.2, 4.6, 2.2], vertical_alignment="center")

with nav_left:
    st.markdown("""
    <div class="nav-brand">
      <svg width="32" height="32" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="6" y="6" width="20" height="20" rx="4" transform="rotate(15 16 16)" stroke="#1D4ED8" stroke-width="2.6" fill="rgba(59,130,246,0.12)"/>
        <rect x="14" y="14" width="20" height="20" rx="4" transform="rotate(-15 24 24)" stroke="#0EA5E9" stroke-width="2.6" fill="rgba(14,165,233,0.12)"/>
      </svg>
      <span class="nav-brand-title">LINÉRA</span>
      <span class="nav-brand-badge">FINAL PROJECT</span>
    </div>
    """, unsafe_allow_html=True)

with nav_mid:
    m1, m2, m3, m4 = st.columns([0.9, 1.0, 1.5, 0.9])
    nav_items = [
        (m1, "Home", "Home"),
        (m2, "Vectors", "Vectors"),
        (m3, "Transformations", "Transformations"),
        (m4, "Guide", "Guide"),
    ]
    for col, key, label in nav_items:
        with col:
            btn_type = "primary" if st.session_state.page == key else "tertiary"
            if st.button(label, key=f"nav_{key}", type=btn_type, use_container_width=True):
                st.session_state.page = key
                st.rerun()

with nav_right:
    st.markdown("""
    <div class="nav-right">
        <div class="badge-live">ℝ³ Live Space</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ==========================================
# HOME PAGE
# ==========================================
if st.session_state.page == "Home":
    # --- BAGIAN ATAS: HERO + SLIDER v1 + 3D CANVAS ---
    col_left, col_right = st.columns([0.95, 1.45], gap="large")

    with col_left:
        st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)
        st.markdown("""
            <div class="hero-sans">Linear</div>
            <div class="hero-serif">Algebra.</div>
            <div class="hero-desc">
                Explore vectors in 2D and 3D, then see how matrices transform an image.
            </div>
        """, unsafe_allow_html=True)

        cta1, cta2 = st.columns([0.52, 0.78], vertical_alignment="center")
        with cta1:
            if st.button("Get Started →", type="primary", use_container_width=True, key="hero_start"):
                st.session_state.page = "Vectors"
                st.rerun()
        with cta2:
            st.markdown('<span class="hero-pill">Interactive 3D · 2D Matrices</span>', unsafe_allow_html=True)

        st.markdown("<div style='height:22px;'></div>", unsafe_allow_html=True)

        # Kartu Kontrol Vektor v₁
        with st.container(border=True):
            st.markdown("<div style='font-size:14px; font-weight:800; color:#0F172A; margin-bottom:8px;'>Interactive Vector v₁ Controls</div>", unsafe_allow_html=True)
            vx = st.slider("x", -2.5, 2.5, 1.0, 0.1, key="hero_vx")
            vy = st.slider("y", -2.5, 2.5, 1.5, 0.1, key="hero_vy")
            vz = st.slider("z", -2.5, 2.5, 2.0, 0.1, key="hero_vz")
            st.caption("Adjust parameters to transform v₁ in real time on the canvas.")

    with col_right:
        with st.container(border=True):
            fig = create_3d_canvas(vx, vy, vz, mode="Isometric")
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
            st.markdown("""
                <div class="canvas-footer">
                    <div class="canvas-hint">✥ Drag to rotate</div>
                    <div class="view-pills">
                        <span class="pill">↻</span>
                        <span class="pill active">3D</span>
                        <span class="pill">Isometric</span>
                        <span class="pill">Perspective</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    # --- BAGIAN TENGAH: EXPLORE LINÉRA ---
    st.markdown("""
    <div class="explore-header">
        <div class="explore-eyebrow">◈ FEATURES &bull; INTERACTIVE MATHEMATICS</div>
        <div class="explore-title">Explore LINÉRA</div>
        <div class="explore-underline"></div>
        <div class="explore-subtitle">
            Select a specialized learning environment to begin experimenting with linear algebra concepts.
        </div>
    </div>
    """, unsafe_allow_html=True)

    f_col1, f_col2 = st.columns(2, gap="large")

    with f_col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-top">
                <div class="feature-badge-icon">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1D4ED8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="12" y1="20" x2="12" y2="4"></line>
                        <polyline points="8 8 12 4 16 8"></polyline>
                        <line x1="4" y1="12" x2="20" y2="12"></line>
                        <polyline points="16 12 20 8"></polyline>
                    </svg>
                </div>
                <div class="feature-label">01 / VECTOR MATHEMATICS</div>
            </div>
            <div class="feature-body">
                <div class="feature-text">
                    <h3>Vector Operations</h3>
                    <p>Perform vector calculations including addition, subtraction, scalar multiplication, dot product, cross product, magnitude, angle, and projection.</p>
                </div>
                <div class="feature-mini-graphic">
                    <svg width="82" height="82" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <line x1="50" y1="10" x2="50" y2="90" stroke="#94A3B8" stroke-width="1.5"/>
                        <line x1="10" y1="50" x2="90" y2="50" stroke="#94A3B8" stroke-width="1.5"/>
                        <polyline points="46,16 50,10 54,16" stroke="#94A3B8" stroke-width="1.5" fill="none"/>
                        <polyline points="84,46 90,50 84,54" stroke="#94A3B8" stroke-width="1.5" fill="none"/>
                        <line x1="50" y1="50" x2="78" y2="22" stroke="#1D4ED8" stroke-width="2.5" stroke-linecap="round"/>
                        <polyline points="70,22 78,22 78,30" stroke="#1D4ED8" stroke-width="2.5" fill="none"/>
                        <line x1="50" y1="50" x2="78" y2="68" stroke="#3B82F6" stroke-width="2.5" stroke-linecap="round"/>
                        <polyline points="71,70 78,68 76,61" stroke="#3B82F6" stroke-width="2.5" fill="none"/>
                        <line x1="78" y1="22" x2="78" y2="50" stroke="#93C5FD" stroke-width="1.5" stroke-dasharray="3 3"/>
                    </svg>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Explore Vector Operations  →", type="primary", use_container_width=True, key="card_vec"):
            st.session_state.page = "Vectors"
            st.rerun()

    with f_col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-top">
                <div class="feature-badge-icon cyan">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="4" y="4" width="16" height="16" rx="2"></rect>
                        <line x1="4" y1="10" x2="20" y2="10"></line>
                        <line x1="4" y1="15" x2="20" y2="15"></line>
                        <line x1="10" y1="4" x2="10" y2="20"></line>
                        <line x1="15" y1="4" x2="15" y2="20"></line>
                    </svg>
                </div>
                <div class="feature-label cyan">02 / IMAGE MATHEMATICS</div>
            </div>
            <div class="feature-body">
                <div class="feature-text">
                    <h3>Geometric Transformations</h3>
                    <p>Discover how matrices transform images through rotation, scaling, reflection, shearing, and translation.</p>
                </div>
                <div class="feature-mini-graphic">
                    <svg width="82" height="82" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <line x1="50" y1="10" x2="50" y2="90" stroke="#94A3B8" stroke-width="1.5"/>
                        <line x1="10" y1="50" x2="90" y2="50" stroke="#94A3B8" stroke-width="1.5"/>
                        <rect x="25" y="25" width="50" height="50" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"/>
                        <polygon points="32,28 80,18 68,72 20,82" fill="rgba(14,165,233,0.18)" stroke="#0284C7" stroke-width="2.2"/>
                    </svg>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Explore Geometric Transformations  →", type="secondary", use_container_width=True, key="card_trans"):
            st.session_state.page = "Transformations"
            st.rerun()

    # --- BAGIAN BAWAH: PROJECT TEAM (GROUP 5) ---
    st.markdown("""
    <div class="team-header">
        <div>
            <div class="team-eyebrow">[ TEAM DIRECTORY // GROUP 5 ]</div>
            <div class="team-title-row">
                <div class="team-title">Project Team</div>
                <span class="team-group-pill">Group 5</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    team_members = [
        {
            "name": "Aniss Respati Meila Maharani",
            "id": "0040202500076",
            "badge": "MEMBER 1",
            "badge_class": "light",
            "role": "Frontend & UI Development",
            "photo": "assets/images/aniss.webp"
        },
        {
            "name": "Shantika Frissa Dhea Ananda",
            "id": "004202500116",
            "badge": "MEMBER 2",
            "badge_class": "light",
            "role": "Technical Report",
            "photo": "assets/images/shantika.webp"
        },
        {
            "name": "Mahesy Naola Fortuna",
            "id": "004202500037",
            "badge": "MEMBER 3",
            "badge_class": "light",
            "role": "Documentation & Research",
            "photo": "assets/images/mahesy.webp"
        }
    ]

    t_cols = st.columns(3, gap="large")
    for col, member in zip(t_cols, team_members):
        img_src = get_image_base64(member["photo"])
        if img_src:
            photo_html = f'<div style="width:155px;height:155px;border-radius:50%;overflow:hidden;margin:0 auto 14px auto;border:3px solid #BFDBFE;box-shadow:0 6px 16px rgba(29,78,216,0.12);"><img src="{img_src}" style="width:100%;height:100%;object-fit:cover;object-position:center center;"></div>'
        else:
            photo_html = '<div style="width:155px;height:155px;border-radius:50%;background:linear-gradient(135deg,#EFF6FF 0%,#F8FAFC 100%);border:2px dashed #93C5FD;margin:0 auto 14px auto;display:flex;align-items:center;justify-content:center;color:#94A3B8;font-size:12px;">No Photo</div>'

        card_html = (
            '<div class="team-card">'
            f'{photo_html}'
            f'<div style="margin-bottom:10px;"><span class="team-role-badge {member["badge_class"]}" style="position:static;display:inline-block;">{member["badge"]}</span></div>'
            f'<div class="team-name">{member["name"]}</div>'
            f'<div class="team-id-pill">STUDENT ID · {member["id"]}</div>'
            '<div class="team-meta-box">'
            '<div class="team-meta-label">MAJOR</div>'
            '<div class="team-meta-value">⚙ Industrial Engineering</div>'
            '</div>'
            '<div class="team-meta-row">'
            '<div class="team-meta-half">BATCH <b>2025</b></div>'
            '<div class="team-meta-half">CLASS <b>4</b></div>'
            '</div>'
            f'<div class="team-footer-role">{member["role"]}</div>'
            '</div>'
        )
        with col:
            st.markdown(card_html, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; color:#94A3B8; font-size:12px; margin-top:52px; padding-top:20px; border-top:1px solid #E2E8F0;">
        <b>LINÉRA</b> &nbsp;·&nbsp; Linear Algebra Interactive Canvas &nbsp;·&nbsp; Group 5 Final Project
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# VECTOR OPERATIONS
# ==========================================
elif st.session_state.page == "Vectors":
    if HAS_PAGES:
        vector_operations_page()
    else:
        st.info("File `main/vector_operations.py` belum ditemukan.")


# ==========================================
# GEOMETRIC TRANSFORMATIONS
# ==========================================
elif st.session_state.page == "Transformations":
    if HAS_PAGES:
        geometric_transformations_page()
    else:
        st.info("File `main/geometric_transformations.py` belum ditemukan.")


# ==========================================
# GUIDE PAGE (ENGLISH)
# ==========================================
elif st.session_state.page == "Guide":
    st.markdown("""
    <div class="guide-eyebrow">USER GUIDE &bull; GETTING STARTED</div>
    <div class="guide-title">LINÉRA User Guide</div>
    <div class="guide-underline"></div>
    <div class="guide-subtitle">
        Follow these steps to explore the interactive linear algebra calculator effortlessly.
    </div>
    """, unsafe_allow_html=True)

    g_col1, g_col2, g_col3 = st.columns(3, gap="large")

    with g_col1:
        st.markdown("""
        <div class="guide-card">
            <div>
                <div class="guide-card-top">
                    <div class="guide-icon-box">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1D4ED8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
                            <polyline points="9 22 9 12 15 12 15 22"></polyline>
                        </svg>
                    </div>
                    <span class="guide-step-badge">01</span>
                </div>
                <h3>Home</h3>
                <p>Use the <b>x, y, z</b> sliders inside the Interactive Vector v₁ Controls card to move vector <b>v₁</b> in real time on the 3D canvas, then scroll down to explore LINÉRA features and our team.</p>
            </div>
            <div class="guide-tags">
                <span class="guide-tag">3D Canvas</span>
                <span class="guide-tag">Real-time</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with g_col2:
        st.markdown("""
        <div class="guide-card">
            <div>
                <div class="guide-card-top">
                    <div class="guide-icon-box">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1D4ED8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <line x1="7" y1="17" x2="17" y2="7"></line>
                            <polyline points="7 7 17 7 17 17"></polyline>
                        </svg>
                    </div>
                    <span class="guide-step-badge">02</span>
                </div>
                <h3>Vectors</h3>
                <p>Perform 2D &amp; 3D vector operations including addition, subtraction, dot product, cross product, angle, and projection.</p>
            </div>
            <div class="guide-tags">
                <span class="guide-tag">2D / 3D</span>
                <span class="guide-tag">Step-by-step</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with g_col3:
        st.markdown("""
        <div class="guide-card">
            <div>
                <div class="guide-card-top">
                    <div class="guide-icon-box cyan">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="2"></rect>
                            <line x1="3" y1="9" x2="21" y2="9"></line>
                            <line x1="9" y1="21" x2="9" y2="9"></line>
                        </svg>
                    </div>
                    <span class="guide-step-badge">03</span>
                </div>
                <h3>Transformations</h3>
                <p>Upload an image and see how transformation matrices (rotation, scaling, reflection, shearing, translation) visually transform objects.</p>
            </div>
            <div class="guide-tags">
                <span class="guide-tag">Matrix 3×3</span>
                <span class="guide-tag">Image Upload</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-tip">
        💡 <b>Navigation Tip:</b> Use the top navigation bar to switch between <b>Home</b>, <b>Vectors</b>, <b>Transformations</b>, and <b>Guide</b>, and hover over any plot to zoom or rotate in 3D.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; color:#94A3B8; font-size:12px; margin-top:48px; padding-top:20px; border-top:1px solid #E2E8F0;">
        <b>LINÉRA</b> &nbsp;·&nbsp; Linear Algebra Interactive Canvas &nbsp;·&nbsp; Group 5 Final Project
    </div>
    """, unsafe_allow_html=True) 