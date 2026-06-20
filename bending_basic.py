import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import time

st.set_page_config(page_title="梁的弯曲 · 智能学习系统", layout="wide")

# ========== 侧边栏 ==========
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/beam.png", width=80)
    st.title("📐 梁的弯曲")
    st.markdown("**智能学习系统**")
    st.markdown("---")

    module = st.radio(
        "选择模块",
        ["📖 理论体系",
         "📊 应力变形计算",
         "💪 强度与刚度设计",
         "📈 剪力图与弯矩图",
         "🏗️ 工程应用",
         "📐 案例分析",
         "🎨 应力云图",
         "🔄 3D变形动画",
         "🧪 虚拟实验"]
    )
    st.markdown("---")
    st.caption("💡 交互式学习 | 实时可视化 | 工程实战")

# ========== 材料数据库 ==========
MATERIALS = {
    "Q235钢": {"E": 210, "sigma_s": 235, "sigma_b": 400, "rho": 7850},
    "45钢": {"E": 210, "sigma_s": 355, "sigma_b": 600, "rho": 7850},
    "40Cr钢": {"E": 210, "sigma_s": 500, "sigma_b": 750, "rho": 7850},
    "铝合金": {"E": 70, "sigma_s": 280, "sigma_b": 310, "rho": 2700},
    "铜合金": {"E": 110, "sigma_s": 70, "sigma_b": 220, "rho": 8900},
    "钛合金": {"E": 110, "sigma_s": 830, "sigma_b": 900, "rho": 4430},
}


def set_chinese_font(fig):
    fig.update_layout(
        font=dict(family="SimHei, Microsoft YaHei, Arial Unicode MS, sans-serif")
    )
    return fig


# ============================================================
# 1. 理论体系
# ============================================================
if module == "📖 理论体系":
    st.title("📖 梁的弯曲 · 理论体系")

    tab1, tab2, tab3, tab4 = st.tabs(["📌 基本概念", "📐 核心公式", "📊 截面属性", "🔗 知识图谱"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            ### 📌 什么是梁的弯曲？

            当杆件受到**垂直于轴线**的外力或**力偶**作用时，
            杆件产生**弯曲变形**。

            **工程实例**：
            - 桥梁的主梁
            - 建筑中的楼板梁
            - 机械中的轴
            - 飞机机翼
            - 机器人臂杆

            ### 📌 变形特点
            - 轴线由直线变为**曲线**（挠曲线）
            - 横截面仍保持平面（平截面假设）
            - 纵向纤维有**伸长和缩短**
            - 存在**中性层**（长度不变）
            """)
        with col2:
            st.markdown("""
            ### 📌 基本假设
            1. **平截面假设**：变形后截面仍为平面
            2. **线弹性假设**：σ ≤ σ_p
            3. **小变形假设**：挠度远小于梁长
            4. **纵向纤维互不挤压**

            ### 📌 纯弯曲与横力弯曲
            - **纯弯曲**：只有弯矩，无剪力
            - **横力弯曲**：同时有弯矩和剪力

            ### 📌 梁的类型
            - **悬臂梁**：一端固定，一端自由
            - **简支梁**：两端铰支
            - **外伸梁**：两端悬出支座
            - **连续梁**：多个支座
            """)

    with tab2:
        st.markdown("""
        ### 📐 核心公式

        #### 1. 弯曲正应力公式
        $$\\sigma = \\frac{M \\cdot y}{I}$$
        - $\\sigma$ — 距中性轴 $y$ 处的正应力 (Pa)
        - $M$ — 截面上的弯矩 (N·m)
        - $y$ — 到中性轴的距离 (m)
        - $I$ — 惯性矩 (m⁴)

        #### 2. 最大正应力
        $$\\sigma_{\\max} = \\frac{M_{\\max}}{W}$$
        - $W = I / y_{\\max}$ — 抗弯截面系数 (m³)

        #### 3. 常见截面惯性矩
        **矩形**：$I = \\dfrac{bh^3}{12}$，$W = \\dfrac{bh^2}{6}$

        **圆形**：$I = \\dfrac{\\pi d^4}{64}$，$W = \\dfrac{\\pi d^3}{32}$

        **空心圆**：$I = \\dfrac{\\pi(D^4-d^4)}{64}$，$W = \\dfrac{\\pi(D^4-d^4)}{32D}$

        **工字形**：查表或计算

        #### 4. 弯曲切应力公式（矩形截面）
        $$\\tau = \\frac{3F_s}{2A}\\left(1 - \\frac{4y^2}{h^2}\\right)$$
        $$\\tau_{\\max} = \\frac{3}{2}\\frac{F_s}{A}$$

        #### 5. 挠曲线微分方程
        $$EI w''(x) = M(x)$$

        #### 6. 常见梁的挠度
        **悬臂梁（集中力）**：$w_{\\max} = \\dfrac{PL^3}{3EI}$

        **简支梁（集中力）**：$w_{\\max} = \\dfrac{PL^3}{48EI}$

        **悬臂梁（均布载荷）**：$w_{\\max} = \\dfrac{qL^4}{8EI}$

        #### 7. 强度与刚度条件
        $$\\sigma_{\\max} \\leq [\\sigma] = \\dfrac{\\sigma_s}{n}$$
        $$w_{\\max} \\leq [w] = \\dfrac{L}{500} \\sim \\dfrac{L}{1000}$$
        """)

    with tab3:
        st.markdown("""
        ### 📊 常见截面几何属性

        | 截面形状 | 面积 A | 惯性矩 I | 抗弯系数 W | 惯性半径 i |
        |----------|--------|----------|------------|------------|
        | 矩形 b×h | bh | bh³/12 | bh²/6 | h/√12 |
        | 圆形 d | πd²/4 | πd⁴/64 | πd³/32 | d/4 |
        | 空心圆 D,d | π(D²-d²)/4 | π(D⁴-d⁴)/64 | π(D⁴-d⁴)/(32D) | √(D²+d²)/4 |

        ### 📌 截面选择原则
        - **抗弯效率**：W/A 越大越好
        - **材料分布**：远离中性轴效率高 → 工字形、空心
        - **稳定性**：需考虑局部失稳
        """)

    with tab4:
        st.markdown("### 🧠 知识图谱")
        st.graphviz_chart('''
        digraph {
            "梁的弯曲" -> "基本概念"
            "梁的弯曲" -> "应力分析"
            "梁的弯曲" -> "变形分析"
            "梁的弯曲" -> "强度设计"
            "梁的弯曲" -> "刚度设计"
            "基本概念" -> "弯矩"
            "基本概念" -> "剪力"
            "应力分析" -> "正应力σ=My/I"
            "应力分析" -> "切应力τ=VQ/(Ib)"
            "变形分析" -> "挠曲线EIw''=M"
            "变形分析" -> "叠加法"
            "强度设计" -> "σmax≤[σ]"
            "刚度设计" -> "wmax≤[w]"
            "常见梁型" -> "悬臂梁"
            "常见梁型" -> "简支梁"
            "常见梁型" -> "外伸梁"
        }
        ''')

# ============================================================
# 2. 应力变形计算
# ============================================================
elif module == "📊 应力变形计算":
    st.title("📊 应力变形计算器")
    st.markdown("输入参数，实时计算弯曲应力和变形")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.markdown("### ⚙️ 输入参数")

        beam_type = st.selectbox("梁的类型", ["悬臂梁", "简支梁"])

        if beam_type == "悬臂梁":
            L = st.slider("梁长 L (m)", 0.2, 4.0, 1.0, 0.1)
            load_type = st.selectbox("载荷类型", ["集中力", "均布载荷"])
            if load_type == "集中力":
                P = st.slider("集中力 P (N)", 10, 5000, 1000, 50)
            else:
                q = st.slider("均布载荷 q (N/m)", 100, 5000, 1000, 100)
        else:  # 简支梁
            L = st.slider("梁长 L (m)", 0.5, 6.0, 2.0, 0.1)
            load_type = st.selectbox("载荷类型", ["集中力", "均布载荷"])
            if load_type == "集中力":
                P = st.slider("集中力 P (N)", 10, 5000, 1000, 50)
                a = st.slider("力作用位置 a (m)", 0.1, L - 0.1, L / 2, 0.1)
            else:
                q = st.slider("均布载荷 q (N/m)", 100, 5000, 1000, 100)

        st.markdown("### 📐 截面参数")
        section_type = st.selectbox("截面形状", ["矩形", "圆形", "工字形"])
        if section_type == "矩形":
            b = st.slider("宽度 b (mm)", 10, 200, 50, 5)
            h = st.slider("高度 h (mm)", 10, 300, 100, 5)
            A = b * h
            I = b * h ** 3 / 12
            W = I / (h / 2)
        elif section_type == "圆形":
            d = st.slider("直径 d (mm)", 10, 200, 50, 5)
            A = np.pi * d ** 2 / 4
            I = np.pi * d ** 4 / 64
            W = np.pi * d ** 3 / 32
        else:  # 工字形
            st.info("工字形截面简化计算")
            b = st.slider("翼缘宽 b (mm)", 50, 300, 150, 5)
            h = st.slider("总高 h (mm)", 100, 500, 250, 5)
            tw = st.slider("腹板厚 tw (mm)", 5, 30, 10, 1)
            tf = st.slider("翼缘厚 tf (mm)", 5, 40, 15, 1)
            A = 2 * b * tf + tw * (h - 2 * tf)
            I = (b * h ** 3 - (b - tw) * (h - 2 * tf) ** 3) / 12
            W = I / (h / 2)

        material = st.selectbox("材料", list(MATERIALS.keys()))
        mat = MATERIALS[material]
        E = mat["E"] * 1e9
        sigma_s = mat["sigma_s"] * 1e6

        I_m4 = I * 1e-12
        W_m3 = W * 1e-9
        A_m2 = A * 1e-6

        # 计算
        if beam_type == "悬臂梁":
            if load_type == "集中力":
                M_max = P * L
                w_max = P * L ** 3 / (3 * E * I_m4)
                # 弯矩分布
                x = np.linspace(0, L, 100)
                M = P * (L - x)
                w = P * x ** 2 / (6 * E * I_m4) * (3 * L - x)
                title_prefix = f"悬臂梁-集中力 P={P}N"
            else:
                M_max = q * L ** 2 / 2
                w_max = q * L ** 4 / (8 * E * I_m4)
                x = np.linspace(0, L, 100)
                M = q * (L - x) ** 2 / 2
                w = q * x ** 2 / (24 * E * I_m4) * (x ** 2 - 4 * L * x + 6 * L ** 2)
                title_prefix = f"悬臂梁-均布载荷 q={q}N/m"
        else:  # 简支梁
            if load_type == "集中力":
                b_pos = L - a
                M_max = P * a * b_pos / L
                w_max = P * a * b_pos * (L ** 2 - a ** 2 - b_pos ** 2) ** 0.5 / (
                            9 * np.sqrt(3) * E * I_m4 * L) if a > 0 and b_pos > 0 else 0
                x = np.linspace(0, L, 100)
                M = np.piecewise(x, [x <= a, x > a],
                                 [lambda x: P * b_pos * x / L,
                                  lambda x: P * a * (L - x) / L])
                # 近似挠度（简化）
                w = P * a * b_pos * x / (6 * E * I_m4 * L) * (L ** 2 - a ** 2 - x ** 2) if a > 0 else np.zeros_like(x)
                title_prefix = f"简支梁-集中力 P={P}N"
            else:
                M_max = q * L ** 2 / 8
                w_max = 5 * q * L ** 4 / (384 * E * I_m4)
                x = np.linspace(0, L, 100)
                M = q * x * (L - x) / 2
                w = q * x / (24 * E * I_m4) * (L ** 3 - 2 * L * x ** 2 + x ** 3)
                title_prefix = f"简支梁-均布载荷 q={q}N/m"

        sigma_max = M_max / W_m3 / 1e6
        sigma_allow = sigma_s / 2.0 / 1e6

        st.markdown("---")
        st.markdown("### 📊 计算结果")
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("最大弯矩", f"{M_max:.1f} N·m")
        with col_b:
            st.metric("最大正应力", f"{sigma_max:.2f} MPa")
        with col_c:
            st.metric("最大挠度", f"{w_max * 1000:.3f} mm")

        if sigma_max <= sigma_allow:
            st.success(f"✅ 强度满足: {sigma_max:.1f} ≤ {sigma_allow:.1f} MPa")
        else:
            st.error(f"❌ 强度不满足: {sigma_max:.1f} > {sigma_allow:.1f} MPa")

    with col2:
        # 弯矩图
        st.markdown("#### 📊 弯矩图")
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=x, y=M, mode='lines', name='弯矩 M',
                                  line=dict(color='red', width=3), fill='tozeroy'))
        fig1.add_hline(y=0, line_dash="dash", line_color="gray")
        fig1.update_layout(title="弯矩分布", xaxis_title="位置 x (m)", yaxis_title="M (N·m)", height=250)
        fig1 = set_chinese_font(fig1)
        st.plotly_chart(fig1, use_container_width=True)

        # 挠曲线
        st.markdown("#### 📊 挠曲线")
        w_vis = w * 1000  # 转mm
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=x, y=w_vis, mode='lines', name='挠曲线',
                                  line=dict(color='blue', width=3), fill='tozeroy'))
        fig2.update_layout(title=f"挠曲线 (w_max = {w_max * 1000:.3f} mm)",
                           xaxis_title="位置 x (m)", yaxis_title="挠度 (mm)", height=250)
        fig2 = set_chinese_font(fig2)
        st.plotly_chart(fig2, use_container_width=True)

# ============================================================
# 3. 强度与刚度设计
# ============================================================
elif module == "💪 强度与刚度设计":
    st.title("💪 强度与刚度设计")

    design_mode = st.radio("设计模式", ["强度校核", "截面设计", "许用载荷计算"], horizontal=True)

    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.markdown("### ⚙️ 设计参数")

        L = st.slider("梁长 L (m)", 0.5, 4.0, 2.0, 0.1)
        beam_type = st.selectbox("梁的类型", ["悬臂梁", "简支梁"])
        load_type = st.selectbox("载荷类型", ["集中力", "均布载荷"])

        if design_mode == "强度校核":
            if load_type == "集中力":
                P = st.number_input("集中力 P (N)", value=1000, step=100, min_value=10)
            else:
                q = st.number_input("均布载荷 q (N/m)", value=1000, step=100, min_value=50)

            b = st.slider("截面宽 b (mm)", 20, 200, 60, 5)
            h = st.slider("截面高 h (mm)", 20, 300, 120, 5)
            material = st.selectbox("材料", list(MATERIALS.keys()))
            mat = MATERIALS[material]
            n = st.slider("安全系数 n", 1.5, 4.0, 2.0, 0.5)
            sigma_allow = mat["sigma_s"] / n

            I = b * h ** 3 / 12 * 1e-12
            W = I / (h / 2000)

            if beam_type == "悬臂梁":
                if load_type == "集中力":
                    M_max = P * L
                else:
                    M_max = q * L ** 2 / 2
            else:
                if load_type == "集中力":
                    M_max = P * L / 4
                else:
                    M_max = q * L ** 2 / 8

            sigma_max = M_max / W / 1e6

            st.markdown("---")
            st.markdown("### 📋 校核结果")
            st.metric("最大应力", f"{sigma_max:.2f} MPa")
            st.metric("许用应力", f"{sigma_allow:.2f} MPa")

            if sigma_max <= sigma_allow:
                st.success(f"✅ 强度通过！裕度 {(sigma_allow / sigma_max - 1) * 100:.1f}%")
            else:
                st.error(f"❌ 强度不通过！超 {(sigma_max / sigma_allow - 1) * 100:.1f}%")

        elif design_mode == "截面设计":
            if load_type == "集中力":
                P = st.number_input("集中力 P (N)", value=1000, step=100, min_value=10)
            else:
                q = st.number_input("均布载荷 q (N/m)", value=1000, step=100, min_value=50)
            material = st.selectbox("材料", list(MATERIALS.keys()))
            mat = MATERIALS[material]
            n = st.slider("安全系数 n", 1.5, 4.0, 2.0, 0.5)
            sigma_allow = mat["sigma_s"] / n

            if beam_type == "悬臂梁":
                if load_type == "集中力":
                    M_max = P * L
                else:
                    M_max = q * L ** 2 / 2
            else:
                if load_type == "集中力":
                    M_max = P * L / 4
                else:
                    M_max = q * L ** 2 / 8

            W_required = M_max / (sigma_allow * 1e6)

            # 推荐矩形截面（假设 b/h = 2/3）
            h_req = (6 * W_required / (2 / 3)) ** (1 / 3) * 1000
            b_req = 2 / 3 * h_req

            st.markdown("---")
            st.markdown("### 📋 设计结果")
            st.metric("所需抗弯系数 W", f"{W_required * 1e6:.0f} mm³")
            st.write(f"**推荐截面**: {b_req:.0f} × {h_req:.0f} mm")
            st.write(f"建议选用 {int(np.ceil(b_req / 5)) * 5} × {int(np.ceil(h_req / 5)) * 5} mm")

        else:  # 许用载荷
            b = st.slider("截面宽 b (mm)", 20, 200, 60, 5)
            h = st.slider("截面高 h (mm)", 20, 300, 120, 5)
            material = st.selectbox("材料", list(MATERIALS.keys()))
            mat = MATERIALS[material]
            n = st.slider("安全系数 n", 1.5, 4.0, 2.0, 0.5)
            sigma_allow = mat["sigma_s"] / n

            I = b * h ** 3 / 12 * 1e-12
            W = I / (h / 2000)

            if beam_type == "悬臂梁":
                if load_type == "集中力":
                    P_allow = sigma_allow * 1e6 * W / L
                    st.metric("许用集中力", f"{P_allow:.1f} N")
                else:
                    q_allow = 2 * sigma_allow * 1e6 * W / L ** 2
                    st.metric("许用均布载荷", f"{q_allow:.1f} N/m")
            else:
                if load_type == "集中力":
                    P_allow = 4 * sigma_allow * 1e6 * W / L
                    st.metric("许用集中力", f"{P_allow:.1f} N")
                else:
                    q_allow = 8 * sigma_allow * 1e6 * W / L ** 2
                    st.metric("许用均布载荷", f"{q_allow:.1f} N/m")

    with col2:
        # 应力分布图
        y = np.linspace(-h / 2 if 'h' in locals() else -50, h / 2 if 'h' in locals() else 50, 50)
        z = np.linspace(-b / 2 if 'b' in locals() else -30, b / 2 if 'b' in locals() else 30, 50)
        Y, Z = np.meshgrid(y, z)
        sigma_plot = (Y / (h / 2 if 'h' in locals() else 50)) * (sigma_max if 'sigma_max' in locals() else 50)

        fig = go.Figure(data=go.Heatmap(
            z=sigma_plot, x=z, y=y,
            colorscale='RdBu_r', zmid=0,
            colorbar=dict(title="应力 (MPa)")
        ))
        fig.update_layout(title="弯曲正应力分布 (线性)", height=400)
        fig = set_chinese_font(fig)
        st.plotly_chart(fig, use_container_width=True)

# ============================================================
# 4. 剪力图与弯矩图
# ============================================================
elif module == "📈 剪力图与弯矩图":
    st.title("📈 剪力图与弯矩图")
    st.markdown("交互式绘制梁的剪力图与弯矩图")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        L = st.slider("梁长 L (m)", 0.5, 6.0, 4.0, 0.5)
        beam_type = st.selectbox("梁的类型", ["简支梁", "悬臂梁"])
        load_type = st.selectbox("载荷类型", ["集中力", "均布载荷", "集中力偶"])

        if load_type == "集中力":
            P = st.slider("集中力 P (kN)", 1, 100, 20, 1)
            if beam_type == "简支梁":
                a = st.slider("力作用位置 a (m)", 0.5, L - 0.5, L / 2, 0.5)
            else:
                a = st.slider("力作用位置 a (m)", 0.5, L, L / 2, 0.5)
        elif load_type == "均布载荷":
            q = st.slider("均布载荷 q (kN/m)", 1, 50, 10, 1)
        else:  # 集中力偶
            M0 = st.slider("力偶 M0 (kN·m)", 1, 100, 20, 1)
            if beam_type == "简支梁":
                a = st.slider("力偶作用位置 a (m)", 0.5, L - 0.5, L / 2, 0.5)

    with col2:
        x = np.linspace(0, L, 1000)

        if beam_type == "简支梁":
            if load_type == "集中力":
                R_A = P * (L - a) / L
                R_B = P * a / L
                Fs = np.zeros_like(x)
                M = np.zeros_like(x)
                for i, xi in enumerate(x):
                    if xi < a:
                        Fs[i] = R_A
                        M[i] = R_A * xi
                    else:
                        Fs[i] = -R_B
                        M[i] = R_A * xi - P * (xi - a)
            elif load_type == "均布载荷":
                R_A = q * L / 2
                R_B = q * L / 2
                Fs = R_A - q * x
                M = R_A * x - q * x ** 2 / 2
            else:  # 集中力偶
                R_A = -M0 / L
                R_B = M0 / L
                Fs = np.ones_like(x) * R_A
                M = np.zeros_like(x)
                for i, xi in enumerate(x):
                    if xi < a:
                        M[i] = R_A * xi
                    else:
                        M[i] = R_A * xi + M0
        else:  # 悬臂梁
            if load_type == "集中力":
                Fs = -P * np.ones_like(x)
                M = -P * (L - x)
            elif load_type == "均布载荷":
                Fs = -q * (L - x)
                M = -q * (L - x) ** 2 / 2
            else:  # 集中力偶
                Fs = np.zeros_like(x)
                M = -M0 * np.ones_like(x)

        fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                            subplot_titles=("剪力图", "弯矩图"),
                            vertical_spacing=0.12)

        fig.add_trace(go.Scatter(x=x, y=Fs, mode='lines', name='剪力 V',
                                 line=dict(color='blue', width=3)), row=1, col=1)
        fig.add_hline(y=0, line_dash="dash", line_color="gray", row=1, col=1)
        fig.add_trace(go.Scatter(x=x, y=M, mode='lines', name='弯矩 M',
                                 line=dict(color='red', width=3)), row=2, col=1)
        fig.add_hline(y=0, line_dash="dash", line_color="gray", row=2, col=1)

        fig.update_xaxes(title_text="梁长 x (m)", row=2, col=1)
        fig.update_yaxes(title_text="剪力 (kN)", row=1, col=1)
        fig.update_yaxes(title_text="弯矩 (kN·m)", row=2, col=1)
        fig.update_layout(height=500, showlegend=True)
        fig = set_chinese_font(fig)
        st.plotly_chart(fig, use_container_width=True)

        # 关键值
        st.metric("最大剪力", f"{max(abs(Fs)):.2f} kN")
        st.metric("最大弯矩", f"{max(abs(M)):.2f} kN·m")

# ============================================================
# 5. 工程应用
# ============================================================
elif module == "🏗️ 工程应用":
    st.title("🏗️ 工程应用案例")

    case = st.selectbox("选择案例", [
        "悬臂吊车设计",
        "简支梁桥设计",
        "机械主轴设计",
        "机器人臂杆设计"
    ])

    if case == "悬臂吊车设计":
        st.markdown("""
        ### 🏗️ 悬臂吊车设计

        **工程背景**：
        某车间悬臂吊车，悬臂长度 **L = 2.5 m**，最大起重量 **P = 15 kN**。
        选用 **工字形** 截面，材料 **Q235钢**。
        要求进行强度与刚度校核。
        """)

        col1, col2 = st.columns(2)
        with col1:
            L = st.slider("悬臂长度 L (m)", 1.0, 5.0, 2.5, 0.1)
            P = st.slider("起重量 P (kN)", 5, 50, 15, 1)
            section = st.selectbox("截面", ["工字形20a", "工字形25a", "工字形30a"])
            sections = {
                "工字形20a": {"I": 2370, "W": 237},
                "工字形25a": {"I": 5020, "W": 402},
                "工字形30a": {"I": 8950, "W": 597},
            }
            I = sections[section]["I"] * 1e-8
            W = sections[section]["W"] * 1e-6

        with col2:
            M_max = P * 1000 * L
            sigma_max = M_max / W / 1e6
            w_max = P * 1000 * L ** 3 / (3 * 210e9 * I) * 1000

            st.metric("最大弯矩", f"{M_max / 1000:.1f} kN·m")
            st.metric("最大正应力", f"{sigma_max:.2f} MPa")
            st.metric("最大挠度", f"{w_max:.2f} mm")

            if sigma_max <= 157:  # Q235许用应力
                st.success("✅ 强度合格")
            else:
                st.error("❌ 强度不合格，需增大截面")

    elif case == "机器人臂杆设计":
        st.markdown("""
        ### 🤖 机器人臂杆设计

        **工程背景**：
        六轴协作机器人小臂长 **L = 0.5 m**，末端负载 **P = 100 N**，
        要求 **重量轻、精度高**。选用 **铝合金** 矩形截面。
        """)

        col1, col2 = st.columns(2)
        with col1:
            L = st.slider("臂长 L (m)", 0.2, 1.0, 0.5, 0.05)
            P = st.slider("末端负载 P (N)", 10, 300, 100, 10)
            b = st.slider("截面宽 b (mm)", 20, 100, 50, 5)
            h = st.slider("截面高 h (mm)", 20, 120, 80, 5)
            material = st.selectbox("材料", ["铝合金", "Q235钢", "钛合金"])

        with col2:
            mat = {"铝合金": {"E": 70, "sigma_s": 280},
                   "Q235钢": {"E": 210, "sigma_s": 235},
                   "钛合金": {"E": 110, "sigma_s": 830}}
            E = mat[material]["E"] * 1e9
            sigma_s = mat[material]["sigma_s"] * 1e6

            I = b * h ** 3 / 12 * 1e-12
            W = I / (h / 2000)

            M_max = P * L
            sigma_max = M_max / W / 1e6
            w_max = P * L ** 3 / (3 * E * I) * 1000
            weight = b * h / 1e6 * L * 2700  # kg

            st.metric("最大应力", f"{sigma_max:.2f} MPa")
            st.metric("最大挠度", f"{w_max:.3f} mm")
            st.metric("估计重量", f"{weight:.2f} kg")

            if sigma_max <= sigma_s / 2 / 1e6:
                st.success("✅ 设计合格")
            else:
                st.error("❌ 应力超限")

# ============================================================
# 6. 案例分析
# ============================================================
elif module == "📐 案例分析":
    st.title("📐 案例分析：工字钢梁设计")

    st.markdown("""
    ### 📌 问题描述

    一简支梁跨度 **L = 6 m**，承受**均布载荷 q = 20 kN/m**。
    选用 **工字形** 截面，材料 **Q235钢**。
    要求：
    1. 选择合适型号的工字钢
    2. 校核强度与刚度
    3. 如果改用矩形截面，需要多大尺寸？
    """)

    col1, col2 = st.columns([1, 1.2])

    with col1:
        L = st.slider("跨度 L (m)", 2.0, 10.0, 6.0, 0.5)
        q = st.slider("均布载荷 q (kN/m)", 5, 50, 20, 1)

        section_type = st.selectbox("对比截面", ["工字钢", "矩形截面"])

        if section_type == "工字钢":
            model = st.selectbox("工字钢型号", ["16", "18", "20a", "22a", "25a"])
            models = {
                "16": {"I": 1130, "W": 141, "A": 26.1, "h": 160},
                "18": {"I": 1660, "W": 185, "A": 30.6, "h": 180},
                "20a": {"I": 2370, "W": 237, "A": 35.5, "h": 200},
                "22a": {"I": 3400, "W": 309, "A": 42.0, "h": 220},
                "25a": {"I": 5020, "W": 402, "A": 48.5, "h": 250},
            }
            I = models[model]["I"] * 1e-8
            W = models[model]["W"] * 1e-6
        else:
            b = st.slider("宽度 b (mm)", 50, 300, 150, 10)
            h = st.slider("高度 h (mm)", 100, 500, 300, 10)
            I = b * h ** 3 / 12 * 1e-12
            W = I / (h / 2000)

    with col2:
        M_max = q * 1000 * L ** 2 / 8
        sigma_max = M_max / W / 1e6
        w_max = 5 * q * 1000 * L ** 4 / (384 * 210e9 * I) * 1000

        st.markdown("### 📊 计算结果")
        st.metric("最大弯矩", f"{M_max / 1000:.1f} kN·m")
        st.metric("最大正应力", f"{sigma_max:.2f} MPa")
        st.metric("最大挠度", f"{w_max:.2f} mm")

        if sigma_max <= 157 and w_max <= L * 1000 / 500:
            st.success("✅ 强度与刚度均满足")
        else:
            st.error("❌ 不满足要求，请调整截面")

# ============================================================
# 7. 应力云图
# ============================================================
elif module == "🎨 应力云图":
    st.title("🎨 弯曲应力云图")
    st.markdown("可视化梁截面的应力分布")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        b = st.slider("截面宽 b (mm)", 20, 200, 80, 5)
        h = st.slider("截面高 h (mm)", 20, 300, 120, 5)
        M = st.slider("弯矩 M (kN·m)", 1, 100, 30, 1)
        view = st.selectbox("视图", ["正应力云图", "3D应力分布", "切应力分布"])

    with col2:
        I = b * h ** 3 / 12
        sigma_max = M * 1000 * (h / 2) / I / 1e6

        if view == "正应力云图":
            y = np.linspace(-h / 2, h / 2, 50)
            z = np.linspace(-b / 2, b / 2, 50)
            Y, Z = np.meshgrid(y, z)
            sigma = sigma_max * (Y / (h / 2))

            fig = go.Figure(data=go.Heatmap(
                z=sigma, x=z, y=y,
                colorscale='RdBu_r', zmid=0,
                colorbar=dict(title="σ (MPa)")
            ))
            fig.update_layout(title="弯曲正应力分布 (线性)", height=450)
            fig = set_chinese_font(fig)
            st.plotly_chart(fig, use_container_width=True)

        elif view == "3D应力分布":
            y = np.linspace(-h / 2, h / 2, 30)
            z = np.linspace(-b / 2, b / 2, 30)
            Y, Z = np.meshgrid(y, z)
            sigma = sigma_max * (Y / (h / 2))

            fig = go.Figure(data=go.Surface(
                x=z, y=y, z=sigma,
                colorscale='RdBu_r'
            ))
            fig.update_layout(title="3D应力分布",
                              scene=dict(xaxis_title="z", yaxis_title="y", zaxis_title="σ (MPa)"),
                              height=450)
            fig = set_chinese_font(fig)
            st.plotly_chart(fig, use_container_width=True)

        else:  # 切应力
            y = np.linspace(-h / 2, h / 2, 50)
            tau = 1.5 * M * 1000 / (b * h) * (1 - 4 * y ** 2 / h ** 2) / 1e6

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=tau, y=y, mode='lines',
                                     name='切应力分布', fill='tozerox',
                                     line=dict(color='orange', width=3)))
            fig.update_layout(title="弯曲切应力分布 (抛物线)",
                              xaxis_title="τ (MPa)", yaxis_title="y (mm)", height=400)
            fig = set_chinese_font(fig)
            st.plotly_chart(fig, use_container_width=True)

# ============================================================
# 8. 3D变形动画
# ============================================================
elif module == "🔄 3D变形动画":
    st.title("🔄 3D弯曲变形动画")
    st.markdown("观察梁在弯矩作用下的三维变形")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        L = st.slider("梁长 L (m)", 0.5, 4.0, 2.0, 0.1)
        b = st.slider("宽度 b (mm)", 20, 150, 50, 5)
        h = st.slider("高度 h (mm)", 20, 200, 80, 5)
        P = st.slider("集中力 P (N)", 100, 3000, 500, 50)
        E = st.slider("弹性模量 E (GPa)", 50, 250, 210, 10)

    with col2:
        I = b * h ** 3 / 12 * 1e-12
        E_Pa = E * 1e9
        w_max = P * L ** 3 / (3 * E_Pa * I)
        sigma_max = P * L * (h / 2000) / (I) / 1e6

        st.metric("最大挠度", f"{w_max * 1000:.3f} mm")
        st.metric("最大应力", f"{sigma_max:.2f} MPa")

        # 3D梁变形
        n_points = 30
        x = np.linspace(0, L, n_points)
        w = P * x ** 2 / (6 * E_Pa * I) * (3 * L - x)
        scale = 50 / max(abs(w) + 1e-10)
        w_vis = w * scale * 1000

        # 绘制原始和变形的梁
        y = np.linspace(-b / 2000, b / 2000, 5)
        z = np.linspace(-h / 2000, h / 2000, 5)

        fig = go.Figure()
        fig.add_trace(go.Scatter3d(
            x=x, y=np.zeros_like(x), z=np.zeros_like(x),
            mode='lines', name='原始', line=dict(color='blue', width=6)
        ))
        fig.add_trace(go.Scatter3d(
            x=x, y=w_vis, z=np.zeros_like(x),
            mode='lines', name='变形(放大)', line=dict(color='red', width=6)
        ))
        fig.update_layout(title=f"3D弯曲变形 (w_max = {w_max * 1000:.3f} mm)",
                          scene=dict(xaxis_title="x (m)", yaxis_title="挠度 (mm)", zaxis_title=""),
                          height=450)
        fig = set_chinese_font(fig)
        st.plotly_chart(fig, use_container_width=True)

# ============================================================
# 9. 虚拟实验
# ============================================================
elif module == "🧪 虚拟实验":
    st.title("🧪 虚拟弯曲实验")

    st.markdown("""
    ### 🔬 虚拟弯曲实验模拟

    在虚拟实验中，你可以**实时加载**，观察梁的变形过程，
    并生成**载荷-挠度**曲线。
    """)

    col1, col2 = st.columns([1, 1.5])

    with col1:
        L = st.slider("梁长 L (mm)", 200, 1000, 500, 50)
        b = st.slider("宽度 b (mm)", 10, 80, 30, 5)
        h = st.slider("高度 h (mm)", 10, 80, 40, 5)
        material = st.selectbox("材料", ["Q235钢", "铝合金", "钛合金"])
        E = {"Q235钢": 210, "铝合金": 70, "钛合金": 110}[material] * 1e9
        sigma_s = {"Q235钢": 235, "铝合金": 280, "钛合金": 830}[material] * 1e6

        load_step = st.slider("加载步长", 0.0, 1.0, 0.0, 0.05)
        P_max = sigma_s * b * h ** 2 / 12 / (L / 2) / 2
        P_current = load_step * P_max

        I = b * h ** 3 / 12 * 1e-12
        M_max = P_current * L / 1000 / 4
        sigma_max = M_max / (I / (h / 2000)) / 1e6
        w_max = P_current * (L / 1000) ** 3 / (48 * E * I) * 1000

        st.markdown("---")
        st.metric("当前载荷", f"{P_current:.1f} N")
        st.metric("最大应力", f"{sigma_max:.2f} MPa")
        st.metric("最大挠度", f"{w_max:.3f} mm")

    with col2:
        # 载荷-挠度曲线
        P_range = np.linspace(0, P_max, 30)
        w_range = P_range * (L / 1000) ** 3 / (48 * E * I) * 1000

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=w_range, y=P_range, mode='lines',
                                 name='P-w曲线', line=dict(color='blue', width=3)))
        fig.add_trace(go.Scatter(x=[w_max], y=[P_current], mode='markers',
                                 marker=dict(color='red', size=16, symbol='star'),
                                 name='当前状态'))
        fig.update_layout(title="载荷-挠度曲线", xaxis_title="挠度 w (mm)",
                          yaxis_title="载荷 P (N)", height=350)
        fig = set_chinese_font(fig)
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption("📐 梁的弯曲 · 智能学习系统 | 理论 + 计算 + 可视化")