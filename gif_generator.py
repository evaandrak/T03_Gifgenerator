import imageio.v3 as iio

filenames = ['/home/eva/Pictures/Pogonias_cromis_-_SERC.jpg', '/home/eva/Pictures/ocean_water_underwater_126683_1920x1080.jpg']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('/home/eva/Pictures/mygif.gif',images, duration = 500, loop = 0)