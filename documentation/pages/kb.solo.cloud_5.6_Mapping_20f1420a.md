# ROGII | Help Resources

Source: https://kb.solo.cloud/5.6+Mapping?updated_at=1747426671452

# **Introduction**

The mapping module allows users to create new or update existing grids with new data. New data can be created within StarSteer from [Geosteering Horizons](/2.7+Horizons) or [Tops](/2.10+Tops). Alternatively, X,Y,Z point data sets representing a single formation can also be imported from other geoscience software packages. ([Importing X,Y,Z](/3.11+Grid)). Grids can be updated while geosteering based on the geosteering interpretation and can also be updated incorporating the trend of an existing [grid](/2.18+Grids) (seismic grid).

**The legacy instructions for StarSteer 2023.1 and earlier are located at the bottom of this page.**

---

## **All new Mapping Mode in StarSteer 2023.2 and newer**

We are excited to release an all new mapping mode! We have redesigned the ribbon and the way you interact with this module. You no longer need to generate intermediary polygons from tops or horizons.

## **Mapping Ribbon Overview**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/image2025-4-25_14-54-10.png?version=1&modificationDate=1745614454985&cacheVersion=1&api=v2&width=1716&height=159)

1. **Mode Tab:** Use the mode tab to enter Mapping Mode

2. **Mapping:** All of the mapping inputs are under the Mapping tab

3. **Mapping Type**: Select between Structure Mapping and Property Mapping

4. **Create New:** This button will great a new grid object under grids. If you are using the inputs from an existing grid, it will create a new grid with a new name.

5. **Update Active:** This button will update the active grid. The active grid will be bolded in the object tree and can be activated by double clicking on it or right clicking on it and selecting 'Set Active'

6. **Input Area:** Users can drag and drop (D'n'D) their Starred horizons from interpretations, Starred tops from Topsets or Polygons (individual points created from tops or folder of points)

7. **Anchor Points:**Toggle on Anchor points with this button to click anywhere in the map view to add control points to the grid. Once created the values and positions of the points can be moved. These points will automatically be added to the active grid's input and remembered.

8. **Outline Area:**[Users can create a polygon with the polygon editing tool](https://kb.solo.cloud/2.17+Polygons) and drag and drop (D'n'D) their polygon here

9. **Well Lists:** Select one or multiple well lists you have from the drop down menu to filter input data

10. **Ignore after MD:**Accommodates the cone of uncertainty, by excluding tops or horizons beyond a specified MD value from the grid calculations

11. **Vertical Corridor:** Accounts for horizons interpreted distantly from the wellbore and disregards horizon data after the indicated wellbore distance

12. **Ignore before Incl:** Filter in the Mapping Mode allows to exclude horizon points from mapping from the curve sections before a specific inclination value.

13. **Algorithm Choices:**

* **Auto:** Uses convergent interpolation for new grids and ABOS when using a trend. It's recommended to always use Auto.
* **Convergent Interpolation:**Convergent interpolation is the most appropriate for creating/updating structure surface. This algorithm uses a Taylor series projection as the gridding algorithm in corporation with a Briggs biharmonic minimum curvature smoother as successively higher resolution grids. This results in a high-quality model with good extrapolation valid for both sparse and dense, randomly distributed data.
* **Inverse Distance Squared Weighted:**IDSW gridding algorithm is best used for creating/updating isopach maps. IDSW takes into account both the intensity of a surrounding value as well as its distance to influence the final intensity of a non-data cell. The resulting value of a non-data is defined by the sum of the hard data value multiplied by the inverse squared distance (Distal hard data values have little influence on the resulting non-data cell value). IDSW does not take into account the arrangement of sample data (i.e. density). Since it is calculated average values, resulting non-data cells will always have lower values than your maximum and higher values that our minimum hard data points.
* **ABOS (Approximation Based On Smoothing):**The ABOS gridding algorithm is based on a numerical tensioning and smoothing and can be applied for both structural surfaces and isopach grids. In contrast to the most known sophisticated interpolation methods (such as kriging), this method is noticeably faster so it can handle a much greater quantity of input points providing similar resulting surfaces.

14. **Trend:**Incorporate an existing trend of up to 2 grids at one time by using the check boxes in the drop down menu. Using 2 grids will create a surface that is proportionally distributed between the two grids to preserve proper thickness.

15. **Dx & Dy:**Set the step (cell) size. Automatically calculated based on input data distribution and size of the grid. Larger grid area will default to a larger grid step. StarSteer will keep the grid size smaller then 2000 by 2000, or it will not allow the grid to be calculated (Dx and Dy will turn red).

16. **Rotation:**Rotates the resulting grid nodes to best fit the input data. Automatically calculated based on input data distribution.

17. **Grid Size:**Resulting rows and columns in the grid are based on DxDy. Click once to reset to default DxDy

## **Creating a Grid**

* The input window accepts:

  + Horizons from Interpretations

    - Users will be able to see which well and interpretation the horizon is from
  + Tops from Topsets

    - Users will be able to see which Topset and specific well the top came from
    - Users can also drag and drop a top from a topset in the Group Tree
  + Polygons (individual points or folders of points)
  + Anchor Points
* All inputs can be dragged and dropped from the object tree into the input window
* Once in the input window, the 3 latest input for each of the 3 objects will show in it. If there are multiple inputs for an object type, users will see a blue box with a '+' and a number indicating how many more objects are being input in addition to the one shown. If users want to see and scroll through all their inputs, they can click on the drop down arrow and open up a window where it will show all the objects in the input.
* If an object is added by accident or a user decides they do not want an input, they can hover over it and an 'X' will appear to the right of the name and they can click it to delete it.
* If users decide not to use any inputs they can click 'clear all' after using the drop down arrow.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Snag_1b1d39.png?version=1&modificationDate=1695833285097&cacheVersion=1&api=v2&width=578&height=150)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Snag_bd64cd.png?version=1&modificationDate=1695843919402&cacheVersion=1&api=v2&width=574&height=327)

## **Anchor Points**

* Anchor points can be added anywhere in the map view
* First, click on edit anchors in the mapping mode ribbon. Any existing anchors will appear.
* Then simply click anywhere on the grid to add a point.
* When you first add an anchor, it will assume the existing TVDSS value of the grid.
* It can be changed by hovering over the number and clicking the pencil next to the number. The TVDSS value can be changed at any time.
* They can be dragged around the map to change their position by left clicking and holding the point and moving your mouse.
* They can be deleted by right clicking on the anchor point and clicking delete.
* The anchor points will be added to inputs as 'Anchors' The entire anchor set can be completely deleted from the input window.
* If you input a TVDSS value to an anchor point any new one added will keep that same value.
* To add an anchor point with the same TVDSS value as the displayed grid, hold the Ctrl key on keyboard and left click your mouse.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Snag_1e9bba59.png?version=1&modificationDate=1712850461185&cacheVersion=1&api=v2&width=1000&height=789)

# **Property Mapping- New to 2025.1**

You can now directly map your Zone Attributes or any attribute polygon. Drag and drop from either the Zones object in your Group Tree or any Polygon, select what attribute you wish to map, and hit Create New.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/image2025-4-25_15-20-51.png?version=1&modificationDate=1745616053162&cacheVersion=1&api=v2&width=1721&height=113)

1. **Mapping Type**: Select between Structure Mapping and Property Mapping

2. **Create New:** This button will great a new grid object under grids. If you are using the inputs from an existing grid, it will create a new grid with a new name.

3. **Update Active:** This button will update the active grid. The active grid will be bolded in the object tree and can be activated by double clicking on it or right clicking on it and selecting 'Set Active'

4. **Input Area:** Users can drag and drop (D'n'D) any of their Zones from the Group Tree or any Polygon in the Object Tree

5. **Anchor Points:**Toggle on Anchor points with this button to click anywhere in the map view to add control points to the grid. Once created the values and positions of the points can be moved. These points will automatically be added to the active grid's input and remembered.

6. **Outline Area:**[Users can create a polygon with the polygon editing tool](https://kb.solo.cloud/2.17+Polygons) and drag and drop (D'n'D) their polygon here

7. **Well Lists:** Select one or multiple well lists you have from the drop down menu to filter input data

8. **Attribute**: Select which attribute you wish to map. Select default calculated attribute or one made in [Zone Attribute Operations tab](/2.10+Tops)

9. **Ignore after Incl:** Filter in the Mapping Mode allows to exclude data points from mapping after a specific inclination value.

10. **Algorithm Choices:**

* **Auto:** Uses Convergent Interpolation to map attributes.
* **Convergent Interpolation:**Convergent interpolation is the most appropriate for creating/updating structure surface. This algorithm uses a Taylor series projection as the gridding algorithm in corporation with a Briggs biharmonic minimum curvature smoother as successively higher resolution grids. This results in a high-quality model with good extrapolation valid for both sparse and dense, randomly distributed data.
* **Inverse Distance Squared Weighted:**IDSW gridding algorithm is best used for creating/updating isopach maps. IDSW takes into account both the intensity of a surrounding value as well as its distance to influence the final intensity of a non-data cell. The resulting value of a non-data is defined by the sum of the hard data value multiplied by the inverse squared distance (Distal hard data values have little influence on the resulting non-data cell value). IDSW does not take into account the arrangement of sample data (i.e. density). Since it is calculated average values, resulting non-data cells will always have lower values than your maximum and higher values that our minimum hard data points.
* **ABOS (Approximation Based On Smoothing):**The ABOS gridding algorithm is based on a numerical tensioning and smoothing and can be applied for both structural surfaces and isopach grids. In contrast to the most known sophisticated interpolation methods (such as kriging), this method is noticeably faster so it can handle a much greater quantity of input points providing similar resulting surfaces.

11. **Trend:**Incorporate an existing trend of up to 2 grids at one time by using the check boxes in the drop down menu. Using 2 grids will create a surface that is proportionally distributed between the two grids to preserve proper thickness.

12. **Dx & Dy:**Set the step (cell) size. Automatically calculated based on input data distribution and size of the grid. Larger grid area will default to a larger grid step. StarSteer will keep the grid size smaller then 2000 by 2000, or it will not allow the grid to be calculated (Dx and Dy will turn red).

13. **Rotation:**Rotates the resulting grid nodes to best fit the input data. Automatically calculated based on input data distribution.

14. **Grid Size:**Resulting rows and columns in the grid are based on DxDy. Click once to reset to default DxDy

## **Updating Existing Grids1210px**

## **Grid Editing Tools**

**Eraser Tool (left)**. It lets you erase peaks on the grid by selecting them with the mouse button click.

1. Activate the grid to populate the grid
2. Grid Format Tab
3. Click on the eraser and using slider bar to adjust size.
4. Use mouse to select area and grid will automatically update

**Averaging Tool (right)**. It lets you smooth out peaks on the grid by selecting them with the mouse button click.

1. Activate the grid to populate the grid
2. Grid Format Tab
3. Click on the averaging tool and using slider bar to adjust size.
4. Use mouse to select area and grid will automatically update

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/image2024-12-12_13-7-27.png?version=1&modificationDate=1734034048577&cacheVersion=1&api=v2&width=1339&height=705)

## **Steps to create a Grid**

## **Converting Grids to Points or an Outline**

## Mapping with Faults

Mapping with Faults enables StarSteer users to create grids that honor faults, making Mapping Mode suitable for complex geological settings.

•All interpolation algorithms are fault-aware and preserve structural discontinuities.

•Works in both Structure and Property mapping

Open Map View, and Enter Mapping Mode. Add all input values for your Structure or Property Grid as outlined above.

1. Select the Faults polygon in your project
2. Drag and Drop the Faults Polygon into the “Faults” field in the toolbar
3. Click “Create New Grid” or “Update Grid”

![Faults in Grids Step 1-3.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Faults%20in%20Grids%20Step%201-3.png?version=1&modificationDate=1765915555723&cacheVersion=1&api=v2&width=606&height=323)

4. Display grid in Map View

Contour lines will honor the Faults. Display the new grid in Slice View or Geosteering View to see the throw distance in cross section.

![Faults in Grids Step 4.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Faults%20in%20Grids%20Step%204.png?version=1&modificationDate=1765915623781&cacheVersion=1&api=v2&width=606&height=323)

# **Creating Grids Tutorial Video**

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1009221769/Mapping FINAL.mp4)