import cv2
import argparse
import numpy as np
import matplotlib.pyplot as plt

class ImageProcessor():

    def __init__(self, img_path):
        self.img_path = img_path
        self.img = None

    def read_img(self, color_scale=-1):
        self.img = cv2.imread(self.img_path, color_scale)
        if self.img is None:
            raise FileNotFoundError(f"No File Found in {self.img_path}")
        
        if len(self.img.shape) < 3:
            self.img_rgb = cv2.cvtColor(self.img, cv2.COLOR_GRAY2RGB)
        else:
            self.img_rgb = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
        return self.img_rgb

    def sharpen_img(self, filter, ddepth=-1):
        if self.img_rgb is None:
            print("No File is loaded. Call read_img() first")
            return 
        return cv2.filter2D(self.img_rgb, ddepth=ddepth, kernel=filter)
    
    def show_img(self, imageList, titleList, figsize=(15, 8)):
        figure = plt.figure(figsize=figsize)
        count = len(imageList)

        for i in range(count):
            figure.add_subplot(1, count, i + 1)
            plt.imshow(imageList[i])
            plt.title(titleList[i])
            plt.axis('off')
        plt.show();


if __name__ == '__main__':

    AVAILABLE_KERNELS = {
        "sharpen": np.array([[0, -1, 0],[-1, 5, -1],[0, -1, 0]]),
        "edge1": np.array([[0, -1, 0],[-1, 4, -1],[0, -1, 0]]),
        "edge2": np.array([[-1, -1, -1],[-1, 8, -1],[-1, -1, -1]]),
        "identity": np.array([[0, 0, 0],[0, 1, 0],[0, 0, 0]])
    }

    parser = argparse.ArgumentParser(description="OOP Based Approach for Processing Image")
    parser.add_argument("-i", "--input", required=True, help="Path For Sharpening Image")
    parser.add_argument("-c", "--color", help="Color Scale in Reading Image. Default -1 (equals to input image's color)", type=int)
    parser.add_argument("-f", "--filter", help="Filters for shapening (sharpen, edge1, edge2, identity)", default=['identity'], nargs="+")
    parser.add_argument("-d", "--depth", help="Depth of bits of output image after sharpening image. Default -1 (equals to input image's depth)")
    parser.add_argument("-s", "--size", help="Figure Size for displaying image", nargs=2, default=[15, 8])

    args = parser.parse_args()

    try:
        processor = ImageProcessor(img_path=args.input)
        processor.read_img(color_scale=args.color)
        images_to_show = []
        titles_to_show = []

        for f_name in args.filter:
            if f_name in AVAILABLE_KERNELS:
                kernel = AVAILABLE_KERNELS[f_name]
                result = processor.sharpen_img(filter= kernel, ddepth=args.depth)
                images_to_show.append(result)
                titles_to_show.append(f_name.capitalize())
            else:
                print(f"Warning: Filter '{f_name}' not recognized. Skipping.")

        processor.show_img(imageList=images_to_show, titleList=titles_to_show, figsize=tuple(args.size))

    except FileNotFoundError as e:
        print(e)