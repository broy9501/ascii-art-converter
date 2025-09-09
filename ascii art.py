# Import the OpenCV library for image processing
import cv2

# Read the image 'image.png' in grayscale mode
image = cv2.imread('image.png', cv2.IMREAD_GRAYSCALE)
# Print the image array (numpy array of pixel values)
print(image)

# Define a function to resize the input image
def resize_image():
    # Resize the image to 50x50 pixels using linear interpolation (default)
    small = cv2.resize(image, (50, 50))
    # Return the resized image
    return small

# Define a function to convert the resized image to ASCII art
def pixel_to_ascii(small=resize_image()):
    # Define a list of ASCII characters, ordered from darkest to lightest
    ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]
    # Create a list to store ASCII rows
    newImage = []
    # Iterate through each row of the resized image
    for row in small:
        # Convert pixel values to ASCII by mapping pixel intensity (0-255) to ASCII characters
        # Divide pixel value by 32 to scale 0-255 to 0-10 (for 11 ASCII characters)
        newRow = "".join(ASCII_CHARS[pixel // 32] for pixel in row)
        # Append the ASCII row to the list
        newImage.append(newRow)
    # Join all rows with newline characters to form the complete ASCII art
    return "\n".join(newImage)

# Convert the image to ASCII art by calling the function
ascii_image = pixel_to_ascii()
# Open a file named 'ascii_image.txt' in write mode
with open('ascii_image.txt', 'w') as f:
    # Write the ASCII art to the file
    f.write(ascii_image)