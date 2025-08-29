import cv2
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread('example.jpeg')

# Check if the image was loaded properly
if image is None:
    print("Error: Image not found. Make sure 'example.jpg' exists in the same folder.")
    exit()

# Convert BGR to RGB for correct color display in matplotlib
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Display RGB image
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.axis('off')
plt.show()

# Convert to Grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Display Grayscale image
plt.imshow(gray_image, cmap='gray')
plt.title("Grayscale Image")
plt.axis('off')
plt.show()

# Crop region: rows 100 to 300 and columns 200 to 400
cropped_image = image[100:300, 200:400]

# Convert cropped BGR image to RGB for display
cropped_rgb = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB)

# Display cropped region
plt.imshow(cropped_rgb)
plt.title("Cropped Region")
plt.axis('off')
plt.show()