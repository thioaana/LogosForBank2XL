# You want to split the Top-left and Bottom-left logos from the generated image for Bank2XL. Here is how you can do it using Python with PIL (Python Imaging Library):

from PIL import Image

# Open the original image
img = Image.open('ChatGPT Image Dec 29, 2025, 10_59_37 AM.png')

# The original image has 4 logos in a 2x2 grid.
# You need to crop Top-left (full logo on light) and Bottom-left (full logo on dark).

# Get image dimensions
width, height = img.size

# Assuming roughly equal quadrants
half_width = width // 2
half_height = height // 2

# Top-left crop (light background, full logo)
top_left = img.crop((0, 0, half_width, half_height))
top_left.save('Bank2XL_top_left.png')

# Bottom-left crop (dark background, full logo)
bottom_left = img.crop((0, half_height, half_width, height))
bottom_left.save('Bank2XL_bottom_left.png')

print('Top-left and Bottom-left logos saved separately.')


# This will produce **two separate PNG files** ready to use.
