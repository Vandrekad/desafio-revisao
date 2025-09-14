import cv2

img = cv2.imread("../brazilian_dodge.jpg")

small = cv2.resize(img, (0,0), fx=0.5, fy=0.5)
large = cv2.resize(img, (0,0), fx=2, fy=2)

cv2.imshow("Doginho", img)
cv2.imshow("Small Doginho", small)
cv2.imshow("Large Doginho", large)
cv2.waitKey(0)
cv2.destroyAllWindows()