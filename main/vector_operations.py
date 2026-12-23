import streamlit as st
import numpy as np
import plotly.graph_objects as go


def vector_operations_page():

    # ---------------------------------------
    # CSS KHUSUS HALAMAN VECTOR (TEMA BIRU LINÉRA)
    # ---------------------------------------
    st.markdown("""
    <style>
    .vector-heading {
        color: #0F172A;
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1px;
        margin-top: 4px;
        margin-bottom: 8px;
        line-height: 1.15;
    }

    .vector-description {
        color: #64748B;
        font-size: 15.5px;
        line-height: 1.6;
        margin-bottom: 24px;
    }

    .panel-title {
        color: #0F172A;
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .blue-line {
        background: #2563EB;
        width: 38px;
        height: 3.5px;
        border-radius: 4px;
        margin-bottom: 18px;
    }

    .input-subtitle {
        color: #0F172A;
        font-size: 15px;
        font-weight: 700;
        margin-top: 14px;
        margin-bottom: 6px;
    }

    /* Styling container(border=True) agar menjadi kartu putih rapi */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 18px !important;
        padding: 18px 20px 14px 20px !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04);
    }

    /* Radio button accent biru */
    div[data-testid="stRadio"] input:checked + div {
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
    }

    /* Kartu hasil numerik */
    .result-card {
        background: #EAF2FF;
        border-left: 5px solid #1D4ED8;
        border-radius: 12px;
        padding: 18px 22px;
        margin-top: 4px;
        min-height: 112px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .result-card h3 {
        color: #0F172A;
        font-size: 24px;
        font-weight: 800;
        margin: 0 0 4px 0;
    }

    .result-card p {
        color: #475569;
        font-size: 13px;
        margin: 0;
    }
    </style>

    <div class="vector-heading">
        Vector Operations and Visualization
    </div>

    <div class="vector-description">
        Choose an operation, enter the components, and the formula,
        the numerical steps and the plot all update together.
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------------------
    # MAIN LAYOUT
    # ---------------------------------------
    input_col, graph_col = st.columns([0.92, 1.58], gap="large")

    with input_col:
        with st.container(border=True):
            st.markdown(
                '<div class="panel-title">Inputs</div>'
                '<div class="blue-line"></div>',
                unsafe_allow_html=True
            )

            operation = st.selectbox(
                "Choose operation",
                [
                    "Vector Addition",
                    "Vector Subtraction",
                    "Scalar Multiplication",
                    "Dot Product",
                    "Cross Product",
                    "Magnitude",
                    "Angle Between Two Vectors",
                    "Vector Projection"
                ],
                key="vector_operation"
            )

            st.caption(
                "Select an operation to see its calculation and visualization."
            )

            if operation == "Cross Product":
                dimension = 3
                st.info("Cross product requires 3D vectors.")
            else:
                dimension = st.radio(
                    "Dimension",
                    [2, 3],
                    horizontal=True,
                    format_func=lambda x: f"{x}D",
                    key="vector_dimension"
                )

            # Vector A inputs
            st.markdown('<div class="input-subtitle">Vector A</div>', unsafe_allow_html=True)
            a_cols = st.columns(dimension)
            A = []
            for i in range(dimension):
                with a_cols[i]:
                    value = st.number_input(
                        ["x", "y", "z"][i],
                        value=float([3, 2, 1][i]),
                        key=f"vector_A_{dimension}_{i}"
                    )
                    A.append(value)
            A = np.array(A, dtype=float)

            # Vector B inputs
            if operation != "Magnitude":
                st.markdown('<div class="input-subtitle">Vector B</div>', unsafe_allow_html=True)
                b_cols = st.columns(dimension)
                B = []
                for i in range(dimension):
                    with b_cols[i]:
                        value = st.number_input(
                            ["x", "y", "z"][i],
                            value=float([1, 3, 2][i]),
                            key=f"vector_B_{dimension}_{i}"
                        )
                        B.append(value)
                B = np.array(B, dtype=float)
            else:
                B = None

            # Scalar input
            if operation == "Scalar Multiplication":
                st.markdown('<div class="input-subtitle">Scalar</div>', unsafe_allow_html=True)
                scalar = st.number_input(
                    "Scalar value (k)",
                    value=2.0,
                    key="vector_scalar"
                )

    # ---------------------------------------
    # CALCULATIONS
    # ---------------------------------------
    result = None
    formula = ""
    steps = []

    if operation == "Vector Addition":
        result = A + B
        formula = r"A + B"
        steps = [
            f"Vector A = {A}",
            f"Vector B = {B}",
            "Add corresponding components.",
            f"Result = {result}"
        ]

    elif operation == "Vector Subtraction":
        result = A - B
        formula = r"A - B"
        steps = [
            f"Vector A = {A}",
            f"Vector B = {B}",
            "Subtract corresponding components.",
            f"Result = {result}"
        ]

    elif operation == "Scalar Multiplication":
        result = scalar * A
        formula = r"kA"
        steps = [
            f"Scalar k = {scalar}",
            f"Vector A = {A}",
            f"Multiply each component by {scalar}.",
            f"Result = {result}"
        ]

    elif operation == "Dot Product":
        result = np.dot(A, B)
        formula = r"A \cdot B"
        steps = [
            "A · B = " + " + ".join(
                [f"({A[i]})({B[i]})" for i in range(dimension)]
            ),
            f"Result = {result:.4f}"
        ]

    elif operation == "Cross Product":
        result = np.cross(A, B)
        formula = r"A \times B"
        steps = [
            "Cross product is calculated using the determinant.",
            f"Vector A = {A}",
            f"Vector B = {B}",
            f"Result = {result}"
        ]

    elif operation == "Magnitude":
        result = np.linalg.norm(A)
        formula = r"|A|"
        steps = [
            "Magnitude = √(x² + y²" + (" + z²)" if dimension == 3 else ")"),
            f"Result = {result:.4f}"
        ]

    elif operation == "Angle Between Two Vectors":
        denominator = np.linalg.norm(A) * np.linalg.norm(B)
        if denominator == 0:
            st.error("Angle cannot be calculated when a vector is zero.")
            return
        cosine = np.clip(np.dot(A, B) / denominator, -1, 1)
        result = np.degrees(np.arccos(cosine))
        formula = r"\theta = \cos^{-1}\left(\frac{A \cdot B}{|A||B|}\right)"
        steps = [
            f"A · B = {np.dot(A, B):.4f}",
            f"|A| = {np.linalg.norm(A):.4f}",
            f"|B| = {np.linalg.norm(B):.4f}",
            f"Angle = {result:.4f}°"
        ]

    elif operation == "Vector Projection":
        denominator = np.dot(B, B)
        if denominator == 0:
            st.error("Projection onto a zero vector is undefined.")
            return
        result = (np.dot(A, B) / denominator) * B
        formula = r"\text{proj}_B A = \frac{A \cdot B}{|B|^2} B"
        steps = [
            f"A · B = {np.dot(A, B):.4f}",
            f"|B|² = {denominator:.4f}",
            f"Projection = {result}"
        ]

    # ---------------------------------------
    # VISUALIZATION (PALET BIRU LINÉRA)
    # ---------------------------------------
    def vector_figure(A, B, result, operation, dimension):
        fig = go.Figure()

        # Palet warna serba biru agar menyatu dengan tema
        navy = "#1E3A8A"       # Vector A
        sky = "#0EA5E9"        # Vector B
        royal = "#2563EB"      # Result / A + B
        helper_a = "#93C5FD"   # Garis putus-putus A
        helper_b = "#60A5FA"   # Garis putus-putus B

        if dimension == 2:

            def add_vector(vector, name, color, dash="solid", width=4):
                fig.add_trace(go.Scatter(
                    x=[0, vector[0]],
                    y=[0, vector[1]],
                    mode="lines+markers+text",
                    name=name,
                    line=dict(color=color, width=width, dash=dash),
                    marker=dict(size=[0, 9], color=color),
                    text=["", name],
                    textposition="top right",
                    textfont=dict(color=color, size=13, family="DM Sans")
                ))

            if operation == "Vector Addition":
                add_vector(A, "A", navy)
                add_vector(B, "B", sky)

                fig.add_trace(go.Scatter(
                    x=[A[0], A[0] + B[0]],
                    y=[A[1], A[1] + B[1]],
                    mode="lines",
                    name="B shifted to head of A",
                    line=dict(color=helper_b, dash="dash", width=2)
                ))

                fig.add_trace(go.Scatter(
                    x=[B[0], A[0] + B[0]],
                    y=[B[1], A[1] + B[1]],
                    mode="lines",
                    name="A shifted to head of B",
                    line=dict(color=helper_a, dash="dash", width=2)
                ))

                fig.add_trace(go.Scatter(
                    x=[0, A[0], A[0] + B[0], B[0], 0],
                    y=[0, A[1], A[1] + B[1], B[1], 0],
                    fill="toself",
                    fillcolor="rgba(37, 99, 235, 0.12)",
                    line=dict(color="rgba(37, 99, 235, 0.25)", width=1),
                    name="Parallelogram"
                ))

                add_vector(result, "A + B", royal, width=5)

            elif operation == "Vector Subtraction":
                add_vector(A, "A", navy)
                add_vector(B, "B", sky)
                add_vector(result, "A - B", royal, width=5)

            elif operation == "Scalar Multiplication":
                add_vector(A, "A", navy)
                add_vector(result, "kA", royal, width=5)

            elif operation in ["Dot Product", "Angle Between Two Vectors"]:
                add_vector(A, "A", navy)
                add_vector(B, "B", sky)

            elif operation == "Magnitude":
                add_vector(A, "A", royal, width=5)

            elif operation == "Vector Projection":
                add_vector(A, "A", navy)
                add_vector(B, "B", sky)
                add_vector(result, "Projection", royal, width=5)

            fig.update_layout(
                font=dict(family="DM Sans", color="#475569"),
                xaxis=dict(
                    title="x-axis",
                    zeroline=True,
                    zerolinewidth=1.8,
                    zerolinecolor="#64748B",
                    showgrid=True,
                    gridcolor="#E2E8F0"
                ),
                yaxis=dict(
                    title="y-axis",
                    zeroline=True,
                    zerolinewidth=1.8,
                    zerolinecolor="#64748B",
                    showgrid=True,
                    gridcolor="#E2E8F0",
                    scaleanchor="x",
                    scaleratio=1
                ),
                height=480,
                margin=dict(l=20, r=20, t=20, b=20),
                legend=dict(
                    orientation="h",
                    y=-0.18,
                    x=0.5,
                    xanchor="center"
                ),
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF"
            )

        else:

            def add_vector_3d(vector, name, color, width=7):
                fig.add_trace(go.Scatter3d(
                    x=[0, vector[0]],
                    y=[0, vector[1]],
                    z=[0, vector[2]],
                    mode="lines+markers",
                    name=name,
                    line=dict(color=color, width=width),
                    marker=dict(size=4, color=color)
                ))

            add_vector_3d(A, "Vector A", navy)
            if B is not None:
                add_vector_3d(B, "Vector B", sky)
            if isinstance(result, np.ndarray) and result.shape == (3,):
                add_vector_3d(result, "Result", royal, 9)

            fig.update_layout(
                font=dict(family="DM Sans", color="#475569"),
                scene=dict(
                    xaxis=dict(title="X-axis", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1"),
                    yaxis=dict(title="Y-axis", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1"),
                    zaxis=dict(title="Z-axis", backgroundcolor="#FFFFFF", gridcolor="#CBD5E1"),
                    aspectmode="cube"
                ),
                height=480,
                margin=dict(l=10, r=10, t=20, b=10),
                legend=dict(orientation="h", y=-0.08, x=0.5, xanchor="center"),
                paper_bgcolor="#FFFFFF"
            )

        return fig

    # ---------------------------------------
    # GRAPH PANEL
    # ---------------------------------------
    with graph_col:
        with st.container(border=True):
            st.markdown(
                f'<div class="panel-title">{operation}</div>'
                '<div class="blue-line"></div>',
                unsafe_allow_html=True
            )

            fig = vector_figure(A, B, result, operation, dimension)

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={
                    "scrollZoom": True,
                    "displayModeBar": True,
                    "doubleClick": "reset"
                }
            )

    # ---------------------------------------
    # RESULTS AND EXPLANATION
    # ---------------------------------------
    st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)
    st.markdown("### Calculation Results")

    result_col, formula_col = st.columns(2, gap="large")

    with result_col:
        if isinstance(result, np.ndarray):
            result_text = np.array2string(result, precision=4)
        elif isinstance(result, (float, np.floating)):
            result_text = f"{result:.4f}"
        else:
            result_text = str(result)

        st.markdown(
            f"""
            <div class="result-card">
                <h3>{result_text}</h3>
                <p>Calculated result</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with formula_col:
        with st.container(border=True):
            st.markdown(
                "<div style='font-size:13px; color:#64748B; font-weight:600; margin-bottom:4px;'>Mathematical Formula</div>",
                unsafe_allow_html=True
            )
            st.latex(formula)

    st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
    with st.expander("View Step-by-Step Calculation", expanded=True):
        for index, step in enumerate(steps, start=1):
            st.write(f"**Step {index}:** {step}")

    st.markdown("""
    <div style="text-align:center; color:#94A3B8; font-size:12px; margin-top:32px; padding-top:16px; border-top:1px solid #E2E8F0;">
        <b>LINÉRA</b> &nbsp;·&nbsp; Calculate · Understand · Visualize
    </div>
    """, unsafe_allow_html=True)