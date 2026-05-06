import cv2
import argparse
import matplotlib.pyplot as plt

class ResizeImge():
    def __init__(self, img_path):
        self.img_path = img_path
        self.img = None

    def read_image(self, color_scale=-1):
        self.img = cv2.imread(self.img_path, color_scale)
        if self.img is None:
            raise FileNotFoundError(f"File can't be found at {self.img_path}")
        
        if len(self.img.shape) < 3:
            self.img_rgb = cv2.cvtColor(self.img, cv2.COLOR_GRAY2RGB)
        else:
            self.img_rgb = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
        self.img_rgb = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
        return self.img_rgb

    def resize_image(self, size:tuple, fx, fy, interpolation):
        return cv2.resize(src=self.img_rgb, dsize=size, fx=fx, fy=fy, interpolation=interpolation)
    
    def show_image(self, image_list, title_list, figsize=(12, 4)):
        figure = plt.figure(figsize=figsize)
        count = len(image_list)

        for i in range(count):
            figure.add_subplot(1, count, i+1)
            plt.imshow(image_list[i])
            plt.title(title_list[i])
            plt.axis("off")
        plt.show();

if __name__ == "__main__":

    AVAILIABLE_INTERS = {
        "area": cv2.INTER_AREA,
        "cubic": cv2.INTER_CUBIC,
        "linear": cv2.INTER_LINEAR
    }

    parser = argparse.ArgumentParser(description="OOP Based Approach for Resizing Image")
    parser.add_argument("-i", "--input", required=True, help="Path of Image Source")
    parser.add_argument("-c", "--color", help="Color for reading image. Default(-1)", type=int)
    parser.add_argument("-s", "--size", help="Shape for resizing image", default=None, nargs=2, type=int)
    parser.add_argument("-x", "--fx", help="Resizing image by x-axis", default=None, type=float)
    parser.add_argument("-y", "--fy", help="Resizing image by y-axis", default=None, type=float)
    parser.add_argument("-inter", "--interpolation", help="Resizing Image by Interpolation (area, cubic, linear)", nargs="*", choices=['area', 'cubic', 'linear'], default=['linear'])

    args = parser.parse_args()

    try:
        process = ResizeImge(img_path=args.input)
        process.read_image(color_scale=args.color)

        images_to_show = []
        titles_to_show = []

        for f_name in args.interpolation:
            if f_name in AVAILIABLE_INTERS:
                result = process.resize_image(size=tuple(args.size), fx=args.fx, fy=args.fy, interpolation=AVAILIABLE_INTERS[f_name])
                images_to_show.append(result)
                titles_to_show.append(f_name.capitalize())

        process.show_image(image_list=images_to_show, title_list=titles_to_show)
    except FileNotFoundError as e:
        print(e)