import cv2
import numpy as np
import matplotlib.pyplot as plt

# load img
image = cv2.cvtColor(cv2.imread('./sample/sample2.png'), cv2.COLOR_BGR2RGB)

# sharpening func
def cv_sharpen(target):    
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    return (cv2.filter2D(target, -1, kernel), "Sharpen")

# horizontal edge detection
def cv_sobel_x(target):    
    kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    return (cv2.filter2D(target, -1, kernel), "Sx")

# vertical edge detection
def cv_sobel_y(target):    
    kernel = np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1]])
    return (cv2.filter2D(target, -1, kernel), "Sy")

# basic box blur
def cv_box_blur(target):    
    kernel = np.array([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) * ( 1/9 )
    return (cv2.filter2D(target, -1, kernel), "BoxB")


# gaussian blur
def cv_gaussian_blur(target):    
    kernel = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]]) * ( 1/16 )
    return (cv2.filter2D(target, -1, kernel), "GaussianB")

# apply a given filter to the image
def apply_filter(filter_key):
    processed = None
    target_image = filters[-1][0]

    if filter_key == "sharpen":
        processed = cv_sharpen(target_image)
    elif filter_key == "sobel_x":
        processed = cv_sobel_x(target_image)
    elif filter_key == "sobel_y":
        processed = cv_sobel_y(target_image)
    elif filter_key == "box_b":
        processed = cv_box_blur(target_image)
    elif filter_key == "gaussian_b":
        processed = cv_gaussian_blur(target_image)

    if processed != None:
        filters.append(processed)

filters = [ (image, "Original") ]
# filter / apply convolution functions
apply_filter("sobel_y")

# render images
n = len(filters)
for i, fil in enumerate(filters):
    plt.subplot(1, n, i + 1)
    plt.imshow(fil[0])
    plt.title(fil[1])
    plt.axis('off')

plt.tight_layout()
plt.show()