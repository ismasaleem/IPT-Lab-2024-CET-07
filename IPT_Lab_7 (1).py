# %% [markdown]
IPT LAB 7
Linear Filter

# %% [markdown]
Task 1: Run all the steps and look at the three images.

# %% [markdown]
Step 1: Upload and show the original image.

# %%
import cv2
import numpy as np
import matplotlib.pyplot as plt
from google.colab import files

uploaded = files.upload()
image_path = next(iter(uploaded))

img = cv2.imread(image_path)

if img is None:
    raise ValueError("Image could not be loaded. Please upload a valid image file.")

img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

plt.imshow(img, cmap='gray')
plt.title('Original Image')
plt.axis('off')
plt.show()

# %% [markdown]
Step 2: Add some noise to the image.

# %%
noisy = np.clip(
    img.astype(float) + np.random.normal(0, 25, img.shape),
    0, 255
).astype(np.uint8)

plt.imshow(noisy, cmap='gray')
plt.title('Noisy Image')
plt.axis('off')
plt.show()

# %% [markdown]
Step 3: Apply the linear filter.

# %%
filtered = cv2.blur(noisy, (5, 5))

plt.imshow(filtered, cmap='gray')
plt.title('After Linear Filter')
plt.axis('off')
plt.show()

# %% [markdown]
Step 4: Show all three images side by side.

# %%
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(noisy, cmap='gray')
plt.title('Noisy')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(filtered, cmap='gray')
plt.title('Filtered')
plt.axis('off')

plt.show()

# %% [markdown]
Task 2: In Step 3, change (5, 5) to (3, 3), then (11, 11). What happens to the picture as the number gets bigger?

# %%
filter_3 = cv2.blur(noisy, (3, 3))
filter_5 = cv2.blur(noisy, (5, 5))
filter_11 = cv2.blur(noisy, (11, 11))

plt.figure(figsize=(14, 5))

plt.subplot(1, 4, 1)
plt.imshow(noisy, cmap='gray')
plt.title('Noisy Image')
plt.axis('off')

plt.subplot(1, 4, 2)
plt.imshow(filter_3, cmap='gray')
plt.title('3x3 Filter')
plt.axis('off')

plt.subplot(1, 4, 3)
plt.imshow(filter_5, cmap='gray')
plt.title('5x5 Filter')
plt.axis('off')

plt.subplot(1, 4, 4)
plt.imshow(filter_11, cmap='gray')
plt.title('11x11 Filter')
plt.axis('off')

plt.show()

# %% [markdown]
Task 3: Write 2 lines about what you saw.

The noisy image looks grainy, but the filtered image looks smoother.

As the filter size increases, the image becomes smoother but also more blurry.
