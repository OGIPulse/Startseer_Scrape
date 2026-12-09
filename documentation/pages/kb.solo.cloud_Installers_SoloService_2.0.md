# ROGII | Help Resources

Source: https://kb.solo.cloud/Installers+SoloService+2.0

[How-to articles (2)](/How-to+articles+2)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Installers SoloService 2.0

## Latest version:

🔗 <https://software.rogii.com/soloservice/SoloService.zip> - always the latest build.

## **Version 26.13.0 (December 1, 2026)**

### content.emoticon.star **Project Exchange**

* **Project Exchange: OpenWells Connector**  
  Import wells and trajectories into a Solo project from OpenWells on SQL Server.
* **Scheduled WellView Transfers**  
  Run WellView transfers on a schedule and track every run in the processing history.
* **Source Connection Status**  
  See what's wrong with a Kingdom, Petra or GeoGraphix connection, right in the source list and the configurator.
* **Completions and Typewells Export**  
  Export Completions and Typewells to MS SQL, PostgreSQL, Snowflake and Databricks, each object as a separate table.
* 🔧 **Bug Fixes**

## **Version 26.12.0 (November 17, 2026)**

### content.emoticon.star **Project Exchange**

* **Project Exchange: GeoGraphix, Kingdom & Petra Connectors**  
  Connect an on-premises Solo Service to local GeoGraphix, Kingdom, and Petra directories to configure and manage bulk data transfers into your Solo project via Project Exchange.
* **Project Exchange: Expanded WellView Database Support**  
  Transfer data from local WellView databases hosted on Databricks, MS SQL Server, or Snowflake into your Solo project via an on-premises Solo Service.

### content.emoticon.star **Solo Service 26.12.0**

* **Solo Service 26.12.0 Required**  
  Update Solo Service to support the new GeoGraphix, Kingdom, Petra, and WellView connectors.
* 🔧 **Bug Fixes**

## **Version 26.11.0 (November 9, 2026)**

### content.emoticon.star **Project Exchange**

* **Project Exchange: Output & Exchange Merged into One Tab**  
  A single place to set up and run bulk data transfers between Solo projects and external systems.
* **WellView: Moved to Project Exchange and Now Streaming Components**  
  Components are now supported, on top of Sections and Runs.

### content.emoticon.star **Solo Service 26.11.0**

* **Solo Service App: Simpler Way to Connect**  
  Every available connection in one list — just choose a destination and connect.
* 🔧 **Bug Fixes**

## **Version 26.10.0 (October 22, 2026)**

### content.emoticon.star **Feed Output**

* **Output: Group Selection Includes Future Objects**  
  Select an entire group (logs, horizons, interpretations, topsets, well attributes) and any objects added to it later are exported automatically — no need to reselect. Requires Solo Service 26.10.
* **Output: Well Attributes — New Types: Identifier & List**  
  Both types are now exported to external databases alongside all other well attributes.

### content.emoticon.star **Feed Exchange**

* **Exchange: Stop Processing**  
  Stop any running Exchange process.
* **Exchange: Petrel Tree Auto-Refresh**  
  The Petrel Studio object tree picks up changes automatically and refreshes before each scheduled run.
* **Output & Exchange: Support Mode**  
  ROGII Support can open any company’s projects in Solo Feed to diagnose issues. Power and Lead Support can make changes; Tech Support has view-only access. Support edits are marked as “Rogii Support”.
* **Exchange: OSDU Integration**  
  Connect to OSDU and exchange Wells, Wellbores (including sidetracks), trajectories, logs, and formation tops. Compatible with the OSDU community platform (milestone M22 / v0.26).
* 🔧 **Bug Fixes**

## **Version 26.9.0 (September 29, 2026)**

### content.emoticon.star **Feed Output**

* **Databricks Cloud Connector**  
  Export Solo data to a Databricks cloud workspace.

### content.emoticon.star **Solo Service 26.9.0**

* **Solo Service App: Store**  
  Access all available Solo applications from the new Store tab.
* 🔧 **Bug Fixes**

## **Version 26.8.0 (September 7, 2026)**

### content.emoticon.star **Feed Output**

* **Output: Individual Tops Selection in Topsets**  
  Expand topsets in the Object tree and pick specific Tops to transfer instead of the whole topset.
* **Output: Hide Empty Objects**  
  Select the checkbox to hide all empty objects in the Solo Output tree.
* 🔧 **Bug Fixes**

## **Version 26.7.0 (July 27, 2026)**

### content.emoticon.star **Feed Output**

* **Output: New Data Type — Well Attributes**  
  Well attribute data can now be transferred to external databases.
* **Output: Starred Object Count in Group Tree**  
  See the number of starred objects directly in the group tree.

### content.emoticon.star **Feed Exchange**

* **Exchange: Group Tree**  
  Switch to group tree view across both Solo and Petrel Studio.
* **Exchange: Bi-Directional Transfer of Well Attributes**  
  Select and pull/push well attributes data between Solo and Petrel Studio.

### content.emoticon.star **Solo Service 26.7.0**

* **Connection Status & Error Details**  
  View connection status with detailed tooltips on status and connection errors in the Solo Service App.

🔧 **Bug Fixes**

## **Version 26.6.0 (June 29, 2026)**

### content.emoticon.star **Feed Output**

* **Output: Detailed Health Status for Output**  
  Database-specific errors for MSSQL, PostgreSQL, and Snowflake when an output is unavailable.

### content.emoticon.star **Feed Exchange**

* **Petrel Studio Bi-Directional Transfer for Polygons & Interpretations**  
  Send polygons and interpretations between Solo and Petrel Studio.
* **Exchange: Multiple Petrel Studio Connections**  
  Connect up to 10 Petrel Studio repositories within a single Solo Service App and run their processes.
* **Exchange: Tree Search & Filtering**  
  Added search and filters to the object trees to extend settings flexibility.

### content.emoticon.star **Solo Service 26.6**

* **Separate Output & Exchange Tabs**  
  Manage Output and Exchange database connections in separate sections.

🔧 **Bug Fixes**

## **Version 26.5.0 (May 28, 2026)**

### content.emoticon.star **Feed Output**

* **Output Process Renaming**  
  Customize process names to define target database tables or to continue streaming into previously created ones.
* **Output Schedule Control**  
  Create a schedule and toggle its status directly from the process control panel.

### content.emoticon.star **Feed Exchange**

* **Bi-Directional Transfer for Grids**  
  Exchange Grids data between Solo and Petrel Studio.

🔧 **Bug Fixes**

## **Version 26.4.0 (April 26, 2026)**

### content.emoticon.star **Feed Output**

* **Output Smart Processing**  
  Transfers only the wells and related objects that have changed since the last update.
* **Output Stop Processing**  
  Added the ability to manually stop data transfers at any time.
* **Output & Process Health Status**  
  Visual indications for output availability, connection errors, and real-time execution status.
* **Output Processing History**  
  Detailed logs for unsuccessful runs to assist with troubleshooting.

### content.emoticon.star **Feed Exchange**

* **Bi-Directional Transfer for Well Plans**  
  Exchange well plans data between Solo and Petrel Studio.
* **Output Processing History (Details)**  
  Detailed logs for unsuccessful runs to assist with troubleshooting.

### content.emoticon.star **Solo Service 26.4**

* **Output Smart Processing**  
  Transfers only the wells and related objects that have changed since the last update.
* **Output Stop Processing**  
  Added the ability to manually stop data transfers at any time.
* **Output & Process Health Status**  
  Visual indications for output availability, connection errors, and real-time execution status.
* **Output Processing History**  
  Detailed logs for unsuccessful runs to assist with troubleshooting.

🔧 **Bug Fixes**

## **Version 26.3.0 (March 19, 2026)**

### content.emoticon.star **Feed Output**

* **Output Processing History**  
  Comprehensive processing history for each run, including execution timestamps, duration, and the initiating user.
* **Reorganized Object Tree**  
  Interpretation selection is now incorporated into the tree with additional validations and suggestions.
* **Improved Schedule Stability and UI/UX**  
  Fixed issues and UI glitches with scheduling.

### content.emoticon.star **Feed Exchange**

* **Bi-Directional Transfer for Logs**  
  Exchange log data between Solo and Petrel Studio.
* **Automated Well Matching**  
  Implemented multi-tier well identification (by Name, API/UWI, and Solo UUID) between Solo and Petrel Studio to prevent duplicates.

🔧 **Bug Fixes**

## **Version 26.2.0 (February 19, 2026)**

<https://software.rogii.com/soloservice/SoloService-26.2.0.exe>

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Feed Outputs:**

* **Output Data Transfer to PostgreSQL**  
  Connect to a local PostgreSQL database via Solo Service, create an output process, and push all supported object types.
* **New Output Process Status: Pending**  
  Indicates that the process is queued and will be executed shortly.
* **Faster Output UI**  
  Removed freezes and unnecessary loaders for smoother performance.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Feed Exchange:**

* **Bi-Directional Transfer for Topsets and Tops**

Exchange Topsets and Tops data between Solo and Petrel Studio.

* **Scheduled Process Execution**

Schedule your process to run automatically at a defined time

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Solo Service v26.2.0**

Solo Service automatically keeps you logged in during long operations.

🔧 **Bug Fixes**

## **Version 26.1.0 (January 20, 2026)**

<https://software.rogii.com/soloservice/SoloService-26.1.0.exe>

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Feed Exchange | Petrel Studio Integration:**

* Users can now choose from previously configured connections when setting up data streaming.
* **Process Management**   
  Users can create, rename, delete, or execute a process with streaming.
* **Selectable Data Types for Streaming (Well Header & Trajectory)**  
  Users can choose *Well Header* and *Trajectory* data for streaming from **Petrel → Solo**.
* **Process Execution Status Display**  
  The UI now shows real‑time status for each running process, improving transparency and monitoring.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Streaming Status Page for Outputs:** View all output processes and statuses in one place.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Solo Service**: Preserve original column name casing for Logs, Horizons, and Topsets during database sync.

🔧 **Bug Fixes**

---

## **Version 4.0.0 (December 08, 2025)**

<https://software.rogii.com/soloservice/SoloService-4.0.0.exe>

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Feed Exchange | Petrel Studio Integration:**

* **Connect via Solo Service** to Petrel Studio through Solo Service running on the local PC.
* **Register to Solo Org**
* **Select in Feed Exchange -** once connected, select the source in the Feed Exchange tab (requires license for each solo user)
* **No Data Transfer Yet -** **a**ctive data transfer will be available in the second release, **coming next month.**

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Solo Service Configurator on Tauri:** Implemented the new Solo Service configurator built on Tauri.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Solo Service App Version Display:** Added application version display for users.

🔧 **Stabilization & Monitoring Improvements:** Technical debt reduction, monitoring and overall stability enhancements.

🔧 **Bug Fixes**

## **Version 3.1.0 (November 25, 2025)**

<https://software.rogii.com/soloservice/SoloService-3.1.0.exe>

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **SaaS Snowflake Optimization:** Key improvements targeting performance and efficiency for SaaS SF processes.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Enhanced Logging:** Expanded and more detailed logging for improved monitoring and troubleshooting.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Improved User Processing Statuses:** Optimized and updated processing status flow for clearer and more accurate user feedback.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Reworked Process Queue Handling:** Updated internal queue mechanics for increased stability and performance.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Output UI Enhancements:** Visual and functional improvements to the Output interface.

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Large Project Processing Stability:** Increased reliability and stability when handling large-scale projects.

🔧 **Bug Fixes**

## **Version 3.0.0 (September 24, 2025)**

<https://software.rogii.com/soloservice/SoloService-3.0.0.exe>

![content.emoticon.star](/wiki/s/1746802027/6452/a3232044183dea2a945bbfea09e60c9024a414e8/_/images/icons/emoticons/72/2b50.png) **Cloud-Based SaaS Solution:** Support for MS SQL and Snowflake connections

🔧 **Solo Service Desktop Healthcheck**: Database access validation & Solo connection verification