import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


# =========================================
# Load Image
# =========================================

image = mpimg.imread(r"try\tasks\sample.jpg")

print("\n===== IMAGE INFORMATION =====")
print("Image Size :", image.shape)
print("Image Type :", image.dtype)


# =========================================
# Convert RGB Image to Grayscale
# =========================================

gray_scale = np.average(image, axis=2)


# =========================================
# Brightness Adjustments
# =========================================

increase_light = np.clip(image + 50, 0, 255)

decrease_light = np.clip(image - 50, 0, 255)


# =========================================
# Flip Operations
# =========================================

horizontal_mirror = np.fliplr(image)

vertical_mirror = np.flipud(image)


# =========================================
# Crop Specific Region
# =========================================

cropped_part = image[100:350, 120:420]


# =========================================
# Basic Blur Filter
# =========================================

smooth_image = image.copy()

for i in range(1, image.shape[0] - 1):
    for j in range(1, image.shape[1] - 1):

        smooth_image[i, j] = np.mean(
            image[i-1:i+2, j-1:j+2],
            axis=(0, 1)
        )


# =========================================
# Display All Processed Images
# =========================================

figure, axes = plt.subplots(
    2,
    4,
    figsize=(17, 9)
)


# Original Image
axes[0, 0].imshow(image)
axes[0, 0].set_title("Original Image")
axes[0, 0].axis("off")


# Grayscale
axes[0, 1].imshow(gray_scale, cmap="gray")
axes[0, 1].set_title("GrayScale")
axes[0, 1].axis("off")


# Bright Image
axes[0, 2].imshow(increase_light.astype(np.uint8))
axes[0, 2].set_title("Brightness Increased")
axes[0, 2].axis("off")


# Dark Image
axes[0, 3].imshow(decrease_light.astype(np.uint8))
axes[0, 3].set_title("Brightness Reduced")
axes[0, 3].axis("off")


# Horizontal Flip
axes[1, 0].imshow(horizontal_mirror)
axes[1, 0].set_title("Horizontal Mirror")
axes[1, 0].axis("off")


# Vertical Flip
axes[1, 1].imshow(vertical_mirror)
axes[1, 1].set_title("Vertical Mirror")
axes[1, 1].axis("off")


# Cropped Image
axes[1, 2].imshow(cropped_part)
axes[1, 2].set_title("Cropped Section")
axes[1, 2].axis("off")


# Blur Image
axes[1, 3].imshow(smooth_image.astype(np.uint8))
axes[1, 3].set_title("Blurred Image")
axes[1, 3].axis("off")


# =========================================
# Final Layout
# =========================================

plt.tight_layout()

print("\nAll image operations completed successfully 🚀")

plt.show()