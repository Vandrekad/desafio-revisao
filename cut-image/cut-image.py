import cv2

img = cv2.imread("../brazilian_dodge.jpg")

# Selecionar região (y1:y2, x1:x2)
roi = img[60:300, 150:300]

cv2.imshow("Original", img)
cv2.imshow("Recorte", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()