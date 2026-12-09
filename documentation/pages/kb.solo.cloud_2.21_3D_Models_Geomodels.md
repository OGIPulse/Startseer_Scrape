# ROGII | Help Resources

Source: https://kb.solo.cloud/2.21+3D+Models+Geomodels

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [2. Objects](/2.+Objects)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.21 3D Models (Geomodels)

### **What are they?**

3D models are any geo-model that you’ve created in a 3rd party geoscience package to model the subsurface.   
  
3D Models can be a great visual aid when Geosteering or planning upcoming wells. Imported from any 3rd party geoscience package, they can provide accurate direction and guidance when drilling wells as well as notify operations geologists of any upcoming unconformities, faults, lenses, or pinch-outs. Models can be projected in either VS or THL horizontal scales.

Similarly, they can be a great tool for well planning. Visualizing the subsurface properties of what the planned horizontal may encounter can dramatically help geologists, engineers, and anyone else involved with operations know what to expect and possibly encounter well before any well is drilled.   
  
The image to the right provides an example of how an imported 3D Model would look when imported into StarSteer. In the following sections, we’ll guide users through making the most of their existing models by guiding them through importing, formatting, and available displays for their 3D Models.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20210409-194651.png?version=1&modificationDate=1617997614481&cacheVersion=1&api=v2&width=544&height=234)

---

### **Import**

Importing 3D models into StarSteer is a fairly straightforward process with the following guiding users through the process of importing 3D models.

**New to StarSteer 2025.2:** **3D Geomodels** are available **in Solo projects**. You can stream large models piece-by-piece in cross-section, and show multiple models at once. This feature requires the Solo Seismic license.

Note: Upon importing 3D Models into StarSteer there are a few limitations to be aware of:

1. To optimize performance, StarSteer currently limits 3D models to one per local project
2. The maximum supported cell count is 35 million. If your 3D model exceeds 35 million cells please explore options in your 3rd party geoscience package to either trim or cut down on the number of cells
3. Currently, the only format supported for 3D models is the RESCUE format.

   * In Addition, users will be able to bring in the following RESCUE formats:

     + RESCUE 35
     + RESCUE 36
     + RESCUE 37
4. Supported Geometries can be in the following formats:

   * X, Y, Z derived from grid origin and step. Or from reference surfaces
   * Splined line via RescuePillar

#### **Import Using .bin files**

The following will guide users through step by step on importing 3D models into StarSteer.

1. Navigate to the location on your machine where you’ve saved your RESCUE geomodel folder.
2. Open the folder with the .bin file type extension.
3. After opening this folder, you should see a list of all the .bin files. Users may select any individual .bin file to load into StarSteer, or bulk load of all the listed .bin files click the top .bin file (unnumbered) and drag it into StarSteer.
4. After dragging in the desired .bin file a StarSteer prompt window will appear. This will update users as to the import status of their 3D model.
5. Once completed users will now have access to an updated drop-down beside the 3D models object in the object tree. Click the drop-down to see the list of all the associated properties.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20210412-151023.png?version=1&modificationDate=1618240226409&cacheVersion=1&api=v2&width=829&height=84)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20210412-153516.png?version=1&modificationDate=1618241720567&cacheVersion=1&api=v2&width=544&height=299)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20210412-154524.png?version=1&modificationDate=1618242327306&cacheVersion=1&api=v2&width=791&height=373)

---

### **Formatting**

Once users have successfully imported their 3D model, there are several different options available to change the format and display of the 3D model. These options revolve around the two file types and folders nested within the 3D model upon import.   
The first folder labeled Grids contains all the grid information for the 3D model, and the second folder Properties contains all the associated property information.   
   
The following provides a brief overview of the different objects brought in with a 3D model and how to adjust their display in StarSteer.

---

#### **Grids**

In much the same way as we edit any other object in the object tree we can edit nested grids within our 3D model.   
  
To edit any nested Grid within the 3D model simply:

1. Click on the grid you wish to edit
2. Navigate up to the top of the StarSteer window and click on the Grid Format tab
3. Choose the desired line color, weight, style, and thickness for your grid from the drop-down option in the far left-hand corner of the Grid Format ribbon.

**Creating Grids from GeoModels**

Additionally, right-clicking on any nested Grid Object under 3D Models will give you the option to create new Polygons and Grids within your project. To create a new [Polygon](/2.17+Polygons), select “To outline”, and to create a new [Grid](/2.18+Grids), select “To grid”. You will then see the new object populate under the relevant section in the Object Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20210412-211248.png?version=1&modificationDate=1618261970485&cacheVersion=1&api=v2&width=442&height=362)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/Grids.png?version=4&modificationDate=1630085900657&cacheVersion=1&api=v2&width=204&height=146)

---

#### **Properties**

In the same way that we can edit nested Grids in our 3D model, we can edit nested Properties as well.   
  
To edit any nested Property within the 3D model simply:

1. Click on the property you wish to edit.
2. Navigate up to the top of the StarSteer window and click on the Properties Format tab.
3. Choose the desired Palette fill options (Normal or Discrete), or Fill editing lightness from the Properties Format ribbon.
4. **Discrete Palette:** Checking ‘Discrete’ will activate a discrete color palette. Open the Palette menu and customize your Values, Colors, and Names of your properties.

**New to 2026.1**

Users can extract 3D geomodel properties and turn them into logs to display along the trajectories of chosen wells.

Steps:

1. Highlight the property in the Object Tree under 3D Models folder.
2. Go to Property Format tab.
3. Choose the well that the newly created log will be attached to (a) and hit “Create Log” (b).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/Properties.png?version=2&modificationDate=1630089483164&cacheVersion=1&api=v2&width=442&height=263)

![image-20260419-204749.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2967273643/image-20260419-204749.png?version=1&modificationDate=1776631672006&cacheVersion=1&api=v2&width=398&height=345)

---