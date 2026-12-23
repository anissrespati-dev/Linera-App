import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from PIL import Image, ImageDraw


# =====================================================
# DEMONSTRATION IMAGE (TEMA BIRU GEOMETRIS)
# =====================================================

def create_demo_image():
    width, height = 520, 360
    bg_color = "#F4F7FC"
    image = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(image)

    # Grid koordinat tipis
    for x in range(0, width, 32):
        draw.line((x, 0, x, height), fill="#DCE5F2", width=1)
    for y in range(0, height, 32):
        draw.line((0, y, width, y), fill="#DCE5F2", width=1)

    # Sumbu koordinat utama
    cx, cy = width // 2, height // 2
    draw.line((cx, 0, cx, height), fill="#94A3B8", width=2)
    draw.line((0, cy, width, cy), fill="#94A3B8", width=2)

    # --- 1. Kubus Wireframe Isometrik (kiri) ---
    ox, oy = 165, 180
    r = 65
    # Titik heksagon luar
    top = (ox, oy - r)
    tr = (ox + int(r * 0.87), oy - r // 2)
    br = (ox + int(r * 0.87), oy + r // 2)
    bot = (ox, oy + r)
    bl = (ox - int(r * 0.87), oy + r // 2)
    tl = (ox - int(r * 0.87), oy - r // 2)
    center = (ox, oy)

    # Isi bidang kubus transparan-simulasi (biru lembut)
    draw.polygon([top, tr, center, tl], fill="#DBEAFE")
    draw.polygon([tl, center, bot, bl], fill="#BFDBFE")
    draw.polygon([center, tr, br, bot], fill="#93C5FD")

    # Garis luar kubus
    cube_outline = [top, tr, br, bot, bl, tl, top]
    draw.line(cube_outline, fill="#1D4ED8", width=4)
    # Garis dalam kubus
    draw.line([tl, center], fill="#1D4ED8", width=3)
    draw.line([tr, center], fill="#1D4ED8", width=3)
    draw.line([bot, center], fill="#1D4ED8", width=3)

    # --- 2. Vektor Basis i dan j (tengah) ---
    # Vektor i-hat (horizontal cyan)
    draw.line((cx, cy, cx + 80, cy), fill="#0EA5E9", width=5)
    draw.polygon([(cx + 80, cy - 8), (cx + 96, cy), (cx + 80, cy + 8)], fill="#0EA5E9")
    # Vektor j-hat (vertikal biru royal)
    draw.line((cx, cy, cx, cy - 80), fill="#2563EB", width=5)
    draw.polygon([(cx - 8, cy - 80), (cx, cy - 96), (cx + 8, cy - 80)], fill="#2563EB")
    draw.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill="#0F172A")

    # --- 3. Ikon Jangka / Compass Geometris (kanan) ---
    jx, jy = 375, 115
    # Kaki jangka kiri & kanan
    draw.line((jx, jy, jx - 45, jy + 125), fill="#1E3A8A", width=8)
    draw.line((jx, jy, jx + 45, jy + 125), fill="#1E3A8A", width=8)
    # Busur jangka
    draw.arc((jx - 38, jy + 55, jx + 38, jy + 115), start=20, end=160, fill="#0EA5E9", width=5)
    # Kepala/poros jangka
    draw.ellipse((jx - 12, jy - 12, jx + 12, jy + 12), fill="#1E3A8A", outline="#FFFFFF", width=3)
    draw.line((jx, jy - 12, jx, jy - 28), fill="#1E3A8A", width=6)

    return image


# =====================================================
# MAIN PAGE
# =====================================================

def geometric_transformations_page():

    # -------------------------------------------------
    # PAGE STYLE (TEMA BIRU LINÉRA)
    # -------------------------------------------------
    st.markdown("""
    <style>
    .geo-heading {
        color: #0F172A;
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1px;
        margin-top: 4px;
        margin-bottom: 8px;
        line-height: 1.15;
    }

    .geo-description {
        color: #64748B;
        font-size: 15.5px;
        line-height: 1.65;
        margin-bottom: 24px;
    }

    .geo-section-title {
        color: #0F172A;
        font-size: 19px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .geo-line {
        background: #2563EB;
        width: 38px;
        height: 3.5px;
        border-radius: 4px;
        margin-bottom: 18px;
    }

    .geo-caption {
        color: #64748B;
        text-align: center;
        font-size: 13px;
        margin-top: 8px;
    }

    /* Styling container(border=True) agar menjadi kartu putih rapi */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 18px !important;
        padding: 18px 20px 14px 20px !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04);
    }

    .geo-note {
        background: #EAF2FF;
        border-left: 5px solid #1D4ED8;
        border-radius: 12px;
        padding: 18px 20px;
        color: #1E293B;
        line-height: 1.7;
        font-size: 14px;
    }
    </style>

    <div class="geo-heading">
        Geometric Transformations
    </div>

    <div class="geo-description">
        Upload an image, select a transformation and adjust its
        parameters. Explore how transformation matrices change
        the position, size and orientation of an image.
    </div>
    """, unsafe_allow_html=True)

    # -------------------------------------------------
    # INPUT SECTION (3 KOLOM DALAM 1 KARTU PUTIH)
    # -------------------------------------------------
    with st.container(border=True):

        col_image, col_transform, col_parameters = st.columns(
            [1.1, 1, 1.1],
            gap="large"
        )

        # 1. IMAGE UPLOAD
        with col_image:
            st.markdown(
                '<div class="geo-section-title">1. Image</div>'
                '<div class="geo-line"></div>',
                unsafe_allow_html=True
            )

            uploaded_file = st.file_uploader(
                "Upload a PNG, JPG or JPEG image",
                type=["png", "jpg", "jpeg"],
                key="geo_image_upload"
            )

            if uploaded_file is not None:
                original = Image.open(uploaded_file).convert("RGB")
            else:
                original = create_demo_image()
                st.caption(
                    "No file uploaded yet. Demonstration image used."
                )

        # 2. TRANSFORMATION SELECTION
        with col_transform:
            st.markdown(
                '<div class="geo-section-title">2. Transformation</div>'
                '<div class="geo-line"></div>',
                unsafe_allow_html=True
            )

            transformation = st.selectbox(
                "Choose transformation",
                [
                    "Rotation",
                    "Scaling",
                    "Reflection",
                    "Shearing",
                    "Translation"
                ],
                key="geo_transformation"
            )

            st.caption(
                "Choose one of the five geometric transformations."
            )

            reset = st.button(
                "Reset parameters",
                key="geo_reset",
                type="secondary",
                use_container_width=True
            )

        # 3. PARAMETERS
        with col_parameters:
            st.markdown(
                '<div class="geo-section-title">3. Parameters</div>'
                '<div class="geo-line"></div>',
                unsafe_allow_html=True
            )

            if reset:
                for key, value in {
                    "geo_angle": 30,
                    "geo_scale_x": 1.5,
                    "geo_scale_y": 1.5,
                    "geo_shear_x": 0.3,
                    "geo_shear_y": 0.0,
                    "geo_translate_x": 50,
                    "geo_translate_y": 50,
                    "geo_reflection": "Horizontal"
                }.items():
                    st.session_state[key] = value
                st.rerun()

            if transformation == "Rotation":
                angle = st.slider(
                    "Rotation angle (degrees)",
                    -180, 180, 30,
                    key="geo_angle"
                )
                theta = np.radians(angle)
                matrix = np.array([
                    [np.cos(theta), -np.sin(theta), 0],
                    [np.sin(theta), np.cos(theta), 0],
                    [0, 0, 1]
                ])
                parameter_data = [["Rotation angle θ", f"{angle}°"]]

            elif transformation == "Scaling":
                scale_x = st.slider("Scale X", 0.1, 3.0, 1.5, 0.1, key="geo_scale_x")
                scale_y = st.slider("Scale Y", 0.1, 3.0, 1.5, 0.1, key="geo_scale_y")
                matrix = np.array([
                    [scale_x, 0, 0],
                    [0, scale_y, 0],
                    [0, 0, 1]
                ])
                parameter_data = [["Scale X", scale_x], ["Scale Y", scale_y]]

            elif transformation == "Reflection":
                reflection = st.selectbox(
                    "Reflection axis",
                    ["Horizontal", "Vertical", "Both"],
                    key="geo_reflection"
                )
                if reflection == "Horizontal":
                    matrix = np.array([[1, 0, 0], [0, -1, 0], [0, 0, 1]])
                elif reflection == "Vertical":
                    matrix = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1]])
                else:
                    matrix = np.array([[-1, 0, 0], [0, -1, 0], [0, 0, 1]])
                parameter_data = [["Reflection", reflection]]

            elif transformation == "Shearing":
                shear_x = st.slider("Shear X", -1.0, 1.0, 0.3, 0.1, key="geo_shear_x")
                shear_y = st.slider("Shear Y", -1.0, 1.0, 0.0, 0.1, key="geo_shear_y")
                matrix = np.array([[1, shear_x, 0], [shear_y, 1, 0], [0, 0, 1]])
                parameter_data = [["Shear X", shear_x], ["Shear Y", shear_y]]

            else:
                translate_x = st.slider("Translation X (pixels)", -300, 300, 50, key="geo_translate_x")
                translate_y = st.slider("Translation Y (pixels)", -300, 300, 50, key="geo_translate_y")
                matrix = np.array([[1, 0, translate_x], [0, 1, translate_y], [0, 0, 1]])
                parameter_data = [
                    ["Translation X", f"{translate_x} px"],
                    ["Translation Y", f"{translate_y} px"]
                ]

    # =================================================
    # IMAGE TRANSFORMATION CALCULATION
    # =================================================
    width, height = original.size

    coordinate_matrix = np.array([
        [1, 0, -width / 2],
        [0, -1, height / 2],
        [0, 0, 1]
    ], dtype=float)

    inverse_coordinate_matrix = np.linalg.inv(coordinate_matrix)
    forward_pixel_matrix = inverse_coordinate_matrix @ matrix @ coordinate_matrix

    corners = np.array([
        [0, 0, 1],
        [width, 0, 1],
        [width, height, 1],
        [0, height, 1]
    ], dtype=float).T

    transformed_corners = forward_pixel_matrix @ corners

    min_x = np.floor(np.min(transformed_corners[0]))
    max_x = np.ceil(np.max(transformed_corners[0]))
    min_y = np.floor(np.min(transformed_corners[1]))
    max_y = np.ceil(np.max(transformed_corners[1]))

    output_width = max(1, int(max_x - min_x))
    output_height = max(1, int(max_y - min_y))

    offset_matrix = np.array([
        [1, 0, -min_x],
        [0, 1, -min_y],
        [0, 0, 1]
    ])

    final_forward_matrix = offset_matrix @ forward_pixel_matrix
    inverse_matrix = np.linalg.inv(final_forward_matrix)

    affine_coefficients = (
        inverse_matrix[0, 0],
        inverse_matrix[0, 1],
        inverse_matrix[0, 2],
        inverse_matrix[1, 0],
        inverse_matrix[1, 1],
        inverse_matrix[1, 2]
    )

    transformed_image = original.transform(
        (output_width, output_height),
        Image.Transform.AFFINE,
        affine_coefficients,
        resample=Image.Resampling.BICUBIC,
        fillcolor=(244, 247, 252)  # #F4F7FC sesuai tema biru-putih
    )

    # =================================================
    # IMAGE COMPARISON
    # =================================================
    st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)
    st.markdown(
        '<div class="geo-section-title">Image Comparison</div>'
        '<div class="geo-line"></div>',
        unsafe_allow_html=True
    )
    st.caption("Compare the original image with the transformed result.")

    image_col1, image_col2 = st.columns(2, gap="large")

    with image_col1:
        with st.container(border=True):
            st.markdown("<div style='font-weight:700; color:#0F172A; margin-bottom:10px;'>Original</div>", unsafe_allow_html=True)
            st.image(original, use_container_width=True)
            st.markdown(
                f'<div class="geo-caption">Original ({width} × {height} px)</div>',
                unsafe_allow_html=True
            )

    with image_col2:
        with st.container(border=True):
            st.markdown("<div style='font-weight:700; color:#0F172A; margin-bottom:10px;'>Transformed</div>", unsafe_allow_html=True)
            st.image(transformed_image, use_container_width=True)
            st.markdown(
                f'<div class="geo-caption">Result ({output_width} × {output_height} px)</div>',
                unsafe_allow_html=True
            )

    # =================================================
    # PARAMETERS AND TRANSFORMATION MATRIX
    # =================================================
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    parameter_col, matrix_col = st.columns([0.85, 1.4], gap="large")

    with parameter_col:
        with st.container(border=True):
            st.markdown('<div class="geo-section-title">Parameters</div><div class="geo-line"></div>', unsafe_allow_html=True)
            parameter_df = pd.DataFrame(parameter_data, columns=["Parameter", "Value"])
            st.dataframe(parameter_df, hide_index=True, use_container_width=True)

    with matrix_col:
        with st.container(border=True):
            st.markdown('<div class="geo-section-title">Transformation Matrix</div><div class="geo-line"></div>', unsafe_allow_html=True)
            matrix_latex = (
                r"M = \begin{bmatrix}"
                + r" \\ ".join(
                    [" & ".join([f"{value:.3f}" for value in row]) for row in matrix]
                )
                + r"\end{bmatrix}"
            )
            st.latex(matrix_latex)
            st.caption(
                "The matrix represents the selected transformation using homogeneous coordinates."
            )

    # =================================================
    # CORNER COORDINATES & EXPLANATION
    # =================================================
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    corner_col, explanation_col = st.columns([1.15, 1], gap="large")

    original_cartesian = coordinate_matrix @ corners
    transformed_cartesian = matrix @ original_cartesian

    corner_names = ["Top-left", "Top-right", "Bottom-right", "Bottom-left"]
    coordinate_rows = []
    for i, name in enumerate(corner_names):
        coordinate_rows.append([
            name,
            f"({original_cartesian[0, i]:.1f}, {original_cartesian[1, i]:.1f})",
            f"({transformed_cartesian[0, i]:.1f}, {transformed_cartesian[1, i]:.1f})"
        ])

    with corner_col:
        with st.container(border=True):
            st.markdown('<div class="geo-section-title">Corner Coordinates</div><div class="geo-line"></div>', unsafe_allow_html=True)
            coordinate_df = pd.DataFrame(
                coordinate_rows,
                columns=["Corner", "Original (x, y)", "Transformed (x', y')"]
            )
            st.dataframe(coordinate_df, hide_index=True, use_container_width=True)

    with explanation_col:
        with st.container(border=True):
            st.markdown('<div class="geo-section-title">Why homogeneous coordinates?</div><div class="geo-line"></div>', unsafe_allow_html=True)
            st.markdown("""
            <div class="geo-note">
                Homogeneous coordinates allow geometric transformations to be represented using <b>3 × 3 matrices</b>.
                Rotation, scaling, reflection, and shearing are linear transformations, while translation is included
                in the last column so all five operations behave consistently.
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            st.caption(
                "Coordinates are centered on the image. Positive x points right, "
                "positive y points up, and positive angles turn counter-clockwise."
            )

    # =================================================
    # COORDINATE PLANE VIEW (PALET BIRU)
    # =================================================
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown('<div class="geo-section-title">Coordinate-Plane View</div><div class="geo-line"></div>', unsafe_allow_html=True)
        st.caption("Compare the original image boundary with the transformed boundary.")

        fig = go.Figure()

        original_x = list(original_cartesian[0]) + [original_cartesian[0, 0]]
        original_y = list(original_cartesian[1]) + [original_cartesian[1, 0]]
        transformed_x = list(transformed_cartesian[0]) + [transformed_cartesian[0, 0]]
        transformed_y = list(transformed_cartesian[1]) + [transformed_cartesian[1, 0]]

        fig.add_trace(go.Scatter(
            x=original_x,
            y=original_y,
            mode="lines+markers",
            name="Original frame",
            line=dict(color="#1E3A8A", width=3, dash="dash"),
            marker=dict(size=7, color="#1E3A8A")
        ))

        fig.add_trace(go.Scatter(
            x=transformed_x,
            y=transformed_y,
            mode="lines+markers",
            name="Transformed frame",
            fill="toself",
            fillcolor="rgba(37, 99, 235, 0.14)",
            line=dict(color="#2563EB", width=3.5),
            marker=dict(size=8, color="#2563EB")
        ))

        fig.add_hline(y=0, line_color="#64748B", line_width=1.5)
        fig.add_vline(x=0, line_color="#64748B", line_width=1.5)

        all_x = original_x + transformed_x
        all_y = original_y + transformed_y
        padding_x = max((max(all_x) - min(all_x)) * 0.2, 20)
        padding_y = max((max(all_y) - min(all_y)) * 0.2, 20)

        fig.update_layout(
            xaxis=dict(
                title="x (px, origin at image centre)",
                range=[min(all_x) - padding_x, max(all_x) + padding_x],
                zeroline=False,
                gridcolor="#E2E8F0"
            ),
            yaxis=dict(
                title="y (px, origin at image centre)",
                range=[min(all_y) - padding_y, max(all_y) + padding_y],
                zeroline=False,
                gridcolor="#E2E8F0",
                scaleanchor="x",
                scaleratio=1
            ),
            height=480,
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font=dict(family="DM Sans", color="#475569"),
            legend=dict(orientation="h", y=-0.18, x=0.5, xanchor="center"),
            margin=dict(l=20, r=20, t=20, b=50)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={
                "scrollZoom": True,
                "displayModeBar": True,
                "doubleClick": "reset"
            }
        )

    # =================================================
    # FOOTER
    # =================================================
    st.markdown("""
    <div style="text-align:center; color:#94A3B8; font-size:12px; margin-top:32px; padding-top:16px; border-top:1px solid #E2E8F0; letter-spacing:2px;">
        <b>LINÉRA</b> &nbsp;·&nbsp; CALCULATE · UNDERSTAND · VISUALIZE
    </div>
    """, unsafe_allow_html=True)