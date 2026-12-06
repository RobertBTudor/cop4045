import numpy as np
from image_blur import image_load, image_save, img_blur, fmt_save_filename


def img_miniature(img: np.ndarray, slices: int = 12, focus: int = 6, step: int = 2) -> np.ndarray:
    """Return a new image with the miniature effect: one sharp slice, more blur the farther a slice is from it

    Parameters: img - the image from image_load; slices - number of equal horizontal slices;
                focus - index of the sharp slice, 0 is the top; step - how fast the blur grid grows
    Precondition: img has shape (height, width, 3) and dtype np.uint8, 0 <= focus < slices, step >= 1,
                some slice is at least 2 slices away from focus so there are 3 or more blur levels
    Postcondition: returns an image with the same shape as img, img is not changed
    """
    h = img.shape[0]
    result = img.copy()
    for k in range(slices):
        distance = abs(k - focus)
        if distance > 0:
            # the grid is size x size, e.g. 5x5, 9x9, 13x13 ... with step 2
            size = 2 * step * distance + 1
            top = k * h // slices
            bottom = (k + 1) * h // slices
            # blur the whole image and keep only this slice, so there are no dark lines between slices
            result[top:bottom] = img_blur(img, np.ones((size, size)))[top:bottom]
    return result


def main() -> None:
    """Load the photo, apply the miniature effect and save it to a new file"""
    filename = 'florida-keys-800-480.jpg'
    img = image_load(filename)
    miniature = img_miniature(img)
    new_filename = fmt_save_filename(filename, 'miniature')
    image_save(new_filename, miniature)
    print('Saved the miniature effect to', new_filename)


if __name__ == '__main__':
    main()
