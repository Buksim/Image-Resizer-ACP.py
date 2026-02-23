import cv2

# -------------------------
# Load Image
# -------------------------

image_path = "download.jpg"  # Replace with your image path
image = cv2.imread(image_path)

if image is None:
    print(" Error: Could not load image.")
    exit()

# -------------------------
# Predefined Scales
# -------------------------

scales = {
    "half": 0.5,
    "three_quarter": 0.75,
    "one_half": 1.5
}

# Get original dimensions
height, width = image.shape[:2]

# -------------------------
# Resize, Display & Save
# -------------------------

for name, scale in scales.items():

    new_width = int(width * scale)
    new_height = int(height * scale)

    resized = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)

    # Display image
    window_name = f"Resized - {name}"
    cv2.imshow(window_name, resized)

    # Save image
    output_filename = f"output_{name}.jpg"
    cv2.imwrite(output_filename, resized)

    print(f" Saved: {output_filename}")

# Wait until key press
cv2.waitKey(0)
cv2.destroyAllWindows()