import streamlit as st
import pandas as pd
import json
import os
import re
import io
import time
import html
import base64
from datetime import datetime
import streamlit.components.v1 as components
import plotly.express as px

# تحميل أيقونة ICON.gif بصيغة base64 مع الكاش
@st.cache_data
def get_icon_b64():
    for name in ["ICON.gif", "icon.gif"]:
        if os.path.exists(name):
            try:
                with open(name, "rb") as f:
                    return base64.b64encode(f.read()).decode()
            except Exception:
                pass
    return ""

icon_b64 = get_icon_b64()

# إعداد الصفحة بنمط Google Gemini الرسمي
st.set_page_config(
    page_title="Gemini Data AI",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ----------------- تصميم Gemini الداكن الراقي بالأيقونات الفيكتور وبدون أي ريفريش -----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700&family=Google+Sans:wght@400;500;700&display=swap');

    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"], section.main {
        background-color: #000000 !important;
        color: #e3e3e3 !important;
        font-family: 'Cairo', 'Google Sans', sans-serif !important;
    }

    header[data-testid="stHeader"] {
        background-color: transparent !important;
    }
    #MainMenu, footer { display: none !important; }

    /* إزالة المستطيل الكحلي أسفل الشاشة وتوحيده مع الخلفية السوداء */
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div,
    [data-testid="stBottomBlockContainer"],
    .stChatFloatingInputContainer {
        background: #000000 !important;
        background-color: #000000 !important;
        border-top: none !important;
        box-shadow: none !important;
    }

    [data-testid="stBottom"] {
        background: linear-gradient(to top, #000000 84%, rgba(0, 0, 0, 0)) !important;
        padding-top: 8px !important;
    }

    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] > div {
        background-color: transparent !important;
        border-color: transparent !important;
    }

    .main .block-container {
        max-width: 740px !important;
        padding-top: 1.25rem !important;
        padding-bottom: 9.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        margin: 0 auto !important;
    }

    /* شريط البيانات العلوي */
    .top-meta-bar {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        padding: 9px 15px;
        background: #0e0f11;
        border-radius: 14px;
        margin-bottom: 24px;
        direction: rtl;
        font-size: 13px;
        color: #c4c7c5;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* كبسولة سؤال المستخدم */
    .chat-row-user {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        direction: rtl;
        margin-bottom: 20px;
    }

    .gemini-user-pill {
        background-color: #181a1d;
        color: #e8eaed;
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 22px;
        padding: 10px 20px;
        font-size: 15px;
        font-weight: 500;
        line-height: 1.6;
        direction: rtl;
        text-align: right;
        display: inline-block;
        max-width: 85%;
        box-shadow: 0 2px 8px rgba(0,0,0,0.45);
        transition: all 0.2s ease;
    }

    /* نص إجابة الذكاء الاصطناعي بنمط Gemini الحر مع نجمة ✦ مضيئة بجانب بداية كل رد */
    .gemini-ai-text, .gemini-ai-content {
        position: relative;
        padding-right: 40px;
        color: #e3e3e3;
        font-size: 15.5px;
        line-height: 1.85;
        direction: rtl;
        text-align: right;
        margin-bottom: 6px;
        overflow-x: auto;
    }

    .gemini-ai-content::before {
        content: "";
        position: absolute;
        right: 0;
        top: 3px;
        width: 28px;
        height: 28px;
        border-radius: 50%;
        border: 1px solid rgba(168, 199, 250, 0.28);
        background-color: rgba(168, 199, 250, 0.08);
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23a8c7fa' d='M12 2L14.4 9.6L22 12L14.4 14.4L12 22L9.6 14.4L2 12L9.6 9.6L12 2Z'/%3E%3C/svg%3E");
        background-repeat: no-repeat;
        background-position: center;
        background-size: 15px 15px;
        box-shadow: 0 0 12px rgba(168, 199, 250, 0.14);
    }

    /* حاوية الرسوم البيانية الداكنة */
    [data-testid="stPlotlyChart"] {
        background: #090a0c !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        padding: 10px 10px 4px 10px !important;
        margin-top: 6px !important;
        margin-bottom: 18px !important;
        overflow: hidden !important;
    }

    .gemini-ai-content table {
        width: 100%;
        border-collapse: collapse;
        margin: 12px 0;
        background: #090a0c;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        overflow: hidden;
        direction: rtl;
        font-size: 14px;
    }

    .gemini-ai-content th {
        background: #141619;
        color: #a8c7fa;
        font-weight: 600;
        padding: 9px 12px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        text-align: right;
    }

    .gemini-ai-content td {
        padding: 8px 12px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        color: #e3e3e3;
        text-align: right;
    }

    .gemini-chart-card {
        background: #090a0c;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 10px 10px 4px 10px;
        margin-top: 6px;
        margin-bottom: 18px;
    }

    .gemini-ai-content p, .gemini-ai-content li {
        font-family: 'Cairo', sans-serif !important;
        font-size: 15.5px !important;
        line-height: 1.85 !important;
        color: #e3e3e3 !important;
        direction: rtl !important;
        text-align: right !important;
    }

    .gemini-ai-content ol {
        direction: rtl !important;
        padding-right: 28px !important;
        padding-left: 0 !important;
        margin: 10px 0 !important;
    }

    .gemini-ai-content ul {
        direction: rtl !important;
        padding-right: 24px !important;
        padding-left: 0 !important;
        margin: 10px 0 !important;
    }

    .gemini-ai-content li {
        margin-bottom: 6px !important;
    }

    .stream-cursor {
        display: inline-block;
        color: #a8c7fa;
        font-weight: 700;
        animation: gemini-blink 0.85s infinite;
    }

    @keyframes gemini-blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.15; }
    }

    /* التمييز اللوني الراقي للبيانات */
    .item-highlight {
        color: #a8c7fa !important;
        font-weight: 700;
    }

    .calc-highlight {
        color: #6dd58c !important;
        font-weight: 700;
        font-family: 'Google Sans', monospace !important;
        direction: ltr !important;
        display: inline-block;
    }

    /* شريط الأيقونات والتوقيت المدمج مع محاذاة بداية نص الرد */
    .action-bar-container {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 12px;
        margin-top: 4px;
        margin-bottom: 20px;
        padding-right: 40px;
        direction: rtl;
    }

    .chat-row-user .action-bar-container {
        padding-right: 0;
    }

    .meta-time-text {
        font-size: 11.5px;
        color: #727775;
        direction: rtl;
        font-family: 'Cairo', sans-serif;
    }

    /* شارة اسم النموذج بنمط Gemini الراقي */
    .gemini-model-badge {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        background: rgba(168, 199, 250, 0.08);
        color: #a8c7fa;
        border: 1px solid rgba(168, 199, 250, 0.22);
        border-radius: 12px;
        padding: 2px 9px;
        font-size: 11.5px;
        font-weight: 500;
        font-family: 'Google Sans', 'Cairo', sans-serif;
        letter-spacing: 0.2px;
        user-select: none;
    }

    .action-icons-group {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        direction: ltr;
    }

    /* أزرار الأيقونات الفيكتور النقية بدون أي حدود أو إطارات مربعة */
    .gemini-svg-btn {
        background: transparent !important;
        border: none !important;
        color: #8e918f !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        padding: 4px 6px !important;
        border-radius: 6px !important;
        cursor: pointer !important;
        box-shadow: none !important;
        outline: none !important;
        transition: color 0.15s ease, background 0.15s ease !important;
    }

    .gemini-svg-btn:hover {
        color: #e3e3e3 !important;
        background: rgba(255, 255, 255, 0.08) !important;
    }

    .gemini-svg-btn.speaking-active {
        color: #a8c7fa !important;
        background: rgba(168, 199, 250, 0.14) !important;
    }

    .gemini-svg-btn svg {
        pointer-events: none;
    }

    /* صندوق الإدخال السفلي الموحد بنمط Google Gemini الرسمي */
    div[data-testid="stChatInput"] {
        position: relative !important;
        background: transparent !important;
        border: none !important;
    }

    div[data-testid="stChatInput"] > div:not(#gemini-voice-dock) {
        background-color: #131417 !important;
        border: 1px solid rgba(255, 255, 255, 0.14) !important;
        border-radius: 24px !important;
        padding: 8px 12px 46px 12px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.85) !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }

    div[data-testid="stChatInput"] > div:not(#gemini-voice-dock) > div {
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }

    div[data-testid="stChatInput"] > div:not(#gemini-voice-dock):focus-within {
        border-color: rgba(168, 199, 250, 0.5) !important;
        box-shadow: 0 8px 32px rgba(168, 199, 250, 0.1) !important;
    }

    div[data-testid="stChatInput"] textarea {
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        color: #e8eaed !important;
        font-family: 'Cairo', sans-serif !important;
        font-size: 15px !important;
        padding: 8px 10px !important;
        direction: rtl !important;
        line-height: 1.5 !important;
    }

    div[data-testid="stChatInput"] textarea::placeholder {
        color: #8e918f !important;
    }

    /* زر الإرسال الدائري الأنيق داخل الكبسولة */
    button[data-testid="stChatInputSubmitButton"] {
        border-radius: 50% !important;
        width: 34px !important;
        height: 34px !important;
        min-width: 34px !important;
        padding: 0 !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        background-color: #1e2025 !important;
        color: #8e918f !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        transition: all 0.2s ease !important;
    }

    button[data-testid="stChatInputSubmitButton"]:not(:disabled) {
        background-color: #a8c7fa !important;
        color: #040e1e !important;
        border-color: transparent !important;
    }

    button[data-testid="stChatInputSubmitButton"]:not(:disabled):hover {
        background-color: #c2d7fb !important;
        transform: scale(1.05);
    }

    /* ضبط القائمة الجانبية بالاتجاه العربي RTL بالكامل */
    section[data-testid="stSidebar"] {
        background-color: #0a0b0d !important;
        border-left: 1px solid rgba(255, 255, 255, 0.08) !important;
        direction: rtl !important;
        text-align: right !important;
    }

    section[data-testid="stSidebar"] * {
        direction: rtl !important;
        text-align: right !important;
    }

    section[data-testid="stSidebar"] [data-testid="stDataFrame"],
    section[data-testid="stSidebar"] input[type="password"] {
        direction: ltr !important;
    }

    section[data-testid="stSidebar"] .stDownloadButton > button,
    section[data-testid="stSidebar"] .stButton > button {
        justify-content: center !important;
        text-align: center !important;
        background-color: #141619 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #e3e3e3 !important;
        font-family: 'Cairo', sans-serif !important;
        transition: all 0.2s ease !important;
    }

    section[data-testid="stSidebar"] .stDownloadButton > button:hover {
        border-color: rgba(168, 199, 250, 0.45) !important;
        background-color: #1a1d22 !important;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        border-color: rgba(242, 139, 130, 0.45) !important;
        color: #f28b82 !important;
    }
</style>
""", unsafe_allow_html=True)

# استبدال علامة التحميل الافتراضية بـ ICON.gif المتحركة في لوب مستمر
if icon_b64:
    st.markdown(f"""
    <style>
        [data-testid="stSpinnerIcon"] {{
            display: inline-block !important;
            width: 46px !important;
            height: 46px !important;
            border: none !important;
            animation: none !important;
            background: url('data:image/gif;base64,{icon_b64}') no-repeat center center !important;
            background-size: contain !important;
            border-radius: 50% !important;
            margin: 0 10px !important;
            vertical-align: middle !important;
        }}
        div[data-testid="stSpinner"] {{
            direction: rtl !important;
        }}
        div[data-testid="stSpinner"] > div {{
            display: flex !important;
            align-items: center !important;
            gap: 10px !important;
            direction: rtl !important;
        }}
        div[data-testid="stSpinner"] p, div[data-testid="stSpinner"] span {{
            color: #a8c7fa !important;
            font-family: 'Cairo', sans-serif !important;
            font-size: 15.5px !important;
            font-weight: 500 !important;
            margin: 0 !important;
        }}
    </style>
    """, unsafe_allow_html=True)

# ----------------- أيقونات فيكتور SVG مرسومة فاخرة (Outlines) -----------------
SVG_COPY = '''<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>'''
SVG_REGEN = '''<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21.5 2v6h-6M2.5 22v-6h6M2 11.5a10 10 0 0 1 18.8-4.3M22 12.5a10 10 0 0 1-18.8 4.2"/></svg>'''
SVG_EDIT = '''<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path></svg>'''
SVG_SPEAK = '''<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path><path d="M19.07 4.93a10 10 0 0 1 0 14.14"></path></svg>'''
SVG_DOWNLOAD = '''<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>'''
SVG_GEMINI_SPARK = '''<svg width="16" height="16" viewBox="0 0 24 24" fill="url(#geminiGrad)"><defs><linearGradient id="geminiGrad" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#a8c7fa"/><stop offset="100%" stop-color="#d3bbff"/></linearGradient></defs><path d="M12 2L14.4 9.6L22 12L14.4 14.4L12 22L9.6 14.4L2 12L9.6 9.6L12 2Z"/></svg>'''

# ----------------- دوال التنسيق واستخراج البيانات والرسوم -----------------
def apply_gemini_styling(text):
    if not text:
        return ""
    text = re.sub(r'\[\[(.*?)\]\]', r'<span class="item-highlight">\1</span>', text)
    text = re.sub(r'\{\{(.*?)\}\}', r'<span class="calc-highlight">\1</span>', text)
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    return text

def parse_safe_json(raw_text):
    clean = raw_text.strip()
    if clean.startswith("```json"): clean = clean[7:]
    elif clean.startswith("```"): clean = clean[3:]
    if clean.endswith("```"): clean = clean[:-3]
    clean = clean.strip()
    try:
        return json.loads(clean)
    except Exception:
        pass

    try:
        ans_match = re.search(r'"answer_arabic"\s*:\s*"(.*?)"(\s*,\s*"|\s*})', clean, re.DOTALL)
        if ans_match:
            ans = ans_match.group(1).replace('\\"', '"').replace('\\n', '\n')
            return {"answer_arabic": ans, "chart": None, "mindmap": None}
    except Exception:
        pass

    return {"answer_arabic": clean, "chart": None, "mindmap": None}

def strip_metadata_block(raw_text):
    """يفصل نص الإجابة العربية النظيف عن كتلة الميتاداتا (الرسوم والخرائط الذهنية)."""
    if not raw_text:
        return "", None, None

    meta_pattern = re.compile(r'<<<METADATA>>>(.*?)(?:<<<END_METADATA>>>|$)', re.DOTALL)
    match = meta_pattern.search(raw_text)
    chart_cfg = None
    mindmap_cfg = None

    if match:
        answer_part = raw_text[:match.start()].strip()
        meta_raw = match.group(1).strip()
        if meta_raw.startswith("```json"): meta_raw = meta_raw[7:]
        elif meta_raw.startswith("```"): meta_raw = meta_raw[3:]
        if meta_raw.endswith("```"): meta_raw = meta_raw[:-3]
        try:
            meta_json = json.loads(meta_raw.strip())
            c = meta_json.get("chart")
            if isinstance(c, dict) and c.get("has_chart"):
                chart_cfg = c
            m = meta_json.get("mindmap")
            if isinstance(m, dict) and m.get("has_mindmap"):
                mindmap_cfg = m
        except Exception:
            pass
        return answer_part, chart_cfg, mindmap_cfg

    # احتياط إذا عاد النموذج بصيغة JSON كاملة
    stripped = raw_text.strip()
    if stripped.startswith("{") or stripped.startswith("```json"):
        parsed = parse_safe_json(stripped)
        c = parsed.get("chart")
        m = parsed.get("mindmap")
        return (
            parsed.get("answer_arabic", stripped),
            c if isinstance(c, dict) and c.get("has_chart") else None,
            m if isinstance(m, dict) and m.get("has_mindmap") else None,
        )

    return stripped, None, None

def build_data_summary(sheets_dict, max_total_chars=48000, max_rows_full=300):
    """يبني ملخصاً كاملاً يشمل جميع الصفوف تلقائياً متى كان الحجم مناسباً مع إجماليات دقيقة."""
    if not sheets_dict:
        return "لا توجد بيانات جداول محملة حالياً."

    parts = []
    used_chars = 0

    for s_name, s_df in sheets_dict.items():
        clean_df = s_df.dropna(how="all").dropna(axis=1, how="all")
        total_rows = len(clean_df)
        cols = [str(c) for c in clean_df.columns]

        header = f"=== ورقة (Sheet): {s_name} | عدد الصفوف: {total_rows} | الأعمدة: {cols} ==="
        num_cols = clean_df.select_dtypes(include=['number']).columns.tolist()
        totals_block = ""
        if num_cols:
            sums = clean_df[num_cols].sum(numeric_only=True).to_dict()
            sums_str = ", ".join([f"{k}: {round(float(v), 2)}" for k, v in sums.items()])
            totals_block = f"\nالمجاميع الدقيقة للأعمدة الرقمية: {sums_str}"

        full_csv = clean_df.to_csv(index=False)
        remaining = max_total_chars - used_chars

        if total_rows <= max_rows_full and len(full_csv) + len(header) + len(totals_block) < remaining:
            block = f"{header}\nكامل الصفوف ({total_rows} صف) بصيغة CSV:\n{full_csv.strip()}{totals_block}"
        else:
            # إرسال أكبر عدد ممكن من الصفوف داخل الميزانية المتاحة مع الإجماليات الكاملة
            est_rows = max(20, min(total_rows, int(max(2000, remaining) / max(40, len(cols) * 14))))
            sample_csv = clean_df.head(est_rows).to_csv(index=False)
            stats_str = clean_df[num_cols].describe().to_string() if num_cols else ""
            block = (
                f"{header}\nعرض أول {est_rows} صف من أصل {total_rows} صف (نظراً لضخامة الملف):\n"
                f"{sample_csv.strip()}{totals_block}"
                + (f"\nإحصائيات شاملة لكامل الورقة:\n{stats_str}" if stats_str else "")
            )

        parts.append(block)
        used_chars += len(block)

    return "\n\n".join(parts)

def resolve_chart_dataframe(chart_cfg, sheets_dict, default_df):
    """يحدد الورقة (Sheet) المناسبة للرسم البياني سواء ذكرت بالاسم أو باستنتاج الأعمدة."""
    if not sheets_dict:
        return default_df, ""

    req_sheet = str(chart_cfg.get("sheet") or "").strip()
    x_col = chart_cfg.get("x_col")
    y_col = chart_cfg.get("y_col")

    if req_sheet:
        if req_sheet in sheets_dict:
            return sheets_dict[req_sheet], req_sheet
        for name, sdf in sheets_dict.items():
            if name.strip() == req_sheet:
                return sdf, name

    if x_col and y_col:
        for name, sdf in sheets_dict.items():
            if x_col in sdf.columns and y_col in sdf.columns:
                return sdf, name

    first_name = next(iter(sheets_dict))
    return (default_df if default_df is not None else sheets_dict[first_name]), first_name

def render_plotly_chart(chart_cfg, sheets_dict, default_df, chart_key):
    """يرسم المخططات البيانية المتنوعة (أعمدة Bar، خطي Line، دائري Pie) من أي ورقة."""
    target_df, resolved_sheet = resolve_chart_dataframe(chart_cfg, sheets_dict, default_df)
    if target_df is None or target_df.empty:
        return

    xc = chart_cfg.get("x_col")
    yc = chart_cfg.get("y_col")
    if xc not in target_df.columns or yc not in target_df.columns:
        return

    work_df = target_df[[xc, yc]].copy()
    work_df[yc] = pd.to_numeric(work_df[yc], errors="coerce")
    work_df = work_df.dropna(subset=[xc, yc])
    if work_df.empty:
        return

    pdf = work_df.groupby(xc, as_index=False, sort=False)[yc].sum()
    chart_type = str(chart_cfg.get("type", "bar")).strip().lower()
    title = chart_cfg.get("title") or (f"{yc} حسب {xc}" + (f" ({resolved_sheet})" if resolved_sheet else ""))
    palette = ['#a8c7fa', '#6dd58c', '#d3bbff', '#f8d866', '#ff8bcb', '#7bdff2']

    if chart_type in ("pie", "donut"):
        fig = px.pie(pdf, names=xc, values=yc, title=title, template="plotly_dark", color_discrete_sequence=palette)
        if chart_type == "donut":
            fig.update_traces(hole=0.4)
    elif chart_type in ("line", "area"):
        fig = px.line(pdf, x=xc, y=yc, title=title, markers=True, template="plotly_dark", color_discrete_sequence=palette)
        fig.update_traces(line=dict(width=3))
    else:
        fig = px.bar(pdf, x=xc, y=yc, color=xc, title=title, template="plotly_dark", color_discrete_sequence=palette)
        fig.update_layout(showlegend=False)

    fig.update_layout(
        paper_bgcolor="#090a0c",
        plot_bgcolor="#090a0c",
        font=dict(family="Cairo", size=12, color="#e3e3e3"),
        title_font=dict(family="Cairo", size=15, color="#a8c7fa"),
        margin=dict(l=16, r=16, t=44, b=16),
    )
    st.plotly_chart(fig, use_container_width=True, key=chart_key)

def export_report_excel(sheets_dict, messages_list):
    """ينشئ ملف Excel يحتوي على أوراق البيانات بالإضافة إلى ورقة سجل التحليلات."""
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        used_names = set()
        for s_name, s_df in sheets_dict.items():
            safe_name = re.sub(r'[\\/*?:\[\]]', '_', str(s_name))[:28] or "Sheet"
            base = safe_name
            i = 1
            while safe_name in used_names:
                safe_name = f"{base[:25]}_{i}"
                i += 1
            used_names.add(safe_name)
            s_df.to_excel(writer, sheet_name=safe_name, index=False)

        qa_rows = []
        for m in messages_list:
            clean_txt = re.sub(r'<.*?>', '', m.get("content", "")).strip()
            qa_rows.append({
                "المرسل": "المستخدم" if m.get("role") == "user" else "Gemini",
                "الوقت": m.get("time", ""),
                "النموذج": m.get("model", "") if m.get("role") == "assistant" else "",
                "المحتوى": clean_txt,
            })
        pd.DataFrame(qa_rows).to_excel(writer, sheet_name="تقرير_التحليل_AI", index=False)
    return buf.getvalue()

def export_report_markdown(messages_list, file_name):
    """ينشئ تقريراً نصياً منسقاً بصيغة Markdown لكامل المحادثة."""
    lines = [
        f"# تقرير تحليل البيانات — {file_name}",
        f"- **تاريخ التصدير:** {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "---",
        ""
    ]
    for m in messages_list:
        role_lbl = "👤 **السؤال**" if m.get("role") == "user" else f"✦ **Gemini ({format_display_model(m.get('model', 'Gemini'))})**"
        clean_txt = re.sub(r'<.*?>', '', m.get("content", "")).strip()
        lines.append(f"### {role_lbl} — `{m.get('time', '')}`")
        lines.append("")
        lines.append(clean_txt)
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines).encode("utf-8-sig")

def format_display_model(raw_name):
    if not raw_name:
        return "Gemini"
    clean = raw_name.replace("models/", "").strip()
    parts = clean.split("-")
    if parts[0].lower() == "gemini":
        return " ".join([p.capitalize() if not p.replace(".", "").isdigit() else p for p in parts])
    return clean

# ----------------- محرك الاتصال المتدفق بـ Google Gemini (Streaming) -----------------
MODEL_OPTIONS = {
    "تلقائي (الأسرع والأذكى)": "auto",
    "Gemini 2.5 Flash (سريع ومتوازن)": "gemini-2.5-flash",
    "Gemini 2.5 Pro (تحليل عميق)": "gemini-2.5-pro",
    "Gemini 2.0 Flash": "gemini-2.0-flash",
}

def stream_ai_response(prompt_text, user_api_key, selected_model="auto", stream_placeholder=None):
    from google import genai
    clean_key = user_api_key.strip()
    client = genai.Client(api_key=clean_key)

    available_models = []
    try:
        for m in client.models.list():
            clean_name = m.name.replace("models/", "")
            if "embed" not in clean_name.lower():
                available_models.append(clean_name)
    except Exception:
        pass

    preferred = ['gemini-2.5-flash', 'gemini-2.0-flash', 'gemini-2.5-pro', 'gemini-2.0-flash-exp']
    models_to_try = [p for p in preferred if p in available_models]
    for a in available_models:
        if a not in models_to_try:
            models_to_try.append(a)

    if not models_to_try:
        models_to_try = ['gemini-2.5-flash', 'gemini-2.0-flash', 'gemini-2.5-pro']

    if selected_model and selected_model != "auto":
        models_to_try = [selected_model] + [m for m in models_to_try if m != selected_model]

    errors = []
    for model_name in models_to_try:
        try:
            t0 = time.time()
            full_text = ""
            stream = client.models.generate_content_stream(model=model_name, contents=prompt_text)
            for chunk in stream:
                chunk_text = getattr(chunk, "text", None)
                if chunk_text:
                    full_text += chunk_text
                    if stream_placeholder is not None:
                        visible_part = full_text.split("<<<METADATA")[0]
                        styled_live = apply_gemini_styling(visible_part)
                        stream_placeholder.markdown(
                            f'<div class="gemini-ai-content">{styled_live} <span class="stream-cursor">▌</span></div>',
                            unsafe_allow_html=True
                        )
            if full_text.strip():
                return full_text, round(time.time() - t0, 1), model_name
        except Exception as err:
            errors.append(f"[{model_name}: {err}]")
            continue

    raise Exception("تعذر الاتصال بالنماذج:\n" + "\n".join(errors[:2]))

# ----------------- إدارة الملفات والإعدادات ديناميكياً -----------------
df = None
all_sheets = {}
active_file_name = "لا يوجد ملف"

if "api_key" not in st.session_state:
    stored_key = ""
    try:
        if hasattr(st, "secrets") and "GEMINI_API_KEY" in st.secrets:
            stored_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        stored_key = ""
    st.session_state.api_key = stored_key

if "selected_model_label" not in st.session_state:
    st.session_state.selected_model_label = "تلقائي (الأسرع والأذكى)"

if "auto_voice" not in st.session_state:
    st.session_state.auto_voice = False

if "voice_lang" not in st.session_state:
    st.session_state.voice_lang = "ar-EG"

VOICE_LANG_MAP = {
    "مصر (ar-EG)": "ar-EG",
    "السعودية / الخليج (ar-SA)": "ar-SA",
    "الإمارات (ar-AE)": "ar-AE",
    "العربية الفصحى (ar-XA)": "ar-SA",
}

with st.sidebar:
    st.markdown("### ⚙️ إعدادات Gemini والنموذج")
    input_key = st.text_input(
        "مفتاح Google Gemini API Key:",
        value=st.session_state.api_key,
        type="password",
        placeholder="AIzaSy..."
    )
    if input_key != st.session_state.api_key:
        st.session_state.api_key = input_key
        st.success("✅ تم حفظ المفتاح")

    selected_label = st.selectbox(
        "النموذج المفضل:",
        list(MODEL_OPTIONS.keys()),
        index=list(MODEL_OPTIONS.keys()).index(st.session_state.selected_model_label)
        if st.session_state.selected_model_label in MODEL_OPTIONS else 0
    )
    st.session_state.selected_model_label = selected_label
    selected_model_id = MODEL_OPTIONS[selected_label]

    st.markdown("---")
    st.markdown("### 🎙️ المحادثة الصوتية التلقائية")
    auto_voice_toggle = st.toggle("نطق رد الذكاء الاصطناعي تلقائياً", value=st.session_state.auto_voice)
    st.session_state.auto_voice = auto_voice_toggle
    lang_label = st.selectbox("لهجة الميكروفون والصوت:", list(VOICE_LANG_MAP.keys()), index=0)
    st.session_state.voice_lang = VOICE_LANG_MAP[lang_label]

    st.markdown("---")
    st.markdown("### 📁 إدارة مصادر البيانات")
    uploaded_file = st.file_uploader("ارفع أي ملف Excel أو CSV:", type=["xlsx", "xls", "csv"])

# تحميل الملف الفعال
if uploaded_file is not None:
    try:
        active_file_name = uploaded_file.name
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
            all_sheets["البيانات"] = df
        else:
            xl = pd.ExcelFile(uploaded_file)
            for s in xl.sheet_names:
                all_sheets[s] = pd.read_excel(uploaded_file, sheet_name=s)
            df = all_sheets[xl.sheet_names[0]]
    except Exception as e:
        st.sidebar.error(f"خطأ في قراءة الملف: {e}")
else:
    available_files = sorted([f for f in os.listdir(".") if f.endswith(('.xlsx', '.csv')) and not f.startswith('.')])
    if available_files:
        chosen_file = "budget_uae.xlsx" if "budget_uae.xlsx" in available_files else available_files[0]
        active_file_name = chosen_file
        try:
            if chosen_file.endswith('.csv'):
                df = pd.read_csv(chosen_file)
                all_sheets["البيانات"] = df
            else:
                xl = pd.ExcelFile(chosen_file)
                for s in xl.sheet_names:
                    all_sheets[s] = pd.read_excel(chosen_file, sheet_name=s)
                df = all_sheets[xl.sheet_names[0]]
        except Exception:
            pass

with st.sidebar:
    if all_sheets:
        sheet_names_list = list(all_sheets.keys())
        chosen_sheet = st.selectbox("📑 استعراض ورقة العمل:", sheet_names_list, key="sidebar_sheet_select")
        view_df = all_sheets[chosen_sheet]
        st.caption(f"الورقة: **{chosen_sheet}** • {len(view_df)} صف × {len(view_df.columns)} عمود")
        st.dataframe(view_df, use_container_width=True, height=300)

# ----------------- تهيئة ذاكرة الشات -----------------
now_time = datetime.now().strftime("%I:%M %p").replace("AM", "ص").replace("PM", "م")

if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    welcome_msg = apply_gemini_styling(f"""أهلاً بك! أنا **Gemini**، مساعدك ومحلل بياناتك المحترف. تم ربط ملف [[{active_file_name}]] بنجاح ({len(all_sheets)} ورقات عمل).
اسألني عن أي تفاصيل، مقارنات إحصائية، رسوم بيانية متنوعة، أو خطط عمل مبنية على كامل بياناتك.""")
    st.session_state.messages = [
        {
            "id": 0,
            "role": "assistant",
            "content": welcome_msg,
            "time": now_time,
            "latency": 0.3,
            "model": "gemini-2.5-flash",
            "chart": None,
            "mindmap": None,
            "raw_query": None
        }
    ]

# ----------------- تصدير التقارير وإدارة المحادثة في الشريط الجانبي -----------------
with st.sidebar:
    st.markdown("---")
    st.markdown("### 📤 تصدير التقارير")
    if all_sheets:
        try:
            excel_bytes = export_report_excel(all_sheets, st.session_state.messages)
            st.download_button(
                label="📥 التقرير الشامل • Excel",
                data=excel_bytes,
                file_name=f"Gemini_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        except Exception:
            pass
    md_bytes = export_report_markdown(st.session_state.messages, active_file_name)
    st.download_button(
        label="📄 ملخص المحادثة • Markdown",
        data=md_bytes,
        file_name=f"Gemini_Chat_{datetime.now().strftime('%Y%m%d_%H%M')}.md",
        mime="text/markdown",
        use_container_width=True
    )

    st.markdown("---")
    if st.button("🗑️ مسح المحادثة بالكامل", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ----------------- شريط الحالة العلوي -----------------
total_rows_all = sum(len(s) for s in all_sheets.values()) if all_sheets else 0
sheets_count = len(all_sheets)
active_model_badge = "تلقائي" if selected_model_id == "auto" else format_display_model(selected_model_id)
st.markdown(
    f'<div class="top-meta-bar">'
    f'<div style="color: #a8c7fa; font-weight: 600;">📁 الملف الحالي: {html.escape(active_file_name)}</div>'
    f'<div style="font-size: 12px; color: #8e918f;">{sheets_count} ورقات • {total_rows_all} صف • {html.escape(active_model_badge)} ✦</div>'
    f'</div>',
    unsafe_allow_html=True
)

def render_user_bubble(msg_id, u_content, u_time):
    return (
        f'<div class="chat-row-user">'
        f'<div class="gemini-user-pill" id="user_pill_{msg_id}">{html.escape(u_content)}</div>'
        f'<div class="action-bar-container">'
        f'<span class="meta-time-text">{u_time}</span>'
        f'<div class="action-icons-group">'
        f'<button type="button" class="gemini-svg-btn gemini-copy-btn" data-target="user_pill_{msg_id}" title="نسخ">{SVG_COPY}</button>'
        f'<button type="button" class="gemini-svg-btn gemini-edit-btn" data-id="{msg_id}" title="تحرير السؤال">{SVG_EDIT}</button>'
        f'</div></div></div>'
    )

# ----------------- عرض رسائل الشات -----------------
latest_ai_id = 0
for idx, msg in enumerate(st.session_state.messages):
    msg_id = msg.get("id", idx)

    if msg["role"] == "user":
        st.markdown(render_user_bubble(msg_id, msg['content'], msg.get('time', now_time)), unsafe_allow_html=True)
    else:
        latest_ai_id = msg_id
        ai_time = msg.get('time', now_time)
        latency_val = msg.get('latency', 0.4)
        raw_q = msg.get('raw_query', '')

        # 1. عرض نص إجابة الذكاء الاصطناعي مع معالجة Markdown بدقة داخل الحاوية النظيفة
        ai_content_html = f'<div class="gemini-ai-content" id="ai_text_{msg_id}">\n\n{msg["content"]}\n\n</div>'
        st.markdown(ai_content_html, unsafe_allow_html=True)

        # 2. تجهيز زر إعادة التوليد باستخدام Base64
        regen_btn_html = ""
        if raw_q:
            b64_q = base64.b64encode(raw_q.encode('utf-8')).decode('utf-8')
            regen_btn_html = f'<button type="button" class="gemini-svg-btn gemini-regen-btn" data-query-b64="{b64_q}" title="إعادة بناء الرد">{SVG_REGEN}</button>'

        # 3. شارة اسم النموذج وشريط الإجراءات (نسخ، إعادة توليد، استماع، تحميل)
        model_name = msg.get("model", "")
        model_badge_html = ""
        if model_name:
            disp_model = format_display_model(model_name)
            model_badge_html = f'<span class="gemini-model-badge" title="النموذج: {html.escape(model_name)}">✦ {html.escape(disp_model)}</span>'

        action_bar_html = (
            f'<div class="action-bar-container">'
            f'{model_badge_html}'
            f'<span class="meta-time-text">{ai_time} • {latency_val} ثانية</span>'
            f'<div class="action-icons-group">'
            f'<button type="button" class="gemini-svg-btn gemini-copy-btn" data-target="ai_text_{msg_id}" title="نسخ الإجابة">{SVG_COPY}</button>'
            f'<button type="button" class="gemini-svg-btn gemini-speak-btn" data-target="ai_text_{msg_id}" data-id="{msg_id}" title="استماع / إيقاف الصوت">{SVG_SPEAK}</button>'
            f'<button type="button" class="gemini-svg-btn gemini-export-btn" data-target="ai_text_{msg_id}" data-id="{msg_id}" title="تصدير هذه الإجابة">{SVG_DOWNLOAD}</button>'
            f'{regen_btn_html}'
            f'</div></div>'
        )
        st.markdown(action_bar_html, unsafe_allow_html=True)

        # الرسم البياني المتعدد الأنواع والأوراق
        if msg.get("chart") and all_sheets:
            render_plotly_chart(msg["chart"], all_sheets, df, chart_key=f"c_{msg_id}")

        # الخريطة الذهنية
        if msg.get("mindmap") and msg["mindmap"].get("mermaid_code"):
            mcode = msg["mindmap"]["mermaid_code"]
            components.html(f"""
            <div style="direction: ltr; background: #090a0c; border: 1px solid rgba(255,255,255,0.08); border-radius: 16px; padding: 12px; margin-bottom: 20px; text-align: center;">
                <pre class="mermaid" style="background: transparent;">{mcode}</pre>
            </div>
            <script type="module">
                import m from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
                m.initialize({{ startOnLoad: true, theme: 'dark' }});
            </script>
            """, height=280)

# ----------------- مشغل التفاعل اللحظي والمحادثة الصوتية (Zero-Refresh + Voice Chat) -----------------
interactive_engine_tpl = """
<script>
(function() {
    const VOICE_LANG = "__VOICE_LANG__";
    const SIDEBAR_AUTO_VOICE = __SIDEBAR_AUTO_VOICE__;
    const LATEST_AI_ID = __LATEST_AI_ID__;

    function initGeminiEngine() {
        let pdoc, pwin;
        try {
            pwin = window.parent;
            pdoc = pwin.document;
        } catch (e) {
            pwin = null;
            pdoc = null;
        }
        if (!pdoc || !pwin) return;

        // 0. حقن وتحديث تنسيقات شريط الصوت في المستند الأب
        let stEl = pdoc.getElementById('gemini-voice-styles');
        if (!stEl) {
            stEl = pdoc.createElement('style');
            stEl.id = 'gemini-voice-styles';
            pdoc.head.appendChild(stEl);
        }
        stEl.textContent = `
            #gemini-voice-dock {
                position: absolute !important;
                right: 26px !important;
                left: 26px !important;
                bottom: 8px !important;
                z-index: 10 !important;
                display: flex !important;
                align-items: center !important;
                justify-content: space-between !important;
                gap: 6px !important;
                height: auto !important;
                padding: 6px 0 0 0 !important;
                margin: 0 !important;
                background: transparent !important;
                border: none !important;
                border-top: 1px solid rgba(255, 255, 255, 0.06) !important;
                border-radius: 0 !important;
                box-shadow: none !important;
                direction: rtl !important;
                font-family: 'Cairo', 'Google Sans', sans-serif !important;
                box-sizing: border-box !important;
            }
            .gemini-dock-right {
                display: inline-flex;
                align-items: center;
                gap: 6px;
            }
            .gemini-dock-left {
                display: inline-flex;
                align-items: center;
                justify-content: flex-end;
                flex: 1;
                min-width: 0;
            }
            .gemini-voice-pill-btn {
                display: inline-flex;
                align-items: center;
                gap: 5px;
                background: transparent;
                color: #9aa0a6;
                border: 1px solid transparent;
                border-radius: 16px;
                padding: 4px 10px;
                height: 28px;
                font-size: 12px;
                font-weight: 500;
                white-space: nowrap;
                font-family: 'Cairo', sans-serif;
                cursor: pointer;
                transition: all 0.18s ease;
            }
            .gemini-voice-pill-btn:hover {
                background: rgba(255, 255, 255, 0.08);
                color: #e8eaed;
            }
            .gemini-voice-pill-btn.active {
                background: rgba(168, 199, 250, 0.14);
                color: #a8c7fa;
                border-color: rgba(168, 199, 250, 0.3);
            }
            .gemini-voice-pill-btn.listening {
                background: rgba(242, 139, 130, 0.16);
                color: #f28b82;
                border-color: rgba(242, 139, 130, 0.45);
                animation: gemini-pulse 1.2s infinite;
            }
            @keyframes gemini-pulse {
                0% { box-shadow: 0 0 0 0 rgba(242,139,130,0.45); }
                70% { box-shadow: 0 0 0 7px rgba(242,139,130,0); }
                100% { box-shadow: 0 0 0 0 rgba(242,139,130,0); }
            }
            #gemini-voice-status {
                font-size: 11.5px;
                color: #a8c7fa;
                max-width: 100%;
                white-space: nowrap;
                overflow: hidden;
                text-overflow: ellipsis;
            }
            @media (max-width: 540px) {
                #gemini-voice-dock { right: 14px; left: 14px; bottom: 7px; }
                .gemini-voice-pill-btn { padding: 3px 8px; font-size: 11.5px; height: 27px; }
            }
        `;

        // مزامنة خيار الصوت التلقائي بين الشريط الجانبي والزر السريع
        if (pwin._gemini_prev_sidebar_voice !== SIDEBAR_AUTO_VOICE) {
            pwin._gemini_prev_sidebar_voice = SIDEBAR_AUTO_VOICE;
            pwin._gemini_auto_voice = SIDEBAR_AUTO_VOICE;
            try { pwin.localStorage.setItem('gemini_auto_voice', SIDEBAR_AUTO_VOICE ? '1' : '0'); } catch(e) {}
        } else if (typeof pwin._gemini_auto_voice === 'undefined') {
            try {
                pwin._gemini_auto_voice = pwin.localStorage.getItem('gemini_auto_voice') === '1';
            } catch(e) {
                pwin._gemini_auto_voice = SIDEBAR_AUTO_VOICE;
            }
        }

        // اختيار أفضل صوت عربي متاح في المتصفح
        function pickArabicVoice() {
            if (!pwin.speechSynthesis) return null;
            const voices = pwin.speechSynthesis.getVoices() || [];
            const arVoices = voices.filter(v => (v.lang || '').toLowerCase().startsWith('ar'));
            if (!arVoices.length) return null;
            const preferred = arVoices.find(v => /natural|neural|online|google/i.test(v.name));
            return preferred || arVoices[0];
        }

        function cleanTextForSpeech(raw) {
            return (raw || '')
                .replace(/[✦✓•*#_`~<>]/g, ' ')
                .replace(/\s+/g, ' ')
                .trim();
        }

        const ICON_MIC_SVG = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path><path d="M19 10v2a7 7 0 0 1-14 0v-2"></path><line x1="12" y1="19" x2="12" y2="23"></line><line x1="8" y1="23" x2="16" y2="23"></line></svg>';
        const ICON_VOL_ON = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path></svg>';
        const ICON_VOL_OFF = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>';

        function updateDockUI() {
            const autoBtn = pdoc.getElementById('gemini-auto-voice-btn');
            const stopBtn = pdoc.getElementById('gemini-stop-speak-btn');
            if (autoBtn) {
                if (pwin._gemini_auto_voice) {
                    autoBtn.classList.add('active');
                    autoBtn.innerHTML = ICON_VOL_ON + '<span>صوت تلقائي: مفعّل</span>';
                } else {
                    autoBtn.classList.remove('active');
                    autoBtn.innerHTML = ICON_VOL_OFF + '<span>صوت تلقائي</span>';
                }
            }
            if (stopBtn) {
                const speaking = pwin.speechSynthesis && pwin.speechSynthesis.speaking;
                stopBtn.style.display = speaking ? 'inline-flex' : 'none';
            }
        }

        function stopSpeaking() {
            try {
                if (pwin.speechSynthesis) pwin.speechSynthesis.cancel();
            } catch(e) {}
            pdoc.querySelectorAll('.gemini-speak-btn.speaking-active').forEach(b => b.classList.remove('speaking-active'));
            const statusEl = pdoc.getElementById('gemini-voice-status');
            if (statusEl && statusEl.dataset.mode === 'speaking') {
                statusEl.textContent = '';
                statusEl.dataset.mode = '';
            }
            updateDockUI();
        }

        function speakText(text, triggerBtn) {
            if (!pwin.speechSynthesis) return;
            const clean = cleanTextForSpeech(text);
            if (!clean) return;

            stopSpeaking();

            const utter = new pwin.SpeechSynthesisUtterance(clean);
            utter.lang = VOICE_LANG;
            utter.rate = 1.03;
            utter.pitch = 1.0;

            const v = pickArabicVoice();
            if (v) utter.voice = v;

            if (triggerBtn) triggerBtn.classList.add('speaking-active');
            const statusEl = pdoc.getElementById('gemini-voice-status');
            if (statusEl) {
                statusEl.dataset.mode = 'speaking';
                statusEl.textContent = '🔊 جاري قراءة الرد...';
            }

            utter.onend = () => {
                if (triggerBtn) triggerBtn.classList.remove('speaking-active');
                if (statusEl && statusEl.dataset.mode === 'speaking') {
                    statusEl.textContent = '';
                    statusEl.dataset.mode = '';
                }
                updateDockUI();
            };
            utter.onerror = utter.onend;

            pwin.speechSynthesis.speak(utter);
            updateDockUI();
        }

        // تركيب شريط الميكروفون والصوت مدمجاً داخل شريط الإدخال السفلي
        function mountVoiceDock() {
            const chatInput = pdoc.querySelector('[data-testid="stChatInput"]');
            if (!chatInput) return;

            let dock = pdoc.getElementById('gemini-voice-dock');
            if (dock && dock.parentElement !== chatInput) {
                dock.remove();
                dock = null;
            }
            if (!dock) {
                dock = pdoc.createElement('div');
                dock.id = 'gemini-voice-dock';
                dock.innerHTML = `
                    <div class="gemini-dock-right">
                        <button type="button" id="gemini-mic-btn" class="gemini-voice-pill-btn" title="تحدث بالعربية وإرسال السؤال تلقائياً">${ICON_MIC_SVG}<span>تحدث</span></button>
                        <button type="button" id="gemini-auto-voice-btn" class="gemini-voice-pill-btn" title="تفعيل أو إيقاف النطق التلقائي لكل رد">${ICON_VOL_OFF}<span>صوت تلقائي</span></button>
                        <button type="button" id="gemini-stop-speak-btn" class="gemini-voice-pill-btn" style="display:none; color:#f28b82;">⏹️ إيقاف</button>
                    </div>
                    <div class="gemini-dock-left">
                        <span id="gemini-voice-status"></span>
                    </div>
                `;
                chatInput.appendChild(dock);

                const autoBtn = dock.querySelector('#gemini-auto-voice-btn');
                autoBtn.onclick = (ev) => {
                    ev.preventDefault();
                    pwin._gemini_auto_voice = !pwin._gemini_auto_voice;
                    try { pwin.localStorage.setItem('gemini_auto_voice', pwin._gemini_auto_voice ? '1' : '0'); } catch(e) {}
                    if (!pwin._gemini_auto_voice) stopSpeaking();
                    updateDockUI();
                };

                const stopBtn = dock.querySelector('#gemini-stop-speak-btn');
                stopBtn.onclick = (ev) => {
                    ev.preventDefault();
                    stopSpeaking();
                };

                const micBtn = dock.querySelector('#gemini-mic-btn');
                micBtn.onclick = (ev) => {
                    ev.preventDefault();
                    const SpeechRec = pwin.SpeechRecognition || pwin.webkitSpeechRecognition;
                    const statusEl = pdoc.getElementById('gemini-voice-status');
                    if (!SpeechRec) {
                        if (statusEl) statusEl.textContent = '⚠️ المتصفح لا يدعم الإدخال الصوتي (استخدم Chrome أو Edge).';
                        return;
                    }

                    if (pwin._gemini_recognition && pwin._gemini_is_listening) {
                        try { pwin._gemini_recognition.stop(); } catch(e) {}
                        return;
                    }

                    stopSpeaking();
                    const rec = new SpeechRec();
                    rec.lang = VOICE_LANG;
                    rec.interimResults = true;
                    rec.continuous = false;
                    pwin._gemini_recognition = rec;
                    pwin._gemini_is_listening = true;

                    micBtn.classList.add('listening');
                    micBtn.innerHTML = '🔴 <span>استمع...</span>';
                    if (statusEl) {
                        statusEl.dataset.mode = 'listening';
                        statusEl.textContent = 'تحدث بسؤالك الآن...';
                    }

                    let finalTranscript = '';
                    rec.onresult = (event) => {
                        let interim = '';
                        for (let i = event.resultIndex; i < event.results.length; i++) {
                            const txt = event.results[i][0].transcript;
                            if (event.results[i].isFinal) finalTranscript += txt + ' ';
                            else interim += txt;
                        }
                        if (statusEl) statusEl.textContent = (finalTranscript + interim).trim() || 'جاري الاستماع...';
                    };

                    rec.onerror = (err) => {
                        pwin._gemini_is_listening = false;
                        micBtn.classList.remove('listening');
                        micBtn.innerHTML = ICON_MIC_SVG + '<span>تحدث</span>';
                        if (statusEl) statusEl.textContent = err.error === 'not-allowed' ? '⚠️ يرجى السماح بصلاحية الميكروفون.' : '⚠️ تعذر التقاط الصوت، حاول مجدداً.';
                    };

                    rec.onend = () => {
                        pwin._gemini_is_listening = false;
                        micBtn.classList.remove('listening');
                        micBtn.innerHTML = ICON_MIC_SVG + '<span>تحدث</span>';
                        const cleaned = finalTranscript.trim();
                        if (cleaned) {
                            if (statusEl) statusEl.textContent = '✓ ' + cleaned;
                            pwin._gemini_speak_next = true;
                            sendQueryToStreamlit(cleaned);
                        } else if (statusEl && statusEl.dataset.mode === 'listening') {
                            statusEl.textContent = '';
                        }
                    };

                    try { rec.start(); } catch(e) {}
                };
            }
            updateDockUI();
        }

        mountVoiceDock();

        // إزالة أي مستمع قديم من دورة رندر سابقة لتفادي مشكلة الـ Dead Iframe Context
        if (pdoc._gemini_click_handler) {
            try {
                pdoc.removeEventListener('click', pdoc._gemini_click_handler, true);
            } catch(err) {}
        }

        pdoc._gemini_click_handler = function(e) {
            // 1. زر النسخ المباشر
            const copyBtn = e.target.closest('.gemini-copy-btn');
            if (copyBtn) {
                e.preventDefault();
                e.stopPropagation();
                let text = copyBtn.getAttribute('data-text');
                const targetId = copyBtn.getAttribute('data-target');
                if (targetId) {
                    const el = pdoc.getElementById(targetId);
                    if (el) text = el.innerText || el.textContent;
                }
                if (!text) return;
                text = text.trim();

                function showDone() {
                    const orig = copyBtn.innerHTML;
                    copyBtn.innerHTML = '<span style="color:#6dd58c; font-size:12px; font-weight:bold; font-family:Cairo,sans-serif;">تم النسخ ✓</span>';
                    setTimeout(() => { copyBtn.innerHTML = orig; }, 1400);
                }

                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(text).then(showDone).catch(fallback);
                } else {
                    fallback();
                }

                function fallback() {
                    const ta = pdoc.createElement('textarea');
                    ta.value = text;
                    ta.style.position = 'fixed';
                    ta.style.opacity = '0';
                    pdoc.body.appendChild(ta);
                    ta.select();
                    try { pdoc.execCommand('copy'); showDone(); } catch(err) {}
                    pdoc.body.removeChild(ta);
                }
                return;
            }

            // 2. زر الاستماع الفردي للرد
            const speakBtn = e.target.closest('.gemini-speak-btn');
            if (speakBtn) {
                e.preventDefault();
                e.stopPropagation();
                const wasActive = speakBtn.classList.contains('speaking-active');
                if (wasActive) {
                    stopSpeaking();
                    return;
                }
                const targetId = speakBtn.getAttribute('data-target');
                const el = targetId ? pdoc.getElementById(targetId) : null;
                if (el) {
                    speakText(el.innerText || el.textContent, speakBtn);
                }
                return;
            }

            // 3. زر تصدير الإجابة كملف فوري بدون ريفريش
            const exportBtn = e.target.closest('.gemini-export-btn');
            if (exportBtn) {
                e.preventDefault();
                e.stopPropagation();
                const targetId = exportBtn.getAttribute('data-target');
                const msgId = exportBtn.getAttribute('data-id') || 'reply';
                const el = targetId ? pdoc.getElementById(targetId) : null;
                if (!el) return;
                const content = (el.innerText || el.textContent || '').trim();
                const reportText = `# تقرير Gemini Data AI\\n\\n${content}\\n`;
                const blob = new Blob(["\\uFEFF" + reportText], { type: 'text/markdown;charset=utf-8;' });
                const url = URL.createObjectURL(blob);
                const a = pdoc.createElement('a');
                a.href = url;
                a.download = `Gemini_Analysis_${msgId}.md`;
                pdoc.body.appendChild(a);
                a.click();
                pdoc.body.removeChild(a);
                URL.revokeObjectURL(url);

                const orig = exportBtn.innerHTML;
                exportBtn.innerHTML = '<span style="color:#a8c7fa; font-size:11.5px; font-weight:bold; font-family:Cairo,sans-serif;">تم الحفظ ✓</span>';
                setTimeout(() => { exportBtn.innerHTML = orig; }, 1400);
                return;
            }

            // 4. زر تحرير السؤال الفوري في مكانه
            const editBtn = e.target.closest('.gemini-edit-btn');
            if (editBtn) {
                e.preventDefault();
                e.stopPropagation();
                const msgId = editBtn.getAttribute('data-id');
                const pill = pdoc.getElementById('user_pill_' + msgId);
                if (!pill || pill.querySelector('textarea')) return;

                const originalText = pill.innerText.trim();
                const safeOriginal = originalText.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

                pill.innerHTML = `
                    <div style="width: 100%; direction: rtl; text-align: right; margin-top: 4px;">
                        <textarea id="inline_edit_ta_${msgId}" style="width: 100%; min-height: 65px; background: #1e1f20; color: #e3e3e3; border: 1.5px solid #a8c7fa; border-radius: 14px; padding: 10px 14px; font-family: 'Cairo', sans-serif; font-size: 14.5px; outline: none; resize: vertical; box-sizing: border-box; line-height: 1.6;">${safeOriginal}</textarea>
                        <div style="display: flex; gap: 8px; justify-content: flex-end; margin-top: 8px;">
                            <button id="cancel_edit_btn_${msgId}" type="button" style="background: transparent; border: 1px solid rgba(255,255,255,0.2); color: #c4c7c5; padding: 5px 14px; border-radius: 18px; font-size: 12.5px; cursor: pointer; font-family: 'Cairo', sans-serif;">إلغاء</button>
                            <button id="save_edit_btn_${msgId}" type="button" style="background: #a8c7fa; border: none; color: #040e1e; padding: 5px 16px; border-radius: 18px; font-size: 12.5px; font-weight: 700; cursor: pointer; font-family: 'Cairo', sans-serif;">حفظ وإرسال ✦</button>
                        </div>
                    </div>
                `;

                const ta = pill.querySelector('#inline_edit_ta_' + msgId);
                if (ta) {
                    ta.focus();
                    ta.setSelectionRange(ta.value.length, ta.value.length);
                }

                const cancelBtn = pill.querySelector('#cancel_edit_btn_' + msgId);
                if (cancelBtn) {
                    cancelBtn.onclick = (ev) => {
                        ev.preventDefault();
                        ev.stopPropagation();
                        pill.innerText = originalText;
                    };
                }

                const saveBtn = pill.querySelector('#save_edit_btn_' + msgId);
                if (saveBtn) {
                    saveBtn.onclick = (ev) => {
                        ev.preventDefault();
                        ev.stopPropagation();
                        const newQuery = ta ? ta.value.trim() : '';
                        if (!newQuery) return;
                        pill.innerText = newQuery;
                        sendQueryToStreamlit(newQuery);
                    };
                }
                return;
            }

            // 5. زر إعادة توليد الرد الفوري
            const regenBtn = e.target.closest('.gemini-regen-btn');
            if (regenBtn) {
                e.preventDefault();
                e.stopPropagation();
                let query = regenBtn.getAttribute('data-query');
                const queryB64 = regenBtn.getAttribute('data-query-b64');
                if (queryB64) {
                    try {
                        query = decodeURIComponent(atob(queryB64).split('').map(c => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2)).join(''));
                    } catch(e) {
                        try { query = atob(queryB64); } catch(e2) {}
                    }
                }
                if (query) {
                    const orig = regenBtn.innerHTML;
                    regenBtn.innerHTML = '<span style="color:#a8c7fa; font-size:11px; font-family:Cairo,sans-serif;">جارٍ التوليد...</span>';
                    setTimeout(() => { regenBtn.innerHTML = orig; }, 2500);
                    sendQueryToStreamlit(query);
                }
                return;
            }
        };

        pdoc.addEventListener('click', pdoc._gemini_click_handler, true);

        // النطق التلقائي لأحدث رد عند تفعيل وضع المحادثة الصوتية أو عند السؤال بالمايك
        if (LATEST_AI_ID > 0 && pwin._gemini_last_spoken_id !== LATEST_AI_ID) {
            if (pwin._gemini_auto_voice || pwin._gemini_speak_next) {
                pwin._gemini_last_spoken_id = LATEST_AI_ID;
                pwin._gemini_speak_next = false;
                setTimeout(() => {
                    const latestEl = pdoc.getElementById('ai_text_' + LATEST_AI_ID);
                    const latestBtn = pdoc.querySelector('.gemini-speak-btn[data-id="' + LATEST_AI_ID + '"]');
                    if (latestEl) {
                        speakText(latestEl.innerText || latestEl.textContent, latestBtn);
                    }
                }, 350);
            }
        }

        function sendQueryToStreamlit(textToSend) {
            const textarea = pdoc.querySelector('textarea[data-testid="stChatInputTextArea"]') ||
                             pdoc.querySelector('[data-testid="stChatInput"] textarea') ||
                             pdoc.querySelector('.stChatInput textarea') ||
                             pdoc.querySelector('textarea');
            if (!textarea) return;

            textarea.focus();
            const proto = window.parent.HTMLTextAreaElement ? window.parent.HTMLTextAreaElement.prototype : HTMLTextAreaElement.prototype;
            const nativeSetter = Object.getOwnPropertyDescriptor(proto, "value").set;
            if (nativeSetter) {
                nativeSetter.call(textarea, textToSend);
            } else {
                textarea.value = textToSend;
            }

            if (textarea._valueTracker) {
                textarea._valueTracker.setValue("");
            }

            textarea.dispatchEvent(new Event('input', { bubbles: true }));
            textarea.dispatchEvent(new Event('change', { bubbles: true }));

            setTimeout(() => {
                const sendBtn = pdoc.querySelector('button[data-testid="stChatInputSubmitButton"]') ||
                                pdoc.querySelector('[data-testid="stChatInput"] button');

                if (sendBtn && !sendBtn.disabled) {
                    sendBtn.click();
                } else {
                    textarea.dispatchEvent(new KeyboardEvent('keydown', {
                        key: 'Enter',
                        code: 'Enter',
                        keyCode: 13,
                        which: 13,
                        bubbles: true
                    }));
                }
            }, 180);
        }
    }

    initGeminiEngine();
    if (document.readyState !== 'complete') {
        window.addEventListener('load', initGeminiEngine);
    }
})();
</script>
"""
interactive_engine = (
    interactive_engine_tpl
    .replace("__VOICE_LANG__", st.session_state.voice_lang)
    .replace("__SIDEBAR_AUTO_VOICE__", "true" if st.session_state.auto_voice else "false")
    .replace("__LATEST_AI_ID__", str(latest_ai_id))
)
components.html(interactive_engine, height=0)

# ----------------- استقبال وتوليد الأسئلة مع البث اللحظي (Streaming) -----------------
user_input = st.chat_input(placeholder="اسأل Gemini عن بياناتك ✦")

if user_input:
    current_time_str = datetime.now().strftime("%I:%M %p").replace("AM", "ص").replace("PM", "م")
    new_user_id = len(st.session_state.messages)

    st.session_state.messages.append({
        "id": new_user_id,
        "role": "user",
        "content": user_input,
        "time": current_time_str
    })

    # عرض سؤال المستخدم فوراً فوق مساحة البث
    st.markdown(render_user_bubble(new_user_id, user_input, current_time_str), unsafe_allow_html=True)

    if not st.session_state.api_key:
        st.session_state.messages.append({
            "id": len(st.session_state.messages),
            "role": "assistant",
            "content": "⚠️ يرجى إدخال مفتاح Google Gemini API Key من سهم الإعدادات الجانبي أولاً للبدء.",
            "time": current_time_str,
            "latency": 0.0,
            "model": "",
            "chart": None,
            "mindmap": None,
            "raw_query": user_input
        })
        st.rerun()
    else:
        stream_placeholder = st.empty()
        with st.spinner("Gemini يفكر ويحلل كامل البيانات ويكتب الإجابة..."):
            try:
                data_summary = build_data_summary(all_sheets)

                hist = []
                for h in st.session_state.messages[-5:-1]:
                    hist.append(f"{h['role']}: {re.sub(r'<.*?>', '', h['content'])}")
                history_text = "\n".join(hist)

                sheet_names_str = ", ".join(list(all_sheets.keys())) if all_sheets else "لا يوجد"

                prompt = f"""
أنت Gemini، مساعد ذكي ومحلل بيانات محترف متخصص في قراءة وتحليل جميع جداول البيانات بدقة 100%.
البيانات الكاملة المتاحة من ملف ({active_file_name}) [الأوراق المتوفرة: {sheet_names_str}]:
{data_summary}

المحادثة السابقة:
{history_text}

سؤال المستخدم: "{user_input}"

تعليمات التنسيق والرد:
1. اكتب إجابتك العربية مباشرة بأسلوب واضح ومنظم (قوائم مرقمة أو نقاط عند الحاجة) بدون لفها داخل JSON.
2. قواعد التلوين:
   - أي اسم عمود أو بند: ضعه بين [[اسم البند]] (سيتحول إلى اللون الأزرق).
   - أي رقم أو ناتج مالي: ضعه بين {{{{الرقم أو المعادلة}}}} (سيتحول إلى اللون الأخضر).
3. في نهاية إجابتك فقط، إذا كان السؤال يطلب رسماً بيانياً أو خريطة ذهنية (أو كان الرسم البياني يوضح البيانات بشكل مفيد)، أضف كتلة الميتاداتا التالية في سطر منفصل آخر الرد، وإلا لا تضفها:
<<<METADATA>>>
{{"chart": {{"has_chart": true, "sheet": "الاسم الدقيق للورقة", "type": "bar أو line أو pie", "title": "عنوان الرسم", "x_col": "اسم عمود المحور الأفقي", "y_col": "اسم عمود القيم الرقمية"}}, "mindmap": {{"has_mindmap": false, "mermaid_code": ""}}}}
<<<END_METADATA>>>
"""
                raw_ans, latency, used_model = stream_ai_response(
                    prompt,
                    st.session_state.api_key,
                    selected_model=selected_model_id,
                    stream_placeholder=stream_placeholder
                )
                clean_ans, chart_cfg, mindmap_cfg = strip_metadata_block(raw_ans)

                st.session_state.messages.append({
                    "id": len(st.session_state.messages),
                    "role": "assistant",
                    "content": apply_gemini_styling(clean_ans),
                    "time": datetime.now().strftime("%I:%M %p").replace("AM", "ص").replace("PM", "م"),
                    "latency": latency,
                    "model": used_model,
                    "chart": chart_cfg,
                    "mindmap": mindmap_cfg,
                    "raw_query": user_input
                })

            except Exception as e:
                st.session_state.messages.append({
                    "id": len(st.session_state.messages),
                    "role": "assistant",
                    "content": f"حدث خطأ أثناء معالجة السؤال: {e}",
                    "time": datetime.now().strftime("%I:%M %p").replace("AM", "ص").replace("PM", "م"),
                    "latency": 0.0,
                    "model": "",
                    "chart": None,
                    "mindmap": None,
                    "raw_query": user_input
                })

        st.rerun()
