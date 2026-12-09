# ROGII | Help Resources

Source: https://kb.solo.cloud/2.1+Wells

# **Well Overview**

The **Wells** section in the [object tree](/1.1+Object+Tree) is where the data pertaining to the [lateral well(s)](/2.4+Typewell) is stored. These are wells that will be geosteered. Data commonly associated with lateral wells includes the [well trajectory](/3.1+Lateral), [geosteering interpretations](/3.7+Interpretations), [logs](/3.4+Logs) (Gamma ray, ROP, gas etc.), [image logs](/3.9+Image+logs), [image backdrops](/3.8+Image), [topsets](/3.6+Topset), [target lines](/2.13+Target+Line), and [comments](/2.12+Comment+Box). For more information in importing lateral wells see [Section 3.1](/3.1+Lateral). For more information on exporting lateral wells see [Section 4.1](/4.1+Lateral+Wells).

**Display Options:** Wells can be displayed in the [Geosteering Cross-section](/1.2+Windows#GeosteeringWindow), [Map View](/1.2+Windows#MapView) and [3D View](/1.2+Windows#3DView).

---

# **Displaying Wells**

![image-20250824-131709.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20250824-131709.png?version=1&modificationDate=1756041434382&cacheVersion=1&api=v2&width=333&height=395)

**Active/Non-Active Wells:**  
Lateral wells can be active and non-active; only one well can be active at a time, and only the active lateral can be geosteered. If there is more than one lateral in the object tree, the user will have to set which well is active. The name of the active well becomes bold.  
*To activate the lateral, double click on the well in the object tree, or right click on the well in the object tree and select "Set active".*

A well can only be made active when the "Geosteering" mode is enabled.

If there is only one lateral in the project, it is always active.

**Copy/Paste Style:**  
Use copy/paste style to easily standardize wells across a project. Style includes line, survey points, text size, and label (see below). The style of the logs within the well is also copied and related based on the log name. (see [Log Objects](/2.5+Logs))

Object names must be identical for the copy/paste style to work.

Starsteer 2027: by default, wells are displayed by name in the Object tree. However, users can choose to display wells by well attributes.

![image-20260926-215419.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260926-215419.png?version=1&modificationDate=1790459661808&cacheVersion=1&api=v2&width=492&height=293)

---

# **Well Format Tab**

The **Well Format** tab becomes active when the lateral well is selected in the Object Tree. This format tab contains options to modify the following:

![image-20250429-062946.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20250429-062946.png?version=1&modificationDate=1745908188950&cacheVersion=1&api=v2&width=1098&height=112)

**A quick link to any of the available formatting options is found below:**  
  
[**Well Format**](/2.1+Wells#Format)

[**Well Style**](/2.1+Wells#Style)

[**Trajectory**](/2.1+Wells#Well-Trajectory-Spreadsheet)

[**Bit Projection Tool**](/2.1+Wells#Bit-Projection)

[**Details**](/2.1+Wells#Details)

---

## **Format**

**Line**: Allows users to customize how the wellbore is displayed.  The Line option allows users to change the color of the well trajectory, change the thickness and also the style.   
**Survey Points**: Change the size and color of the Survey Points along the well trajectory. Simply "unselect" the box next to Survey Points to remove survey points from displaying.   
**Hide Line in X-section**: Option to turn off the well path for a type well or lateral in the x-section while still being able to see the interpretation or associated logs.    
**Bit Projection**: When the Bit projection has been enabled this option acts in much the same way as the Line formatting option. The Bit projection drop-down allows users to customize the projection color, and select the line weight and style of the bit projection.   
**Text Size:** When selected allows users to change the text size of the well trajectory label.  
**Grid slice/Seismic slice**: Choose to slice the loaded grids and/or seismic volume along the wellbore. There is a similar option in the Well Plan format tab.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Well%20Format%20Tab%20Format%202022.3.png?version=1&modificationDate=1673383917084&cacheVersion=1&api=v2&width=283&height=128)

**Well format in Map View**

Users now have the ability to color well trajectory in the map view based on Well Attributes. This feature allows users to quickly compare different trajectory parameters, zone attributes, logs, or horizon intersections while in Map View.

![image-20260926-205502.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260926-205502.png?version=1&modificationDate=1790456104324&cacheVersion=1&api=v2&width=501&height=578)

New to 2026.1 - Users can control display settings for all contained objects in a well folder or well lists via the Formats tab.

---

## **Style**

**Set Global**: This option allows users to take the current wellbore formatting and save it as a Global template that users can then apply to other wells within StarSteer.   
  
**Apply Global**: Allows users to apply a previously set Global Style to the current wellbore.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image2020-9-8_10-22-28.png?version=1&modificationDate=1599582150640&cacheVersion=1&api=v2&width=107&height=99)

---

## **Well Trajectory Spreadsheet**

The Well Trajectory spreadsheet contains all the data pertaining to the well's directional survey and coordinates. The MD, INCL and AZIM data is auto-populated when the survey is imported; the remaining fields, including TVD, are auto-calculated.    
Rows can be added or removed by right-clicking in the spreadsheet. The MD, INCL, AZIM, TVD, N/S(GN) and E/W(GN) values can be edited directly in the spreadsheet.

**New to 2026.1:** True North displacement columns N/S(TN) and E/W(TN) appear when grid convergence is non-zero.

Surface location coordinates for the well can be added in the Xsrf and Ysrf fields. **These values must be X,Y coordinates (not lat/long)**. The X coordinate will be the Easting, and the Y coordinate the Northing.

Vertical section azimuth can be entered and will be reflected in the cross-section projection.  
  
Convergence angle is the angle between True North and Grid North at the surface location. StarSteer uses Grid North, therefore a convergence angle is necessary only if the imported data was recorded in Truth North. When grid convergence is applied, users will be able to view 2 separate azimuth columns: one in True North, and one in Grid North. Grid convergence values can often be found in the directional survey/plan from your directional provider. For more information pertaining to Grid Convergence, see [Section 3.1.2](/3.1.2+Grid+Convergence).

![image-20260420-092756.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260420-092756.png?version=1&modificationDate=1776677283640&cacheVersion=1&api=v2&width=468&height=91)

## **VS Calculation in Well Trajectory Spreadsheet**

In StarSteer version 2024.1, the well trajectory spreadsheet now calculates VS  based on its own values, not relying on the VS azimuth of the active well in the Geosteering window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Sheet23.3.png?version=3&modificationDate=1714666357077&cacheVersion=1&api=v2&width=507&height=366)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Sheet24.1.png?version=1&modificationDate=1714666422605&cacheVersion=1&api=v2&width=542&height=374)

---

## **Bit Projection**

Select well and Navigate to the Well Format tab.

**Select Projection**: This allows users to choose from either a Predefined or a Calculated BP (Bit Projection).  
     
**Predefined BP**: Takes the last survey in the Trajectory spreadsheet and uses it as the bit projection. This would typically be selected if directional has given an actual projection to bit based on their calculations. Selecting this option will grey out the remaining options for bit selection as the projection has been predefined.   
  
**Calculated BP**: Allows users to fully customize how the Bit projection is calculated. Selecting this option will enable all of the remaining options for customizing the projection to bit calculation.

**Drillspot BP:** For wells connected to Solo Feed, automated multi-point projection calculated by DrillSpot is based on full drilling data.  
  
**Distance to Bit**: Manually enter in the distance to bit. This feature operates in conjunction with the "From" drop-down.   
  
**From**: Allows users to select what they want their bit projection calculation to be based on. Users can choose a projection calculation based on the last survey, or from any log that they have imported into the current well. 

If users choose to select a log in the "From" option, this will base the calculated projection on that log and its sensors.   
  
For example, if a user wishes to calculate a bit projection from their gamma log, and they know that the gamma tool sensor is offset 20m from the bit, they would select Gamma in the "From" option while entering in a distance to bit of 20.

**Projection Calculation Options:**  
The following 3 options allow users to select how they want to calculate the bit projection.    
  
**1. Trend**: Will calculate a bit projection based on the current trend of the well. Especially useful in build sections and for landing wells.

Selecting the Trend option will perform a bit projection based on the trend of the last **5 Surveys**.

**2. DLS (Dog Leg Severity)**: Here users can enter a Dog Leg Severity constraint for calculating the bit projection. This works in tandem with the TF (Tool Face) option.   
  
**TF (Tool Face)**: This is where users can enter in a Tool Face angle for Calculating the bit projection. This works in tandem with the DLS option.

Just a quick reminder that when referencing Tool Face angle's:  
  
0 = Up              90 = Right  
180 = Down    -90 = Left

**3. Cont. Incl. log**: Here is where users can select a bit projection calculation based on a continuous inclination log  (Cont. Incl. log)

![Projections.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Projections.png?version=1&modificationDate=1765997290485&cacheVersion=1&api=v2&width=257&height=151)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/bit%20projection.png?version=1&modificationDate=1659463351503&cacheVersion=1&api=v2&width=476&height=103)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image2020-9-8_14-36-3.png?version=1&modificationDate=1599597365674&cacheVersion=1&api=v2&width=377&height=126)

---

## **Details**

## **Streaming Status From Solo Feed**

Colored dots on the Well Icon tell you if the data is streaming now, recently, or a while ago.  
  
**Green Status:** Actively Streaming  less than 10 minutes  
**Yellow Status**: Recently Streamed  more than 10 minutes but less than an hour.  
**Red Status**: Streamed more then two hours ago  
  
  
Learn more about Solo Feed and how to setup streaming:  <https://kb.solo.cloud/StarSteer+Logs+Streaming>

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Picture7.jpg?version=1&modificationDate=1714498551429&cacheVersion=1&api=v2&width=395&height=146)

**Green Status:** Actively Streaming  less than 10 minutes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Picture8.jpg?version=1&modificationDate=1714498551861&cacheVersion=1&api=v2&width=395&height=146)

**Yellow Status**: Recently Streamed  more than 10 minutes but less than an hour.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Picture9.jpg?version=1&modificationDate=1714498552302&cacheVersion=1&api=v2&width=393&height=149)

**Red Status**: Streamed more then two hours ago

## **Lock Trajectory & Well Header**

Lock **wells trajectories** and **well headers** to prevent accidental changes and preserve historical data.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/Lock%20Trajectory.png?version=1&modificationDate=1725979509233&cacheVersion=1&api=v2&width=411&height=302)

## Well Attribute

Starting from SS v2026.1. You can add/remove well attribute in the well spread sheets. To edit well attributes, open well spreadsheet:

1. Look for the “All attributes” icon.
2. The “Well Attributes” dialog opens: the table displays all the attributes as column names and the well names as rows. You can drag and drop the columns to change the the order
3. To mange well attribute, go to configure table icon on the top right

   ![image-20260420-174454.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260420-174454.png?version=1&modificationDate=1776707097453&cacheVersion=1&api=v2&width=36&height=33)

![image-20260420-175124.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260420-175124.png?version=1&modificationDate=1776707488955&cacheVersion=1&api=v2&width=660&height=358)

### Configure table

This allows users to add custom attribute (a) or the available grouped attributes (b) to the current well lists. Use the search bar on top of the grouped attribute section to search for any specific attribute name.

![image-20260411-184208.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260411-184208.png?version=1&modificationDate=1775932931289&cacheVersion=1&api=v2&width=258&height=232)

Grouped attributes are organized by fields, location, well status, production.. and other topic. To select attribute(s) belong to a topic, simply toggle down the topic field and select the attribute. In contrast, toggle off the attribute to de-select that attribute in the well-attribute table

![image-20260411-185023.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260411-185023.png?version=1&modificationDate=1775933425315&cacheVersion=1&api=v2&width=258&height=351)

### Display well attributes

Well attributes can be displayed on either map view or correlation panel. Simply go to object tree, turn on attributes in the “Well Attribute“ group.

![image-20260420-150407.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260420-150407.png?version=1&modificationDate=1776697450660&cacheVersion=1&api=v2&width=1385&height=563)

To edit the position of displayed attributes along the the well in map view, highlight the attributes and go to Attribute Format.

![image-20260420-150848.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260420-150848.png?version=1&modificationDate=1776697731831&cacheVersion=1&api=v2&width=660&height=153)

**Pie chart for well attributes in map view (Starsteer 2027)**

To display pie chart for well attribute, use the “ATTRIBUTE FORMAT“ tab:

* Position: where to display the bubbles
* Fill: drop down menu to select attributes for displaying
* Radius: to control the unanimous size of the pie for all wells when “Size by“ is not ticked
* Size by: display different size for pie chart base on the well attribute

![image-20260926-191547.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/413761590/image-20260926-191547.png?version=1&modificationDate=1790450150459&cacheVersion=1&api=v2&width=492&height=282)