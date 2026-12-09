# ROGII | Help Resources

Source: https://kb.solo.cloud/Well+Attributes.

[Data Manager](/Data+Manager)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Well Attributes.

This feature allows users to integrate attributes such as production summaries, well characteristics, and completion summaries into our system allowing for enhanced filtering and gun barrel analysis capabilities. Currently, users can upload attributes included in our predefined, comprehensive list included in the XLSX file below.

Users must have an Advanced Data Manager license to import well attributes.

## **Available Well Attributes**

Below is a comprehensive list of all the possible well attributes that Data Manager will accept. This list will continue to grow in future updates to the Data Manager. An XLSX spreadsheet containing all of these possible attributes, their options, and variable types is attached below for organization and upload.

### Required Attributes

### Well Attributes

### Production Attributes

* Well Name
* API
* Operator
* KB
* Azimuth
* Convergence
* X-surface
* Y-surface

* Well Type
* Well System
* Pad
* Field
* Basin
* State (Province)
* County
* License Type
* Spud Date
* Rig Release Date
* Permit Date
* Frac Date
* Re-frac Date
* On Prod Date
* Shut-in Date
* # of stages
* Lateral Length
* Final MD
* Final TVD
* Final TVDSS
* Formation

* Production Status
* Production Liquid
* Initial oil production
* Initial gas production
* Initial condensate production
* Initial water production
* 1 month oil production
* 1 month gas production
* 1 month condensate production
* 1 month water production
* 3 month oil production
* 3 month gas production
* 3 month condensate production
* 3 month water production
* 12 month oil production
* 12 month gas production
* 12 month condensate production
* 12 month water production
* Cumulative month oil production
* Cumulative month gas production
* Cumulative month condensate production
* Cumulative month water production
* Oil EUR
* Gas EUR
* Condensate EUR
* BOE
* Total Proppant
* Total Fluid
* Frac Fluid

If you have custom attributes needed for importing, you can create custom attributes by going to the upper right hand corner and selecting the Configure Table button. Here you can select Create Attribute. Then the window will change allowing the user to name, select grouping, and data type of the new custom attribute.

![image-20250627-180839.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20250627-180839.png?version=1&modificationDate=1762847351068&cacheVersion=1&api=v2&width=584&height=700)

![image-20250627-180824.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20250627-180824.png?version=1&modificationDate=1762847351068&cacheVersion=1&api=v2&width=374&height=319)

![image-20250627-180721.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20250627-180721.png?version=1&modificationDate=1762847351395&cacheVersion=1&api=v2&width=372&height=366)![image-20250627-180746.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20250627-180746.png?version=1&modificationDate=1762847351069&cacheVersion=1&api=v2&width=374&height=313)

---

## **Importing Well Attributes**

Click on the arrow and line icon boxed to the right to start uploading well attributes.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/DTM_Import%20Well%20Attributes_1.png?version=1&modificationDate=1762847352077&cacheVersion=1&api=v2&width=442&height=253)

Attributes can be imported using an XLS, XLSX, or XLSM file. Users can browse their computer for a file or drag and drop the file into the import window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/DTM_Import%20Well%20Attributes_2.png?version=1&modificationDate=1762847352289&cacheVersion=1&api=v2&width=340&height=256)

The XLSX file needs to have a column with either the API/UWI or well name that matches the value in Data Manager along with any attribute(s) that are to be imported.

Some attributes require a name to match exactly what’s in Data Manager. For example, the well type of a horizontal well needs to say ‘Horizontal’. If users are bulk importing wells the the same abbreviation for an attribute, they can change it for one well and apply the change to all wells with the same attribute during import.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/Screenshot_18.png?version=1&modificationDate=1762847351871&cacheVersion=1&api=v2&width=553&height=267)

After dragging and dropping or selecting the file to upload with your well attributes, the screen to the right will appear.

1. Choose if you want to merge the attributes to existing wells or replace existing wells in the project

   * Merging will import only missing attributes
   * Replacing will overwrite all paired attributes for each well
2. Choose if the wells will be matched by the Well Name or API
3. Use the small blue bar to move the selection row right above the data to be uploaded
4. Select the correct header for each attribute across the entire table
5. Select either the Well Name or API depending on how you want to match the wells
6. Select the well type based on your data
7. This will tell you how many wells are paired
8. Once all the rows and columns are correctly filled out, click import

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/Import%20Well%20Attributes%20Assignment%20Table.png?version=1&modificationDate=1762847352076&cacheVersion=1&api=v2&width=680&height=136)

![image-20240514-145447.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20240514-145447.png?version=1&modificationDate=1762847351633&cacheVersion=1&api=v2&width=665&height=294)

After importing, a notification will pop up at the bottom of the Data Manager to tell the user how many wells were imported.

Wells that have at least one attribute associated with them will be highlighted in the configure column menu.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/DTM%20Wells%20Successfully%20Imported.png?version=1&modificationDate=1762847352077&cacheVersion=1&api=v2&width=544&height=44)

---

## **Display Well Attributes**

Users have the option to show up to two attributes in the [gun barrel plot](https://kb.solo.cloud/DTM+Gun+Barrel+Plot). One attribute will be represented by the size of the dot and one by the color of the dot.

1. The well attributes will be added to the table in Data Manager
2. The gun barrel plot will compare two of the uploaded attributes by circle size and color
3. Select the attribute from the drop down menu that will dictate the size of the circle
4. Select the attribute(s) from the drop down menu that will determine the color of the circles
5. Users can change the circle’s color pallet from this drop down menu

   1. To unselect the attribute for either the dot size or color, open the drop down menu again and click on the selected attribute to deselect it.
   2. By hovering your cursor over the color with a pie chart display, the % of the pie chart will be highlighted.
6. This allows users to show or hide starred horizons from the plot
7. Circle Size Size Scale: Hover over the circles to show the attribute name and numerical value
8. Circle Color Scale: Hover over the color bar to see the color values

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/Display%20of%20Imported%20Well%20attributes%20in%20table%20and%20lateral%20length%20vs%2012mo%20oil%20production.png?version=1&modificationDate=1762847351872&cacheVersion=1&api=v2&width=1920&height=967)![image-20250425-181810.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5533270017/image-20250425-181810.png?version=1&modificationDate=1762847351633&cacheVersion=1&api=v2&width=436&height=314)