# styles.py
# Gemini 3 Pro Preview

"""
方块风格配置文件
Key 的格式为元组: (地图色是否为亮/白, 视觉纹理是否为亮/白)
- True  = 亮色 / 白色
- False = 暗色 / 黑色
"""

STYLES = {
    # 风格 1: 诡异菌 (青色地图 / 深浅纹理)
    # 适合场景: 隐藏密室入口，或者单纯的艺术画
    "青色（诡异菌）": {
        (True, False):  "minecraft:warped_stem[axis=x]",           # 地图亮(青)，视觉暗(带皮)
        (True, True):   "minecraft:stripped_warped_stem[axis=x]",  # 地图亮(青)，视觉亮(去皮)
        (False, False): "minecraft:warped_hyphae[axis=x]",         # 地图暗(紫)，视觉暗(带皮)
        (False, True):  "minecraft:stripped_warped_hyphae[axis=x]" # 地图暗(紫)，视觉亮(去皮)
    },
    "红色（绯红菌）": {
        (True, False):  "minecraft:crimson_stem[axis=x]",           # 地图亮(青)，视觉暗(带皮)
        (True, True):   "minecraft:stripped_crimson_stem[axis=x]",  # 地图亮(青)，视觉亮(去皮)
        (False, False): "minecraft:crimson_hyphae[axis=x]",         # 地图暗(紫)，视觉暗(带皮)
        (False, True):  "minecraft:stripped_crimson_hyphae[axis=x]" # 地图暗(紫)，视觉亮(去皮)
    }
    
}