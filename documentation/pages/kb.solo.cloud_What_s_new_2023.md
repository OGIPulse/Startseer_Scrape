# ROGII | Help Resources

Source: https://kb.solo.cloud/What+s+new+2023

## **December 2023**

## **StarSteer 2023.3**

Welcome to StarSteer 2023.3! As we bid farewell to 2023, we're thrilled to introduce a significant update to Well Planning functionality, featuring enhancements such as the ability to display logs and select wells with the lasso in Map View, the introduction of creating horizons based on grids, and numerous user experience improvements.

Dive into the details of the new features in StarSteer 2023.3 below:

[**Well Planning Mode**](/5.9+Well+Planning)

* **Edit Pad Area.** When creating a new pad area from Well Planning mode in Map View, enjoy the flexibility of:

  + Adding new points to the area boundaries to create complex areas,
  + Snapping area boundaries to polygons, wells, or existing sticks,
  + Editing buffer areas directly in Map View; press Ctrl to edit the buffer area individually from each side.
* **Accordion Tool.** Double-click inside the area to commence editing ghosted sticks. Orient them parallel or create a fan-shaped arrangement.

**Major New Features**

* [**Horizons from Grids**](/2.7+Horizons). When creating horizons from a Typewell Topset, now you can use the grids as an initial trend for horizons.
* [**Logs in Map View**](/2.5+Logs). Display logs from the Group tree or individually from the Object tree. Please note that log fill is not supported in this release.
* [**Lasso in Map View**](/1.3.7+Tools+Ribbon)**.**Access this new tool in the top right bar. Draw it around multiple wells to select them in the object tree.
* **Multi-points editing** - select with lasso to move or delete many points at once.

[**Group Tree**](/1.1.1+Group+Tree)

* **Starred Groups**. Groups of the Interpretations with Horizons or Topsets with Tops now consolidate all objects with a Starred flag into single rows.
* **Object Counter** is now embedded into the object icon for a seamless check of the number of logs, tops, or any other group objects sharing the same name.

**Improvements**

* **Folders in .sswell and .ssinterp.**Folders are now retained when a well or interpretation is exported-imported in StarSteer formats.
* [**StarLite default View for All Projects**](/1.3.2+Window+Tab)**.** This option is now in the VIEW tab, prompting whether to set the default view for the active well in all Virtual or Global projects or only for the current project.
* [**Create Well Plan from Extension to WellPlan**](/2.2+Well+plan)**.**
* [**Single Logs data**](/2.5+Logs)will now be displayed when logs are shown as points.
* [**Reference project and .sswell**](/3.13+Reference+Project+Tool) import will bring dynamic logs or image logs with preserved formatting from the original project.

**UX Improvements**

* **Auto-selection of newly created or imported objects.**StarSteer now highlights and proposes an immediate rename for new objects in the Object Tree.
* **Dropdown Icons.**Most dropdowns in the ribbon now have icons for quicker association with actual objects in the Object tree.
* [Better **touchpad and left-click support**:](/7.+Hot+Keys+and+Mouse+Functions)

  + Space key + Touchpad click replaces the middle-mouse button for panning or dragging log headers between the log tracks.
  + Pinch in and out to zoom in and out in the windows.
* [**Open Well from Map**](/6.6+Tips+and+Tricks)**.** Double-click on a well in Map View to open and activate it in the Geosteering View.
* **Active Objects redesign.** Active Objects now correspond to both the active window and active mode.

**Performance and Calculations**

* Significantly improved well activation in Geosteering View in projects with hundreds of wells and interpretations.
* Improved rendering of objects with labels in map view.
* Resistivity Forward modeling refactoring.
* Miscellaneous bug fixes and general enhancements.

# **Solo Feed**

Meet the new Solo Feed release. This release includes:

* Suggested units for DrillSpot Trace Mapping
* Ability to stream **Image Logs** from 3rd-party WITSML servers, and easily identify them with a dedicated icon.
* Improved UX for project selection
* Increased frequency for data requests from the database for Email and DDH.
* Ability for users to set up specific time zones for each Solo wellbore.
* Improved logic for WARNINGS during editing of Sources.
* Other UI Improvements and bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Feed.gif?version=1&modificationDate=1719352919341&cacheVersion=1&api=v2&width=510&height=246)

## **DrillSpot**

![](https://emoji.slack-edge.com/T96H98CDP/drillspot/01c58ef0ea1f8d81.png)

**Please meet the new DrillSpot release.**

This new release includes:

* Ability to switch the unit of a trace in the trace ribbon
* New Trace color palette
* Corrected color conversion for Solo objects
* Integration of Solo Chat and Alerts component
* Icon and Well name in the Monitoring Zone header
* Formation Tops control in the Driller's Panel ribbon
* Other UI Improvements and bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-12-21_18-01-54.gif?version=1&modificationDate=1719352919370&cacheVersion=1&api=v2&width=442&height=248)

## **November 2023**

# **Data Manager**

In this new update Data Manager functionality has been enhanced by adding following features:

* Remembering the last map position and selected layer style.
* Drag-and-drop functionality for objects into folders now only allows dropping matching category objects if multiple object types are selected and dragged

In the Data Manager Gun Barrel Plot:

* Selection of grids and polygons is now remembered. When users select grids or polygons from dropdown menus, subsequent well selections within the same areas will display all associated objects.
* Full sets of attributes for public sources are now available. Users displaying both Solo and public wells can opt to showcase attributes present in both lists or solely display public attributes for public wells.
* Typewell Mark for Typelog is highlighted on the map.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DM%20Project.gif?version=1&modificationDate=1719352919382&cacheVersion=1&api=v2&width=476&height=238)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DM-2.gif?version=1&modificationDate=1719352919392&cacheVersion=1&api=v2&width=476&height=238)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Untitled%20Projectffccf47.autosave14a74ee7.autosave.gif?version=1&modificationDate=1719352919402&cacheVersion=1&api=v2&width=510&height=238)

# **Solo Feed**

Meet Solo Feed 2.0.1 This release includes:

* Ability to connect to multiple data sources including (Email, WITSML, Survey Servers, Drilling Data Hubs)
* Ability to edit all sources and streaming settings at any time
* Implementation of different notifications and validations
* Improved UI for setting up Streaming to StarSteer and DrillSpot
* Enhanced Autoscroll and Autozoom to objects in object trees
* Other UI Improvements and bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/New%20Feed.gif?version=1&modificationDate=1719352919412&cacheVersion=1&api=v2&width=476&height=238)

## **DrillSpot**

![](https://emoji.slack-edge.com/T96H98CDP/drillspot/01c58ef0ea1f8d81.png)

**Please meet the new DrillSpot release.**

This new release includes:

* Numeral widget (Simple view)
* Improvements on discrete traces z-ordering on the Linear Widget (KPIs can now be visualized on one track)
* Driller's Panel: now takes trajectory and starred well's topset into account
* Bug fixes for Driller's panel and Geotarget

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-11-21_16-55-12.gif?version=1&modificationDate=1719352919424&cacheVersion=1&api=v2&width=442&height=248)

# **October 2023**

## **Data Manager**

In this new update, Data Manager has been enhanced with quick information for TGS wells, accessible through a simple click. Users must be logged in with their TGS account to access this quick information

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_233.png?version=1&modificationDate=1719352919436&cacheVersion=1&api=v2&width=340&height=244)

## **StartSteer 2023.2**

Welcome to the StarSteer 2023.2 release.  We're introducing a groundbreaking transformation to our mapping functionality. With a simple process of dragging-and-dropping the tops or horizons from the group tree and adjusting influence parameters, a new grid will be at your fingertips. Polygons are now editable in Map View and the cross-section view's performance has been significantly enhanced. Faster Solo project opening and activation of wells in larger projects is now a reality.

Explore the comprehensive enhancements below and brace yourself for the StarSteer 2023.2 experience!

**Mapping Mode**

We have entirely redesigned the way you interact with mapping functionality.

* Gone are the days of generating intermediary polygons/points from tops or horizons; you can now utilize **top or horizon groups by dragging-and-dropping** them into the Mapping Mode ribbon. Any modifications made in interpretations will be seamlessly integrated into the subsequent grid updates.
* New restrictions for the algorithms:
* + **Influence radius**: Operates when the grid trend is selected. The calculated grid will only update within the radius from the input tops/horizons.
  + **Ignore after MD**: Accommodates the cone of uncertainty, by excluding tops/horizons, beyond a specific MD value from grid calculations.
  + **Vertical corridor**: Accounts for horizons interpreted distantly from the wellbore and disregards horizon data after the indicated wellbore distance.
* **Outline** option has expanded to **include a polygon or a grid**.
* **Grid** Objects can now be set as **active**, akin to topsets or wells. Active grid parameters are displayed in the ribbon, and the Update button is tailored to the active grid.
* New context menu buttons for Grids:
* + **Update:** This option facilitates multiple grid updates generated previously
  + **Convert Input to points**. This option generates a polygon for assessing the data points used in mapping.

**Groups**

* The Group Tree has been expanded to encompass **Interpretation and Horizon Groups**, enabling a more organized overview of these objects in the project.
* **Group styles** are now automatically retained. Formatting changes to a group of logs, horizons, or tops with the same name will be preserved. This formatting will be inherited when creating or importing objects with the same name.
* '**Available Logs on Top**' option: Right-click Logs in the Group Tree to enable. When active, logs that can be turned on in the current window will appear at the top of the list.
* Top Groups and Horizon Groups can now be **sorted stratigraphically** rather than alphabetically.
* Improved Correlation Panel Logs drag-and-drop: When you place a log group in a track, all other wells will adopt that log, **inheriting the track's type and width** from the source well.

Selecting a **top** in the correlation panel now **highlights it in the Group Tree**.

**Major Features**

* **Polygon Editing** in Map View: Edit existing polylines by adding intermediate points or creating new ones. Polygon editing supports point snapping to some objects displayed in Map View.
* **Multiple Interpretation Segments Editing**:
* + Select segments by holding the Shift key.
  + Adjust dip or shift, mirroring the process of modifying a single segment.
  + Compatibility with the thickness change tool.
  + **Seismic** Operations Tab: **Z-shift** option facilitates shifting the entire cube if imported without accurate datum.

**Well and Interpretation Extensions**

* **Last segment boundary snapping**: Prevents segment creation beyond well trajectory by aligning the last segment boundary with the last survey point.
* **Tops and image log dips**: Can be picked and displayed on the bit projection or well extensions.
* **Enhanced Cursor Tracking**: Tracks MD and other depths/parameters in the log tracks along the actual trajectory, including extensions.
* **Zone Statistics**: Calculates exit distance based on extension path (e.g., well plan or target line extension). In-zone stats now include the bit projection.
* **Dynamic Image Logs**: Now calculated for the well extensions and endless interpretation.
* **Forward model Resistivity Logs**: Now calculated for the well extensions and endless interpretation.
* **Secondary MD scale** in cross-section: Now extends beyond the last survey point.
* Added proper **projection of Well Plan** with an extension from the well trajectory **in THL**.
* Fixed **grid slice** for complex well extensions (e.g., well + well plan + target line).

**Python Improvements**

* Python scripting now supports **accessing folders and object tree structure** to create custom scripts for tidying complex projects.
* New Methods to **Create, Delete, or Copy a target line**.
* New Method for Extension to Well Plan.

**Python Scripts**

* New script **‘Export Typewell Data’**.
* Existing scripts have been updated and enhanced.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/TypeWellData.gif?version=1&modificationDate=1719352919448&cacheVersion=1&api=v2&width=340&height=191)

**Resistivity**

* **Forward modeling for UDAR** tools now accommodates pinchout horizons in the interpretation.
* **Resistivity inversion** now runs up **to the calculated bit projection**

**Improvements**

* **Ruler tool,** in Map View, now “**snaps”** to objects, enhancing measurement precision.
* Geosteering mode is now accessible for an empty trajectory. Utilize the "extension to a well plan" option to prepare a pre-job interpretation.

**Performance and Calculations**

* Significant **performance boost for cross-section** in Geosteering View, particularly for heavy horizon fills, Earth Models, and Seismic visualizations.
* Enhanced **performance when activating wells** in larger projects with numerous displays in map view.
* **Solo - Larger image logs** are now stored in the cloud.
* **Solo - Larger projects open faster**, with speed improvements ranging from 20% to 100% based on project complexity.
* Improved **Map View performance** with multiple objects displayed in Geosteering View.
* Miscellaneous bug fixes and general enhancements.

# **September 2023**

## **DrillSpot Analytics**

Please meet the new updated **Drillspot**Analytics reports!

**WHAT’S NEW:**

* + Reorganized Well Statistic page
  + Daily report now has a comparison of average ROP and Distance drilled with the previous 24hr
  + Solo tops in Days vs Depth
  + Ability for the next top to prognose more closely
  + Geology insights page with ROP, Distance drilled, Normalized reaming time per formation

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-09-25_19-06-09.gif?version=1&modificationDate=1719352919459&cacheVersion=1&api=v2&width=340&height=191)

## **DrillSpot 1.9.2**

**Please meet the new DrillSpot release.**

This new release includes:

* Linear: Next top in N m/ft hint
* Linear: Current time/depth line
* Processing of geological zeros
* Ability for the next top to prognose more closely
* Minor improvements and Bug fixing

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-09-14_23-06-49.gif?version=1&modificationDate=1719352919472&cacheVersion=1&api=v2&width=680&height=382)

---

---

# **August 2023**

---

## **StarLite**

**We've enhanced StarLite Web with the following updates:**

* Cursor tracking over the composite trajectory
* Dynamic logs calculated along the composite trajectory

![image-20240625-203716.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image-20240625-203716.png?version=1&modificationDate=1719347837429&cacheVersion=1&api=v2&width=720&height=445)

## **Solo Connect**

**The new Solo Connect Desktop features;**

* Enhanced **OpenWorks**integration with;

  + Comments and Mudlogs processing
  + Updated logic to the well's total depth attribute that considers logs and mudlogs as a source of maximum depth values.
  + New reading environment variables from the .soloconnect.env file that includes a script for creating for applying migrations without UAC and rebooting

    Users running the script must have access to the database and configuration files.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Connect-logo-black.png?version=9&modificationDate=1719336589363&cacheVersion=1&api=v2&width=680&height=100)

## **Data Manager (DTM)**

* We've made an update to Data Manager by adding a "**Source**" attribute. This attribute indicates whether the wells were imported from TGS or Solo Data Factory for easy filtering.

* Improved visibility of objects on the map
* New control for polygons in **Gun Barrel**. Similarly to grids, you can now activate polygons directly in Gun Barrel window by using a dedicated dropdown menu
* **Well Attributes Import**: WellHeader attributes like Name, API, KB, Xsrf, Ysrf, Azimuth VS and Convergence can no longer be overwritten in replace mode, preventing unintended changes in these positions.

![image-20240625-203407.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image-20240625-203407.png?version=1&modificationDate=1719347649621&cacheVersion=1&api=v2&width=720&height=409)

![polygons select 2.gif](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/polygons%20select%202.gif?version=2&modificationDate=1719347770092&cacheVersion=1&api=v2&width=736&height=241)

## **Data Manager (DTM) + TGS Integration**

We are excited to announce our integration with TGS for our US clients!

This collaboration allows users of both companies to download well data from TGS directly into their Solo projects using ROGII's Data Manager.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/1_TGS_Overview%20of%20TGS.png?version=3&modificationDate=1719336577894&cacheVersion=1&api=v2&width=680&height=341)

## **Data Manager (DTM)**

* Introducing Folder Management

  + Folders can now be created, renamed, and deleted (along with all contents) from within Data Manager
  + Objects from the objects table can be dragged and dropped into both folders and virtual projects
  + Objects have been removed from the folder window, transforming it into a navigation panel between categories and folders
  + While the bulk map visibility setting remains in the folders window, individual visibility settings have been relocated to the objects table
* Improvements for Well Attributes import

  + Attributes that have values for at least one well in the project are highlighted in the configure column menu
  + Importing attributes such as production statuses, which require an exact match with a predefined set of values, has been made easier with the addition of the 'Apply to all' feature. For example, all 'prod' wells from the list might be automatically renamed to 'Producing' wells within one click
* Gun Barrel plot

  + Selected public wells are now available for examination on the Gun Barrel plot without the need to import both in TVDSS and TVT modes.
  + In addition to the standard method of adding to the selection, grids can also be chosen from the dropdown menu and integrated into the plot

## **StarLite**

StarLite Web:

* Endless interpretation
* TVT log calculations are now significantly faster thanks to the implementation of the geomath library
* The AutoSteer 'Always ON' toggle has been moved to Custom View. Users with access to Custom View can now modify and save this parameter for Default View users

StarLite Android:

* While in Custom View, it's possible to activate logs, interpretations, and other objects to have them displayed on the cross-section and tracks
* Saving to the Default View and copying from the Default view features are now available

StarLite iOS:

* All extensions and dynamic logs calculations are fully supported beyond last survey point for interpretation segments
* The AutoSteer 'Always ON' toggle has been moved to Custom View. Users with access to Custom View can now modify and save this parameter for Default View users
* Patterns for mudlogs are now available

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/SLA%20Custom%20profile%20.gif?version=3&modificationDate=1719336578289&cacheVersion=1&api=v2&width=374&height=801)

## **Solo Feed 1.8.2**

Meet Solo Feed 1.8.2. This release includes:

* Ability to rename wells from the context menu on the object tree
* UI improvements (user messages, unified method order) for survey servers
* Handling 400 and 404 responses
* Other UI and Improvements and bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Feed-logo-black.png?version=4&modificationDate=1719347119238&cacheVersion=1&api=v2&width=680&height=128)

## **SoloBox**

* SB Output: added a feature that displays the last index and time lag for all WITS objects after starting or stopping the output
* Email Import: empty values for Md, Incl, or Azi will now be skipped during the email import process

![image2023-5-26_9-47-15.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-5-26_9-47-15.png?version=4&modificationDate=1719347051036&cacheVersion=1&api=v2&width=400&height=69)

## **DrillSpot 1.9.1**

This new release includes:

* Ability to display tops in Time mode on the linear widget. Tops can now be displayed in both Depth and Time modes.
* Improved track/trace behavior on the Linear widget
* Critical bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-07-31_13-51-20.gif?version=3&modificationDate=1719336579130&cacheVersion=1&api=v2&width=680&height=382)

# **July 2023**

---

## **Solo Connect**

[Here's the new Solo Connect](https://software.rogii.com/SoloConnect/SoloConnect-4.4.0.zip) version, which comes with significant improvements that enhance the performance of the platform.

**Performance Enhancements:**

* In this update, we focused on optimizing SoloConnect's performance, resulting in notable speed improvements for various database systems. The processing speed has been increased approximately 20 times for psql and Snowflake, and 10 times for MSSQL. For example, a HighLoad Processing task that used to take 16 hours in psql is now completed in just 1 hour!
* Additionally, we achieved an impressive 2.5x reduction in memory usage. Our team is committed to further enhancing processing speed in future updates.

**New Database Support:**

* Starting from this version, Solo Connect now fully supports MSSQL 2022, allowing users to seamlessly connect and manage their databases with the latest technology.
* As a reminder: AzureDB is also supported and can be set up as Microsoft SQL Server storage backend ([guide to configure Azure server](https://rogii.slack.com/files/U02J07QLM4G/F05DKJ51UC9/azure_sql_database_set_up.pdf?origin_team=T96H98CDP&origin_channel=C02Q1A978MT)).

**Important Directory and File Changes:**

* We have relocated the configuration files from C:\Users\User to C:\ProgramData\SoloConnect\config and the logs from C:\Users\User to C:\ProgramData\SoloConnect\log.

As always, it is recommended to back up your databases and configuration files before installing this release to prevent any potential data loss.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Connect-logo-black.png?version=9&modificationDate=1719336589363&cacheVersion=1&api=v2&width=960&height=141)

## **Admin Panel**

What's New?

* Users can now restrict the creation of an external user in the SSO settings
* Usage Reports can be run for:

  1. PAPI
  2. Petrel-plugin
  3. Python-SDK
  4. SOLO-Connect

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/7.13.23%20Admin%20Panel%202.png?version=3&modificationDate=1719336580249&cacheVersion=1&api=v2&width=680&height=529)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/7.13.23%20Admin%20Panel%201.png?version=3&modificationDate=1719336580729&cacheVersion=1&api=v2&width=979&height=299)

## **SoloBox**

A new release for SoloBox and WITSML Server includes:

* Wellbore Autoswitching for RigCloud platform

![image2023-5-26_9-47-15.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-5-26_9-47-15.png?version=4&modificationDate=1719347051036&cacheVersion=1&api=v2&width=400&height=69)

## **SOLO Feed release 1.8.1**

* Survey Servers: UI and streaming improvements
* Fixed bugs

![Solo-Feed-logo-black.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Feed-logo-black.png?version=4&modificationDate=1719347119238&cacheVersion=1&api=v2&width=400&height=75)

## **DrillSpot 1.8.3**

The new release includes:

* Ability to display tops in MD mode on the linear widget
* Bit and hole depth info bars now show last values on the linear widget
* Trace's last data point now highlighted by colored dot on the linear widget
* Improved email parsing to handle cells containing broken formulas
* Critical bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DrillSpot%201.8.3.gif?version=3&modificationDate=1719336581139&cacheVersion=1&api=v2&width=680&height=382)

## **SoloBox & WITSML Server**

The new release includes:

* Network Settings on SoloBox for managing Wi-Fi and Ethernet connections
* Cloud autoswitch improvements - select Well Wellbore for SoloBox streaming by name from Pason
* Added support for a new WITSML object - RIG (CRUD object via SOAP and API)
* Improved email parsing to handle cells containing broken formulas
* Infrastructure improvements

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo%20Box%20and%20WITSML.gif?version=3&modificationDate=1719336581569&cacheVersion=1&api=v2&width=680&height=368)

---

# **June 2023**

---

## **Data Manager (DTM)**

What's New:

* Polygons can now displayed on the plot in both TVT and TVDSS modes as vertical projections for every polyline intersected by the well spacing curtain

  + Users can measure the distance between a well and a polygon line in both scales
* Deviation lines for well trajectories are now calculated individually for each well from LP to TD to represent each well's curvature

  + Previously, deviation lines were calculated as projections to the well spacing azimuth line.
* Stability and interface fixes for Well Attributes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/6.29.23%20Data%20Manager%20Update%20-%20Lease%20Lines%20in%20GB_1.png?version=3&modificationDate=1719336582070&cacheVersion=1&api=v2&width=680&height=258)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/6.29.23%20Data%20Manager%20Update%20-%20Lease%20Lines%20in%20GB_2.png?version=3&modificationDate=1719336582497&cacheVersion=1&api=v2&width=680&height=264)

## **DrillSpot 1.8.2**

**What's New:**

* Hazards: Drag & Slack Off
* Other improvements and bug fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DrillSpot%201.8.2.gif?version=3&modificationDate=1719336582940&cacheVersion=1&api=v2&width=680&height=418)

## **Solo Feed 1.8.0**

**What's New:**

* Ability to create and rename wells
* Survey servers improvements
* Bug fixes.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/SoloFeed%201.8.0.gif?version=3&modificationDate=1719336583356&cacheVersion=1&api=v2&width=680&height=418)

## **Data Manager (DTM)**

**Gun Barrel plot:**

* TVDSS mode now works as a slicer, displaying well intersections with well spacing curtain. Deviation lines are no longer displayed for TVDSS
* The WS azimuth widget can now be dragged along the well in TVDSS, allowing you to find the right point for section and tie to the center of the well in TVT scale
* Grids can now be displayed in both TVDSS and TVT scales.
* The TVT plot now displays wells against either interpretation horizons or flattened grids

**Folders Window:**

* Object checkboxes have been removed from the folders tree to improve object selection performance
* We are transitioning the Folders Window from an object tree to a navigation area between major categories such as Wells or Grids and folders.
* Major categories (i.e. Wells or Grids) are now clickable and act as fast filters

**Objects Table:**

* Objects visibility settings on map view have been moved to the objects table
* Supported Sticks objects can now be moved between Virtual projects. Sticks in Map view, Gunbarrel plot, and Well Insights will be supported in upcoming releases

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Data%20Manager%20Update%206.14.23.png?version=3&modificationDate=1719336583810&cacheVersion=1&api=v2&width=680&height=338)

## **Solo Feed 1.7.0**

We are happy to introduce Solo Feed 1.7.0!

What's New?

* Surveys now stream from MagVar and SQC
* Traces required for RAC and KPI are moved up in the tracing interface
* Updated Solo projects list

\*It is strongly recommended that the transition from RTM to Solo Feed MagVar/SQC stream is done gradually in case there are unexpected problems with the new service. If any issues arise, we are still running RTM's FEED and are able to switch the stream back.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo%20Feed%201.7.0.gif?version=3&modificationDate=1719336584272&cacheVersion=1&api=v2&width=680&height=382)

## **Admin Panel**

* Batch Drilling (from Pason Trajectories) - Autoswitching for multilaterals and wells will occur based on the rig name from Pason
* Fixed bugs

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Box-logo-black.png?version=3&modificationDate=1719336584649&cacheVersion=1&api=v2&width=272&height=179)

## **StarSteer 2023.1**

We are excited to announce the release of StarSteer 2023.1!

New for StarSteer 2023.1:

* StarSteer 2023.1 is going to the dark side! **Dark Mode** provides a sleek interface that geosteerers can especially enjoy during night shifts.
* The new **Well Planning** mode allows users to quickly plan well pads in map view.
* **Tops** are now a part of the **Group Tree.** You can toggle them on and off in the Correlation Panel and preview them in a full spreadsheet for all wells.
* Creating **ProgTops** has never been easier from the new Grid Operations tab.
* Our **Stochastic Resistivity Inversion** can now be run on our powerful server machines0 launched directly from within StarSteer.
* **Download and install** the update from [this link](https://software.rogii.com/2023.1/StarSteer-2023.1.ActivationCode.zip).
* Сheck out our [product call demo](https://drive.google.com/file/d/1da-iiFPkiHJhmmccDGyZWlhdXpWtjFep/view?usp=sharing) and [webinar demo](https://kb.solo.cloud/StarSteer+2023.1+New+Release+Features++++May+18%2C+2023?updated_at=1685713239880) for more information

Check out the [Release Notes](https://kb.solo.cloud/StarSteer+Release+Notes) or the details below and get ready to experience StarSteer 2023.1 and take your geoscience workflow to the next level!

**Well Planning Mode**

* Introduced an easy and quick **well planning** mode with the ability to specify the
* ratio of the pad area, number of sticks, set azimuth, and place it in the map view to
* generate a set of sticks.
* **Sticks** are a new object as a product of well planning mode, with a spreadsheet
* containing SHL, LP, and TD points, and the possibility to add more waypoints.
* Sticks can also be **converted to** an empty **well** with a target line to view in the cross-section.

**User Experience and Interface**

* StarSteer is in **Dark Mode** by default, with all views and interface colors inverted.

  + "True" object colors are automatically adjusted to be visible on the dark background, making trajectory lines and logs more readable.
  + Solo Collaborators will still see true colors in light mode, while adjusted colors will be visible in dark mode.
  + Ability to switch back to the light version in the Project Settings.
* **Filters per object type,** allowing users to toggle off object icons they don't want to see in the object tree, such as target lines or interpretations.
* Fixed broken ribbon and fonts when moving StarSteer window between screens with different resolutions or scales

**Tops and Topsets**

* Expanded the Group Tree to include **Topset and Top Groups**, grouping individual names for a higher-level overview of all tops in the project.
* **More flexibility to the correlation panel and map view**. Turn on tops for all wells from the group tree or individually from the object tree.
* **Top Group Formatting.** Clean up tops in the project by renaming topset and top groups, and assign consistent names and colors to the whole group with the same name. Individual formats can still be changed in the object tree.
* Full **Topset Spreadsheet** now contains well names, making it easier to view all wells in a selected topset.
* **Bulk tops import.** While importing a set of tops, you can choose between single-well or multi-well import options.
* **ProgTops in Grid Operations Tab.** Create a topset as an intersection of an active trajectory or well plan with selected grids.
* **Top Depth Values** now available in the Map View for all displayed tops when this option is turned on in the VIEW tab.

**Major Features**

* **Resistivity Server** integration. Users can send stochastic inversion calculations directly from StarSteer to a Resistivity server.
* **Comments in horizontal track.** D’n’d a comment object into a track in the cross-section window.
* **Grid Transparency.** Adjust transparency and lightness in the Grid Format tab for the Map View.
* **Grids** can now be **sorted by depth** in the most probable order, replacing the previous alphabetic sorting.
* **Keep Target Line Azimuth** option when editing in the Geosteering Cross-Section gives users more control over target line azimuth after editing in the Map View.

**Major Improvements**

* **Folders.** Copy-paste of an object (e.g. well or interpretation) will keep the nested folders structure.
* **Color legends** in Cross-section for displayed Seismic and Geomodels.
* **Seismic:**

  + Can be displayed in log scale.
  + Improved import for some cases, such as the little-endian SEGY format, when units are not recorded or there are empty traces in the original file.
* **Solo Apps** menu is located in the upper right corner of StarSteer for quick access to web apps on solo.cloud.
* **WITSML Mudlogs.** You can now choose what data from mudlogs should be streamed into the well - either as a description or percentage.
* **Python:**

  + New methods to **get, set and reset Starred** Tops, Topsets, and Horizons.
  + Support of Endless interpretation

**Python Scripts**

* **Image Log along Wellbore in Cross-section.** Script generates a picture to support the picked dips or simply visualize the bed dips.
* **Export Image log to LAS file**.

**Minor Improvements**

* Fixed an issue where copying and pasting interpretations with Dynamic Logs, Image Logs, and Resistivity logs did not inherit the logs position in the tracks.
* Image Logs are now properly projected in well extensions to well plan or target line for accurate visualization.
* The TVT position of a segment boundary now corresponds to the position of a segment on the trajectory or extensions.
* Dropdown menus in the ribbon have the same order of objects as the object tree.
* Resistivity:

  + Reset curve matching button for a new Multi-layer inversion.
  + Improved auto matching of mnemonics for AziTrak Resistivity tool in the inversions drop-down menu.
  + For Stochastic inversion, MD end is set as max by default
  + Boundary Tracker Tool. Added 4 MHz curves

**Performance and Calculations**

* **Geosteering Cross-Section.** Improved performance of the vertical tracks in the geosteering window when displaying logs with 100,000+ values as thick lines.
* **Solo**:

  + Improved compression of objects during upload to Solo to speed up synchronization.
  + Improved synchronization of tops and topsets.
  + Fixed the issue of some objects jumping out of folders when working in virtual projects.
* Other bug fixes and general improvements.

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/StarSteer%202023.1.png?version=3&modificationDate=1719336585074&cacheVersion=1&api=v2&width=380&height=485)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/StarSteer%202023.1.png?version=3&modificationDate=1686233604001&cacheVersion=1&api=v2)

## **Starlite Web**

* Trajectory extension to the Well Plan
* Trajectory extension to the Target Line, trajectory interpolation, and dynamic logs calculations now utilize Geomath module calculations. This update ensures consistent calculations across all StarLite and StarSteer applications.
* Stability fixes to enhance the overall performance of the application

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/StarLite-logo-black.png?version=3&modificationDate=1719336585539&cacheVersion=1&api=v2&width=680&height=148)

---

# **May 2023**

---

## **SoloBox & WITSML Server**

The latest release for SoloBox and WITSML includes:

* Depth Log Resampling:

  + Elimination of repeated values
  + Default step is 0.5 (ft or m) with the ability to change it in Settings
  + Null values are placed if the missing interval is more than 10 times the Step
* Lag time Indicator for individual curves in the Output section
* Redesigned top bar and SoloBoxes list cards
* Rename Solo Boxes
* Performance optimization for email parsing of large Excel files

Fixed:

* The issue of infinite login page reloading
* Email depth indexes
* Mass spectrometer streaming issues from several sources
* Connection issues and freezes for Solo Boxes with SoloCloud

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/SoloBox%20WITSML%205.31.23%20Release.gif?version=3&modificationDate=1719336586034&cacheVersion=1&api=v2&width=680&height=368)

## **Starlite iOS**

* Implemented the capability to display corridor fill for well plans and target lines
* Updated dynamic log calculations and performance improvements for wells with high-density surveys
* Improved project navigation: Tap the dropdown button to switch between wells in the project

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Starlite%20iOS%205.31%20Release.png?version=3&modificationDate=1719336586478&cacheVersion=1&api=v2&width=680&height=510)

## **DrillSpot 1.8.1**

* New Statistics Table in Geotarget (corrected calculations and new design)
* Improved Crosshair tooltips in Linear (performance, trace's units)
* Ability to collapse the Ribbon
* Add widget buttons are on the ribbon panel
* User role in project was added to the user profile
* Other small fixes

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DrillSpot%201.8.1.gif?version=3&modificationDate=1719336586947&cacheVersion=1&api=v2&width=680&height=382)

## **Data Manager (DTM)**

We're excited to announce the latest update to our Data Manager, introducing the initial release of Well Attributes. This update empowers our users to seamlessly integrate attributes such as production summaries, well characteristics, and completion summaries into our system, allowing for enhanced filtering and Gun Barrel analysis capabilities.

Key highlights of the Well Attributes release:

* **Pre-defined Attributes:** We've curated a comprehensive list of pre-defined attributes, logically grouped in the column manager or any other window where you can make selections.
* **Advanced Data Manager License:** Users must have an Advanced Data Manager license to import Well Attributes.
* **Attribute Import from XLS, XLSX, or XLSM Files:** Data Manager facilitates attribute parsing and imports from XLS, XLSX, or XLSM files. The spreadsheet should be organized with wells listed as rows and attributes as columns.
* **Two-Step Import Process:** The import process consists of two main steps. First, pairing Solo wells with the corresponding wells in the spreadsheet. Second, pairing attributes from the spreadsheet with Solo Well attributes. Search functionality is available for wells and attributes in the respective fields.
* **Import Modes:** There are two import modes available. With Merge mode, only missing attributes are imported, while Replace mode overwrites all paired attributes for each paired well. Hovering over a cell provides a comparison between the original attribute in Solo and the one to be imported from the spreadsheet.
* **User and Project-Based Attribute Pairing:** Once attributes are paired, the pairing is remembered on a per-user and per-project basis. Even if the spreadsheet is updated with new values or its name is changed, users won't need to re-pair columns when running subsequent imports.
* **Enhanced Gun Barrel Plot:** The Gun Barrel plot now supports displaying bubbles based on different attribute parameters, allowing for color and size customization.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DTM%20Well%20Attributes_1.png?version=3&modificationDate=1719336587395&cacheVersion=1&api=v2&width=680&height=340)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DTM%20Well%20Attributes%20GIF.gif?version=3&modificationDate=1719336587897&cacheVersion=1&api=v2&width=680&height=424)

## **SoloBox & WITSML Server**

WITSML Server v2.5

* Cloud platform Improvements
* Performance optimization including new excel library for parsing email attachments.
* Add method for logout from solo. It fixed the problem with Expired solo cookie.
* API for resampling on Batch drilling rigs.
* Stabilization of SB-SBMP sync
* Operation bug fixes.

WITSML Viewer v1.10

* New solobox list with cards.
* Ability to rename solobox units.
* New Top bar design
* Time Lag column for log curves in the WITS output section
* Cloud Platforms window improvement
* Fluent UI for confirmation windows

SoloBox v1.17

* Log reset without deleting
* Depth log resampling
* Fix for logs reset after restart aggregator
* Fix for tuck depth indexes
* Mass Spectrometer Streaming

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-5-26_9-47-15.png?version=4&modificationDate=1719347051036&cacheVersion=1&api=v2&width=680&height=118)

## **Solo Connect Cloud**

* You can now pause a job in Solo Connect
* Solo Connect picks either starred or available topsets from the list to process it into the database
* A list of logs and horizon names can now be pasted into text boxes
* Project CRS & latitude & longitude columns are now in the Well Header table
* Create date and last revision date timestamps. All timestamps are in UTC 0
* The Zones column projects the closest horizon from above to every processed trajectory point.
* Starred tops & horizons flags

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Solo-Connect-logo-black.png?version=9&modificationDate=1719336589363&cacheVersion=1&api=v2&width=680&height=100)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Solo-Connect-logo-black.png?version=3&modificationDate=1690385401466&cacheVersion=1&api=v2)

## **DrillSpot 1.7**

* You can toggle between MD and Time for the zoombar in the navigation track
* Widgets have their own headers
* The linear widget design was upgraded with smaller trace headers, narrow tracks, add/delete buttons in tracks, and grids
* Major bugs are fixed
* You may need to hold down Ctrl and press F5 to do a hard reload of DrillSpot to see the new version

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DrillSpot%201.7%20GIF.gif?version=3&modificationDate=1719336589818&cacheVersion=1&api=v2&width=680&height=382)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Drill%20Spot%20%201.7.gif?version=2&modificationDate=1684500959951&cacheVersion=1&api=v2)

---

# **April 2023**

---

## **Solo Feed**

**The new Solo Feed features "StarSteer Logs Streaming" and "Trajectory Streaming" improvements:**

* The 'Append' has been added to 'Trajectory Streaming'
* "Logs without data" toggle changed to "Hide empty logs" toggle
* The upper level of data-tree now automatically expands if Solo well has one WITSML Link
* Logs and Trajectories in data-tree are updated every 2 minutes to reflect changes on WITSML server

**Design:**

* Solo Apps Design update in top bar
* "Pin and Collapse Ribbon" improvements for DrillSpot and Solo Feed
* Ability to display two decimal points in From/To columns
* Thousands separator added to numbers
* Reduced margin between Solo wells in the left panel data tree
* Left Panel with Solo wells is not hidden by default
* Other fixes and improvements

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-4-24_10-2-25.png?version=1&modificationDate=1719413169119&cacheVersion=1&api=v2&width=446&height=216)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-4-24_9-59-48.png?version=1&modificationDate=1719413169152&cacheVersion=1&api=v2&width=506&height=247)

# **Drillspot 1.7**

* Zoombar in left navigation track now has controls (available both in time and depth modes);
* Widgets have their headers (in old dashboards widget name in header may be incorrect, you need to create new widget to fix it);
* Linear widget design was upgraded (smaller trace headers, narrow tracks, add/delete buttons in tracks, grid);
* Major bugs are fixed.

Analytics zone MVP version will be delivered in testing mode (available only to one or two Solo companies) in few weeks from now.

![2023-04-26_14-43-07.gif](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/2023-04-26_14-43-07.gif?version=1&modificationDate=1719413169163&cacheVersion=1&api=v2&width=572&height=321)

# **StarLite Web**

* **Zone Statistics widget.** The widget shows % in zone, distance to top and bottom horizons and expected range to enter or exit the zone. You can change the state of the widget by clicking on it. The full statistics table is still available and can be accessed by hovering over the button to reveal it.
* **Editable min and max for logs.** You can now right-click on the log header or log itself on tracks to access a context menu that allows you to manually set the log limits or swap them. Please note that the context menu will also be displayed for a couple of times after the usual changing of min/maxes by drag action, just to introduce clients to the right-click feature.

![224.gif](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/224.gif?version=1&modificationDate=1719413169174&cacheVersion=1&api=v2&width=572&height=360)

# **Starlite IOS**

* New StarLite for iOS with image logs inside is available on the AppStore

![image (14).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image%20(14).png?version=1&modificationDate=1719413169185&cacheVersion=1&api=v2&width=572&height=429)

# **Starlite Android**

* Geomath integration
* Trajectory extension to the Well Plan.
* Improved trajectory extension to the Target Line

![image (15).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image%20(15).png?version=1&modificationDate=1719413169196&cacheVersion=1&api=v2&width=572&height=266)

## **Data Manager (DTM)**

* Integrated licensing: From now on, every import or data edit performed within Data Manager will require an Integrated license to proceed.
* Users with GEOTECH role will no longer be able to rename or delete virtual projects.
* Data Manager's Integrated license is also available in floating mode -

  + It is assigned only when someone triggers import functions. It is released when the session ends.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_80.png?version=1&modificationDate=1719413169207&cacheVersion=1&api=v2&width=250&height=41)

* An Integrated license is needed to view Gun Barrel plots

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_78.png?version=1&modificationDate=1719413169220&cacheVersion=1&api=v2&width=250&height=46)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_105.png?version=1&modificationDate=1719413169231&cacheVersion=1&api=v2&width=372&height=417)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_110.png?version=1&modificationDate=1719413169244&cacheVersion=1&api=v2&width=454&height=148)

* The Well Insights window now has a Comments tab.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_107.png?version=1&modificationDate=1719413169255&cacheVersion=1&api=v2&width=514&height=246)

# **March 2023**

---

## **StarLite Web**

* Top symbols now display along the well path in the cross-section
* Top names are now displayed only in the first horizontal track

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Starlite%20Web.png?version=1&modificationDate=1719413233282&cacheVersion=1&api=v2&width=456&height=297)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Starlite%20Web.png?version=2&modificationDate=1684500990722&cacheVersion=1&api=v2)

## **DrillSpot 1.6**

* New navigation time-depth track with zoom bar in Linear widget in time mode
* Updated bit and hole depth info bars
* Improved grid Linear widget
* Saving user settings
* You may need to hold down Ctrl and press F5 to do a hard reload of DrillSpot to see the new version

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/DrillSpot%201.6.png?version=1&modificationDate=1719413233316&cacheVersion=1&api=v2&width=518&height=255)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/DrillSpot%201.6.png?version=2&modificationDate=1684501001047&cacheVersion=1&api=v2)

## **StarLite for iOS**

* Top symbols are now supported along the well path in the cross-section
* It is now possible to achieve a comprehensive view of object names for easier navigation by expanding  the object tree window to cover almost the entire window
* Trajectory extension to the Well Plan
* Improved trajectory extension to the Target Line
* Trajectory-related calculations have been transferred to the Geomath library

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Starlite%20for%20iOS.png?version=1&modificationDate=1719413233329&cacheVersion=1&api=v2&width=268&height=578)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/SL%20iOS.jpg?version=1&modificationDate=1684501105949&cacheVersion=1&api=v2)

## **Python SDK 0.4**

* Now available using the pip install Rogii-Solo command
* The new version includes support for the latest Interpretation 2.0 format
* This is a beta version so may still contain some bugs

## **SOLO Connect Desktop 4.3.1**

* Updated with improved interface responsiveness and profile processing performance for Open Works storage
* There is no need to set up the Open Works environment while re-installing the new Solo Connect update
* It is important to note that you must change the log on account for the Solo Connect service from the default value to the same Windows user account that runs Solo connect

# **Solo Connect Cloud**

* We have updated the [Solo Connect Cloud](https://connect.solo.cloud/) with support for Endless Interpretation.  
  The interpretation table will only be assembled for actual trajectory points only.

## **SOLO Feed 1.5**

* StarSteer Streaming; Independent Streaming from Starsteer to Solo from a witsml server
* Trajectory Streaming: Streaming data directly from a witsml server to Starsteer
* Ability to aggregate and stream data from multiple witsml servers
* Several streaming modes; Trajectory (Replace & Merge), Logs (Merge & Append)
* Group checkboxes & Logs without data toggle allows, with couple of clicks, to select all non-empty logs

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-3-22_9-28-21.png?version=1&modificationDate=1719413233341&cacheVersion=1&api=v2&width=552&height=268)

## **SOLO Data Manager**

* Now you can see the outline of the Co-ordinate Reference System

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Data%20Manager1.png?version=1&modificationDate=1719413233355&cacheVersion=1&api=v2&width=334&height=342)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Data%20Manager1.png?version=2&modificationDate=1684501031329&cacheVersion=1&api=v2)

* X-Y widget!
* Now you can simply click on any point within the CRS frame on the map and get its coordinates instantly. With the added convenience of copying the coordinates to your buffer, you can easily use them for further work.

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Data%20Manager2.png?version=1&modificationDate=1719413233367&cacheVersion=1&api=v2&width=388&height=229)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Data%20Manager2.png?version=2&modificationDate=1684501044095&cacheVersion=1&api=v2)

* You can now toggle township grids off and on
* This feature covers most of the USA and Alberta allowing you to explore you desired areas in detail
* Get ready to take a deep dive into the roadmap and uncover new insights!

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Data%20Manger3.png?version=1&modificationDate=1719413233379&cacheVersion=1&api=v2&width=432&height=307)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Data%20Manger3.png?version=2&modificationDate=1684501052727&cacheVersion=1&api=v2)

# **Admin Panel**

We are excited to announce that we have made several updates to the Admin panel, which we believe will improve your experience.

One of the most notable changes is the ability to multi-select rows using the Shift key. This feature is now available for users in the Users and Global Project/Virtual Project tabs, making bulk actions much more convenient.

Additionally, we have made it easier to see your licenses because they are now sorted by the number your company has. This can be seen when you open the filter window.  We hope that these fixes will make using the Admin panel a more seamless and efficient process for you.

* User Rights - updated GEOTECH role - these users cannot update or delete objects any longer. StarSteer will throw Undefined error for now if a geotech tries to do it.

---

# **February 2023**

---

# **StarLite Android**

* New Object Tree that displays the Default view (Custom view coming soon)
* Tap on the cross-section to access the panel and drag the view until it is the desired size

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/SL_Android.png?version=1&modificationDate=1719413233404&cacheVersion=1&api=v2&width=251&height=539)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/Data%20Manger3.png?version=2&modificationDate=1684501052727&cacheVersion=1&api=v2)

# **StarLite Web**

* Comment boxes now prevent text overflow
* Comments can be auto-hidden so overlapping comments will be hidden on the screen.  Hidden comment boxes can be viewed by hovering the mouse over them.
* Image log dips have an updated geosteering dip calculation

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/chrome_zEbZMhMcf6.gif?version=1&modificationDate=1719413233419&cacheVersion=1&api=v2&width=468&height=269)

# **StarLite iOS**

* Geosteering interpretations now have grid extension

[![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image.jpg?version=1&modificationDate=1719413233430&cacheVersion=1&api=v2&width=420&height=203)](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1830489670/SL_Android.png?version=3&modificationDate=1684501067576&cacheVersion=1&api=v2)

# **Solo Connect Desktop 4.3.0**

* Support for Endless Interpretations - The interpretation table will only be assembled for actual trajectory points only.
* Addition of Min/Max MD values to log metadata.

### Warning

**Once an interpretation is modified in StarSteer 2022.3, it will no longer be recognized by previous Solo Connect versions (4.2.1 and below).**

* Updating to the latest version does not require uninstalling previous versions. User and Connection settings will remain unaffected.

# **Solo Data Manager**

* Ruler segments, on the Gun Barrel plot, are now highlighted when you hover over them.
* The ruler hint window now displays both the minimum distance between two wells and their average.

* An icon for the base lateral has been added to the Gun Barrel plot. In addition, wells in the plot will now be highlighted when hovered over or selected.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-2-13_12-55-29.png?version=1&modificationDate=1719413233443&cacheVersion=1&api=v2&width=406&height=277)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-2-13_12-55-47.png?version=1&modificationDate=1719413233459&cacheVersion=1&api=v2&width=398&height=280)

# **Activity Log / Admin Panel**

* The Activity Log has been updated with the Source column. Depending on where the wells/objects are created, this dedicated column will show the well's origin.
* The Admin panel has been updated with:

  + Compact view for the Users and Projects tabs
  + Improved indication for bulk actions with licenses.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/Screenshot_83.png?version=1&modificationDate=1719413233474&cacheVersion=1&api=v2&width=416&height=154)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image%20(6).png?version=1&modificationDate=1719413233491&cacheVersion=1&api=v2&width=341&height=445)

---

# **January 2023**

---

# **StarSteer 2022.3**

We are thrilled to announce the release of StarSteer 2022.3, the most significant update of 2022!

**New** for StarSteer 2022.3:

* **Endless Interpretations**: Interpretations now go beyond the last survey point giving you the flexibility to plan and change the structure for the future.
* **Well Correlation Mode**: Draw a new correlation line directly in Map View by connecting the wells.
* **Group Tree and Log Groups**: Introducing the Group Tree. This tree will eventually combine many objects that are children of the wells. We are starting with Log Groups. Individual names are grouped, so that you see all the logs in the project at a higher level.
* **Multi-well Auto Steer**: Import a set of wells and typewells with the proper surface hole locations, gamma logs and typelogs, and typewell topsets. Then just hit Run.
* **Seismic:** Import window now automatically sets the proper bytes for X, Y, Z, Inlines and Cross-lines headers. You can also preview the SEGY file header info.

...And so much more!

Check out the [full release notes](/StarSteer+Release+Notes) for an in-depth description of all the new features being released this new year with StarSteer 2022.3!

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-2-13_9-53-9.png?version=1&modificationDate=1719413233507&cacheVersion=1&api=v2&width=438&height=429)

# **Solo Data Manager**

* Gun Barrel Azimuth Widget (drag and drop)
* Tasks on integration imports of trajectories from TGS
* Click on a well to get X,Y coordinates in Map View
* Change the base well of your Gun Barrel plot by using Drag'n'drop in the map.
* UI fix for the Ruler tool on the map
* Showing well attributes from DTM in the activity log
* When importing, DTM will let you know the number of trajectories it imports

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-2-13_9-59-48.png?version=1&modificationDate=1719413233521&cacheVersion=1&api=v2&width=402&height=197)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image2023-2-13_10-0-21.png?version=1&modificationDate=1719413233538&cacheVersion=1&api=v2&width=356&height=174)

# **Starlite**

We have updated StarLite Web

* StarLite is ready to receive Endless Interpretation and display segments only for actual trajectory. We'll support trajectory extensions and segments beyond trajectory later in Q1.
* Receiving default profile from SS
* Multiple copies of the well log can be displayed at several tracks. Hold the Ctrl key and d'n'd log to create a copy. Just as in SS
* Infobar shows the user's project role instead of the default

New version of StrarLite for iOS is also available on the Market!  
*What’s new in this version?*

* StarLite is ready to display Default profiles pushed from StarSteer!
* Additional new developments allow it to support StarSteer's Endless interpretation format: all segments are tied to MD and are displayed for actual survey points only.

Fresh StarLite for Android is available on the Market!   
**WHAT’S NEW**

* StarLite is ready to display Default profiles pushed from StarSteer!
* StarSteer's new Endless interpretation format supported: all segments are tied to MD and are displayed for actual survey points only
* Multiple interpretations saved in the Default profile might be displayed on the cross-section

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4583850007/image.png?version=1&modificationDate=1719413233551&cacheVersion=1&api=v2&width=442&height=204)

---