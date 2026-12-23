#扩展训练
#安装Pillow
from PIL import Image
# 生成一张 200x100 的红色图片
img = Image.new('RGB', (200, 100), 'red')
img.save('red.png')
print('saved')
# 再读回来看看尺寸
img2 = Image.open('red.png')
print(img2.size, img2.format)
import sys
print(sys.path)