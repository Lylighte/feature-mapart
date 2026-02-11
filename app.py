# app.py
# Gemini 3 Pro Preview
import streamlit as st
from PIL import Image
import mcschematic
import io

# 导入自定义模块
from styles import STYLES
import generator

# ================= 页面设置 =================
st.set_page_config(page_title="Minecraft 特性地图画", page_icon="🎨", layout="wide")

st.markdown(
    """
    <style>
    [data-testid="stDeployButton"] {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Minecraft 特性地图画")
st.markdown("利用已知特性（**绯红木/诡异木**及其去皮变种的的视觉颜色和[地图基色](https://zh.minecraft.wiki/w/%E5%9C%B0%E5%9B%BE%E5%AD%98%E5%82%A8%E6%A0%BC%E5%BC%8F#%E5%9C%B0%E5%9B%BE%E5%9F%BA%E8%89%B2)）可以创建特性地图画。")
st.markdown("上传两张图片，生成一个 `.schem` 文件。建议自备128x128等尺寸的黑白像素画。")

# ================= 侧边栏: 设置 =================
with st.sidebar:
    st.header("参数设置")
    
    # 1. 从 styles.py 读取风格列表
    style_names = list(STYLES.keys())
    selected_style_name = st.selectbox("选择方块风格", style_names)
    
    # 2. 其他参数
    map_size = st.number_input("画作尺寸 (宽高)", value=128, step=128, help="通常是128的倍数。非1:1尺寸将**拉伸**至1:1")
    use_dither = st.checkbox("启用抖动", value=False, help="通过控制点密度实现不同灰度表现")

# ================= 主区域: 上传 =================
col1, col2 = st.columns(2)

with col1:
    st.subheader("地图显示的图")
    st.caption("在地图物品上看到的画面 (亮色/暗色)")
    map_file = st.file_uploader("传入图片 1", type=["png", "jpg", "jpeg"])

with col2:
    st.subheader("玩家看到的图")
    st.caption("站在方块上低头看到的画面 (去皮/带皮)")
    vis_file = st.file_uploader("传入图片 2", type=["png", "jpg", "jpeg"])

# ================= 逻辑处理 =================
if map_file and vis_file:
    st.divider()
    
    # 1. 打开图片
    img_a = Image.open(map_file)
    img_b = Image.open(vis_file)
    
    # 2. 调用 generator 处理图片
    processed_a = generator.process_image(img_a, (map_size, map_size), use_dither)
    processed_b = generator.process_image(img_b, (map_size, map_size), use_dither)
    
    # 3. 显示预览
    st.subheader("3. 二值化预览")
    p_col1, p_col2 = st.columns(2)
    p_col1.image(processed_a, caption="地图层处理结果", use_container_width=True)
    p_col2.image(processed_b, caption="视觉层处理结果", use_container_width=True)
    
    st.divider()
    
    # 4. 生成按钮
    if st.button("生成 Schematic 文件", type="primary"):
        with st.spinner("正在构建方块数据..."):
            # 获取当前选择的风格字典
            current_style_mapping = STYLES[selected_style_name]
            
            # 调用 generator 生成对象
            schem = generator.generate_schematic(processed_a, processed_b, current_style_mapping)
            
            # 保存到内存缓冲区 (BytesIO) 以便下载，不产生垃圾文件
            # mcschematic 的 save 方法通常写入磁盘，我们这里先写临时文件再读取
            temp_filename = "temp_output"
            schem.save(".", temp_filename, mcschematic.Version.JE_1_20_1)
            
            with open(f"{temp_filename}.schem", "rb") as f:
                file_bytes = f.read()
            
            st.success("生成成功！")
            
            # 下载按钮
            st.download_button(
                label="点击下载 .schem 文件",
                data=file_bytes,
                file_name="dual_pixel_art.schem",
                mime="application/octet-stream"
            )
            
            st.info("将文件放入 schematics 文件夹，使用 WorldEdit / Litematica 等模组处理。")


def render_footer() -> None:
    st.divider()
    left, right = st.columns([3, 1])
    with left:
        st.caption("程序由Gemini强力构建。")
    with right:
        st.caption("© 2026 Lylighte. [GitHub](https://github.com/Lylighte/feature-mapart/)")


render_footer()