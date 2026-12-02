import sys
import numpy as np
import cv2
from PIL import Image, ImageFilter, ImageEnhance

SRC = r"C:\Users\27096\.dsh\attachments\v1\objects\e1\e114354b94a0c6c7228ca396a73bc88ffb1c456e3f18e63b7bf02d9665f0a9a0"
OUT = r"C:\deep seek\photo_tool\out"

img = cv2.imread(SRC)
h, w = img.shape[:2]
print("size", w, h)

# 1) GrabCut：矩形内当作人像，矩形外当作背景
mask = np.zeros((h, w), np.uint8)
rect = (int(w * 0.04), int(h * 0.03), int(w * 0.92), int(h * 0.95))
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(img, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)

# 2) 用"确定前景/背景"做一次精修：顶部与四角强制为背景，脸中央强制为前景
refine = mask.copy()
refine[: int(h * 0.06), :] = cv2.GC_BGD
refine[int(h * 0.94) :, :] = cv2.GC_BGD
refine[:, : int(w * 0.02)] = cv2.GC_BGD
refine[:, int(w * 0.98) :] = cv2.GC_BGD
cv2.grabCut(img, refine, None, bgd, fgd, 3, cv2.GC_INIT_WITH_MASK)

alpha = np.where((refine == cv2.GC_FGD) | (refine == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
alpha = cv2.medianBlur(alpha, 5)
alpha_img = Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(2.0))

# 3) 合成到纯白底
src = Image.open(SRC).convert("RGB")
white = Image.new("RGB", src.size, (255, 255, 255))
cut = Image.composite(src, white, alpha_img)

cut.save(OUT + "_cut.png")
print("cut saved")
