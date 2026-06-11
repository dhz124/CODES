import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. 环境初始化
plt.rcParams['font.sans-serif'] = ['SimHei']  # 解决中文显示问题
plt.rcParams['axes.unicode_minus'] = False

def roberts_edge_detection(img_gray, threshold=55.0):
    """
    实现Roberts算子边缘检测
    参数:
        img_gray: 输入灰度图像（uint8类型）
        threshold: 边缘检测阈值
    返回:
        edge_img: 边缘检测结果图像（uint8类型，0为背景，255为边缘）
    """
    # 转换为双精度浮点型避免运算溢出
    img_double = np.float64(img_gray)
    h, w = img_double.shape
    
    # 初始化边缘图像（全黑）
    edge_img = np.zeros((h, w), dtype=np.uint8)
    
    # 遍历图像像素（避免边界越界）
    for i in range(h - 1):
        for j in range(w - 1):
            # 计算两个对角线方向的梯度
            gx = img_double[i+1, j+1] - img_double[i, j]
            gy = img_double[i+1, j] - img_double[i, j+1]
            # 计算梯度幅值
            grad = np.abs(gx) + np.abs(gy)
            # 阈值化处理
            if grad > threshold:
                edge_img[i, j] = 255  # 边缘点设为白色
    
    return edge_img

# 2. 配置测试图像路径（请将此处替换为你的3张图片实际路径）
image_paths = [
    'Lenna_(test_image).png',  # 第一张：彩色原图
    'lenna_light_dark.png',   # 第二张：黑白原图1
    'lenna_light_histo.png'    # 第三张：黑白原图2
]

# 3. 统一设置边缘检测阈值
threshold = 55.0

# 4. 创建3行3列的显示画布
plt.figure(figsize=(15, 15))

# 5. 批量处理并显示所有图像
for idx, img_path in enumerate(image_paths):
    # 读取图像
    img = cv2.imread(img_path)
    if img is None:
        print(f"警告：无法读取图像 {img_path}")
        continue
    
    # 转换为RGB格式用于Matplotlib显示
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    # 转换为灰度图像
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 执行Roberts边缘检测
    edge_img = roberts_edge_detection(img_gray, threshold)
    
    # 显示原图像
    plt.subplot(3, 3, idx*3 + 1)
    plt.imshow(img_rgb)
    plt.title(f'图像{idx+1} - 原图像')
    plt.axis('off')
    
    # 显示灰度图像
    plt.subplot(3, 3, idx*3 + 2)
    plt.imshow(img_gray, cmap='gray')
    plt.title(f'图像{idx+1} - 灰度图像')
    plt.axis('off')
    
    # 显示边缘检测结果
    plt.subplot(3, 3, idx*3 + 3)
    plt.imshow(edge_img, cmap='gray')
    plt.title(f'图像{idx+1} - Roberts边缘检测(阈值={threshold})')
    plt.axis('off')

# 6. 调整子图间距并显示
plt.tight_layout()
plt.show()