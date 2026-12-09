# ROGII | Help Resources

Source: https://kb.solo.cloud/2.17+Polygons

# **Polygons Overview**

Data such as lease lines and seismic line locations can be imported as polygons into StarSteer. For detailed instructions on importing a polygon, refer to [Section 3.10](/3.10+Polygons). 

**Display options:** The polygons can be displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow), [Map View](/1.2+Windows#MapView) and [3D View](/1.2+Windows#3DView).

---

# **Displaying Polygons**

Polygons are located in the object tree. Simply check or uncheck the box to display the polygon or turn it off.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/image2020-9-8_16-28-10.png?version=1&modificationDate=1599604091619&cacheVersion=1&api=v2&width=130&height=132)

Is your polygon displaying in one window but not another? For example, if the lease lines are displayed in the map view but not displaying in the 3D window, ensure you have activated the 3D window (by clicking somewhere inside the window) and then revisit your object tree to see what objects are turned on. The object tree acts independently between each window so that the view in each one can be different.

# Polygon attributes

Import or create attributes in StarSteer 27. Attributes will be imported with shape files and can be displayed in Map View and Slice View

Modify existing attributes by double clicking in the cell. Create new attributes using the menu at the top right.

![image-20260928-200026.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/image-20260928-200026.png?version=1&modificationDate=1790625626120&cacheVersion=1&api=v2&width=872&height=394)

![image-20260928-195454.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/image-20260928-195454.png?version=1&modificationDate=1790625295426&cacheVersion=1&api=v2&width=717&height=444)

---

# **Polygon Format Tab**

The Polygon Format tab becomes active when a polygon is selected in the Object Tree. This format tab contains options to modify the following:

![image-20260928-194907.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/image-20260928-194907.png?version=1&modificationDate=1790624947171&cacheVersion=1&api=v2&width=782&height=170)

**Line**: Change the color of the well polygon lines.  
**Point**: Show and adjust the size and colors of the points associated with the polygons.  
**Font:** Adjusts the size of the font associated with the polygons.  
**Fill:** When selected will color fill polygons based on the colors defined in the attributes  
**Attributes:**Lists all of the attributes for the polygon. This is where users will be able to find the polygon ID's, assigned colors and labels.  
**Polygon spreadsheet:**Access the raw data associated with the polygon. See below for further details.

**Edit Polygon**: Edit a polygon in your project

**New Polyline:** Create a new polygon or add to a current one

---

# **Polygon Editing**

Edit Existing polylines by adding intermediate points or creating new ones. Polygon editing supports point snapping to some objects displayed in map view.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/EditedPolygon1.png?version=2&modificationDate=1697221526942&cacheVersion=1&api=v2&width=476&height=246)

**1.**Create new polygon in object tree

**2.**Modes: Polygon Format

**3.**Edit Polygon: This button will activate “New Polyline” funciton.

**4.**Create new Polyline: This will allow you to create new polylines.

---

# **Polygon Spreadsheet**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/spreadsheet.jpg?version=1&modificationDate=1528398983850&cacheVersion=1&api=v2&width=592&height=316)

The polygon spreadsheet tracks the information related to the selected polygon. All the data in the polygon spreadsheet can be directly edited, and new data can be brought in either manually (right click → insert row) or by pasting in data from another source.

---

# **Polygons. Multi-points editing**

With the new lasso tool in Map View, the interpreter have the flexibility to select multiple points of a polygon at once and edit or delete them. It allows fine-tuning data for mapping and overall display.

---

## **Multi-points editing tool**

In order to edit or delete multi points in any polygon:

* Activate a Polygon: Go to the Object Tree > Polygons folder > Activate the polygon to be edited by toggling the box next to the polygon name.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20204203.png?version=1&modificationDate=1703700461526&cacheVersion=1&api=v2&width=300&height=360)

* With the polygon activated > go to the Polygon Format tab > click on *Edit Polygon.*

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20204534.png?version=1&modificationDate=1703700649823&cacheVersion=1&api=v2&width=600&height=152)

* The polygons points will now be actives and turning into a blue and green color .

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20205542.png?version=1&modificationDate=1703700893156&cacheVersion=1&api=v2&width=700&height=407)

Edit Z-Values of Polygon points directly in the Map View

* Right click on blue and green colors and “Edit Z”.
* Input Z-value to your polygon point.

![Ziisasa.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Ziisasa.png?version=1&modificationDate=1713296017472&cacheVersion=1&api=v2&width=781&height=461)

---

## **Activate the Lasso Tool**

In the StarSteer Main window > select the *Lasso Tool* from the tool bar in the upper right corner.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-27%20122213.png?version=1&modificationDate=1703701536782&cacheVersion=1&api=v2&width=637&height=52)

* When the *Lasso Tool* is active, the mouse pointer will change to a plus symbol +.
* On the map in Map View > left click mouse and hold > select the polygon points to be edited by drawing any shape around them > release left click mouse to finish the selection.
* The points from the selected polygons will turn bold and with a white ring around them.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Untitled3.png?version=1&modificationDate=1703701706939&cacheVersion=1&api=v2&width=612&height=353)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Untitled4.png?version=1&modificationDate=1703701792596&cacheVersion=1&api=v2&width=577&height=336)

---

## **Editing Multi-points selection**

In order to edit the selected Multi-points:

* In Map View > selected one of the points that turned bold with a white ring > mouse left click and hold > drag the point to a new position. All the Multi-points selected from the polygon will move to the new location.
* Click anywhere on the map to unselect the points .

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20205722.png?version=1&modificationDate=1703702311307&cacheVersion=1&api=v2&width=700&height=407)

---

## **Deleting Multi-points**

In order to delete the selected Multi-points:

* In Map View> selected one of the polygons points that turned bold with a white ring.
* Mouse right click > click *Delete* > all the selected Multi-points will disappear from the polygon.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20210436.png?version=1&modificationDate=1703702647375&cacheVersion=1&api=v2&width=283&height=232)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/489259022/Screenshot%202023-12-23%20210516.png?version=1&modificationDate=1703702741450&cacheVersion=1&api=v2&width=350&height=238)