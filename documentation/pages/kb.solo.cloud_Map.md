# ROGII | Help Resources

Source: https://kb.solo.cloud/Map.

Welcome to the home page for everything Map view-related within the Data Manager. Here we'll explore the various different features and functionality related to navigating the Map view. Feel free to scroll through the page to gain an in-depth understanding of the Map view or click on any of the links below to be quickly directed to your particular area of interest.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/1%20DTM%20Map%20View.png?version=1&modificationDate=1762845180002&cacheVersion=1&api=v2&width=1280&height=644)

## **Navigation**

Upon [logging in](/Accessing+Data+Manager), users will be shown the Data Manager home screen which enables users to easily navigate between their projects in SOLO, switch between the different SOLO products available to their organization, as well as set their desired screen layout.

In order to switch between a vertical or horizontal split-screen, users can toggle between the two buttons highlighted below, or simply click and drag on the split border to expand and enable a full-screen map or table view option.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/2%20DTM%20Map%20View%20-%20Navigation.png?version=1&modificationDate=1762845180026&cacheVersion=1&api=v2&width=960&height=483)

---

## **Screen Setup**

The Map view has a number of different options available for navigating and managing data.

The following will help guide users through the navigation and functionality of the Map view.

1. **Well Selection:** These tools allow users the option of selecting either multiple wells or a single well at a time.

* Multiple Well Selection:

  + Box Selection: The dashed square outline tool allows users to select multiple wells from the map at once by simply clicking and dragging over the desired region.
  + Lasso Selection: The dashed lasso next to the box selection option allows users to easily select multiple wells from the map by drawing a free-hand polygon around the desired area of interest.

2. **Ruler Tool:**This tool allows users to easily measure distances between two points, pads, or wells, all while dynamically scaling.

* You can create multiple rulers at once for multi-segment measurements which is great for toe-to-toe or landing-to-landing distances across pads. To end a segment click **Esc** or **double-click**, to undo last points use ctrl-z, and to edit segments afterwards simply drag the points.

You can use MIDDLE MOUSE PAN in lasso & ruler modes.

3. [**Gun Barrel Plot**](https://kb.solo.cloud/DTM+Gun+Barrel+Plot)**:** This tool displays the wells bores as if looking at them head on from the toe.
4. **Map View:**This tool displays the map view window.
5. **Layers:** The layers option in map view allows users to choose amongst five different layers: Satellite, Roadmap, Terrain, Hybrid, or Blank Layer views. A detailed description of each is found below.

Map Layers

* **Satellite:** Gives a satellite view to the map. This layer allows users to view topography, lakes, rivers, roads, and other culture
* **RoadMap:** The classic road map view and default view of google maps. Highlights roads, highways, towns, and cities
* **Terrain:** Highlights the terrain and relief of features on the map. Great for viewing surface features or planning your next pad location
* **Hybrid:** A cross between satellite and road map views. This layer is great for viewing real-time imagery while highlighting important roadways
* **Blank:** Contains just the objects in your project

Regional Map Layers

* **Townships:** Toggle on the townships layer to display the townships grid. This feature is currently available for most of the USA and Alberta regions.
* **Counties:** Toggle on the Counties layer to display county polygons

6. **Data Integration Layers**

* [**TGS**](https://kb.solo.cloud/TGS+-+Public+Data+Integration) **Layers:** Displays surveys from TGS
* [ArcGIS Layers](https://kb.solo.cloud/ArcGIS+-+Data+Integration): Connect to your ArcGIS server and select a layer to display

Users can view TGS data in Data Manager. To download the data, companies need to log in to their own TGS account.

7. **X-Y widget:** This allows you to quickly retrieve the X-Y coordinates of any point on the map within the CRS frame. To use this feature, simply click on any well or area of interest, and the X-Y widget will display the point's coordinates. Users can copy the coordinates for further analysis or use in other applications.

* This feature will be especially useful for those working with coordinate data and will save you valuable time in retrieving and working with this information.

8. **Wells:**

* **Typewells:** Can easily be differentiated in map view. Typewells will be highlighted with a **red** circle outlining the well location.
* **Laterals:** Likewise, laterals or deviated wells will be differentiated with a **purple** circle outlining the well location.

Wells will not plot or display in Map View if a Coordinate reference system (CRS) has not been selected. In order to select a CRS for your Global project users will need to login to the [Admin Panel](https://admin.solo.cloud/login).  
More information on [determining a CRS](#) for your project, see below.

* **9. Zoom:**
* Zoom In (+): The purple plus sign allows users to manually zoom in to an area on the map.

  + Note: Zooming in can also be achieved by scrolling forward on the mouse wheel.
* Zoom Out (-): The purple minus sign allows users to manually zoom out of an area on the map.

  + Note: Zooming out can also be achieved by scrolling backward on the mouse wheel.
* Zoom to All Wells: The purple "Target" allows users to zoom to all wells, by selecting either a Global or Virtual Project from the list

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/3%20DTM%20Map%20View%20-%20Screen%20Setup.png?version=1&modificationDate=1762845180054&cacheVersion=1&api=v2&width=1280&height=644)![SDF Layers.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/SDF%20Layers.png?version=1&modificationDate=1762845180071&cacheVersion=1&api=v2&width=916&height=588)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/image2022-12-7_8-21-56.png?version=1&modificationDate=1762845180088&cacheVersion=1&api=v2&width=1280&height=640)

10. **Well Coloring**

Wells displayed on the map view can be colored by a text strings, numerical values, and date ranges.

a. Click the Well Color Dropdown

b. Filter by Data Type or scroll in the menu

c. Click the Data type, and the wells will color

d. Choose your color range with the palette button

e. Use your cursor and hover over the legend widgets to filter the view

![Well Coloring.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Well%20Coloring.png?version=1&modificationDate=1765218498491&cacheVersion=1&api=v2&width=385&height=380)![Well Coloring2.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Well%20Coloring2.png?version=1&modificationDate=1765218694115&cacheVersion=1&api=v2&width=354&height=293)

---

## **Viewing Objects**

Another useful feature is the ability to toggle on/off objects in Map view.

Any object within the folder tree of DTM can easily be toggled on/off allowing users to easily view and clean up particular areas of interest.

In order to toggle on/off objects for view, simply left-click the eye icon to the right of each object in the folder tree and toggle through the view settings.

Alternatively, users can also bulk toggle objects on/off. For instance, if a user wanted to turn off all the Typewells in their project area, they can simply left-click on the eye icon until it is partially greyed out with a diagonal slash through, indicating that all of the Typewells have been hidden from view in Map view.

The following describes the different Icons and their meaning for viewing objects in map view.

**Objects are partially displayed in the Objects Table:**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Objects%20Partially%20on%20and%20off%20in%20Object%20Table.png?version=1&modificationDate=1686764489248&cacheVersion=1&api=v2)

**Object on in the Objects Table:** ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Object%20on%20in%20Object%20Table.png?version=1&modificationDate=1686764078791&cacheVersion=1&api=v2)

**Object off in the Objects Table:**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Object%20Off%20in%20Object%20Table.png?version=1&modificationDate=1686764010244&cacheVersion=1&api=v2)

**Object on in Folder Window:**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Objects%20on%20in%20Folders%20Window.png?version=1&modificationDate=1686764573757&cacheVersion=1&api=v2)

**Object off in the Folders Window:**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Objects%20off%20in%20Folders%20Window.png?version=1&modificationDate=1686764413863&cacheVersion=1&api=v2)

**Objects are partially displayed in the Folders Window:**![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/DTM%20Map%20View%20-%20Objects%20Partially%20on%20in%20Folders%20Window.png?version=1&modificationDate=1686764425110&cacheVersion=1&api=v2)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/DTM%20Map%20View%20-%20Viewing%20Objects.png?version=1&modificationDate=1762845180106&cacheVersion=1&api=v2&width=1280&height=644)

## **When Working Within a Virtual Project**

When working within a Virtual Project, some users may notice that not all of the wells from the Global project are being displayed.

In order to display all of the wells from the **Global project in a Virtual project** simply click on the 'Show Global' icon in the top left corner of the map to display all of the objects from the Global project.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/6%20DTM%20Map%20View%20-%20When%20working%20within%20a%20virtual%20project.png?version=1&modificationDate=1762845180123&cacheVersion=1&api=v2&width=1280&height=644)

---

## **Determining a Coordinate Reference System (CRS) for your Project**

The Coordinate system for a well is typically found on the survey report given to an operator by the MWD or directional company. 

A typical survey report will have the Map system, Geo Datum, and Map zone listed. From this information, we can quickly and easily determine the correct coordinate reference system that our well is in.

Using the example on the right we can determine our coordinate reference system.

The map system and Geo Datum tells us that were using the NAD 27 datum and a zone of Texas North central.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/image2020-8-18_14-16-3.png?version=1&modificationDate=1762845180139&cacheVersion=1&api=v2&width=1184&height=120)

### CRS Outline

The CRS frame that you choose is now seen on a map.  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2217181409/CRS%20Frame.png?version=1&modificationDate=1678136166761&cacheVersion=1&api=v2&width=244&height=250)

---

## **Setting the Coordinate Reference System (CRS) for your Project**

Once users have determined the appropriate coordinate reference system for their project, they can set the CRS by logging into the solo admin panel at [admin.solo.cloud/login](https://admin.solo.cloud/login).

The following outlines the process to either set or change a Global projects Coordinate reference system.

1. Login to the solo admin panel at [admin.solo.cloud/login](https://admin.solo.cloud/login)
2. Navigate to the Global Project tab and find the Global Project of Interest
3. On the far right-hand side next to the "X" click on the blue pencil to edit the project.
4. This will bring up a new "Edit Global Project" window. From here we can check the box next to "Select coordinate systems"  
   This will then activate the coordinate systems search window where users will be able to search for their specific system.
5. Once a system has been selected click OK in the bottom right-hand corner.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/image2020-8-18_15-28-9.png?version=1&modificationDate=1762845180156&cacheVersion=1&api=v2&width=680&height=320)

### **Changing the Coordinate System**

In order to change the coordinate system after it has been set. We can log in to the admin panel at [admin.solo.cloud/login](https://admin.solo.cloud/login), and follow steps 1 through 4 outlined above.

This will prompt the Edit Global Project window, but now users will see a Change button located to the right of the selected coordinate system.

Clicking on the change button will re-prompt the coordinate system search window where users will be able to search for the desired coordinate system and then once again click OK to save their selection.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/image2020-8-18_15-40-46.png?version=1&modificationDate=1762845180172&cacheVersion=1&api=v2&width=562&height=344)

---

## **Adding Selected Wells to a Virtual Project**

Adding selected wells from the Map view to a Virtual Project is a simple and straightforward process that makes it easy to visualize well locations and regionally organize projects.

The following guides users through the process of either adding wells to an existing virtual project or creating a new virtual project. 

1. Once a user has narrowed down or zoomed into their particular area of interest, they can begin selecting wells using the Well selection tools which allow them to either bulk or individually select wells.
2. From here, users will now notice that their selected wells now display highlighted in bold white and have a checkmark within the Well header.
3. In order to add our selection to a virtual project, users can click Add to. This will prompt a new window where users can add the selected wells to an existing project, search for a virtual project, or create a new virtual project.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/DTM%20Map%20View%20-%20Adding%20Selected%20Wells%20to%20a%20Virtual%20Project.png?version=1&modificationDate=1762845180189&cacheVersion=1&api=v2&width=1280&height=596)

### **Adding to an Existing Virtual Project**

Once wells have been selected from the Map view and users wish to add them to an existing Virtual project the workflow is the exact same as adding wells to a Virtual project from the Table view.

1. With wells selected, users can click on Add to from the ribbon beside Virtual Projects.
2. This will prompt the add to window. From here users can search for their project of interest, and click on the desired project.
3. This will allow the user to click on the project of interest.  The selected wells have now been added to the desired Virtual project.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Adding%20Wells%202.png?version=1&modificationDate=1762845180207&cacheVersion=1&api=v2&width=408&height=396)

### **Adding to a New Virtual Project**

Once wells have been selected from the Map view and users wish to create a new Virtual project the workflow is the exact same as creating a new Virtual project with selected data from the Table view.

1. With wells selected, users can click on Add on the ribbon next to Virtual Projects.
2. This will prompt the Add to window. From here users can click on the  plus sign at the bottom of the drop down window.
3. This will then open up a new box within the Add to window. Here users will be prompted to enter in a new project name. Once a project name has been entered, users can click Add objects and the selected wells will be added to the newly created project.
4. After the new project has been created, users can now select the desired project from the list.

Hovering over the newly created Virtual project will prompt the quick info panel to appear. This panel will inherit the same CRS and project units as the parent global project as well as outline some useful information.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Adding%20Wells%204.png?version=1&modificationDate=1762845180224&cacheVersion=1&api=v2&width=476&height=390)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Adding%20Wells%203.png?version=1&modificationDate=1762845180242&cacheVersion=1&api=v2&width=476&height=246)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Adding%20Wells%205.png?version=1&modificationDate=1762845180260&cacheVersion=1&api=v2&width=476&height=247)

---

## Define an Auto Update Boundary

Create an outline on your Virtual Project map where any new wells created in this boundary in the Global Project or another Virtual Project will auto populate inside your Virtual Project

1. Select the Boundary Out Line Tool by hovering you mouse over your Virtual Project name in the Virtual Project list

2. Draw your outline on your map to define your boundary and hit save

3. A new symbol will appear next to your Virtual project indicating that the boundary has been set.

From here on any new wells added inside this boundary will automatically populate in the virtual project, reducing work load and avoiding duplicates. The map boundary will always appear on the Virtual Project Map so it is clear that the boundary has been set.

![Untitled1-20250716-211503.jpg](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Untitled1-20250716-211503.jpg?version=1&modificationDate=1762845180277&cacheVersion=1&api=v2&width=279&height=347)

![Untitled2-20250716-211407.jpg](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Untitled2-20250716-211407.jpg?version=1&modificationDate=1762845180294&cacheVersion=1&api=v2&width=916&height=678)![Untitled3-20250716-211724.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532352562/Untitled3-20250716-211724.png?version=1&modificationDate=1762845180312&cacheVersion=1&api=v2&width=691&height=377)