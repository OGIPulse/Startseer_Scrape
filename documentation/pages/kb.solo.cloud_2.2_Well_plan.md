# ROGII | Help Resources

Source: https://kb.solo.cloud/2.2+Well+plan

# **Well Plan Overview**

Nested wells (well plans) can be loaded under the main lateral. A single lateral well can have multiple well plans loaded into it.  Please view the [Wells](/2.1+Wells) section to learn more about the Well Format Tab. For more information on Importing Well plans see [Section 3.2](/3.2+Well+Plan). For more information on Exporting Well Plans see [Section 4.2](/4.2+Well+Plans).

Unlike lateral wells, well plans cannot have any objects associated with them other than Topsets!

# **Well Plan Tab**

In much the same way as users can edit and format attributes pertaining to the main well bore, users can also customize a well plan. The following depicts an overview of the well format tab when the well plan is highlighted in the object tree. Also a more detailed description of the different formatting options can be found below.   
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2024-1-4_19-42-29.png?version=1&modificationDate=1704386554286&cacheVersion=1&api=v2&width=729&height=130)

## **Format**

**Line**: Allows users to customize how the wellbore is displayed. the Line option allows users to change the color of the well trajectory, change the thickness and also the style.   
**Survey Points**: Change the size and color of the Survey Points along the well trajectory. Simply "unselect" the box next to Survey Points to remove survey points from displaying.   
**Text Size:** When selected allows users to change the text size of the well trajectory label.  
**Grid/Seismic slice**: Selecting this will display the grid slice along a well plan.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2023-1-4_9-35-18.png?version=1&modificationDate=1672850119324&cacheVersion=1&api=v2&width=283&height=98)

## **Trajectory**

The Well Plan Trajectory spreadsheet contains all the data pertaining to the well's directional survey and coordinates. The MD, INCL and AZIM data is auto-populated when the survey is imported; the remaining fields, including TVD, are auto-calculated.    
Rows can be added or removed by right-clicking in the spreadsheet. The MD, INCL, AZIM, (TVD, N/S, E/W at tie-in) values can be edited directly in the spreadsheet.

Surface location coordinates for the well can be added in the Xsrf and Ysrf fields. **These values must be X,Y coordinates (not lat/long)**. The X coordinate will be the Easting, and the Y coordinate the Northing. If a well plan does not have X,Y coordinates defined, the same coordinates as the parent well will be adopted and the fields will read "as parent well".

Convergence angle is the angle between True North and Grid North at the surface location. StarSteer uses Grid North, therefore a convergence angle is necessary only if the imported data was recorded in Truth North. This data can often be found in the well header. For more information pertaining to Grid Convergence, see [Section 3.1.2](/3.1.2+Grid+Convergence).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2020-9-8_16-6-49.png?version=1&modificationDate=1599602812710&cacheVersion=1&api=v2&width=750&height=375)

## **Corridor**

**Fill:**When Selected, allows users to choose a color fill based on the Top and Base limits for the corridor  
**Top :** Add an upper limit(Positive and Negative) to the target line.  
**Base:**Add a lower limit(Positive and Negative) to the target line

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/kjkjkj.png?version=1&modificationDate=1713296246013&cacheVersion=1&api=v2&width=500&height=386)

## **Extension**

**Extend trajectory:** Extend the trajectory to your well plan based on the DLS defined.  
  
  
  
  
  
  
  
  
  
**DLS:**Set the maximum allowed dog-leg severity. Click on the checkbox and define the achievable DLS. The dashed projected trajectory will only be drawn if the DLS can be honoured at the given position.  
  
**Append to Well**:  Converts the extended trajectory into survey data. The new data can be accessed via the well spreadsheet.   
  
**Create Well Plan** :Allow user to generate a new well plan from an extended trajectory. This functionality provides the user the ability to rejoin his  intended well plan.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2024-1-4_20-0-39.png?version=1&modificationDate=1704387645225&cacheVersion=1&api=v2&width=272&height=92)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2024-1-4_20-2-5.png?version=1&modificationDate=1704387730278&cacheVersion=1&api=v2&width=613&height=277)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/image2024-1-4_20-3-50.png?version=1&modificationDate=1704387835018&cacheVersion=1&api=v2&width=613&height=277)

## **Well Plan Widget**

**Activate the Widget in Cross Section:** Under the “Window” tab, click the checkbox for “56.1 Widget”

![Widget Checkmark.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/Widget%20Checkmark.png?version=1&modificationDate=1758143346313&cacheVersion=1&api=v2&width=512&height=241)

**Last Survey Spreadsheet:**With the widget activated, the Last Survey Spreadsheet is displayed by default.

![Widget Table View.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/Widget%20Table%20View.png?version=1&modificationDate=1758143385771&cacheVersion=1&api=v2&width=512&height=333)

**Change the Widget:** Click on the icon in the top left of the widget to switch to the directional Well Plan Widget

![Widget - Change View.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/Widget%20-%20Change%20View.png?version=1&modificationDate=1758143425972&cacheVersion=1&api=v2&width=488&height=237)

**Distance to Target line or Well Plan Widget:**Shows the distance from the last survey point or bit projection to the well plan.

![Widget Arrow View.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/896139308/Widget%20Arrow%20View.png?version=1&modificationDate=1758143525394&cacheVersion=1&api=v2&width=512&height=333)