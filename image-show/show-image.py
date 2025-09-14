import cv2

img = cv2.imread('../brazilian_dodge.jpg')
cv2.imshow('Doginho', img)
cv2.waitKey(0)
cv2.destroyAllWindows()