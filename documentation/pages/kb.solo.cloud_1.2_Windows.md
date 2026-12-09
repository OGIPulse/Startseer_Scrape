# ROGII | Help Resources

Source: https://kb.solo.cloud/1.2+Windows

# **Overview**

In this section, the five different windows of StarSteer are discussed (**Geosteering, Map View, 3D View, Correlation Panel, and Slice View).** Each window behaves independently as far as objects that are displayed, but data is dynamically updated across them. Each window also has limitations in what data can be displayed. Windows can also be rearranged for efficiency on a multi-monitor setup.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Windows%20OverView.png?version=1&modificationDate=1673292649568&cacheVersion=1&api=v2&width=680&height=309)

---

# **Geosteering Window**

The main geosteering window consists of the **Geosteering Cross-Section, Horizontal Track, and Vertical Track.**

**Geosteering Cross-Section** objects: [Wells](/2.1+Wells), [Well Plans](/2.2+Well+plan), [Logs](/2.5+Logs), [Topsets](/2.10+Tops), [Interpretations](/2.3+Interpretation), [Horizons](/2.7+Horizons), [Target Line](/2.13+Target+Line), [Comments](/2.12+Comment+Box), [Images](/2.14+Image), [Polygons](/2.17+Polygons), [Grids](/2.18+Grids), [3D Models](/2.18+Grids), [Seismic](/2.23+Seismic+Data)  
**Horizontal Track**objects: [Logs](/2.5+Logs), [Image Logs](/2.11+Image+Logs), [Dynamic Logs](/2.15+Dynamic+Log), [Dynamic Image Logs](/2.16+Dynamic+Image+Log), [Topsets](/2.10+Tops)  
**Vertical Track** objects: [Logs](/2.5+Logs), [Topsets](/2.10+Tops), [Horizons](/2.7+Horizons)

![image-20260928-132555.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-132555.png?version=1&modificationDate=1790601955842&cacheVersion=1&api=v2&width=753&height=400)

**Scale bars redrawn** - the grey axis strips are gone and the values now float over the scene.

* Any window can be resized by dragging its border with the left mouse button
* Window size and number of tracks can be modified individually for each project
* Change the limits of the color legend for the filled objects by dragging on the left, middle or right of the legend bar, similar to log headers in any log track.
* To visualize color legends in the cross-section window for displayed seismic and geomodels click the Legend checkbox in the View tab
* Clicking on a well, well plan, target line, the type well header, or a formation top will highlight that object in the object tree!

---

## **Color Legends**

In StarSteer version 2024.1 , Color legend names in Geosteering View now display typelog-filled and Geomodel property names

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Legend.png?version=1&modificationDate=1714665689203&cacheVersion=1&api=v2&width=476&height=236)

# **Map View**

The **Map View** allows you to display various objects in X,Y space.  Color legends are displayed for grids along with a North arrow and scale bar.  Correlation lines can be hidden in Map View with an option in the VIEW tab.  Tops in Map View are now oriented perpendicular to the well azimuth.  Adjust transparency and lightness in the Grid Format tab for the Map View.

**Map View**objects: [Wells](/2.1+Wells), [Interpretations](/2.3+Interpretation) ([Segments](/2.9+Segments)/[Faults](/2.8+Faults)), [Topsets](/2.10+Tops), [Target Lines](/2.13+Target+Line), [Polygons](/2.17+Polygons), [Grids (Surfaces](/2.18+Grids)), [Seismic (Boundaries)](/2.17+Polygons), and [Well Correlation Lines](/5.7+Correlation+Panel).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image2023-5-12_12-52-13.png?version=1&modificationDate=1683917535927&cacheVersion=1&api=v2&width=680&height=510)

### Tip

You can select objects in the Object Tree by clicking on objects of interest in the Map View.

### Tip

Turn on tops for all wells from the group tree or individually from the object tree

You can also navigate to or highlight an object in map view quickly by right click on the object and go “Jump to …“

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Map%20Object%20Selection.gif?version=1&modificationDate=1640018824588&cacheVersion=1&api=v2&width=677&height=380)

**New to 2026.1**

1. “Jump to well”: objects like wells, polygons, grids and sticks can be quickly navigated to and centered in map view. Right click of the object on the object tree and click “Jump to…“

2. **Underlay:** Map view now can be integrated with other layers of data such as roadmap, satellite or townships. To turn on this feature in map view, under Window tab, toggle on the Underlay. **Note**: for the underlay feature to work, your current project needs to be set to a Coordinate Reference System (CRS)  
     
   Options:

   1. Cloud White (New to 2027.1 that shows your Solo Data Factory data without a Google basemap behind it.)
   2. Satellite
   3. Terrain
   4. Blank Layer

Toggle on other features such as township or counties, lands and SDF to display the wells in solo data factory.

3. Objects in map view can access to the same other objects as we have for objects in the object tree

## **New to 2027.0**

**A. Display pie charts to visualize different attribute values associated with the wells.**

1. To display pie charts in Map View, simply check the **“Fill”** checkbox in the **Attribute** **Format** tab.
2. You can then use the drop-down menu to select multiple attributes.

When you hover your mouse over a pie chart, you can view the selected attributes along with their corresponding values.

3. The size of the pie charts can be adjusted by dragging the radius control. Alternatively, you can size the pie charts dynamically based on another numerical attribute
4. You can also customize the colors of the attributes by clicking on an attribute and selecting a different color.
5. Finally, you can choose the position of the pie chart along the well, including the **Well Head, Landing Point, Mid-Lateral,** or **Bottomhole.**

**B. Color wells based on any attribute value.**

Simply select the desired wells, open the **Well Format** tab, and choose an attribute from the drop-down menu. You can then configure the color scale according to your requirements.

**C. Show and edit Images and Comments.**

You can drag and drop images to display them in Map View. Or if they already exist in the project, simply check the box next to the image that you want to display. It should be located in the cultural Layers in the object tree.

In the **Image Format** tab, select **Image Scaling** to adjust the image size and rotation. You can also modify the image’s **lightness** and **transparency**.

For more precise positioning, you can enter exact **X and Y coordinates** and specify a **rotation angle** for the image.

To display comments, similar to the Geosteering View, simply check the comment box in the **Object Tree**. You can then double-click the comment in **Map View** to edit it.

**D. Grids isolines adapt to the zoom**

The right number of lines and labels at every scale, smoothed so they no longer look angular.

**E. Lasso to edit Sticks in bulk.**

Sticks can be edited in bulk using the **Lasso Tool**. Simply select the sticks or waypoints you want to edit, then move them freely as a group

**F. Display Trajectory corridors**

You can set a corridor for your wells and display it directly in StarSteer.

In the **Well Format** tab, enter the desired **left and right corridor distances**. You can also specify an **inclination threshold**; the corridor will be displayed once the specified inclination is reached.

**G. Push a saved Map View to StarLite.**

Similar to the Geosteering View, you can now push your Map View to StarLite for visualization.

**Step 1****:** Open the Map View  
Navigate to *Window Tab > Map View. You can open unlimited map views.*

![image-20250516-143612.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20250516-143612.png?version=1&modificationDate=1747406175004&cacheVersion=1&api=v2&width=244&height=211)

**Step 2****:** Moving the Map View  
The map view can be detached from the main StarSteer window and placed on a separate screen. To detach the map view click the window in window button at the top right of the window. Next click and drag the top of the window to the preferred location. It can also be docked at different places within the StarSteer window based on user preference ([more info here](https://starsteer.atlassian.net/wiki/pages/resumedraft.action?draftId=348028978#id-1.2Windows-Detaching)).

**A**: Color legend 

**B**: North arrow

**C**: Scale bar

**D**: Depths of displayed tops

These options can be toggled on and off from the Window Tab. 

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image2025-4-28_14-11-46.png?version=1&modificationDate=1745871107791&cacheVersion=1&api=v2&width=856&height=128)

* Data that is imported into StarSteer has to be spatially defined in the same CRS for it to display accurately on the map view. For more information refer to Coordinate Reference Systems in StarSteer

![image-20260418-184220.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260418-184220.png?version=1&modificationDate=1776537742906&cacheVersion=1&api=v2&width=483&height=359)

![image-20260418-185646.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260418-185646.png?version=1&modificationDate=1776538608954&cacheVersion=1&api=v2&width=485&height=54)

![image-20260928-165449.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-165449.png?version=1&modificationDate=1790614491021&cacheVersion=1&api=v2&width=273&height=179)

![image-20260420-201906.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260420-201906.png?version=1&modificationDate=1776716349366&cacheVersion=1&api=v2&width=677&height=433)

![image-20260928-141933.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-141933.png?version=1&modificationDate=1790606479418&cacheVersion=1&api=v2&width=380&height=299)

![image-20260928-142309.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-142309.png?version=1&modificationDate=1790606479443&cacheVersion=1&api=v2&width=362&height=300)

![image-20260928-142434.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-142434.png?version=1&modificationDate=1790606479452&cacheVersion=1&api=v2&width=305&height=141)![image-20260928-145233.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-145233.png?version=1&modificationDate=1790607154355&cacheVersion=1&api=v2&width=674&height=585)

![image-20260928-162808.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-162808.png?version=1&modificationDate=1790612892206&cacheVersion=1&api=v2&width=653&height=635)

![image-20260928-164402.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-164402.png?version=1&modificationDate=1790613844117&cacheVersion=1&api=v2&width=518&height=431)

![image-20260928-164637.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-164637.png?version=1&modificationDate=1790613999108&cacheVersion=1&api=v2&width=572&height=499)

![image-20260928-170520.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-170520.png?version=1&modificationDate=1790615122221&cacheVersion=1&api=v2&width=674&height=50)

---

# **3D View**

The **3D View** allows objects to be displayed in X,Y,Z space.

**3D View**objects: [Wells](/2.1+Wells), [Interpretations](/2.3+Interpretation) ([Segments](/2.9+Segments)/[Faults](/2.8+Faults)), [Topsets](/2.10+Tops), [Polygons](/2.17+Polygons), [Grids (Surfaces)](/2.18+Grids)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/3D%20View.png?version=1&modificationDate=1673295144335&cacheVersion=1&api=v2&width=1280&height=618)

**Step 1****:** Open the 3D View.  
Navigate to *View  > 3D View.*  
  
**Step 2****:** Moving the 3D View.  
The 3D view can be detached from the main StarSteer window and placed on a separate screen. To detach the 3D view click the window in window button at the top right of the window. It can also be docked within the StarSteer window based on user preference ([more info here](https://starsteer.atlassian.net/wiki/pages/resumedraft.action?draftId=348028978#id-1.2Windows-Detaching))

* Data that is imported into StarSteer has to be spatially defined in the same CRS for it to display accurately on the 3D view. For more information refer to Coordinate Reference Systems in StarSteer

HOT KEYS

R: Rotational Center - when selected allows you to choose a point to anchor the view window at  
P: Pan - allows you to move the viewed area (clicking on you scroll wheel, will have the same effect)  
Esc : Pointer - allows you to tilt and rotate about the windows rotational center  
Zoom +/-: Scroll wheel

NOTE: Measurement tool is not available for use in the 3D Viewer at this time.

New to 2027: 3D view is significantly enhanced with visible contour lines, horizons, topsets and objects label.

![image-20260928-193723.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20260928-193723.png?version=1&modificationDate=1790624244912&cacheVersion=1&api=v2&width=906&height=758)

---

# **Correlation Panel**

The **Correlation Panel** allows users to create multiple cross-sections of typewells and lateral wells for easier visualization of data and manipulation of tops. For more information on the **Correlation Panel,** see [Section 5.7](/5.7+Correlation+Panel).

**Correlation Panel**objects: [Wells](/2.1+Wells), [Topsets](/2.10+Tops), [Logs](/2.5+Logs). and [Grids](/2.18+Grids).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Correlation%20Panel%20.png?version=1&modificationDate=1673299229484&cacheVersion=1&api=v2&width=680&height=328)

**Step 1****:** Open the Correlation Panel.  
Navigate to *View > Correlation Panel.*

To create multiple cross sections simply navigate to the window tab>Correlation Panel>Create New  
  
**Step 2****:** Moving the Correlation Panel.  
The Correlation Panel can be detached from the main StarSteer window and placed on a separate screen. To detach the Correlation Panel click the window in window button at the top right of the window. It can also be docked within the StarSteer window based on user preference ([more info here](https://starsteer.atlassian.net/wiki/pages/resumedraft.action?draftId=348028978#id-1.2Windows-Detaching)).

Correlation Panels can be given **custom names**. Double-click on the Correlation Panel tab to change the name.

---

# **Slice Window**

Introducing a new window where you can display a cross-section along any line  
  
**Display laterals, typewells, well plans, polygons, and grid slices**

![15be813e-da7b-428c-93f5-50e5abfd2dea.jpg](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/15be813e-da7b-428c-93f5-50e5abfd2dea.jpg?version=1&modificationDate=1757004528809&cacheVersion=1&api=v2&width=606&height=340)![image-20250904-164611.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image-20250904-164611.png?version=1&modificationDate=1757004377697&cacheVersion=1&api=v2&width=606&height=351)

**Step 1****:** Open the Map View.  
Navigate to *Window> Slice Lines.*

To create multiple cross sections simply navigate to the window tab>Correlation Panel>+(Plus Sign)  
  
**Step 2****:** Ediitng the Slice Line.  
To edit the slice line click the pencil in window button at the top ribbon.   
  
**Step 3****:** Once Slice Line is made, double click in space. Slice Window will pop up

Once Slice View is open.

Projection distance option to filter objects beyond a specified distance

* Slice View supports polygon display with and without elevation. Zero-elevation polygons appear as vertical boundaries, while 3D polygons project onto the slice plane and can be edited interactively.
* Right-click the stick to create a synced Slice View as you move it. You can also edit the stick directly from the Slice View.

## Trajectory Intersection Markers

After creating a Slice View, the Slice Line will intersect objects at certain points on well paths, as can be seen in Map View. In Slice View, this is denoted by black squares along the well path. This helps distinguish true intersections from the projection.

![Slice View Icons.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Slice%20View%20Icons.png?version=1&modificationDate=1766515315636&cacheVersion=1&api=v2&width=605&height=438)

# **Window Navigation**

Navigating in StarSteer can be fully done with the use of an external mouse. The following controls hold true for the Geosteering Window (cross-section/vertical/horizontal track), Map View, and 3D View:

**Zoom in (Ctrl++):** Scroll wheel forward  
**Zoom out (Ctrl+-):** Scroll wheel backward  
**Fine zoom (F+Left Mouse button):** Move forward and backward  
**Pan (P):** Click center mouse button (scroll wheel), hold, move mouse  
**Rotation Center (R):** 3D View only. Defines the point which the window rotates around.   
**Default/Pointed Tool (ESC)**

Alternatively, individual tools exist within the context menu of each window. Right click on the respective window and select the tool from the context menu.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/context%20windows.png?version=1&modificationDate=1599500616783&cacheVersion=1&api=v2&width=680&height=387)

* When objects are turned on in the Object Tree and are not visible in the respective window try choosing "Show all" from the context menu. Sometimes objects are spatially referenced incorrectly and display far way from the current area of interest.

---

# **Displaying Objects in Windows**

Each window (Geosteering Window, Map View, 3D View) behaves independently as far as which objects are displayed. To display objects in a specific window, click on the window to make it active and then select the objects in the Object Tree to make them display. This allows you to display different objects in the geosteering window vs map view vs 3D view to best suit your geosteering needs. Certain objects cannot be displayed in all windows (these objects will not have a check box next to them in the object tree when a certain window is selected). Refer to the individual sections of each window in this manual to see the limitations. All three windows are dynamically linked with the data displayed (i.e. if a change is made to a segment in geosteering mode then the change will be automatically updated in all three windows).

**Geosteering Window Active:**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/1.2.5DisplayingObjectsInWindows_Geosteering_2020.3.png?version=1&modificationDate=1599501468503&cacheVersion=1&api=v2&width=680&height=366)

**Map View Active:***Notice objects without a checkbox in the Object Tree that cannot be displayed.*

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/1.2.5DisplayingObjectsInWindows_Maps_2020.3.png?version=1&modificationDate=1599501503648&cacheVersion=1&api=v2&width=680&height=366)

**Drag & Drop:** Individual objects can also be dragged from the Object Tree and dropped into any of the three windows or tracks to be displayed. Hold CTRL and drag and drop the same log onto multiple horizontal or vertical tracks.

**Multi-select:** Use the CTRL or SHIFT key to select multiple objects at once in the Object Tree to batch select on/off on each window!

---

# **Adding/Removing Vertical or Horizontal Track**

It is possible to add any number of horizontal and vertical tracks to display logs. To add a track, simply right-click in either the horizontal or vertical track and select "Add track" from the context menu. Select "Remove track" from the context menu to remove a specific track.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/1.2.4AddTrack_2020.3.png?version=1&modificationDate=1599500993965&cacheVersion=1&api=v2&width=646&height=399)

Tracks in both the horizontal and vertical correlations windows can be re-sized by dragging the track boundary.  Double clicking on the track boundary will re-set the track widths to be equidistant from each other.

---

# **Detaching/Attaching Windows**

Each of the four windows (Geosteering Window, Map View, 3D View, Correlation Panel) can be docked at different places within the main StarSteer window or be detached to be viewed on multiple monitors. To detach one of the windows click the window in window button at the top right of the respective window. It will now overlay the main geosteering window. To reattach it to a different location, click the top of the window frame and drag it to the position you would like to attach it. The main StarSteer window will rearrange the other windows and show a light blue background placeholder to where the detached window will snap (see video below). Additionally you can navigate to the redock button in the Tools tab and it will transfer the active window to a tabbed position with the main geosteering window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/redock.png?version=1&modificationDate=1599501579503&cacheVersion=1&api=v2&width=213&height=129)

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/detachwindows.mp4)

You can also double-click the top of the window frame of each respective window to quickly detach it. Once detached, simply double-click the top of the window frame again and it will snap back into place!

---

# **Status Bar**

The status bar is located at the bottom of the screen and becomes active whenever the mouse hovers over the geosteering window, map view, 3D view, and the correlation windows. When hovered over the wellbore trajectory in any window, data associated with that specific MD will be displayed (VS, MD, Incl, AZ, DLS, TVD, TVDSS, TVT, N/S, E/W, X, Y). When certain objects are selected (segments, target lines, ruler tool) additional data is displayed at the bottom right of the screen.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/StatusBar_2020.3.png?version=1&modificationDate=1599501792910&cacheVersion=1&api=v2&width=680&height=366)

# **Different Mode for each Window**

Each **window** can have a different **mode**, like geosteering or well correlation, allowing for simultaneous work in various modes without switching. Mapping Mode can be accessed anytime, having its own ribbon tab.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/image2024-9-10_8-48-39.png?version=1&modificationDate=1725979721559&cacheVersion=1&api=v2&width=557&height=427)

# **Slice Along**

Slice grids, seismic, or 3D models in the geosteering view with the  **Slice along** option in the geosteering view ribbon, instead of the previous individual object settings.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/348028978/Slice%20Along.png?version=1&modificationDate=1725979967278&cacheVersion=1&api=v2&width=680&height=392)