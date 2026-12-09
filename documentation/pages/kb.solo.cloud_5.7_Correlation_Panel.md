# ROGII | Help Resources

Source: https://kb.solo.cloud/5.7+Correlation+Panel

# **Getting Started**

The **Correlation Panel** allows for illustration of multiple typewells, laterals, and associated logs simultaneously in a cross-section view. In this window the user can:

* View data in relation to each other.
* More confidently pick and adjust tops based on correlating stratum signatures.
* Evaluate structural changes.
* Pick Casing and Coring points.
* Anticipate the next horizons based on geo-progs.
* Flatten on tops and evaluate thickness changes of the formation.
* Create [Ghost](#) logs to allow for easy and direct comparison
* Employ the **Auto Tops** algorithm to quickly and easily pick tops and make correlations

Skip to the bottom to [watch a video of the Correlation Panel](#) in action

---

# **Navigating the Correlation Panel Window**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2025-5-16_9-13-52.png?version=1&modificationDate=1747408434840&cacheVersion=1&api=v2&width=862&height=125)

To Create a new Correlation Panel Window go to: Window *>Correlation Panel or create in map view from Correlation Mode*

The Correlation Panel supports the following functionality:

* Supports any number of wells (lateral/typewell) and logs.
* Supports the creation of multiple correlation windows.
* Rename correlation lines
* Drag and drop wells, logs, and tops from the object tree.
* Logarithmic log scales.
* Scales: supports MD, TVD, TVDSS, and TVT.
* Interactive log scaling.
* Context menu in the vertical tracks.
* Add/edit tops.
* Flattening based on an individual top.
* Displaying Top Depths in the depth track
* Display image logs and their "smiles/frowns" in MD scale
* [Ghost mode](#)
* Auto Tops Correlation
* Displaying Zones
* Displaying Attributes

**Tip:**

To change the sequence of wells, turn them on and off in the order you would like in the Object Tree. Additionally, you can drag and drop them from the Object Tree, or drag them into position within the Correlation Panel. If you would like to rearrange wells already placed in the correlation panel, click the left mouse button and drag on top of another well to displace one well with another.  
Alternatively, in Correlation Mode and in Map view, the nodes for the wells can be rearranged to match the order you need.

---

# **View**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2020-9-9_17-4-0.png?version=1&modificationDate=1599692642001&cacheVersion=1&api=v2&width=603&height=657)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/survey%20position.png?version=1&modificationDate=1658959036255&cacheVersion=1&api=v2&width=382&height=373)

1. **Vertical Scroll Bar**: For easy depth tracking
2. **Horizontal Zoom**: For easily visualizing many wells next to each other simultaneously  
   **Fine Zoom Hot Key:**Hold down F+Left Mouse button while dragging to change the scale at a slower rate.
3. **Last Survey Position/Bit Projection**: When viewing in TVD, TVDSS, or TVT scale, the last survey position or bit projection (if used) is denoted by a red arrow in the vertical depth track.  In TVT scale this is tied to the Starred Interpretation.  
     
   **Pan tool:** Now you can use the middle scroll wheel of your mouse to Pan vertically and horizontally on the Correlation Panel. Click mouse scroll wheel, hold, and move the mouse to Pan. You can also click "**P**" on your keyboard to activate the Pan tool.

**Tip:**

Change the name of a Correlation Panel by double-clicking on its associated tab in the dock.

**Tip:**

Turn on tops for all wells from the group tree or individually from the object tree

---

# **Well Correlation Lines (Map View)**

---

## **Viewing Data**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/Renaming%20Tops%20Group%20Tree.gif?version=1&modificationDate=1683825249510&cacheVersion=1&api=v2&width=1280&height=720)

**Using the Group Tree**

* If you want the same log/top/topset added to every well in the correlation panel you can add it with one "click".  
  This can be repeated for multiple logs.

**Top Group Formatting.**

* Clean up tops in the project by renaming logs/topset or top groups
* Assign consistent names and colors to the whole group with the same name.
* Individual formats can still be changed in the object tree.

**New to 2026.1:** Identical tops from differently named topsets are now linked in the Correlation Panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2023-1-16_11-24-39.png?version=1&modificationDate=1673893480595&cacheVersion=1&api=v2&width=861&height=506)

**Using the Object Tree**

Logs can also be added to the correlation panel from the object tree.  This functionality allows users to have customized log configurations for individual wells.

Adding curves to wells:

* Find the well you want to add a curve to in the object tree (single click on the header of the well)
* Click on the curves you want displayed

Note: If you want to make all the logs look the same as one that you have, right click in the log track of the well you like and select "Apply to all"

![image-20260924-025550.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image-20260924-025550.png?version=1&modificationDate=1790218553991&cacheVersion=1&api=v2&width=196&height=204)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/tops%20in%20correlation%202024.2.png?version=2&modificationDate=1726165927656&cacheVersion=1&api=v2&width=514&height=399)

### **Tops fill**

Users can add a color and pattern fill to their tops in the correlation panel. Fill will be added from the chosen top until the next displayed top in the correlation panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/2024-12-10_08-44-49.jpg?version=1&modificationDate=1733845513129&cacheVersion=1&api=v2&width=300&height=664)

### **Horizon Fill**

Users can add a color and pattern fill to their horizons in the correlation panel. Fill will be added from the chosen horizon until the next displayed horizon in the correlation panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/1.jpg?version=1&modificationDate=1733845604009&cacheVersion=1&api=v2&width=300&height=847)

### **Comments**

Users can now display comments in the Correlation Panel.

![image-20250904-163122.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image-20250904-163122.png?version=1&modificationDate=1757003487424&cacheVersion=1&api=v2&width=413&height=554)

### **Numerical Value**

Users can now display logs and their numerical values at once.

## **Image Logs**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image%20(9).png?version=1&modificationDate=1673889004189&cacheVersion=1&api=v2&width=708&height=733)

Import Images logs for use in the correlation panel.  
You can now view the smiles and frowns of your logs!

* By entering **Well Correlation Mode** image tops can be adjusted

Note: At this time, Image log interpretations cannot be performed from the correlation mode

## **Grids**

Grids play an important part in any geoscience workflow. They help us to QA/QC our mapping, as well as visualize any changes that may be occurring in the subsurface as we drill.   
  
In order to view grids in the correlation panel we must ensure that:  
  
1: The well or typewell has survey data, otherwise grids won't display as their is no subsurface or "Z" value to reference them to.

2.: That the well or typewell has location data and lies within the boundaries of the grid.

Once the above criteria are met, users can simply click on their grids from the object tree while working in the correlation panel and see their grids appear.   
  
The image to the right depicts how grids can be displayed within the correlation panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2021-12-22_11-36-28.png?version=1&modificationDate=1640198190837&cacheVersion=1&api=v2&width=850&height=297)

## **Horizons**

Display horizons in the correlation panel in 2024.2. Horizons are displayed in the correlation panel with the horizon symbol. User can view where wellbore will intersect these horizons while landing the well. Horizons will be displayed in the log track with faint lines in the log track based on an extension to target line or well plan.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/correlation%20panel%202024.2.png?version=2&modificationDate=1726164388730&cacheVersion=1&api=v2&width=473&height=634)

## **Zones and Attributes**

Display zones and attributes in the correlation panel. Toggle zone and attribute objects on/off from the object tree. Choose to display all on one track or on separate tracks.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/zones.png?version=1&modificationDate=1747408930787&cacheVersion=1&api=v2&width=815&height=525)

---

# **Depth Tracks**

# **Notes about Depth Track and Projection in the Correlation Panel**

The Correlation panel is a great tool for visualizing isopachs, tops, correlations, structure, and overall changes in wells across an area.  
  
However, with the introduction of the correlation panel's TVT scale, there are some important features for our users to keep in mind.

## **TVT Scale**

TVT scale is a great new addition to the correlation panel. It helps users visualize wells in TVT ( True Vertical Thickness) space while comparing it to the other scales available.   
  
A couple of important things to note:  
  
Wells are projected in TVT by Starred interpretation. Please be sure to assign a **Starred interpretation** when projecting wells in TVT space.   
  
NOTE: In deviated wells, log data will not display above the Interpretation Start point.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/starred%20vs%20unstarred-%202.png?version=1&modificationDate=1639608843971&cacheVersion=1&api=v2&width=964&height=399)

## **TypeWells in TVT**

Typewells are an important part of any workflow in StarSteer. Now with the added TVT (True Vertical Thickness) scale, even more so.   
  
When dealing with Typewells, it is important to note that the TVT of the typewell is equal to its TVD.   
  
The image on the right depicts this as the tops displayed, have the exact same depth regardless of TVT or TVD.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2021-12-17_14-5-53.png?version=1&modificationDate=1639775154548&cacheVersion=1&api=v2&width=250&height=356)

## Distance Labels

Display the distance between tops, grids, horizons, and wellheads in the Correlation Panel.

1. Open a Correlation Panel Window
2. Check “Distance” then click the dropdown and select:

* Wellheads
* Tops
* Horizons
* Grids

3. Distance labels will show next to the object chosen. Pictured: Tops.

![CP Distances Step 1-3.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/CP%20Distances%20Step%201-3.png?version=1&modificationDate=1765995325502&cacheVersion=1&api=v2&width=606&height=392)

---

# **Editing the Correlation Panel Window**

## **Move tracks**

Drag tracks into a new order in the Correlation Panel and the Geosteering window.   
Hold **Shift** while dragging or resizing to apply the change to every displayed well at once, or **use the "to all wells" icon** to add, remove or reconfigure tracks across all wells in one click.

![8e401cd5-ec19-4707-935e-6b2a3091b270.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/8e401cd5-ec19-4707-935e-6b2a3091b270.png?version=1&modificationDate=1790569922898&cacheVersion=1&api=v2&width=606&height=399)

---

# **Ghost Mode**

The Ghost Mode is an exciting feature that allows users to easily select a section of a well, and directly compare it against another by overlapping or "Ghosting" one log on top of another.

### **Enable / Disable Ghost Mode**

**1**. **Enable:** To enable ghost mode, users can simply right-click on any of the logs in their correlation panel and at the bottom of the window that appears, will have the option of turning Ghost mode on and off. Alternatively, press **H**.Users will know that they have successfully enabled Ghost once a checkmark appears to the left of the Ghost in the window.  
  
  
**2.** **Disable:** To disable ghost mode, users can simply click on the X in the top right-hand corner of the ghost window. This will exit out of the current Ghost session.   
Notice that when users right-click on a track after exiting, the Ghost feature will no longer be selected.   
To create another ghost window, users can right-click on any of the log tracks and select Ghost from the window that appears. 

Grid projections will also be copied over in Ghost Mode. Ghost area now moves and zooms in sync with the Correlation Panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2023-1-5_14-36-8.png?version=1&modificationDate=1672954569907&cacheVersion=1&api=v2&width=203&height=153)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2022-4-13_7-27-7.png?version=1&modificationDate=1649856428174&cacheVersion=1&api=v2&width=225&height=402)

### **Functionality**

**1. Creating the Ghost Window**  
  
Once the Ghost mode has been enabled in the correlation panel users can create a Ghost window by simply left-clicking and holding their mouse and dragging over the desired section of the log to create a Ghost window of the log.   
  
This will then create a duplicate of the log selection in a new window outlined with a dashed border.   
  
From here users can left click and hold to drag the window for a direct comparison against any of the other logs displayed within the correlation panel.   
  
**2. Resizing**  
  
Once the window has been created, users can resize the window at any time by simply clicking and dragging on any of the square nodes on the border of the ghost window. 

**3. Inverting**

Once a ghost window has been created, users can vertically invert the ghost log (ie. flip) by clicking and dragging either the middle top or middle bottom nodes.

This can be especially useful if a fault has been encountered or for modeling what the stratigraphy would look like if overturned.   
  
**4. Exiting**

Users can exit the Ghost window by clicking the X in the top right-hand corner of the Ghost window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2020-9-10_14-56-42.png?version=1&modificationDate=1599771404541&cacheVersion=1&api=v2&width=400&height=319)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2020-9-10_14-57-11.png?version=1&modificationDate=1599771433205&cacheVersion=1&api=v2&width=500&height=306)

### **Picking Tops While in Ghost Mode**

A great feature of Ghost mode is the ability to pick tops while the Ghost is enabled. The following describes the steps to easily pick tops while in Ghost mode. 

**Warning:**

### You must be in [**Well Correlation** **Mode**](/5.8+Well+Correlation+Mode) to pick tops.

Note:   
  
1. Enable ghost mode, and create a ghost over the portion of the well which you would like to correlate.  
  
2. Make sure the for the well you've created a ghost for, that it already has a few tops picked within the ghost window.  
  
3. Click and drag the ghost over to the new well that you wish to pick tops for.

4. Once the ghost lined up with the top you want to pick, simply hover the mouse over any of the tops within the ghost window. An opposing arrows icon will appear, then double click on the top, and voila! The new top has now been picked on the new well.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2020-9-11_10-30-31.png?version=1&modificationDate=1599841833347&cacheVersion=1&api=v2&width=600&height=446)

---

# **Tops**

**Warning:**

### You must be in [**Well Correlation** **Mode**](/5.8+Well+Correlation+Mode) to pick tops.

## **Set Active Top**

 To set a top as active. Go to the object tree and select the top of interest within the **TopSet** of the **Active Well**. Right-click and select set active, or double-click on the top in the object tree. Users can also simply select the active top by clicking on the top in the correlation panel.

Only tops of the active well may be set as active for quick top selection.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/cp4.png?version=2&modificationDate=1557782044484&cacheVersion=1&api=v2&width=1187&height=649)

To Create a new top:

* Right-click topset > new > top to create a top. In the object tree define MD value of the new top in the topset spreadsheet by right-clicking topset > spreadsheet.
* Or, Double click desired position on the Well Track. This will create a new Top under the respective well.

The new top will assume the name of the current active top if selected in the correlation window. You will want to rename this top int he object tree if it is not applicable.

To add/remove/delete existing tops in the tracks:

* Drag and drop lateral/typewell tops from the object tree under the respective well in the panel.
* Toggle on/off lateral/typewell tops in the object tree to remove them.
* Right-click on the top within the track to delete a top.

To edit Tops in the tracks:

* Click on the lateral/typewell Top in the track - hold left mouse button - slide to the desired position. Release mouse.
* Top data will be changed automatically in the Topset spreadsheet.

If tops are adjusted associated horizons must be recreated. To do this delete previous horizons in the interpretation. Then right-click topsets of linked typewell>Create Horizons.

To Flatten on a top:

* **Step 1:** Double click on the Well Top in the Correlation Panel.

**Starting with StarSteer 2027.1, you can select an existing top name from the project**

Make top names in your project consistent: right-click to pick a top name already in the project.

## **Picking Tops with Trajectory Wraps**

![af052dea-1522-4430-8abc-95b4c8e4f723.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/af052dea-1522-4430-8abc-95b4c8e4f723.png?version=2&modificationDate=1790310070355&cacheVersion=1&api=v2&width=582&height=794)

With the addition of the TVT scale in the correlation comes a brand new feature designed for making our users' lives easier.   
  
Users will now notice that when their correlation panels are set to TVT as the default scale, the well will "wrap" upon itself, especially if the interpretation has the well overlying the same section numerous times.   
  
With the TVT scale and wrap we are now able to pick tops once within the "wrapped" section and have that top picked numerous times along the lateral wherever the well has crossed the "wrapped" top pick.   
  
Please see the diagram to the right for an illustration of how this process works.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/tvt%20correlation%20wrap.png?version=1&modificationDate=1640023503663&cacheVersion=1&api=v2&width=989&height=399)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/Top%20picking%20in%20TVT%20wrap.png?version=1&modificationDate=1640024168567&cacheVersion=1&api=v2&width=665&height=399)

# **Auto Tops (Legacy: Assisted Correlation)**

Assisted correlation or "**Auto Tops**" is a great feature for quickly and easily taking top picks from one well and with the click of a button, automatically picking and generating those exact same tops across the wells in your correlation panel. Using the [**GeoAssist**](/GeoAssist) module as a foundation, the Auto Tops feature borrows the same principles and algorithm from the [Assisted Geosteering](/5.3+Auto+Steer) mode to drastically improve your top picks and correlation projects.

An active [GeoAssist](/GeoAssist) License is needed in order to access the Auto Tops feature in the Correlation Panel.

For a step-by-step guide on how to enable the Auto Tops correlation, please follow the steps below. 

In order to use the Auto Tops feature on Typewells, the Typewells **must have a Trajectory** (ie Survey file) loaded.

1. Select your wells and logs for the correlation panel
2. Ensure one of the wells displayed in the correlation panel has a Topset loaded in

   **Warning:**

   ### You must be in [**Well Correlation** **Mode**](/5.8+Well+Correlation+Mode) before Auto Tops can run.
3. From the well with the loaded Topset right-click in the track and select Auto Top Picking  
    Choose between:

   1. Auto "\_\_\_\_" log correlation:   
      This option allows the algorithm to "auto-detect" the logs loaded into the correlation panel regardless of differences in naming conventions (ie GR, GRAX, Gamma, Gamma Ray) to run the Auto Tops Correlation on.
   2. Log selection Ex GR: If all of your wells loaded into the correlation panel have the exact same log and exact same naming convention (ie. spelling and spacing) then select this option to run your Auto Tops correlation.   
      Note: For any logs that deviate from the selected naming, the Auto Tops correlation **will not run** for those wells with naming deviating from the selection.
4. Once you've selected the option to execute the Auto Tops correlation, the current status of the Auto Tops progress will be displayed at the top and center of your StarSteer window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2021-9-1_13-51-46.png?version=1&modificationDate=1630525908258&cacheVersion=1&api=v2&width=600&height=304)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image2021-9-1_15-55-57.png?version=1&modificationDate=1630533360063&cacheVersion=1&api=v2&width=600&height=286)

**Auto Tops Technology in Action!**  
  
The short clip to the right depicts the power of the Auto Tops feature in Action!

[
Your browser does not support the HTML5 video element
](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/Assisted Tops Correlation - For Giff 1.5X Speed.mp4)

---

# **Adding Color Fill**

### **How to Add color fill to the Correlation Panel**

---

# Correlation Panel Templates

All formatting applied to a vertical track in the Correlation Panel can be saved as a layout template in the Template Library. This makes it easy for users to share their formatting with colleagues.

* Save a well’s full visual configuration – logs, scales, colors, and track settings – as a reusable layout.
* Apply layouts to individual wells via drag-and-drop or to all wells using the context menu.
* Layouts appear as a separate section in the tree for quick access.
* Make layouts public so they are available to all users in global and virtual projects.

1. Right click vertical track of the well you want to create a Template from, and select “Save as New Layout”

![CP Template Step 1.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/CP%20Template%20Step%201.png?version=1&modificationDate=1765992043439&cacheVersion=1&api=v2&width=606&height=626)

2. The Layout will appear in the “Template Library” panel under “Correlation Panel Layouts”
3. To apply the layout, open a new Correlation Panel with the wells that you want to apply the formatting, then right click the layout, and select “Apply to the Active Window”. Drag and drop the Layout onto the vertical track of a well in a Correlation Panel to apply to only one well.
4. Click “Set Public” if you want to share this layout with colleagues in a Virtual or Global project
5. Export the layout so you can share it with a colleague or reuse it in other projects, by importing it via the “**Import Layout**” option after right-clicking on Correlation Panel Layouts.
6. Delete Layout
7. Rename Layout
8. Access the spreadsheet of the layouts and **manage** them. There, you can manage the tracks, their scales, the objects displayed in each track (logs, image logs, and tops), and their formats.

![image-20260419-102659.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image-20260419-102659.png?version=1&modificationDate=1776594425809&cacheVersion=1&api=v2&width=376&height=189)![image-20260419-103547.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image-20260419-103547.png?version=1&modificationDate=1776594951318&cacheVersion=1&api=v2&width=368&height=106)![image-20260419-110316.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1382613059/image-20260419-110316.png?version=1&modificationDate=1776596600230&cacheVersion=1&api=v2&width=668&height=356)

---

# Correlation Panel Video

<https://www.youtube.com/watch?v=pyrFDPXSkhw>