# ROGII | Help Resources

Source: https://kb.solo.cloud/3.11+Grid

# **Grid Overview**

Gridded surfaces, whether from structural maps or seismic, can be of assistance to users when planning and drilling a well. See [Section 2.18](/2.18+Grids) for more information on Grids. For more information on exporting grids see [Section 4.8](/4.8+Grids).

**Supported file types:** ZMAP, .CPS3, .IRAP-ASCII, .IRAP-Binary, .EarthVision-ASCII, .EarthVision-Binary, .Surfer, .Resque, .Geographix XYZ, .txt  
**Display options:** Map view, Geosteering cross section, 3D view.

## **Important Notes about different Grid formats**

When importing grids from 3rd party software providers it is important to note a couple of key features regarding the different import formats and their implications when importing into StarSteer.  
  
**ZMAP**  
  
An important feature to note when importing in any ZMAP or ZMAP+ files is to **be aware of any rotation angle or grid convergence**. Since **ZMAP files do not support rotation angles or grid convergence**, users need to be aware of exporting grids in **True North vs Grid North**.  
  
As StarSteer plots with respect to **Grid North**, it is **highly recommended** that users double-check the data before exporting out / importing in any grid with the ZMAP file type. If the ZMAP grid file has been exported out of a project that was created in True North, it will not plot correctly in StarSteer (Grid North) and it is recommended to **re-export the grid** in an **XYZ file format**.   
  
**EarthVision**   
  
An important feature to note when exporting grids in the Earthvision file format is to ensure that they are in the **Structural format.**This will ensure a seamless import of the Earthvision file into StarSteer. If the **Earthvision file is not in a structural format**, StarSteer will present users with an **unrecognized file format error** upon import.   
  
If users are unable to format their Earthvision file to a structural format before exporting, it is recommended that users export the data points instead, and re-grid the points in StarSteer using the [Mapping module](/5.6+Mapping).

---

# **Importing Grids**

---

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453063/Grid%20import%20(drag-drop).png?version=1&modificationDate=1599599246117&cacheVersion=1&api=v2&width=400&height=307)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453063/manual%20grid%20import.png?version=3&modificationDate=1599599273281&cacheVersion=1&api=v2&width=368&height=400)

**Batch Import**

Batch import is also possible by **Drag and Drop** method by selecting multiple **Grids** from the data folder onto the Grids Portion of the **Object Tree,**or manually by:

**Step 1****:** Select Grids in the object tree.

**Step 2****:** Right click > Import.

**Step 3****:** Select all of the Grids you want to be imported using **Shift + Click,** or **Ctrl + Click.**

Alternatively, Data tab > Import > Grid.

## Importing Data from GeoScout to make a grid

1. In **GeoScout** export the surface you want to export

   1. right click on "Data Points" and save UTM’s (X,Y,Z) as a .dat file
2. Convert to a text file

   1. open the .dat file in **NotePad** and save as a .txt file
3. Convert to an .xlsx

   1. open **Excel** → open the .txt file and ensure that you select "comma delimited"  
      -save as an .xlsx file type
4. Bring the data into **StarSteer**  
   -Open **StarSteer**, select the .xlsx file and drag and drop it on "Polygons" in the object tree  
   -If you view the polygon in the map window it will look like a lot of lines  
   -click on the polygon you just created → go to "Polygon Format" in the main ribbon → under "format" turn off "line"  You will be left with the location of all the data points you brought in
5. Create a Grid  
   **A**: Under MODES → Mapping  
   **B**: Set the Input to be the polygon of data you just imported  
          -Set the outline or let StarSteer create one based on your data set  
          -Select it as a "New" grid or select the grid you are adding data to  
   **C**: Set the geometry of the grid  
   **D**: Select the type of Algorithm you would like to use.  
         -If necessary set the formation whose trend you would like this grid to follow  
   **E**: When everything is setup, select "RUN"  
   Your new grid will now be available at the bottom of the "Grids" section in the object tree.  It can be viewed in the Map window or the Geosteering Window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/721453063/image2022-4-20_14-9-4.png?version=1&modificationDate=1650485345978&cacheVersion=1&api=v2&width=680&height=139)