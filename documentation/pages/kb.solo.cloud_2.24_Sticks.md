# ROGII | Help Resources

Source: https://kb.solo.cloud/2.24+Sticks

# **Sticks Overview**

Sticks are a new object in StarSteer 2023.1 and can be created in [Well Planning Mode](https://kb.solo.cloud/5.9+Well+Planning). Sticks represent the horizontal portion of a new well from the landing point to TD. A surface hole location can be added to the sticks to include a vertical and curve section of a planned well.

---

## **Stick Creation**

Sticks are created by adding a new area in the [Well Planning Mode](https://kb.solo.cloud/5.9+Well+Planning).

Users can set:

1. The length of the stick
2. The distance between sticks in a new area
3. The buffer distance around the sicks in a given area

   1. Right now, the long and short sides of the buffer area cannot be changes independently. This feature will be coming in a future release.
4. To determine the number of sticks that can be in a new area users can:

   1. A specific spacing between sticks in an area and StarSteer will determine how many sticks can be in the area
   2. A desired number of sticks in an area and StarSteer will determine the necessary spacing
5. The azimuth of the sticks.
6. The TVDSS value of the sticks.

Click the check mark in the top right part of the area to accept the new are with sticks.

The units for the values are determined by the project units set in your [project settings](https://kb.solo.cloud/9.+Project+Settings).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/Well%20Planning%20-%20Stick%20Creation.png?version=1&modificationDate=1687185354889&cacheVersion=1&api=v2&width=960&height=146)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/Sticks%20-%20Stick%20Creation%20-%20check%20box.png?version=1&modificationDate=1687192306241&cacheVersion=1&api=v2&width=238&height=567)

# Stick Format

Once a new are with sticks is created, the sticks are housed in the [object tree](https://kb.solo.cloud/1.1+Object+Tree). Each area created will be labelled as a pad with the amount of sticks. The default stick name is Stick followed by a number starting with 1 and increasing left to right in the area. The name of sticks and the pad can be changed by right clicking on the object in the object tree and clicking rename.

![image-20250903-065945.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-065945.png?version=1&modificationDate=1756882787897&cacheVersion=1&api=v2&width=684&height=132)

**1.** **Format**  
**Line**: Allows users to customize how the wellbore is displayed. the Line option allows users to change the color of the stick, change the thickness and also the style.   
**Text Size:** When selected allows users to change the text size of the stick label.  
**Label:** Selecting this will display the label of the Stick.   
  
**2.** **Stick**  
**Stick spreadsheet:**View and edit the data associated with the stick (X, Y, TVDSS, TVD, INC, AZIM, LENGHT, Point Type and DLS for the trajectory).

**3.** **Edit**  
**Edit Stick:** Click the "Edit Stick" button, it enables to modify the stick, by adding, deleting or moving SHL, LP, way points and TD.  
  
**4.** **Corridor** **( Displayed only in map view)**  
**Fill:** Add corridor around sticks to avoid collisions and fill it with a color.  
**Width:** Manually enter a value to define the width of the corridor.

**5.** **Well Plan****(New to 2025.2)**  
**Trajectory:**  When selected, this option allows users to display the trajectory in both the map view and the geosteering cross-section, providing full path control and enabling real-time preview of the results.  
**DLS:** Set the maximum allowed dog-leg severity. Click on the checkbox and define the achievable DLS. you can also disable it or reset DLS.  
**Step MD:** It gives users the ability to define the measured depth step rate.  
  
**6.** **Well**  
**Create well**: Click on “Create Well” to create a well from the planned Stick.

---

## **Sticks Operations**

**New to 2024.1**- Lets you quickly adjust the position of one or more sticks at once

From this tab you can:

1. A new surface hole location will appear directly behind the stick. This can be edited using Sticks Edit function (see below)
2. Flip values from landing point to TD for selected sticks.
3. Specify depth values for the stick using one of the following methods:

   1. Between grids: choose two grids from your project and project the stick in between them
   2. Distance: specify a distance to grid to set landing point. Positive numbers place stick about grid and negative numbers set stick below grid.
   3. TVDSS: set stick to a certain TVDSS value
4. After choosing or modifying Z values for stick hit "Apply Z" to modify the values in Sticks spreadsheet.

**New to 2026.1** - new functionality in Operation tabs to create multiple complex sticks:

* instantly between two existing ones (see video).
* complex fish bone sticks within a defined area:

1. Choose “Fishbones”
2. Choose the parameters for the fishbone layout. See the instance changes on map view to adjust your parameters
3. Define the polygon to contain your sticks.
4. Click to generate sticks.

![image-20250903-091250.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-091250.png?version=1&modificationDate=1756890772741&cacheVersion=1&api=v2&width=639&height=128)

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/2026-04-13_11-10-39.mp4)

![image-20260416-174713.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20260416-174713.png?version=1&modificationDate=1776361635568&cacheVersion=1&api=v2&width=485&height=83)

---

## **Sticks Editing**

**New to 2024.1**- Edit sticks and add waypoints/surface hole location directly in Map View

#### **New to 2025.2**- Double-click on the stick in the map view or the geosteering cross-section to edit it.

Right click on your stick and enable editing- editing not possible when in Well Planning mode. Once enabled you will be able to set a surface hole location and waypoint directly onto your stick.

Set/modify Surface Hole Location by clicking on the orange dot that appears at the start of the stick.  
Add/modify waypoints by clicking and dragging on white dots that appear when cursor is hovered over the stick.  
  
**New to 2024.1**- Display and edit sticks by adding, deleting or moving LP, TD, and  way points in Geosteering View.  
  
       \* Right click on the stick → Edit stick.  
       \* Add/move waypoints by clicking and dragging on white dots that appear when cursor is hovered over the stick.  
       \* Delete way point by right clicking on it → Delete.

For correct projection, make sure that the Grid Slicing option in the View Tab is selected for the stick you are editing.

**New in version 2025.2: Display sticks with their trajectories in both the map view and geosteering cross section for full path control and real-time result preview by enabling the option in the stick format Tab.**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/Sticks%20editing-KBV2.gif?version=1&modificationDate=1714594979383&cacheVersion=1&api=v2&width=720&height=387)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/Untitled%20Project01.gif?version=2&modificationDate=1724335438717&cacheVersion=1&api=v2&width=856&height=452)![image-20250903-094455.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-094455.png?version=1&modificationDate=1756892697393&cacheVersion=1&api=v2&width=876&height=355)

---

## **Stick Spreadsheet**

The stick spreadsheet gives the:

1. Surface Hole Location (SHL): The X, Y, and TVDSS values will be blank and filled in yellow when the spreadsheet is initially opened and needs to be specified by the user.

   1. The surface hole location's values can be copy and pasted into each of the stick's spreadsheets. The specified SHL will be shown by a dot in the map view where each stick will radiate from.
2. Landing Point (LP): The X and Y locations represent the start of the horizontal part of the planned well. The TVDSS can be updated by the user.

   1. When TVDSS is changed, the TVD automatically changes. The length,  inclination, azimuth, and TVD will update when the X, Y, and TVDSS of the SHL is set.
3. Way points (WPi) : The X and Y represent the location of the waypoints and can be edited in the spreadsheet, in map view or in geosteering view. Once edited the other parameters will be updated in the spreadsheet.
4. 1. Total Depth (TD): The X and Y locations represent the location of the toe of the well. The azimuth of a single stick can be changed in the azimuth box of the TD row.

      1. When TVDSS is changed, the TVD automatically changes. The TVD will update when the X, Y, and TVDSS of the SHL is set.
5. VS: A new column in the Stick spreadsheet calculates the distance along azimuth VS from SHL to TD

**Stick Length** is a new column in **StarSteer 2024.2** the stick spreadsheet. It is similar to MD for trajectories and is available for editing

**New in version 2025.2:** Additional trajectory details have been added to the stick spreadsheet. **MD**, **Inclination**, **Azimuth (GN)**, and **DLS** are now automatically calculated for each point based on the stick properties.

**DLS** can also be manually edited for each waypoint, offering greater control over the well path.

Additionally, you can now choose how the trajectory passes through the **Landing Point (LP)** and **Way Point (WP)** using one of the following three options:

* **Honor Pre**: The trajectory will pass through the waypoint following the preceding stick segment.
* **Honor Post**: The trajectory will pass through the waypoint following the subsequent stick segment.
* **Smooth**: The trajectory will smoothly pass through the waypoint, creating a continuous curve between stick segments.

![image-20250903-103637.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-103637.png?version=1&modificationDate=1756895799551&cacheVersion=1&api=v2&width=629&height=459)

You can also open a full **spreadsheet for multiple** selected sticks or stick folders.

![image-20250428-183644.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250428-183644.png?version=1&modificationDate=1745865406685&cacheVersion=1&api=v2&width=868&height=357)![image-20250903-095410.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-095410.png?version=1&modificationDate=1756893252060&cacheVersion=1&api=v2&width=620&height=296)![image-20250903-094939.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-094939.png?version=1&modificationDate=1756892981237&cacheVersion=1&api=v2&width=876&height=198)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image2024-8-26_12-16-37.png?version=1&modificationDate=1724663806357&cacheVersion=1&api=v2&width=680&height=291)

---

## **Creating [Wells](https://kb.solo.cloud/2.1+Wells) from Sticks**

Once all the stick variables have been set for each stick, the user can right click on the stick and create a new horizontal well from it. The stick will remain in the Stick folder in the object tree and a new object with the same name will be added to the Wells folder.  Alternatively, you can click on Create Well in the Stick Format Tab.

![image-20250903-085938.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/image-20250903-085938.png?version=1&modificationDate=1756889981006&cacheVersion=1&api=v2&width=674&height=324)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4115103745/Sticks%20-%20Creating%20Wells%20from%20Sticks.png?version=1&modificationDate=1687195153916&cacheVersion=1&api=v2&width=374&height=477)