# ROGII | Help Resources

Source: https://kb.solo.cloud/Solo+Feed+What+s+new?updated_at=1782855833859

![Solo-Feed-logo-black-20230330-041708.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Solo-Feed-logo-black-20230330-041708.png?version=1&modificationDate=1729524771781&cacheVersion=1&api=v2&width=148&height=28)

Check here often for the latest updates, releases, and newest features that we're working on.

Latest Solo Service is available via this [link](https://software.rogii.com/soloservice/SoloService.zip).

# November 2026

## **Well Streaming**

* [**Well Streaming**](https://kb.solo.cloud/How+to+Start+Streaming)**:** A new single-screen flow shows every object you can stream. Drag objects from a source to map them and start streaming right there. (existing, link fixed)
* **More Ways to Start Log Streaming:** Start streaming a log by ticking its checkbox (streaming starts straight away), by dragging and dropping it, or by clicking it and choosing an option from the menu.
* **Add Curves to an Active Stream:** Add new curves to a running stream without stopping or restarting the curves already streaming.
* **Faster Drag-and-Drop:** Dragging and dropping stays smooth on wells with hundreds of streaming curves, with no UI freezes.
* **Auto-Pairing Time and Depth Logs:** Drop a time or depth log onto a trace, and the matching log of the other index from the same source is added automatically.
* **Pause and Resume Trajectory Streams:** Pause a trajectory stream and resume it later.
* **Private Wells by Default:** New wells are private by default. Change this per project in Settings.
* **Rig, Spud Date and API in the Object Tree:** View and edit these Solo attributes directly in the object tree.
* **Object Counter for Folders:** Folders in the object tree show how many objects they hold.
* **Floating-License Access Control:** Admins can limit Feed access for users on floating licenses.

## **Project Exchange**

* **GeoGraphix, Kingdom and Petra Connectors:** Connect an on-premises Solo Service to local GeoGraphix, Kingdom and Petra directories to set up and manage bulk data transfers into your Solo project.
* **More WellView Databases:** Transfer data from local WellView databases hosted on Databricks, MS SQL Server or Snowflake into your Solo project through an on-premises Solo Service.
* Feed Output and Feed Exchange are now part of Project Exchange.

### **General**

* **New Languages:** Solo Feed is now available in Spanish. Switch the language in your user profile. Russian and Chinese can be turned on for your organization on request.

![image-20261116-214021.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20261116-214021.png?version=1&modificationDate=1794865223779&cacheVersion=1&api=v2&width=565&height=303)

![image-20261130-212124.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20261130-212124.png?version=1&modificationDate=1796073686713&cacheVersion=1&api=v2&width=520&height=119)

![image-20261130-212138.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20261130-212138.png?version=1&modificationDate=1796073699909&cacheVersion=1&api=v2&width=282&height=61)

![image-20261130-212425.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20261130-212425.png?version=1&modificationDate=1796073867306&cacheVersion=1&api=v2&width=388&height=546)

# October 2026

## **Feed Input**

* **Rogii support**: engineers can open other companies projects in Solo Feed to diagnose issues directly, without asking for your credentials. Power and Lead Support can make changes on your behalf; Tech Support has view-only access.
* **Restart Stream Options in DrillSpot Traces** :Restart a stream come s in full options now. Users can restart streaming in full, for new data only, or from a chosen time or depth, so data you already have is not downloaded again.
* **Append Mode for Geometry Streaming** : Choose whether Sections, Runs and Casing streamed from Innova and WellView are added to the existing data or replace it.
* **Optional Depth Traces for Slide Sheet and Projection to Bit** :Map continuous inclination and azimuth from measurement-while-drilling and rotary steerable tools as optional depth inputs
* Wellview hosted on Oracle can now be added and its objects streaming via Solo Service 26.10

## **Feed Output**

**Group Selection Includes Future Objects: s**elect an entire group (logs, horizons, interpretations, topsets, well attributes) and any objects added to it later are exported automatically — no need to reselect. Requires Solo Service 26.10.

**Well Attributes:** Identifier & List**,** both types are now exported to external databases alongside all other well attributes.

## **Feed Exchange**

**Stop Processing:** Stop any running Exchange process.

**Petrel Tree Auto-Refresh:** The Petrel Studio object tree picks up changes automatically and refreshes before each scheduled run.

**OSDU Integration:** Connect to OSDU and exchange Wells, Wellbores (including sidetracks), trajectories, logs, and formation tops. Compatible with the OSDU community platform (milestone M22 / v0.26).

![image-20261026-155036.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20261026-155036.png?version=1&modificationDate=1793029839083&cacheVersion=1&api=v2&width=529&height=234)

# September 2026

## **Feed Input**

* Get Rig data from any WITSML or Pason DataHub source, and manage the Rig object for each well in the object tree.
* Solo wells are now matched to file data by API in addition to name, finding more matches across multi-page DDR reports.
* Prevent streaming and data changes on locked objects, with folder structure kept intact.
* Private objects: are visible only to their owner — hidden from everyone else in the object tree and data streams, except managers, who can choose to reveal them via the new "Show All Private Objects" toggle.

![image-20260924-183455.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260924-183455.png?version=1&modificationDate=1790274899486&cacheVersion=1&api=v2&width=246&height=222)

# August 2026

## **Feed Input Enhancements**

* **Definitive Survey from SQC**: Solo Feed now supports direct connection and live streaming of corrected surveys from **SuperiorQC (SQC)**. This allows users to stream definitive surveys directly from the source into their projects.
* **Consistent Behavior for SQC & MagVAR**: Both SQC and MagVAR sources have been updated to behave like standard Input types. A key improvement is that these sources no longer disappear from the interface after trajectory streaming is stopped, ensuring a more stable user experience.

## **StarSteer & Solo Feed Synchronization**

* **Streaming**: You can now rename a log or move it to a different folder within StarSteer without breaking the active stream. Solo Feed automatically detects these changes while maintaining the data flow.
* **Improved UX**: If a curve that is currently being streamed is deleted in StarSteer, Solo Feed will now trigger a notification to alert the user. This prevents "silent" streaming failures and allows for immediate troubleshooting.
* **Streaming Curves with Identical Mnemonics**: Each curve is now tracked by a unique internal **UUID** rather than just its name. This allows multiple curves with the same mnemonic (e.g., multiple "GR" logs from different sources) to stream independently into different folders without conflict.

![image-20260807-174216.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260807-174216.png?version=1&modificationDate=1786124538212&cacheVersion=1&api=v2&width=543&height=175)

![image-20260807-174233.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260807-174233.png?version=1&modificationDate=1786124554941&cacheVersion=1&api=v2&width=503&height=112)

# July 2026

## Feed Input

* **"Email To" auto-generation feature**: automates email address creation and management for Email sources in Solo Feed, replacing manual address entry with system-generated and custom addresses per organization.

## Feed Output

* Well attributes can now be transferred to external databases

## Feed Exchange

* Bi-directional well attributes exchange with Petrel Studio. Group tree view is now added for both Solo and Petrel Studio.

# June 2026

## Feed Input

* **Organizational Log** [**Templates**](https://kb.solo.cloud/Template)**:** Create and share standardized curve list templates across your team to ensure data consistency.
* **On-the-Fly Mnemonic Renaming:** Rename incoming source logs directly within the interface to match your preferred StarSteer curve naming conventions.
* **Direct Streaming Navigation:** Use the new quick-jump feature to transition instantly from Input or Output views to their exact subsection on the Streaming page.
* **Stream WITSML messages**: Depth based comments can be streamed now under “Rig Memos” folder. In Starsteer and Drillsport the received data will live under the same folder name.

## Feed Output

* **Detailed Health Status for Output:** Database-specific errors for MSSQL, PostgreSQL, and Snowflake when an output is unavailable

## Feed Exchange

* **Petrel Studio Bi-Directional Transfer for Polygons & Interpretations:** send polygons and interpretations between Solo and Petrel Studio.
* **Multiple Petrel Studio Connections**  
  Connect up to 10 Petrel Studio repositories within a single Solo Service App and run their processes.
* **Tree Search & Filtering:** added search and filters to the object trees to extend settings flexibility.

![image-20260611-151810.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260611-151810.png?version=1&modificationDate=1781191091955&cacheVersion=1&api=v2&width=673&height=331)

![image-20260629-163820.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260629-163820.png?version=1&modificationDate=1782751104401&cacheVersion=1&api=v2&width=223&height=77)![image-20260629-164240.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260629-164240.png?version=1&modificationDate=1782751363757&cacheVersion=1&api=v2&width=673&height=161)

# May 2026

## **Feed Output**

* **Output Process Renaming**  
  Allowed customization of any process names to define target database tables or to continue streaming into previously created ones.
* **Output Schedule Control**  
  Scheduled processes can be directly switched on/off by toggle button from the process control panel.

## **Feed Exchange**

* **Bi-Directional Transfer for Grids:** Exchange Grids data between Solo and Petrel Studio is now available.

# April 2026

## Feed Input

* **MudLog Stream:** WITSML Streamed Mudlog objects are now supported in the StarSteer logs tab. Muglog data can be streammed in real time to both StarSteer and DrillSpot.

## **Feed Output**

* **Output Smart Processing**  
  Transfers only the wells and related objects that have changed since the last update. Unchanged wells are skipped entirely
* [**Output Stop Processing**](https://kb.solo.cloud/Data+Transferring)  
  Added the ability to manually stop data transfers at any time.
* [**Output Health Status**](https://kb.solo.cloud/Input+Status)  
  Visual indications for output availability, connection errors, and real-time execution status.
* [**Output Processing History**](https://kb.solo.cloud/Data+Transferring)  
  Detailed logs for unsuccessful runs to assist with troubleshooting.

## **Feed Exchange**

* **Bi-Directional Transfer for Well Plans**  
  Exchange well plans data between Solo and Petrel Studio.
* **Output Processing History (Details):** Detailed logs for unsuccessful runs to assist with troubleshooting.

![image-20260430-165930.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20260430-165930.png?version=1&modificationDate=1777568372647&cacheVersion=1&api=v2&width=677&height=336)

# March 2026

## **Solo Feed Input**

[**Multi-page DDR Email Parsing**](https://kb.solo.cloud/Data+Sources.)

* A single PDF file containing reports for multiple wells within your organization can be processed automatically.

[**Image Log: Build & Stream**](https://kb.solo.cloud/Data+Sources.)

* Create an Image Log from WITSML curves and stream it to StarSteer in real time with automatic updates.

[**WITSML Connection Search & Filter**](https://kb.solo.cloud/Data+Sources.)

* Added search and filtering to WITSML Connections for easier setup and management. (pictured)

![Filter WITSML Connxn.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Filter%20WITSML%20Connxn.png?version=1&modificationDate=1772642556145&cacheVersion=1&api=v2&width=385&height=110)

## **Solo Feed Output**

### **Output** [**Processing History**](https://kb.solo.cloud/Data+Transferring)

* Comprehensive processing history for each run, including execution timestamps, duration, and the initiating user.

### **Reorganized Object Tree**

* Interpretation selection is now incorporated into the tree with additional validations and suggestions.

## **Solo Feed Exchange**

### **Bi-Directional Transfer for Logs**

* Exchange log data between Solo and Petrel Studio.

### **Automated Well Matching**

* Implemented multi-tier well identification (by Name, API/UWI, and Solo UUID) between Solo and Petrel Studio to prevent duplicates.

**Solo Service v26.3.0** *(latest version is always available via this* [*link*](https://software.rogii.com/soloservice/SoloService.zip)*)*

# February 2026

## **Solo Feed Output**

[**Push Data to PostgreSQL**](https://kb.solo.cloud/Solo+Service)

* Connect to a local PostgreSQL database via Solo Service and run output processes for all supported object types

[**New Process Status: Pending**](https://kb.solo.cloud/Data+Transferring)

* Shows that the process is queued and will start shortly

**Faster Output UI**

* Removed freezes and unnecessary loaders for smoother performance

## **Solo Feed Exchange**

**Bi-Directional Transfer for Topsets and Tops**

* Exchange Topsets and Tops data between Solo and Petrel Studio.

**Scheduled Process Execution**

* Schedule your process to run automatically at a defined time

## **Solo Service v26.2.0** *(latest version is always available via this* [*link*](https://software.rogii.com/soloservice/SoloService.exe)*)*

[**Local PostgreSQL Connection**](https://kb.solo.cloud/Solo+Service)

* Added support for connecting to a local PostgreSQL database

**No Login Interruptions**

* Solo Service automatically keeps you logged in during long operations

## **Solo Feed Input**

[**Create Custom Traces by Drag-and-Drop**](https://kb.solo.cloud/Stream+data)  
Drag a curve or a folder with multiple curves into the DrillSpot Custom Traces area — traces will be created automatically and filled with curves from the source.

# January 2026

[**Mud Reports via Email Source**](https://kb.solo.cloud/Data+Sources.)  
Mud Reports can be parsed to automatically extract data to:

* Populate in DrillSpot
* Create depth logs with weight parameters in StarSteer

![MudReport.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/MudReport.png?version=1&modificationDate=1769120070709&cacheVersion=1&api=v2&width=605&height=327)

[**Streaming Status Page for Outputs**](https://kb.solo.cloud/Output+Status)**:**  
View all output processes and statuses in one place.

![FeedOutput StreamingStatus.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/FeedOutput%20StreamingStatus.png?version=1&modificationDate=1769012252557&cacheVersion=1&api=v2&width=547&height=284)

# December 2025

Solo Feed 2.27.0

* [**StarSteer Logs Streaming to Folder**](https://kb.solo.cloud/Stream+data?updated_at=1767134086558)

Organize streaming into Solo well-level folders for better structure and traceability.

* **Light Mode Interface (pictured)**

Easily turn off dark appearance in settings and enjoy the light UI.

![Light Mode.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Light%20Mode.png?version=1&modificationDate=1766593041795&cacheVersion=1&api=v2&width=605&height=309)

Solo Feed Exchange Release 4.0.0:

**Solo Service App Upgrade**

* **Improved Monitoring & Stability -** multiple internal improvements and added monitoring tools for easier troubleshooting.
* **App Version Display -** application version is now visible for users.
* **New Source: Petrel Studio (SLB) -** added support for Petrel Studio as a new source connection.

**Feed Exchange | Petrel Studio Integration**

* **Connect via Solo Service** to Petrel Studio through Solo Service running on the local PC.
* **Register to Solo Org**
* **Select in Feed Exchange (pictured) -** once connected, select the source in the Feed Exchange tab (requires license for each Solo user)

![DB Connection.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/DB%20Connection.png?version=1&modificationDate=1765310099764&cacheVersion=1&api=v2&width=426&height=292)

# November 2025

### Solo Feed Output:

Release 3.1.0 Improvements:

* **SaaS Snowflake Optimization:** Key improvements targeting performance and efficiency for SaaS SF processes.
* **Enhanced Logging:** Expanded and more detailed logging for improved monitoring and troubleshooting.
* **Improved User Processing Statuses:** Optimized and updated processing status flow for clearer and more accurate user feedback.
* **Reworked Process Queue Handling:** Updated internal queue mechanics for increased stability and performance.
* **Output UI Enhancements:** Visual and functional improvements to the Output interface.
* **Large Project Processing Stability:** Increased reliability and stability when handling large-scale projects.

### Solo Feed Input:

[Pre-Listed Popular WITSML Servers](https://kb.solo.cloud/Data+Sources.)

* Pick a common server — just enter login and password to connect

**Org-Wide or Project WITSML Connections**

* Create WITSML Connections at the organization level or for a specific project

**All Projects on Streaming Page**

* See streams across all projects; actions depend on user project permissions

**Role-Based Project Restrictions**

* GEOTECH and VIEWER roles now have limited rights to modify connections or configure streamings

![Popular Pre-List.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Popular%20Pre-List.png?version=2&modificationDate=1762795781003&cacheVersion=1&api=v2&width=576&height=307)

# October 2025

### Solo Feed Input:

* [DDR from Pason](/DDR+Streaming#PASON-DDR-Connection)  
  Automatically receive DDR data from Pason and view it in DrillSpot and Boss Dashboard

![BOSS Dashboard Pason DDR.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/BOSS%20Dashboard%20Pason%20DDR.png?version=1&modificationDate=1761073149254&cacheVersion=1&api=v2&width=732&height=649)

* Personal Projects Highlight  
  Personal projects are now marked with a distinct icon in the project list

![SoloProject P.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/SoloProject%20P.png?version=1&modificationDate=1760718810712&cacheVersion=1&api=v2&width=217&height=115)

* [More Filters for StarSteer Logs](/StarSteer+Logs+Streaming#Search-and-Filter-Logs)  
  Added ability to filter logs by units

![Fitler by Units.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Fitler%20by%20Units.png?version=1&modificationDate=1760718451147&cacheVersion=1&api=v2&width=464&height=442)

> [Solo Feed Output SaaS](https://kb.solo.cloud/Solo+Feed+Output+SaaS) is now released:
>
> * Available to users and organizations with a Feed Cloud Output license
> * Configure on demand or scheduled pushes of data to MS SQL or Snowflake databases from feed.solo.cloud
> * Supported objects for streaming include Well Headers, Trajectories, Interpretations, Topsets, and Target lines
> * Rename any process without stopping active streams

![Solo Feed Output Page.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Solo%20Feed%20Output%20Page.png?version=1&modificationDate=1759352077771&cacheVersion=1&api=v2&width=876&height=664)

# September 2025

> Folders with Time and Depth-based curves can now be [auto-mapped by folders](/Trace+Mapping#Drag-%26-Drop-Folders-for-Curve-Auto-Mapping) containing specific mnemonics. This will ensure that auto-mapping selects the correct mnemonic when creating traces in Solo Feed.

# August 2025

> We have rolled out Desktop **Solo Feed Output**, which will replace Solo Connect with the same functionality. In Solo Feed Output, you can set up scheduled jobs to pull out of data out of Solo Cloud and into your SQL database (currently Snowflake and MSSQL supported). Reach out to Rogii Support or your Account Executive if you have any questions.

> New Solo Feed release (2.24.0) includes:  
>   
> **Unified Source List**  
> All providers are now listed without grouping for faster access.  
>   
>   
>   
>   
>   
>   
>   
> **Folder Drag & Drop for Curve Automapping**  
> Drop a folder into Traces to automap its curves.  
>   
> **Sticky Header in DrillSpot Traces**  
> Action buttons stay visible while scrolling or expanding layout.  
>   
> **Append Mode by Default for StarSteer Logs**  
> The type can be changed manually at any time.

![image (21)-20250808-183555.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image%20(21)-20250808-183555.png?version=1&modificationDate=1754678198515&cacheVersion=1&api=v2&width=618&height=600)![image (22)-20250808-183603.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image%20(22)-20250808-183603.png?version=1&modificationDate=1754678311049&cacheVersion=1&api=v2&width=518&height=49)![image (23)-20250808-183608.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image%20(23)-20250808-183608.png?version=1&modificationDate=1754678388459&cacheVersion=1&api=v2&width=558&height=260)

# June 2025

* **Object Tree Updates**  
  Ability to filter by streaming status: Active, Delay, Error  
  Improved performance for large datasets and instant tree refresh after changes  
  "Collapse All" / "Expand All" buttons for faster navigation
* **Daily Drilling Report Processing**

  + Set up an [Email source](/Email+Parsing) with DDR enabled, send a PDF file, and automatically receive summarized data in [Boss Dashboard](/Landing+Page) and StarSteer. In StarSteer these are visible as comments.

# May 2025

* **License-based Access Hints**

  + Provides clear prompts to help users access functionality unavailable due to missing licenses.
* **DrillSpot Trace Completion Indicators**

  + Displays real-time trace mapping status and hints to complete required data.
* **Refresh Trace Streaming**

  + Helps update trace data when it stalls or contains missing values.
* **Last Update for Traces**

  + Each trace with selected data now displays the timestamp of its last update.

![image-20250620-202200.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20250620-202200.png?version=1&modificationDate=1750450922008&cacheVersion=1&api=v2&width=691&height=306)

Daily Drilling Reports as Comments in StarSteer

![Screenshot 2025-05-20 092855-20250520-152901.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Screenshot%202025-05-20%20092855-20250520-152901.png?version=1&modificationDate=1747755715673&cacheVersion=1&api=v2&width=624&height=323)![image-20250520-154209.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image-20250520-154209.png?version=1&modificationDate=1747755665295&cacheVersion=1&api=v2&width=624&height=392)

# April 2025

* **Merge similar logs**

  + Select and merge multiple logs for each DrillSpot Trace
* **WITSML Connection Management**

  + Track where the WITSML connection is used and jump there for follow-up actions
* **Components from Innova**

  + Stream components to DrillSpot from the Innova source

![Merge Similar Logs.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Merge%20Similar%20Logs.png?version=1&modificationDate=1744915927607&cacheVersion=1&api=v2&width=356&height=190)![WITSML_Sources.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/WITSML_Sources.png?version=1&modificationDate=1744915977092&cacheVersion=1&api=v2&width=356&height=233)

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Components.mp4)

# **March 2025**

* **New Source NOV**

Connect and stream surveys instantly from NOV Sever.

* **Trace Mapping redesign**

New user experience, one-page view, easy drag & drop, error alerts.

* **All Projects on Streaming Status Page:**

Boosted speed to open all in one click

![image (4).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image%20(4).png?version=1&modificationDate=1741387001703&cacheVersion=1&api=v2&width=328&height=399)[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/New%20UX%20Traces.mp4)

# **January 2025**

* **Project Status Display**

Organized into two groups: With Streaming Wells (blue icon) and Other Projects (grey icon)

* **Sources Management**

Stop data streaming from all Sources simultaneously or individually

* **Improved support for Streaming Logs in StarSteer Mudlogs**

Mudlog channels are updated automatically when changes occur in log data

* **New Icon for Wells in Object Tree**

Additional sign to mark empty Solo Wells

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Project%20Status%20Display.mp4)

![image (2).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/image%20(2).png?version=1&modificationDate=1737651236775&cacheVersion=1&api=v2&width=390&height=200)

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4758634642/Sources%20Management.mp4)