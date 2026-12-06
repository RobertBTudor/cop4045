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
