import cv2
import argparse

class ReadWriteImage():
    def __init__(self, img_path):
        self.img_path = img_path
        self.image = None

    def read_img(self, color_scale=-1):
        self.image = cv2.imread(self.img_path, color_scale)
        if self.image is None:
            raise FileNotFoundError(f"There is no image in {self.img_path}")
        return self.image

    def show_img(self, label=None):
        if self.image is None:
            print("No image is loaded.Call read_img() first")
            return
        cv2.imshow(label, self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    def write_img(self, output=None):
        if self.image is None:
            print("No image is loaded.Call read_img() first")
            return
        success = cv2.imwrite(output, self.image)
        return "Successed" if success else "Failed"
       
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="OOP Based Approach For Read, Write, Show Image")
    parser.add_argument("-i", "--input", type=str, required=True, help="Path to input image file")
    parser.add_argument("-c", "--color", type=int, help="Color scale mode: 1 (Color), 0 (Grayscale), -1 (Unchanged/Alpha). Default is -1.", default=-1)
    parser.add_argument("-l", "--label", type=str, required=True, help="Label for showing image", default="default")
    parser.add_argument("-o", "--output", type=str, required=True, help="Path and Name for output File")
    args = parser.parse_args()

    try:
        handler = ReadWriteImage(img_path=args.input)
        handler.read_img(color_scale=args.color)
        handler.show_img(label=args.label)
        handler.write_img(output=args.output)
    except FileNotFoundError as e:
        print(e)

