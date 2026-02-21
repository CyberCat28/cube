import cv2
import numpy as np

image = 'dice/3_1.jpg'
image_name = image.split('/')[-1]
    
orig_image = cv2.imread(image)
edit_image = cv2.imread(image)
    
gray_image = cv2.cvtColor(edit_image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray_image, (7, 7), 0)
edges = cv2.Canny(blur, 40, 250)
    
contours, hierarchy = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
if edit_image is None:
    print("Ошибка: изображение не загружено")
else:
    print(f"Файл: {image_name} -> Предполагаемое значение:")

cv2.drawContours(edit_image, contours, -1, (0, 255, 0), 2)
cv2.imshow('orig_images', orig_image), cv2.imshow('edit_images', edit_image)
cv2.waitKey(0)
cv2.destroyAllWindows()