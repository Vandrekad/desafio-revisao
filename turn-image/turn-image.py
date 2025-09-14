import cv2
img = cv2.imread("../brazilian_dodge.jpg")

# Rotação 90 graus
rot180 = cv2.rotate(img, cv2.ROTATE_180)

# Rotação 45 graus em torno do centro
(h, w) = img.shape[:2]
centro = (w//2, h//2)
matriz = cv2.getRotationMatrix2D(centro, 60, 1.0)
rot60 = cv2.warpAffine(img, matriz, (w, h))
cv2.imshow("Original", img)
cv2.imshow("180 graus", rot180)
cv2.imshow("60 graus", rot60)
cv2.waitKey(0)
cv2.destroyAllWindows()