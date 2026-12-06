from collections.abc import Iterator
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def image_load(filename: str) -> np.ndarray:
    """Load an image file into an ndarray"""
    return plt.imread(filename)


def convert_bw(img: np.ndarray) -> np.ndarray:
    """Return the B/W (grayscale) version of img, each pixel is [a, a, a] where a is the average of r, g, b

    Parameters: img - the color image
    Precondition: img has shape (height, width, 3) and dtype np.uint8
    Postcondition: returns an array with the same shape and dtype, img is not changed
    """
    avg = np.uint8(np.mean(img, axis=2))
    # broadcasting copies the (height, width, 1) average into all 3 colors
    return np.zeros_like(img) + avg[:, :, np.newaxis]


def image_gen(filename: str, steps: int = 30) -> Iterator[np.ndarray]:
    """Generate image arrays that fade from color to B/W and back, forever

    Parameters: filename - the color image file; steps - number of frames for each direction
    Precondition: the file is a color image with shape (height, width, 3) and dtype np.uint8
    """
    img1 = image_load(filename)     # load the color image into an ndarray
    img2 = convert_bw(img1)         # and make its B/W version

    # go from img1 to img2 then back to img1. s varies from 0 to 1 and then back to 0:
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    # get a new image as a combination of img1 and img2
    while True:             # repeat all images in a loop
        for img in images:
            yield img


fig = plt.figure()
# create image plot and indicate this is animated. Start with an image.
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none', animated=True)

# only one image is needed, its B/W version is made by image_gen:
imggen = image_gen("florida-keys-800-480.jpg", steps=30)


# updatefig is called for each frame, each update interval:
def updatefig(*args) -> tuple:
    """Show the next image from imggen, called by FuncAnimation for each frame"""
    global imggen
    img_array = next(imggen)     # get next image animation frame
    im.set_array(img_array)       # set it. FuncAnimation will display it
    return (im,)


# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
plt.title("Color to B/W transformation")
plt.show()
