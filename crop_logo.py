from PIL import Image

im1 = Image.open('assets/images/43a7815dafcd18def78fe87171e12e93024c8752.png')
print("im1 size:", im1.size)
im2 = Image.open('assets/images/3d3a574f406f5766313ace9002348fbd71b987fa.png')
print("im2 size:", im2.size)

# Let's crop the actual visible logo area from the 1080x1080 canvas if it's on a canvas
# Figma imageTransform: [0.5824, 0, 0.2037], [0, 0.2583, 0.3574]
# This means:
# x_start = 0.2037 * 1080 = 220
# width = 0.5824 * 1080 = 629
# y_start = 0.3574 * 1080 = 386
# height = 0.2583 * 1080 = 279
box = (int(0.2037 * im1.width), int(0.3574 * im1.height), int((0.2037 + 0.5824) * im1.width), int((0.3574 + 0.2583) * im1.height))
print("Crop box:", box)
cropped = im1.crop(box)
cropped.save('assets/logo-cropped.png')
print("Saved assets/logo-cropped.png:", cropped.size)
