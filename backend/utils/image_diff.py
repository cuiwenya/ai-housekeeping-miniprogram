import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim

class ImageComparator:
    @staticmethod
    def compare_ssim(img_old_bytes, img_new_bytes):
        """计算两幅图像的SSIM，返回0-1之间的值，1表示完全相同"""
        # 将bytes转为OpenCV图像
        nparr_old = np.frombuffer(img_old_bytes, np.uint8)
        nparr_new = np.frombuffer(img_new_bytes, np.uint8)
        img_old = cv2.imdecode(nparr_old, cv2.IMREAD_COLOR)
        img_new = cv2.imdecode(nparr_new, cv2.IMREAD_COLOR)
        if img_old is None or img_new is None:
            return 0.5
        gray_old = cv2.cvtColor(img_old, cv2.COLOR_BGR2GRAY)
        gray_new = cv2.cvtColor(img_new, cv2.COLOR_BGR2GRAY)
        score, _ = ssim(gray_old, gray_new, full=True)
        return score