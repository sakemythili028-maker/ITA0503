import cv2
import numpy as np

w = int(input("Enter width: "))
h = int(input("Enter height: "))

img = np.ones((h,w,3), dtype=np.uint8)*255

a, b = w//10, h//10

cv2.rectangle(img,(0,0),(a,b),(0,0,255),-1)
cv2.rectangle(img,(w-a,0),(w-1,b),(0,255,0),-1)
cv2.rectangle(img,(0,h-b),(a,h-1),(255,0,0),-1)
cv2.rectangle(img,(w-a,h-b),(w-1,h-1),(0,255,255),-1)

cv2.imshow("Rectangles",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
