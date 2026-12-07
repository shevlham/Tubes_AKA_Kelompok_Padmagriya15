import streamlit as st
import time
import random
from time import perf_counter
from typing import List, Tuple
import altair as alt


# Konfigurasi halaman
st.set_page_config(
    page_title="Perbandingan Algoritma Palindrome",
    layout="wide"
)

st.markdown("""
<style>
    /* Main background with vibrant teal gradient */
    .main {
        background: linear-gradient(120deg, #070F2B 0%, #1B1A55 50%, #070F2B 100%);
        animation: gradientShift 8s ease infinite;
    }
    .stApp {
        background: linear-gradient(120deg, #070F2B 0%, #1B1A55 50%, #070F2B 100%);
        animation: gradientShift 8s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { filter: hue-rotate(0deg); }
        50% { filter: hue-rotate(10deg); }
        100% { filter: hue-rotate(0deg); }
    }
    
    /* Typography with modern look */
    h1 {
        color: #ffffff !important;
        font-weight: 900 !important;
        text-align: center;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        padding: 30px 0 10px 0;
        font-size: 3rem !important;
        letter-spacing: -1px;
    }
    h2, h3 {
        color: #ffffff !important;
        font-weight: 800 !important;
    }
    h4, h5, h6, p, label, .stMarkdown {
        color: #f0fdfa !important;
    }
    
    /* Sidebar with dark emerald theme */
    [data-testid="stSidebar"] {
        background: #070F2B;
        border-right: 3px solid #1B1A55;
    }
    
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #d1fae5 !important;
    }
    
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] label {
        color: #a7f3d0 !important;
    }
    
    /* Status boxes with modern neon effect */
    .status-box {
        padding: 28px;
        border-radius: 20px;
        margin: 16px 0;
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(16px);
        border: 3px solid rgba(255, 255, 255, 0.25);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.25),
                    inset 0 1px 1px rgba(255, 255, 255, 0.3);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .status-box::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
        transform: rotate(45deg);
        animation: shine 3s infinite;
    }
    
    @keyframes shine {
        0%, 100% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        50% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .status-box:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 16px 48px rgba(0, 0, 0, 0.3),
                    inset 0 1px 1px rgba(255, 255, 255, 0.4);
    }
    
    .iterative-box {
        border-color: #22d3ee;
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.25) 0%, rgba(14, 165, 233, 0.15) 100%);
    }
    .recursive-box {
        border-color: #a78bfa;
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.25) 0%, rgba(139, 92, 246, 0.15) 100%);
    }
    
    /* Character display with dark glassmorphism DNA tiles */
    .char-display {
        font-family: 'Courier New', 'SF Mono', 'Monaco', monospace;
        padding: 20px 16px;
        background: rgba(15, 23, 42, 0.82);
        border-radius: 16px;
        margin: 14px 0;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25),
                    inset 0 1px 1px rgba(255, 255, 255, 0.12);
        border: 2px solid rgba(56, 189, 248, 0.3);
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        align-items: flex-end;
        gap: 6px;
    }

    .char-display.compact {
        gap: 4px;
        padding: 14px 12px;
    }

    .char-display.compact .char-cell {
        min-width: 24px;
    }

    .char-display.compact .char-box {
        width: 24px;
        height: 26px;
        font-size: 13px;
        border-radius: 6px;
    }

    .char-display.compact .char-index {
        font-size: 9px;
    }

    .char-cell {
        display: inline-flex;
        flex-direction: column;
        align-items: center;
        min-width: 36px;
    }

    .char-badge {
        font-size: 10px;
        font-weight: 900;
        padding: 1px 6px;
        border-radius: 6px;
        margin-bottom: 4px;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }

    .char-box {
        width: 36px;
        height: 38px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 8px;
        font-size: 18px;
        font-weight: 800;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .char-index {
        font-size: 10px;
        color: #94a3b8;
        margin-top: 4px;
    }

    .pair-pill {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 10px 16px;
        border-radius: 12px;
        font-size: 14px;
        font-weight: 700;
        margin-top: 8px;
    }

    .pair-match {
        background: rgba(16, 185, 129, 0.2);
        border: 1px solid rgba(52, 211, 153, 0.55);
        color: #a7f3d0;
    }

    .pair-mismatch {
        background: rgba(239, 68, 68, 0.22);
        border: 1px solid rgba(248, 113, 113, 0.65);
        color: #fecaca;
    }
    
    /* Stat cards with neon glow effect */
    .stat-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.18) 0%, rgba(255, 255, 255, 0.08) 100%);
        backdrop-filter: blur(12px);
        padding: 24px;
        border-radius: 20px;
        border: 2px solid rgba(255, 255, 255, 0.35);
        margin: 12px 0;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.15),
                    0 0 20px rgba(6, 182, 212, 0.2);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    
    .stat-card:hover {
        transform: translateY(-6px) scale(1.03);
        box-shadow: 0 16px 32px rgba(0, 0, 0, 0.2),
                    0 0 30px rgba(6, 182, 212, 0.4);
        border-color: rgba(34, 211, 238, 0.6);
    }
    
    .stat-label {
        color: #ccfbf1;
        font-size: 12px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    .stat-value {
        color: #ffffff;
        font-size: 36px;
        font-weight: 900;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.3);
        letter-spacing: -1px;
    }
    
    /* Algorithm header with glowing effect */
    .algo-header {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.25) 0%, rgba(255, 255, 255, 0.15) 100%);
        backdrop-filter: blur(12px);
        padding: 20px;
        border-radius: 16px;
        border: 3px solid rgba(255, 255, 255, 0.4);
        margin-bottom: 20px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15),
                    0 0 25px rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .algo-header:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.2),
                    0 0 35px rgba(255, 255, 255, 0.15);
    }
    
    /* Button with neon effect */
    .stButton > button {
        background: linear-gradient(135deg, #f59e0b 0%, #f97316 100%);
        color: white;
        font-weight: 800;
        border-radius: 16px;
        padding: 14px 28px;
        border: none;
        box-shadow: 0 6px 16px rgba(245, 158, 11, 0.5),
                    0 0 20px rgba(249, 115, 22, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        font-size: 16px;
        letter-spacing: 0.5px;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.05);
        box-shadow: 0 10px 24px rgba(245, 158, 11, 0.6),
                    0 0 30px rgba(249, 115, 22, 0.5);
        background: linear-gradient(135deg, #fbbf24 0%, #fb923c 100%);
    }
    
    /* Progress bar with glow */
    .stProgress > div > div {
        background: linear-gradient(90deg, #f59e0b 0%, #f97316 100%);
        box-shadow: 0 0 15px rgba(245, 158, 11, 0.6);
    }
    
    /* Conclusion box with premium look */
    .conclusion-box {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%);
        backdrop-filter: blur(16px);
        padding: 28px;
        border-radius: 20px;
        border: 3px solid rgba(255, 255, 255, 0.35);
        margin: 24px 0;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.2);
    }
    
    /* DataTable with modern styling */
    .stDataFrame {
        background: rgba(255, 255, 255, 0.98);
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
    }
    
    /* Sidebar button styling */
    [data-testid="stSidebar"] .stButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
    }
    
    [data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(135deg, #34d399 0%, #10b981 100%);
        box-shadow: 0 6px 16px rgba(16, 185, 129, 0.6);
    }
</style>
""", unsafe_allow_html=True)

class PalindromeChecker:
    def __init__(self):
        self.reset_stats()
    
    def reset_stats(self):
        self.iterative_comparisons = 0
        self.recursive_comparisons = 0
        self.recursive_depth = 0
        self.max_recursive_depth = 0
        self.nucleotides = ['A','T','G','C']
        self.complement = {'A':'T','T':'A','G':'C','C':'G'}

    
    def check_iterative(self, text: str, visualize_callback=None) -> Tuple[bool, List[Tuple[int, int]]]:
        """Algoritma Iteratif untuk pengecekan palindrome"""
        self.iterative_comparisons = 0
        steps = []
        left = 0
        right = len(text) - 1
        
        while left < right:
            steps.append((left, right))
            self.iterative_comparisons += 1
            
            if visualize_callback:
                visualize_callback(left, right, text)
            
            if text[left] != self.complement.get(text[right]):
                return False, steps

            
            left += 1
            right -= 1
        
        return True, steps
    
    def check_recursive(self, text: str, left: int = 0, right: int = None, 
        visualize_callback=None, steps: List = None) -> Tuple[bool, List[Tuple[int, int]]]:
        
        if steps is None:
            steps = []
            self.recursive_comparisons = 0
            self.recursive_depth = 0
            self.max_recursive_depth = 0
        
        if right is None:
            right = len(text) - 1

        if right - left + 1 <= 1:
            return True, steps

        self.recursive_depth += 1
        self.max_recursive_depth = max(self.max_recursive_depth, self.recursive_depth)

        steps.append((left, right))
        self.recursive_comparisons += 1
        if visualize_callback:
            visualize_callback(left, right, text)

        if text[left] != self.complement.get(text[right]):
            self.recursive_depth -= 1
            return False, steps

        result, steps = self.check_recursive(text, left + 1, right - 1, visualize_callback, steps)
        self.recursive_depth -= 1
        return result, steps


    
    def generate_dna(self, length: int, palindromic: bool = True) -> str:
        half = length // 2
        first_half = [random.choice(self.nucleotides) for _ in range(half)]
    
        if palindromic:
            if length % 2 == 0:
                return ''.join(first_half + [self.complement[b] for b in reversed(first_half)])
            else:
                middle = random.choice(self.nucleotides)
                return ''.join(first_half + [middle] + [self.complement[b] for b in reversed(first_half)])
        else:
            return ''.join(random.choice(self.nucleotides) for _ in range(length))



DNA_COLORS = {
    "A": ("#06b6d4", "rgba(6, 182, 212, 0.18)"),
    "T": ("#f59e0b", "rgba(245, 158, 11, 0.18)"),
    "G": ("#10b981", "rgba(16, 185, 129, 0.18)"),
    "C": ("#a78bfa", "rgba(167, 139, 250, 0.18)"),
}
DNA_COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G"}


def _render_char_tile(idx: int, char: str, left: int, right: int, is_match: bool, accent: str) -> str:
    is_left = idx == left
    is_right = idx == right
    is_verified = idx < left or idx > right

    base_border, base_bg = DNA_COLORS.get(char, ("#64748b", "rgba(100, 116, 139, 0.18)"))
    badge_html = '<div class="char-badge" style="visibility:hidden;">·</div>'

    if is_left or is_right:
        label = "L / R" if (is_left and is_right) else ("L" if is_left else "R")
        glow = "#10b981" if is_match else "#ef4444"
        badge_bg = "#22d3ee" if is_left else "#a78bfa"
        badge_html = f'<div class="char-badge" style="background:{badge_bg}; color:#0f172a;">{label}</div>'
        box_style = (
            f"background:{glow}; color:#ffffff; border:2px solid #ffffff; "
            f"box-shadow:0 0 14px {glow}; transform:scale(1.12);"
        )
    elif is_verified:
        box_style = (
            f"background:rgba(16, 185, 129, 0.16); color:#6ee7b7; "
            f"border:1px solid rgba(52, 211, 153, 0.45);"
        )
    else:
        box_style = f"background:{base_bg}; color:#e2e8f0; border:1px solid {base_border};"

    return (
        f'<div class="char-cell">'
        f'{badge_html}'
        f'<div class="char-box" style="{box_style}">{char}</div>'
        f'<div class="char-index">{idx}</div>'
        f'</div>'
    )


def visualize_string(text: str, active_indices: Tuple[int, int] = None,
                     color: str = "#3b82f6") -> str:
    """Membuat visualisasi seluruh sekuens DNA dengan badge L/R, indeks, dan status match."""
    n = len(text)
    if not active_indices:
        active_indices = (0, max(0, n - 1))
    left, right = active_indices
    is_match = text[left] == DNA_COMPLEMENT.get(text[right])

    cls = "char-display compact" if n > 60 else "char-display"
    tiles = "".join(
        _render_char_tile(i, char, left, right, is_match, color)
        for i, char in enumerate(text)
    )
    html = f'<div class="{cls}">{tiles}</div>'

    if is_match:
        pill = (
            f'<div class="pair-pill pair-match">'
            f'<span>Pos {left} (<b>{text[left]}</b>) <-> Pos {right} (<b>{text[right]}</b>)</span>'
            f'<span>Komplemen Valid</span>'
            f'</div>'
        )
    else:
        expected = DNA_COMPLEMENT.get(text[left], "A/T/G/C")
        pill = (
            f'<div class="pair-pill pair-mismatch">'
            f'<span>Pos {left} (<b>{text[left]}</b>) <-> Pos {right} (<b>{text[right]}</b>)</span>'
            f'<span>Tidak Cocok (harus {expected})</span>'
            f'</div>'
        )
    return html + pill


def main():
    st.title("Perbandingan Efisiensi Algoritma untuk menganalisis DNA Sequence")
    st.markdown("<h3 style='text-align: center; color: #f1f5f9; font-weight: 600; margin-top: -10px;'>Validasi DNA: Iteratif vs Rekursif</h3>", unsafe_allow_html=True)

    # Sidebar untuk kontrol
    st.sidebar.markdown("<h2 style='color: #d1fae5;'>Pengaturan</h2>", unsafe_allow_html=True)

    data_size = st.sidebar.slider(
        "Ukuran Data (jumlah karakter)",
        min_value=3,
        max_value=1000,
        value=14,
        step=1
    )

    dataset_type = st.sidebar.radio(
        "Tipe Dataset",
        options=["DNA Nukleotida Palindromic", "Input DNA"],
        index=0
    )

    speed = st.sidebar.slider(
        "Kecepatan Animasi (ms)",
        min_value=1,
        max_value=2000,
        value=300,
        step=1
    )

    checker = PalindromeChecker()
    if dataset_type == "Input DNA":
        custom_input = st.sidebar.text_input("Masukkan sekuens DNA (A, T, G, C):", value="ATGCAT")
        test_data = custom_input.strip().upper()
    else:
        if (
            "dna_data" not in st.session_state
            or st.session_state.get("dna_size") != data_size
            or st.sidebar.button("Generate DNA Baru", use_container_width=True)
        ):
            st.session_state.dna_data = checker.generate_dna(data_size, palindromic=True)
            st.session_state.dna_size = data_size
        test_data = st.session_state.dna_data

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Data yang digunakan:**")
    st.sidebar.code(test_data[:50] + ("..." if len(test_data) > 50 else ""))
    st.sidebar.markdown(f"Panjang: {len(test_data)} karakter")

    is_valid_palindrome, _ = checker.check_iterative(test_data) if test_data else (False, [])
    if is_valid_palindrome:
        st.sidebar.success("Data adalah PALINDROME DNA yang valid")
    else:
        st.sidebar.warning("Data BUKAN palindrome DNA")

    if st.sidebar.button("Mulai Simulasi", type="primary", use_container_width=True):
        if not test_data:
            st.error("Data DNA tidak boleh kosong.")
        else:
            run_and_store_simulation(test_data)

    if "sim_data" in st.session_state:
        render_simulation(st.session_state.sim_data, speed)
    else:
        st.info("Atur ukuran/input DNA di sidebar lalu klik **Mulai Simulasi** untuk melihat animasi dan inspeksi langkah secara interaktif.")


def run_and_store_simulation(test_data: str):
    """Menjalankan benchmark murni lalu menyimpan langkah simulasi ke session_state."""
    checker = PalindromeChecker()

    checker.reset_stats()
    start_iter = perf_counter()
    is_palindrome_iter, steps_iter = checker.check_iterative(test_data)
    time_iter = perf_counter() - start_iter
    iter_comparisons = checker.iterative_comparisons

    checker.reset_stats()
    start_rec = perf_counter()
    is_palindrome_rec, steps_rec = checker.check_recursive(test_data)
    time_rec = perf_counter() - start_rec
    rec_comparisons = checker.recursive_comparisons
    max_rec_depth = checker.max_recursive_depth

    total_steps = max(1, len(steps_iter), len(steps_rec))
    st.session_state.sim_data = {
        "text": test_data,
        "is_valid_iter": is_palindrome_iter,
        "is_valid_rec": is_palindrome_rec,
        "steps_iter": steps_iter,
        "steps_rec": steps_rec,
        "time_iter": time_iter,
        "time_rec": time_rec,
        "iter_comparisons": iter_comparisons,
        "rec_comparisons": rec_comparisons,
        "max_rec_depth": max_rec_depth,
        "total_steps": total_steps,
    }
    st.session_state.autoplay = True
    st.session_state.step_idx = total_steps


def _render_step_frame(
    sim: dict,
    step_num: int,
    iter_viz_slot,
    iter_status_slot,
    rec_viz_slot,
    rec_status_slot,
    iter_progress,
    rec_progress,
):
    text = sim["text"]
    steps_iter = sim["steps_iter"]
    steps_rec = sim["steps_rec"]
    total_steps = sim["total_steps"]

    if steps_iter:
        i_idx = min(step_num - 1, len(steps_iter) - 1)
        i_left, i_right = steps_iter[i_idx]
        iter_viz_slot.markdown(visualize_string(text, (i_left, i_right), "#3b82f6"), unsafe_allow_html=True)
        iter_status_slot.markdown(
            f"""
            <div class="status-box iterative-box">
                <p><strong>Langkah:</strong> {i_idx + 1} / {len(steps_iter)}</p>
                <p><strong>Pointer:</strong> Left = {i_left} ('{text[i_left]}') &nbsp;|&nbsp; Right = {i_right} ('{text[i_right]}')</p>
                <p><strong>Kompleksitas Ruang:</strong> O(1) — tanpa call stack tambahan</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        iter_progress.progress(min((i_idx + 1) / len(steps_iter), 1.0))

    if steps_rec:
        r_idx = min(step_num - 1, len(steps_rec) - 1)
        r_left, r_right = steps_rec[r_idx]
        cur_depth = r_idx + 1
        max_depth = max(1, sim["max_rec_depth"])
        rec_viz_slot.markdown(visualize_string(text, (r_left, r_right), "#8b5cf6"), unsafe_allow_html=True)
        rec_status_slot.markdown(
            f"""
            <div class="status-box recursive-box">
                <p><strong>Langkah:</strong> {r_idx + 1} / {len(steps_rec)}</p>
                <p><strong>Pointer:</strong> Left = {r_left} ('{text[r_left]}') &nbsp;|&nbsp; Right = {r_right} ('{text[r_right]}')</p>
                <p><strong>Call Stack Depth:</strong> {cur_depth} / {max_depth}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        rec_progress.progress(min((r_idx + 1) / len(steps_rec), 1.0))


def render_simulation(sim: dict, speed: float):
    """Menampilkan simulasi interaktif (auto-play simultan + step inspector + grafik)."""
    speed_sec = speed / 1000.0
    total_steps = sim["total_steps"]

    st.markdown("---")
    st.markdown("### Kontrol Visualisasi Interaktif")

    ctrl_cols = st.columns([1, 1, 1.3, 1, 1])
    if ctrl_cols[0].button("Awal", use_container_width=True):
        st.session_state.autoplay = False
        st.session_state.step_idx = 1
    if ctrl_cols[1].button("Prev", use_container_width=True):
        st.session_state.autoplay = False
        st.session_state.step_idx = max(1, st.session_state.get("step_idx", 1) - 1)
    if ctrl_cols[2].button("Putar Ulang", use_container_width=True):
        st.session_state.autoplay = True
    if ctrl_cols[3].button("Next", use_container_width=True):
        st.session_state.autoplay = False
        st.session_state.step_idx = min(total_steps, st.session_state.get("step_idx", 1) + 1)
    if ctrl_cols[4].button("Akhir", use_container_width=True):
        st.session_state.autoplay = False
        st.session_state.step_idx = total_steps

    if total_steps > 1 and not st.session_state.get("autoplay", False):
        st.session_state.step_idx = st.slider(
            "Inspeksi Langkah ke-",
            min_value=1,
            max_value=total_steps,
            value=min(st.session_state.get("step_idx", total_steps), total_steps),
        )

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="algo-header">
            <h2 style='margin: 0; color: #22d3ee;'>Algoritma Iteratif</h2>
            <p style='margin: 5px 0 0 0; font-size: 14px; color: #a7f3d0;'>Looping Two-Pointer (O(1) Space)</p>
        </div>
        """, unsafe_allow_html=True)
        iterative_viz = st.empty()
        iterative_status = st.empty()
        iter_progress = st.progress(0)

    with col2:
        st.markdown("""
        <div class="algo-header">
            <h2 style='margin: 0; color: #a78bfa;'>Algoritma Rekursif</h2>
            <p style='margin: 5px 0 0 0; font-size: 14px; color: #a7f3d0;'>Pemanggilan Fungsi Diri Sendiri (O(n) Stack)</p>
        </div>
        """, unsafe_allow_html=True)
        recursive_viz = st.empty()
        recursive_status = st.empty()
        rec_progress = st.progress(0)

    if st.session_state.get("autoplay", False):
        viz_stride = max(1, total_steps // 40)
        frame_steps = list(range(1, total_steps + 1, viz_stride))
        if frame_steps[-1] != total_steps:
            frame_steps.append(total_steps)
        for s in frame_steps:
            _render_step_frame(
                sim, s,
                iterative_viz, iterative_status,
                recursive_viz, recursive_status,
                iter_progress, rec_progress,
            )
            time.sleep(speed_sec)
        st.session_state.autoplay = False
        st.session_state.step_idx = total_steps
    else:
        current_step = min(st.session_state.get("step_idx", total_steps), total_steps)
        _render_step_frame(
            sim, current_step,
            iterative_viz, iterative_status,
            recursive_viz, recursive_status,
            iter_progress, rec_progress,
        )

    # ================= STATISTIK & GRAFIK =================
    st.markdown("<br>", unsafe_allow_html=True)
    tab_stats, tab_charts = st.tabs(["Ringkasan Statistik", "Grafik Perbandingan"])

    time_iter = sim["time_iter"]
    time_rec = sim["time_rec"]
    iter_comparisons = sim["iter_comparisons"]
    rec_comparisons = sim["rec_comparisons"]
    max_rec_depth = sim["max_rec_depth"]
    faster = "Iteratif" if time_iter < time_rec else "Rekursif"
    diff_sec = abs(time_iter - time_rec)
    max_time = max(time_iter, time_rec)
    diff_pct = (diff_sec / max_time) * 100 if max_time > 0 else 0.0
    memory_est = max_rec_depth * 8

    with tab_stats:
        stat_col1, stat_col2, stat_col3 = st.columns(3)
        with stat_col1:
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Waktu Iteratif</div><div class='stat-value'>{time_iter:.8f}s</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Perbandingan Iteratif</div><div class='stat-value'>{iter_comparisons}</div></div>", unsafe_allow_html=True)

        with stat_col2:
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Waktu Rekursif</div><div class='stat-value'>{time_rec:.8f}s</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Perbandingan Rekursif</div><div class='stat-value'>{rec_comparisons}</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Kedalaman Rekursi</div><div class='stat-value'>{max_rec_depth}</div></div>", unsafe_allow_html=True)

        with stat_col3:
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Lebih Cepat</div><div class='stat-value'>{faster}</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Selisih (Detik)</div><div class='stat-value'>{diff_sec:.8f}s</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Selisih (Persen)</div><div class='stat-value'>{diff_pct:.2f}%</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='stat-card'><div class='stat-label'>Memory Rekursif</div><div class='stat-value'>{memory_est} bytes</div></div>", unsafe_allow_html=True)

        status_text = "VALID (Palindrome Komplemen DNA)" if sim["is_valid_iter"] else "TIDAK VALID (Bukan Palindrome Komplemen DNA)"
        st.markdown(
            f"""
            <div class="conclusion-box">
                <h3 style="margin-top:0;">Kesimpulan Analisis</h3>
                <p><strong>Status Sekuens ({len(sim['text'])} bp):</strong> {status_text}</p>
                <p><strong>Performa Waktu:</strong> Algoritma <b>{faster}</b> lebih cepat sebesar <b>{diff_pct:.2f}%</b> ({diff_sec:.8f} detik).</p>
                <p><strong>Efisiensi Memori:</strong> Iteratif memakai ruang konstan <b>O(1)</b>, sedangkan Rekursif memakai call stack sedalam <b>{max_rec_depth}</b> frame (~{memory_est} bytes estimasi).</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with tab_charts:
        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            time_chart = (
                alt.Chart(
                    alt.Data(
                        values=[
                            {"Algoritma": "Iteratif", "Waktu (ms)": time_iter * 1000},
                            {"Algoritma": "Rekursif", "Waktu (ms)": time_rec * 1000},
                        ]
                    )
                )
                .mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8, size=60)
                .encode(
                    x=alt.X("Algoritma:N", title="Algoritma"),
                    y=alt.Y("Waktu (ms):Q", title="Waktu Eksekusi (ms)"),
                    color=alt.Color(
                        "Algoritma:N",
                        scale=alt.Scale(domain=["Iteratif", "Rekursif"], range=["#22d3ee", "#a78bfa"]),
                        legend=None,
                    ),
                    tooltip=["Algoritma:N", alt.Tooltip("Waktu (ms):Q", format=".6f")],
                )
                .properties(title="Perbandingan Waktu Eksekusi (ms)", height=320)
            )
            st.altair_chart(time_chart, use_container_width=True)

        with chart_col2:
            metric_chart = (
                alt.Chart(
                    alt.Data(
                        values=[
                            {"Metrik": "Perbandingan Iteratif", "Jumlah": iter_comparisons, "Grup": "Iteratif"},
                            {"Metrik": "Perbandingan Rekursif", "Jumlah": rec_comparisons, "Grup": "Rekursif"},
                            {"Metrik": "Kedalaman Rekursi", "Jumlah": max_rec_depth, "Grup": "Rekursif"},
                        ]
                    )
                )
                .mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8, size=50)
                .encode(
                    x=alt.X("Metrik:N", title="Metrik", sort=None),
                    y=alt.Y("Jumlah:Q", title="Jumlah"),
                    color=alt.Color(
                        "Grup:N",
                        scale=alt.Scale(domain=["Iteratif", "Rekursif"], range=["#22d3ee", "#a78bfa"]),
                        legend=None,
                    ),
                    tooltip=["Metrik:N", "Jumlah:Q"],
                )
                .properties(title="Perbandingan Langkah & Kedalaman Rekursi", height=320)
            )
            st.altair_chart(metric_chart, use_container_width=True)

if __name__ == "__main__":
    main()
