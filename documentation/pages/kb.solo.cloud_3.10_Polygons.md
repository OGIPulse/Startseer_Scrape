# ROGII | Help Resources

Source: https://kb.solo.cloud/3.10+Polygons

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [3. Data Import](/3.+Data+Import)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3.10 Polygons

# **Polygons Overview**

Data such as lease lines, seismic line locations and faulted areas can be imported as polygons into StarSteer. See [Section 2.17](/2.17+Polygons) for more information.

**Supported file types:** \*.shp, \*.shx, \*.txt, \*.xls, \*.xlsx

---

# **Importing Polygons**

## **Importing Shapefiles**

Shapefiles can be imported by either dragging and dropping the file over Polygons in the object tree or by right-clicking Polygons from the object tree, selecting import -> polygon, and then selecting the location of the desired shapefile. For a more detailed explanation of importing polygons please see the above description.

**In 2027.0** you can now bring in polygons and their attributes directly from the shape file. Import or drag and drop your shapefile into the project and select what CRS your project is in, if a conversion is necessary. Once the file has imported your shapefile will appear in the object tree with all attributes nested below

![image-20260928-191012.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453123/image-20260928-191012.png?version=1&modificationDate=1790622612583&cacheVersion=1&api=v2&width=226&height=212)

Importing polygon in previous versions  
  
Once a Shapefile has been imported the following steps outline the process of importing data from the shapefile.

1. **Shapefile Import:** Once the Shapefile has been imported a Shapefile Import window will appear. This window has a dropdown menu for both Label and Color.
2. **Label:**  Allows users to choose the label for the imported polygons. For example ObjectID
3. **Color:** Allows users to choose the color for the polygon to be based on. For example when importing contours, color by elevation.

![image-20260928-185355.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453123/image-20260928-185355.png?version=1&modificationDate=1790621635402&cacheVersion=1&api=v2&width=603&height=188)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453123/image2020-6-1_9-1-55.png?version=1&modificationDate=1591023717692&cacheVersion=1&api=v2&width=550&height=196)

## **Importing Excel Files**

Excel files can be imported in much the same way as Shapefiles. Excel files can be imported by either dragging and dropping the file over Polygons in the object tree or by right-clicking Polygons from the object tree, selecting import -> polygon, and then selecting the location of the desired excel file. For a more detailed explanation of importing polygons please see the above description.   
  
Once an Excel file has been imported the following steps outline the process of importing data from the Excel file.

1. **Import Polygon Window:** Once the Excel file has been imported an Import polygon window will appear. This window will contain dropdown menus for defining  Polygon ID, X, Y, and Z columns as well as labels and colors.
2. **Define Columns:** In order to begin the import process users must click on the first row containing the data to import. This will populate the drop-down menus for each column allowing users to define each column of data before importing.
3. **Import data:** Once all of the columns have been defined from the drop-down menus, the OK button in the bottom right-hand corner will be enabled and users will be able to import their polygon data.

This process works with either .xls, .xlsx or .csv excel files.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453123/image2020-4-27_15-5-44.png?version=1&modificationDate=1588021546279&cacheVersion=1&api=v2&width=500&height=340)

---

# Polygons as stripes

An area-only polygon becomes a colored band on the Cross Section, bounded where the trajectory crosses in and out

Polygon Z-values must be set to 0

![image-20260928-051456.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453123/image-20260928-051456.png?version=1&modificationDate=1790572498423&cacheVersion=1&api=v2&width=606&height=296)

---

# **Displaying Polygons**