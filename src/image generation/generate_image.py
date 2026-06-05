import cv2
import albumentations as A

image = cv2.imread(r"Data\faces\Shri Kishan\shrikishan.jpg")

transform = A.Compose([
    A.Rotate(limit=20, p=0.5),
    A.RandomBrightnessContrast(p=0.5),
    A.GaussNoise(p=0.3),
    A.HorizontalFlip(p=0.5),
    A.RandomScale(scale_limit=0.1, p=0.5)
])

for i in range(10):
    augmented = transform(image=image)
    success = cv2.imwrite(
    f"augmented/sk_{i}.jpg",
    augmented["image"]
)

print("Saved:", success)