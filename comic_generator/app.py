"""Streamlit application for the manga card generator."""
from __future__ import annotations

import textwrap
from typing import List

import streamlit as st

from .api import APIError, GeneratedImage, create_default_client
from .styles import AVAILABLE_STYLES, ComicStyle

st.set_page_config(
    page_title="灵感工坊：漫画生成器",
    page_icon="🖌️",
    layout="wide",
)


def _render_style_badge(style: ComicStyle) -> None:
    palette_css = style.palette_css()
    st.markdown(
        f"""
        <div style="background: {palette_css}; padding: 0.75rem 1rem; border-radius: 12px; color: white;">
            <strong>{style.title}</strong><br/>
            <span style="font-size: 0.85rem; opacity: 0.85;">{style.description}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _card_grid(images: List[GeneratedImage]) -> None:
    columns = st.columns(2)
    for idx, image in enumerate(images):
        with columns[idx % 2]:
            st.image(image.image_url, use_column_width=True, caption=image.alt_text or image.prompt)
            st.caption(textwrap.shorten(image.prompt, width=120, placeholder="…"))


st.markdown(
    """
    <style>
    .stApp {background: radial-gradient(circle at top, #121c31 0%, #0a0f1f 45%, #01030a 100%);}
    .stButton > button {
        background: linear-gradient(120deg, #ff71ce, #01cdfe);
        color: white;
        border: none;
        border-radius: 999px;
        padding: 0.6rem 1.6rem;
        font-weight: 600;
        box-shadow: 0 12px 24px rgba(1, 205, 254, 0.3);
    }
    .stButton > button:hover {
        filter: brightness(1.1);
    }
    .stMarkdown h1 {
        font-weight: 700;
        color: #f8f9ff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("灵感工坊：漫画生成器")
st.caption("选择喜爱的漫画风格，描述场景，即刻生成灵感卡片。")

client = create_default_client()

style_titles = {f"{style.title} · {style.key}": style for style in AVAILABLE_STYLES}
selected_key = st.selectbox("选择风格", list(style_titles.keys()))
selected_style = style_titles[selected_key]

with st.sidebar:
    st.header("风格概览")
    _render_style_badge(selected_style)
    st.markdown("### 调整参数")
    card_count = st.slider("卡片数量", min_value=2, max_value=6, value=4)
    image_size = st.select_slider("图片尺寸", options=["512x512", "768x768", "1024x1024"], value="512x512")

prompt_description = st.text_area(
    "画面描述",
    placeholder="例如：身披霓虹斗篷的城市守护者跃上高楼，与巨型全息广告牌并肩。",
    height=140,
)

if st.button("生成漫画卡片", type="primary"):
    with st.spinner("正在召唤灵感…"):
        try:
            cards = client.generate_comic_cards(
                style=selected_style,
                description=prompt_description,
                count=card_count,
                size=image_size,
            )
        except APIError as exc:
            st.error(f"生成失败：{exc}")
        else:
            st.session_state["generated_cards"] = cards

if "generated_cards" in st.session_state:
    st.subheader("创作成果")
    _card_grid(st.session_state["generated_cards"])
else:
    st.info("填写描述并点击上方按钮，即可生成多张风格化漫画卡片。")
