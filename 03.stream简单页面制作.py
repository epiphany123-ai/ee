import streamlit as st
from PIL import Image
import os

st.set_page_config(
    page_title="王者荣耀打野英雄-曜-皮肤介绍及展示",
    page_icon="💣",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# 缓存图片加载
@st.cache_data
def load_compressed_image(path, max_width=600):
    """加载并压缩图片"""
    if os.path.exists(path):
        img = Image.open(path)
        # 计算等比缩小后的尺寸
        ratio = max_width / img.width
        new_size = (max_width, int(img.height * ratio))
        img = img.resize(new_size, Image.Resampling.LANCZOS)
        return img
    return None


# Logo和标题
st.logo("resources/Snipaste_2026-05-24_14-05-40.png", size="large")
st.title("王者荣耀打野英雄-曜-皮肤")
st.header("四款皮肤")
st.subheader("【山海·苍雷引】,【李逍遥】,【云鹰飞将】,【器灵·螭龙剑】")

# 使用选项卡分页，一次只加载一个皮肤（最优化）
tab1, tab2, tab3, tab4 = st.tabs(["⚡ 山海·苍雷引", "🍶 李逍遥", "🦅 云鹰飞将", "🐉 器灵·螭龙剑"])

# ==================== 皮肤1：山海·苍雷引 ====================
with tab1:
    st.subheader("一、山海·苍雷引")

    st.subheader("皮肤海报")
    col1, col2 = st.columns(2)
    with col1:
        img = load_compressed_image("./resources/Snipaste_2026-05-24_14-07-55.png")
        if img:
            st.image(img, use_container_width=True)
    with col2:
        img = load_compressed_image("./resources/Snipaste_2026-05-24_14-08-25.png")
        if img:
            st.image(img, use_container_width=True)

    st.subheader("视频展示")
    if st.button("🎬 播放苍雷引视频", key="btn_video1"):
        st.video("./resources/37653a7dd1d6651406e987e8f1cd1445.mp4")

    p1 = {
        "项目": ["上线时间", "皮肤品质", "获取方式", "设计主题"],
        "具体内容": ["2023年春节", "传说限定（兔年限定·山海有灵系列）", "限时出售", '以《山海经》神兽"驺吾"为灵感']
    }
    st.table(p1)

    st.write("**设计亮点：**")
    st.write("· 灵兽相伴：以《山海经》中'驺吾'（大若虎，日行千里）为原型，灵兽名为'追电'，自曜出生时便陪伴左右")
    st.write("· 配色风格：以象征闪电的紫色为主，点缀耀眼的白和亮橘色，表现雷电的迅捷与勇猛")
    st.write("· 身份设定：他是善制兵甲的九黎族少族长，金属右臂作为与苍雷的媒介")
    st.write("· 技能特效：以雷电之力为核心，呈现雷鸣电闪的视觉氛围")

# ==================== 皮肤2：李逍遥 ====================
with tab2:
    st.subheader("二、李逍遥")

    st.subheader("皮肤海报")
    col1, col2 = st.columns(2)
    with col1:
        img = load_compressed_image("./resources/微信图片_20260524095545_531_1.jpg")
        if img:
            st.image(img, use_container_width=True)
    with col2:
        img = load_compressed_image("./resources/微信图片_20260524141700_536_1.jpg")
        if img:
            st.image(img, use_container_width=True)

    st.subheader("视频展示")
    if st.button("🎬 播放李逍遥视频", key="btn_video2"):
        st.video("./resources/1ed25cf3d80f1765e235f2eac8fb030e.mp4")

    p2 = {
        "项目": ["上线时间", "皮肤品质", "获取方式", "设计主题"],
        "具体内容": ["2021年6月3日", "传说限定", "限时出售(首周1430点券，原价1788点券)，已多次通过抽奖形式返场",
                     '《仙剑奇侠传》98柔情版正版联动']
    }
    st.table(p2)

    st.write("**设计亮点：**")
    st.write("· 形象还原：完美还原李逍遥经典造型，武器选用七星剑，与曜召唤星辰的力量设定契合")
    st.write("· 情怀配音：特邀《仙剑》原配音姜广涛录制经典台词")
    st.write("· 技能特效：强化普攻召唤'天剑'，强化三技能复刻终极招式'酒神咒'，二技能强化有'剑神'虚影现身")
    st.write("· 回城特效：重现余杭镇被婶婶用平底锅敲醒的经典场景")

# ==================== 皮肤3：云鹰飞将 ====================
with tab3:
    st.subheader("三、云鹰飞将")

    st.subheader("皮肤海报")
    col1, col2 = st.columns(2)
    with col1:
        img = load_compressed_image("./resources/Snipaste_2026-05-24_14-11-52.png")
        if img:
            st.image(img, use_container_width=True)
    with col2:
        img = load_compressed_image("./resources/微信图片_20260524141702_537_1.jpg")
        if img:
            st.image(img, use_container_width=True)

    st.subheader("视频展示")
    if st.button("🎬 播放云鹰飞将视频", key="btn_video3"):
        st.video("./resources/f30dd4a59dc2fc2ed3d3c2a2927f5a18.mp4")

    p3 = {
        "项目": ["上线时间", "皮肤品质", "获取方式", "设计主题"],
        "具体内容": ["2020年8月8日", "传说（FMVP系列）", '商城直售（1688点券，首周1350点券）',
                     "为职业选手彭云飞（ID：Fly）定制的FMVP皮肤"]
    }
    st.table(p3)

    st.write("**设计亮点：**")
    st.write("· 选手致敬：皮肤名称'云鹰飞将'取自选手本名'彭云飞'中的'飞'字，后背绣有传统书法'飛'字")
    st.write("· 形象设计：红黑锦服搭配飞鹰纹饰，武器剑柄融入鹰翼造型，展现少年将领的英气")
    st.write("· 技能特效：强化普攻召唤展翅雄鹰，强化三技能地面出现烫金'飛'字")
    st.write("· 回城特效：选手Fly与曜共同捧起奖杯，被飞鹰带向高空")

# ==================== 皮肤4：器灵·螭龙剑 ====================
with tab4:
    st.subheader("四、器灵·螭龙剑")

    st.subheader("皮肤海报")
    col1, col2 = st.columns(2)
    with col1:
        img = load_compressed_image("./resources/微信图片_20260524142656_538_1.jpg")
        if img:
            st.image(img, use_container_width=True)
    with col2:
        img = load_compressed_image("./resources/微信图片_20260524141653_534_1.jpg")
        if img:
            st.image(img, use_container_width=True)

    st.subheader("视频展示")
    if st.button("🎬 播放螭龙剑视频", key="btn_video4"):
        st.video("./resources/56334146568c7ee463fa79489cf8352d.mp4")

    p4 = {
        "项目": ["上线时间", "皮肤品质", "获取方式", "设计主题"],
        "具体内容": ["2025年1月28日", "无双限定", "限时活动【无双祈愿】抽奖获取", '「未尽之器」系列——错金银螭龙剑']
    }
    st.table(p4)

    st.write("**设计亮点：**")
    st.write("· 器灵设定：曜是从螭龙剑中诞生的器灵，承载着与少年将军的深久羁绊")
    st.write(
        "· 双形态特效：非强化状态为青金色（表现错金银工艺），强化状态变为红金色（寓意烈火淬炼后真金本色），螭龙从虚影转为完整形态")
    st.write("· 形象设计：白发以金箔挑染，发尾拖曳金属熔炼液体（象征尚未完全铸造），披风以金丝勾勒螭龙形状")
    st.write("· 无双特性：拥有双海报（支持陀螺仪效果）、推进铭刻、出击表演、血条消散特效等专属特性")

# ==================== 底部对比表格 ====================
st.divider()
st.subheader("📊 皮肤对比总览")

comparison = {
    "皮肤": ["山海·苍雷引", "李逍遥", "云鹰飞将", "器灵·螭龙剑"],
    "手感": ["轻盈，特效丰富", "公认最优，最丝滑", "打击感强，厚重", "动作独特，顶配"],
    "代表元素": ["雷电，紫白配色", "酒神咒，天剑，剑神", "飞鹰，书法'飛'字", "螭龙，青红双形态"],
    "使用率": ["5%", "37%", "12%", "41%"]
}
st.table(comparison)