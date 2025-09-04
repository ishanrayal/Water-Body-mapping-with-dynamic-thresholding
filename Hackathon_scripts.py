from osgeo import gdal
import numpy as np
from matplotlib import pyplot as plt
from skimage import filters
from glob import glob

path = r"D:\Hackthon - Research-Problem\C-Research-Problem"

rasterfile = glob(path + "\\*.img",recursive=True)

for image in rasterfile:
    
    g = gdal.Open(image)

    nir = g.GetRasterBand(1).ReadAsArray().astype(np.float32)
    green = g.GetRasterBand(3).ReadAsArray().astype(np.float32)

    ndwi_a = (green - nir)/(green + nir)

    thres_ndwi_a = filters.threshold_triangle(ndwi_a)

    wb_ndwi_a = np.where(ndwi_a > thres_ndwi_a, 1, 0)
    
    drv = gdal.GetDriverByName("GTiff")
    
    file_name = image.split('\\')[-1][:-4] + "_wb"

    dst_ds = drv.Create(path + '\\' + file_name + ".tif",
                        g.RasterXSize ,
                        g.RasterYSize,
                        1,
                        gdal.GDT_Float32,
                        options = ["COMPRESS=LZW"])

    dst_ds.GetRasterBand(1).WriteArray(wb_ndwi_a.astype(np.float32))
    dst_ds.SetGeoTransform(g.GetGeoTransform())
    dst_ds.SetProjection(g.GetProjection())
    dst_ds = None

    plt.imshow(ndwi_a)

    plt.imshow(wb_ndwi_a)