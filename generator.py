# generator.py
# by Gemini 3 Pro Preview
from PIL import Image
import mcschematic

def process_image(image, size=(128, 128), dither=True):
    """
    调整图片大小并转换为二值图 (1-bit)
    :param dither: 是否开启抖动。True适合照片，False适合文字/线条。
    """
    # 使用 LANCZOS 滤镜进行高质量缩放
    img = image.resize(size, Image.Resampling.LANCZOS)
    
    if dither:
        # convert('1') 默认使用 Floyd-Steinberg 抖动算法
        return img.convert('1')
    else:
        # 转灰度 -> 强制阈值 -> 转二值 (无抖动)
        # 128 是中间值，大于变白，小于变黑
        return img.convert('L').point(lambda x: 255 if x > 128 else 0, mode='1')

def generate_schematic(map_img, vis_img, block_mapping):
    """
    根据两张二值图和映射表生成 Schematic 对象
    """
    schem = mcschematic.MCSchematic()
    width, height = map_img.size
    
    # 获取像素访问对象
    pixels_map = map_img.load()
    pixels_vis = vis_img.load()
    
    for x in range(width):
        for y in range(height):
            # 获取像素状态
            # PIL '1' 模式下: 0=黑, 255=白 (有些版本可能是1)
            # 统一转为布尔值: True=亮/白, False=暗/黑
            is_map_white = pixels_map[x, y] > 0
            is_vis_white = pixels_vis[x, y] > 0
            
            # 从风格字典中查找方块
            # key 是 (地图状态, 视觉状态)
            block = block_mapping.get((is_map_white, is_vis_white))
            
            if block:
                # 设置方块
                # Minecraft 平板画是在 X, Z 平面上 (y=0)
                # 图片的 y 坐标对应 Minecraft 的 Z 轴
                schem.setBlock((x, 0, y), block)
                
    return schem