# ROGII | Help Resources

Source: https://kb.solo.cloud/1.1.1+Group+Tree

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [1. Windows and Ribbon /](/1.+Windows+and+Ribbon) [1.1 Object Tree](/1.1+Object+Tree)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

1.1.1 Group Tree

## **Overview**

The **Group Tree** is a subset of the Object Tree and allows the user to see groups of objects across an entire project. Log Groups allow users to easily see all log names in a project at once, similar functionality is also seen with Topset and Interpretation Groups.

### Tip:

Hover over any name to see how many objects have that name.

---

![image-20260928-134042.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image-20260928-134042.png?version=1&modificationDate=1790602843964&cacheVersion=1&api=v2&width=270&height=760)

**Search:**Hit Ctrl + F on your keyboard to automatically enable the fast and dynamic search function. Search by Object Names, API, or Operator fields. Users can also click in the Search Bar at the top of the Object Tree and start typing.

[**Object Tree**](/1.1+Object+Tree)**: Divided up into 5 permanent top-level groups:**[**Wells**](/2.1+Wells)**,** [**Typewells**](/2.4+Typewell)**, Sticks,**[**Polygons**](/2.17+Polygons)**,** [**Grids**](/2.18+Grids)**,**[**3D Models**](https://kb.solo.cloud/2.21+3D+Models)**and Seismic.**

[**Group Tree:**](https://kb.solo.cloud/1.1+Object+Tree) This Tree combines objects that are children of the wells. Individual names are grouped, so that you see all the logs, interpretations, and topsets and tops in the project at a higher level. 

Group Trees currently contain: Well Attributes, Well Lists, Interpretations, Logs, Topsets, and Completions.

* Well Attributes:

  + Different Groups of Attributes.
  + You can add any custom attributes.
  + Attributes can be toggled on or off for a selection of wells.
  + You can show or hide empty attributes.
  + Attributes can be sorted “Ascending or Descending”.
  + Easily review and edit object attributes directly in the Attribute Spreadsheet.
* Well Lists

  + Groups of wells selected by the user.
  + Well lists can be created, or imported.
  + Wells can be toggled on or off using the Well List button in the group tree.
* Interpretations and Horizon Groups

  + Interpretations and Horizon Groups can be toggled on and off in the Group Tree.
  + Similar to Tops, Horizons can also be sorted stratigraphically by right click on the interpretation header and hitting "Sort Shallow to Deep"
* Logs:

  + All logs with the same name can be toggled on or off in the Group Tree.  Logs that are renamed to match other logs will fall under the same group in the Group Tree. You again see how many well shave the same log name by hovering over the log.
  + Available logs can be toggled on top by right clicking, and selecting "Available on Top".
* Topsets:

  + Displays all tops with the same name in all wells.
  + Tops can be toggled to display stratigraphically by right clicking and hitting "Sort Shallow to deep".
* Completions

---

## **Group Formatting**

The **Group Tree** is a great tool to format and organize your objects across your project.  
  
**Rename Groups**: Right-click (F2) on any name/group to change the name of all objects under that group.

**Formatting:**When highlighted on a group name, navigate to the [**Format Tab**](/1.3.5+Format+Tab) to assign all objects the same colour, range, palette, etc. to the entire group. You can still change formats individually in the Object Tree.

**Organizing**: Highlight groups then drag them to your preferred location within the Group Tree.

**Delete objects:** Objects can be deleted directly from the Group Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/delete%20object.png?version=1&modificationDate=1734460625375&cacheVersion=1&api=v2&width=408&height=236)

**Object Counter:** Has been integrated directly into the object icon, providing a seamless way to quickly check the quantity of logs, tops, or any other group of objects with identical names.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2023-12-6_9-49-36.png?version=1&modificationDate=1701881377576&cacheVersion=1&api=v2&width=272&height=231)

**Starred Groups-** Groups of the Interpretations with Horizons or Topsets with Tops now consolidate all objects with a Starred flag into single rows.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2023-12-6_9-50-14.png?version=1&modificationDate=1701881415425&cacheVersion=1&api=v2&width=204&height=216)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2023-12-6_9-50-51.png?version=1&modificationDate=1701881452702&cacheVersion=1&api=v2&width=204&height=239)

Group styles are automatically retained. Formatting changes to any group of logs, horizons or tops with same name will be preserved across objects. When creating new objects with the same name, the style will also be preserved. This is also true for the Correlation Panel. If you drag a new log group into a track, all other wells will adapt to that log style.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2023-9-25_10-30-10.png?version=1&modificationDate=1695655812212&cacheVersion=1&api=v2&width=750&height=291)

## **Well Attributes**

The Well Attributes are grouped by categories: (General, Location, Well status, Dates, Production, Completion and Development caracteristics

To add an attribute, simply right-click **Well Attributes** and select **“Add Attribute.”** A small window will appear, allowing you to enter the attribute name, select the appropriate **group** and **data type**, and then click **“Create.”**

You can also add **Identifier attributes**, a new attribute type whose values must be unique across the entire project.

To create a unique attribute, select **“Identifier”** as the data type when you add a . This tells StarSteer that the attribute must have a unique value for each well in the project.

If you enter a value that already exists for another well, StarSteer will highlight the field with a red rectangle in the Object Tree and will not allow you to enter the duplicate value. This ensures that each well has a unique identifier within the project.

![image-20260928-140116.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image-20260928-140116.png?version=1&modificationDate=1790604076747&cacheVersion=1&api=v2&width=266&height=160)

![image-20260928-140520.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image-20260928-140520.png?version=1&modificationDate=1790604321457&cacheVersion=1&api=v2&width=250&height=152)

![image-20260928-160910.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image-20260928-160910.png?version=1&modificationDate=1790611752180&cacheVersion=1&api=v2&width=462&height=299)

---

## **Well Lists**

Well Lists are collections of wells as defined by the user. It is located in the Group Tree. Well Lists are private objects when you are working in Solo. Other users will not be able to see them. Well lists can be used for mass formatting wells, creating correlation panels quickly, and other useful functions for organizing your data. 

**Creating Well Lists**

Well Lists can be imported from txt files by right clicking on "Well Lists in the Group Tree and selecting "Import". Well Lists can be exported as a txt file by right clicking on the Well List and selecting export list.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2024-4-3_14-25-29.png?version=1&modificationDate=1712172329999&cacheVersion=1&api=v2&width=410&height=225)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2024-4-3_14-26-16.png?version=1&modificationDate=1712172377261&cacheVersion=1&api=v2&width=341&height=249)

**Import                                                                                                                             Export**

Well lists can be created from objects in the Group Tree (Logs, Topsets, Interpretations) by right clicking on the object and selecting "Create Well List". If two or more objects are selected (hold shift, then select the next object) the following options are available

**Create Union Well List:** Will merge the objects together, all wells with the either of the objects will be combined into one list.   
**Create Intersection Well List:** Will create a Well List of wells that only have all of the objects within them.   
**Add to Well List (Union):** Add to a Well List using the union logic.   
**Add to Well List (Intersection):** Add to a well list using the intersection logic.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2024-4-4_12-18-47.png?version=1&modificationDate=1712251128546&cacheVersion=1&api=v2&width=481&height=213)

Well Lists can be imported by dragging and dropping well lists from the object tree, or from using the Lasso tool in the map view.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2024-4-3_15-2-30.png?version=1&modificationDate=1712174552025&cacheVersion=1&api=v2&width=1248&height=557)

### **Viewing Well Lists**

Well List spreadsheets can be viewed by right clicking on the Well List and viewing the spreadsheet. It displays all information coming from the headers of those wells.

| image-20250818-182312.png | image-20250429-070424.png You can delete and copy wells from the Well list spreadsheet. |
| --- | --- |

Well Lists can be hidden using the filter in the object tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2024-4-3_15-5-31.png?version=1&modificationDate=1712174732628&cacheVersion=1&api=v2&width=323&height=175)

Wells inside of a Well List can be toggled on/off in any window by toggling in the Group Tree. Well Lists can be used to crate Correlation Panel by dragging from the Group Tree. 

### Sharing Well Lists

Right click a Well List in the Group Tree and click “Set Public”. This will release the Well List into the Solo environment, and allow other users to see and use it in a Virtual or Global Project.

![Well List Set Public.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/Well%20List%20Set%20Public.png?version=1&modificationDate=1765994660569&cacheVersion=1&api=v2&width=263&height=216)

## **Log Families**

Logs can be organized in the Group tree using Log Families Folders. Right click on a log or bulk select multiple logs in the object tree, and click "Create new Log Family". A List of log families options will be shown. The new log family will appear in the group tree, with a drop down of all logs in that family. Logs can be added or removed from existing log families. To remove a log from a family, you can drag and drop it out of the log family in the Group Tree, similar to how you would remove a well from a folder in the Object Tree.

Replace Log names with Log Family names in the Object tree and views using a new option in the Log Family format tab.

## **Topset Spreadsheet**

A full Topset Spreadsheet for all tops with the same name in the Group Tree.

* Contains well names, making it possible to view the tops for all wells under a selected topset.
* The spreadsheet can be sorted based on any header:

  + This allows you to see tops in each well.
  + Sort by top name to see what wells have that top and the depth.

![image-20250428-171052.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image-20250428-171052.png?version=1&modificationDate=1745860254796&cacheVersion=1&api=v2&width=590&height=146)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3979542529/image2023-9-25_10-15-13.png?version=1&modificationDate=1695654915206&cacheVersion=1&api=v2&width=680&height=481)