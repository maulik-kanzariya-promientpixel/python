import os
import sys
from PIL import Image,ImageEnhance

_,source_dir,dest_dir,*others = sys.argv

brightness= float(others[0]) if len(others) > 1 else 1
contrast= float(others[1]) if len(others) > 2 else 1
sharpness= float(others[2]) if len(others) > 3 else 1

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

def extra_enhance(img):
     enhancer = ImageEnhance.Brightness(img)
     img = enhancer.enhance(brightness)
     enhancer = ImageEnhance.Contrast(img)
     img = enhancer.enhance(contrast) 
     enhancer = ImageEnhance.Sharpness(img)
     img = enhancer.enhance(sharpness) 
     return img

for image in os.listdir(source_dir):
    clear_name = os.path.splitext(image)
    if(clear_name[1] != ".jpg" or not clear_name[1] != ".jpeg"):
        print("invalid file : ",image)
        continue
    img = Image.open(f"{source_dir}/{image}")
    enhanced_img = extra_enhance(img)
    enhanced_img.save(f"{dest_dir}/{clear_name[0]}.png","png")
    print(f"Saved : {clear_name[0]}.png")