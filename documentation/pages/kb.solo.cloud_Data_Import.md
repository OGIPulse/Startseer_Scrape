# ROGII | Help Resources

Source: https://kb.solo.cloud/Data+Import

Various types of data files can be imported into TLog including LAS (version 2.0 and 3.0) files, CSV (comma separated value) files, TXT (ASCII Text Tab Delimited) files, and images in the form of JPEG files. New to 2026.6.0: WellSight, Geologix and MainLog projects data can also be imported in to TLog.  
To import data, simply click on **File → Import**, then select the data you wish to import.

![image-20260506-073539.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260506-073539.png?version=1&modificationDate=1778067556286&cacheVersion=1&api=v2&width=431&height=314)

### Importing Curve Data

In general, curve data includes readings taken on a continuous basis, represented in a depth-based format, such as ROP, Gamma Ray, Resistivity, WOB, Hook Load, Temperature In/Out and lagged Total Gas, CO2, and Chromatography readings. Basically, any EDR WITS or E-Log data can be imported and displayed in TLog when the data is indexed in a depth-based format

#### Importing Curve Data from LAS and TXT Files

In order to import an LAS file with curve data into TLog, open TLog and select either VERTICAL or HORIZONTAL, and then select File → File → Import → Curve Data. Then just browse to the location of the desired LAS file. A menu will appear similar to the one below in Figure 2. The Data Import menu indicates the file name and depth range of values within the file. The menu also displays the name of the various fields within the header of the LAS file. It gives the option of importing all of the data, just recent data, or importing a depth range. The Data Preview window allows a preview of the data in the LAS file, before importing it. There are also options to import only particular curve tracks from an LAS or TXT file. For instance in Figure 2, the WOBX values are NOT selected, and as a result the WOBX values appear greyed out in the Data Preview window.

![image-20260506-063934.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260506-063934.png?version=1&modificationDate=1778067556307&cacheVersion=1&api=v2&width=760&height=559)

When curve data is imported using the Data Import menu, it is also possible to select both a Data Step (such as 1’, 2’, etc.) and a Sampling Mode, such as *AVERAGE, MAXIMUM, MINIMUM, TOTAL* and *ACTUAL* (the default.) In **Figure 2**, a 2’ Average Data Step and Sampling Mode are selected. As a result, the ROP, Gamma and Chromatograph values will all be averaged and plotted every 2’ on the log. The averaged values for ROP, Gamma and Chromatography will appear in the *Curve Data Editor* as well.

Once the appropriate depth range and fields are selected, just select OK to import the data. The main TLog window will appear with the newly imported curve data, and a message will appear indicating the number of rows that were imported from the LAS file.

In order to move a particular curve from one track to another, simply LEFT click and highlight the curve to be moved, hold down the left mouse button and drag the curve to the appropriate track.

#### Importing Curve Data from ASCII (TXT) files

When importing curve data from ASCII (TXT) files, it may be necessary to select the TYPE of data being imported for a particular column. For instance in **Figure 3** below, the SURVEY column is not associated with a particular data type, so selecting the TYPE cell across from SURVEY allows the user to select a predefined or CUSTOM type. In this case, the predefined TYPE of DEPTH was selected.

![image-20241022-151159-20260506-070724.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20241022-151159-20260506-070724.png?version=1&modificationDate=1778067556340&cacheVersion=1&api=v2&width=248&height=291)

The IMPORT box will automatically be selected when the TYPE (or field) is selected for a particular column, so that particular column will be imported from the TXT file. If a CUSTOM type is selected, the user will be prompted to add the TYPE for that data column, depending on the data represented 12 in the column, such as temperature, resistivity, density, etc. The user can also type in a description and units for the data.

### Importing Survey Data from LAS or TXT files

Survey Data can either be imported from an LAS, TXT or CSV files, or entered manually into TLog. The imported survey data can be used to create a separate True Vertical Depth (TVD) Log from deviated well data for correlating Gamma Ray curves to a true vertical offset log. The survey data can also be used to generate a Horizontal Well Log with a Well Bore track to display the actual borehole graphed as Measured Depth (X-axis) versus True Vertical Depth (Y-axis). The Well Bore track displays actual survey data, interpretive lithology and sample descriptions.

In order to import survey data from a file, simply select *FILE -> IMPORT -> SURVEYS,* and then browse to the survey file. Once the file containing the survey data is opened, a menu will appear similar to **Figure 4** below.

The TXT file in **Figure 4** included Measured Depth, TVD, Inclination, Azimuth, Northings, Eastings, X, Y coordinates, DLS and Vertical Section survey data. Once the appropriate columns are selected, just select OK to import and display the Horizontal Log. Then just adjust the TVD scale (Y-axis) in order to keep the Well Bore curve in the Well Bore track. Just right-click in the Well Bore track to bring up the menu to adjust the TVD scale.

In order to plot a Well Bore track curve, only Measured Depth and TVD data is necessary. The other survey data can be used to generate a Survey Plan and Survey Elevation plot of the well later, to be printed just below the Well Header information if desired.

![image-20260506-073101.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260506-073101.png?version=1&modificationDate=1778067556357&cacheVersion=1&api=v2&width=741&height=586)

### **Importing Third-Party Projects (WellSight, Geologix, MainLog)**

*New in TLog 2026.6.0.* TLog can open projects made in other mudlogging software, so you don't have to rebuild an existing log by hand.

| **Software** | **File types** |
| --- | --- |
| WellSight | `ml8` (MudLog), `.sl8` (StripLog), `.hl8` (HoriLog) |
| Geologix | `.odf` |
| MainLog | `.mlw`, `.ml_` |

**Open as a new project**

* Go to **File → Open Local File…**
* Choose the WellSight, Geologix or MainLog file.

![image-20261116-184639.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-184639.png?version=1&modificationDate=1794854802567&cacheVersion=1&api=v2&width=760&height=314)

* A new file will open. Use **Save As Cloud Well** window so you can link the project to a Solo well. Check that the depth units match the Solo well. TLog warns you if they don't.

**Import into the open project**

* Go to **File → Import → Reference Project** and choose **Geologix**, **MainLog** or **WellSight**. All three open the same file chooser, which shows every supported file type.

![image-20261116-183046.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-183046.png?version=1&modificationDate=1794853848505&cacheVersion=1&api=v2&width=757&height=415)

* Choose the file.

![image-20261116-183037.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-183037.png?version=1&modificationDate=1794853838640&cacheVersion=1&api=v2&width=760&height=328)

* TLog might warn that the import will **replace the project data**. Click OK to continue.

**Note:** importing a reference project replaces the data in the open project. It does not merge with it. To keep your current data, open the file as a new project instead.

**Review what was imported**

When the import finishes, TLog lists what it imported and anything it skipped or could not read, such as an unsupported curve or text.

![image-20261116-184842.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-184842.png?version=1&modificationDate=1794854924012&cacheVersion=1&api=v2&width=649&height=582)

**Save the import logs**

If an import looks incomplete, save the logs and send them to Rogii Support. To save the logs

* Go to **Help → Save Reference Project Logs…**.
* Set the **From** and **To** days to cover the imports.
* Click **Save…** and choose a folder. TLog saves a `.zip` file and opens the folder.

The ZIP shows, for each import, which file was read, what was imported, and what was left out or failed.

![image-20261116-190319.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-190319.png?version=1&modificationDate=1794855801091&cacheVersion=1&api=v2&width=438&height=383)

### Stream from Folder

Curve and traces data can be streamed into TLog from a folder. Logs and traces only need to be mapped from this file once. TLog will then monitor the file in this folder, and when a change to the file is detected, it will push the new data into the project. This feature works with **.csv** files and **PeakSimple chromatograph** .LOG files

1. Go to File>Import>Stream from Folder

![File Import Stream from Folder.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/File%20Import%20Stream%20from%20Folder.png?version=1&modificationDate=1778067556371&cacheVersion=1&api=v2&width=356&height=245)

2. Navigate to the file in your File Browser. Please ensure the name of the file does not change when updated

![example csv.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/example%20csv.png?version=1&modificationDate=1778067556390&cacheVersion=1&api=v2&width=356&height=190)

3. Set Stream Settings: Select “Start Stream from Folder” and “Autopush data to Solo” if this is a Solo Project

![Start Stream from Folder.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/Start%20Stream%20from%20Folder.png?version=1&modificationDate=1778067556405&cacheVersion=1&api=v2&width=356&height=274)

3. Review all Data Import settings. If there are any unmapped traces, click “Specify Import Mappings” to assign

![Specify Import Mappings.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/Specify%20Import%20Mappings.png?version=1&modificationDate=1778067556421&cacheVersion=1&api=v2&width=356&height=282)

4. Select the Destination Track for the imported Curves

![Destination Track.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/Destination%20Track.png?version=1&modificationDate=1778067556437&cacheVersion=1&api=v2&width=356&height=308)

5. Review the Data Preview, then click OK

![Click OK 2.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/Click%20OK%202.png?version=1&modificationDate=1778067556452&cacheVersion=1&api=v2&width=356&height=274)

### **Streaming PeakSimple Chromatograph Data**

*New in TLog 2026.6.0.* TLog can stream gas data from PeakSimple chromatograph `.LOG` files. PeakSimple records each gas reading by time, not depth. So TLog uses the depth from a running WITS0 connection to place each reading at the right depth.

**Before you start:** set up a WITS0 connection that sends bit depth, and start it (see Stream from WITS0 below). TLog needs it running to place PeakSimple readings at the right depth.

1. Go to **File → Import → Stream from Folder** and choose the PeakSimple `.LOG` file. The **Data Import** window opens with a **PeakSimple** section.
2. Keep **Start stream from folder** selected. Under the Data File section, user can see the file path of the file name being streamed from. Use **“Browse…“** to select other files.
3. In **WITS0 connection**, choose the connection that sends depth. A green **Connected** status shows that it is running.
4. In **Depth code**, enter the WITS0 code that carries depth, for example `0110` for bit depth.
5. In **Skip cycles when the depth stands still for (min)**, set how long depth can stay unchanged before TLog stops importing cycles. The default is 10 minutes. This keeps readings taken off bottom or during a connection from piling up at one depth.
6. Check the **Date pattern**, for example `M/d/yyyy`. TLog fills it in from the file. Next to it, it shows how many rows it read, how many it couldn't read, and the time range. If rows are unreadable or the range looks wrong, correct the pattern.
7. Under **Data Curves**, choose the **Destination Track for New Curves**. Then check the mapping table. TLog matches each gas component to a curve by name. IC4, NC4, IC5 and NC5 stay separate. Select **Import** for each component you want, or use **Specify Import Mappings…** to change a destination.
8. Click **OK**.

![image-20261116-195228.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20261116-195228.png?version=1&modificationDate=1794858752146&cacheVersion=1&api=v2&width=760&height=553)

TLog keeps checking the file and adds new cycles as PeakSimple writes them. The window shows the status of the last pass. It also shows how many cycles had no depth data and their time range.

**Re-importing after a change:** if you change the depth code, the mapping…TLog will Clear and re-import. It means TLog clears the curves fed by PeakSimple over the depth range already written, then imports again.

**Note:** these settings are saved for each well on your computer. The stream resumes on its own when you reopen the project.

### Stream from WITS0

Data can be streamed from WITS0 in the version of 26.1.0

1. Go to File
2. Import
3. WITS0 Data Acquisition

**New to TLog 26.2.0** - to stream from WITS0, user need to go **Setup → WITS0 Data Aquisition**

![image-20260323-192841.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-192841.png?version=1&modificationDate=1778067556469&cacheVersion=1&api=v2&width=356&height=230)![image-20260430-151847.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260430-151847.png?version=1&modificationDate=1778067556484&cacheVersion=1&api=v2&width=207&height=105)

4. Create new connection. In the edit WITS connection dialog:

#### General Tab

* Name: enter the connection name
* Type: choose the type of connection you would like to set up. Either TCP or PORT. If you are going to receive data over the internet network , choose TCP (**TCP\_Client**). Select the option of **PORT** to set up receiving data through cable connection.
* Equipment: which kind of data you want to get from WIST0. Options available: EDR, MASS, GAS
* Transmit mode: choose you server vendor. Options: COMMON (for other vendors) or PASON
* Handshake intervals: only available to edit when choosing PASON as transmit mode. Adjust this option to determine how often the data will be pushed from to EDR to your system
* Endpoint settings: enter the IP address and/or the Port of the WITS you would like to connect to
* Hit Ok to continue

![image-20260323-204649.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-204649.png?version=1&modificationDate=1778067556500&cacheVersion=1&api=v2&width=356&height=141)

#### Mapping tab

* Showing type of data or logs being streamed
* To Edit or Add more curve to the default mappings:

a. Look for the local temp TLog folder. Open the corresponding file and make adjustment.

b. Simply add a new row to the file using the standard **WITS code** (e.g., `0112` for WOB) and ensure the **depth\_code** is set to `0110` so the data maps correctly to the bit depth. Make sure to follow the existing comma-separated format and restart the connection or software to apply your changes

![image-20260323-205415.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-205415.png?version=1&modificationDate=1778067556516&cacheVersion=1&api=v2&width=356&height=141)![image-20260323-205832.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-205832.png?version=1&modificationDate=1778067556530&cacheVersion=1&api=v2&width=356&height=124)

5. After the connection is set up. Hit “Start” on the connection you would like to start streaming. Hit “View” to see the connection settings and hit “Delete“ to delete the connection

![image-20260323-204851.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-204851.png?version=1&modificationDate=1778067556547&cacheVersion=1&api=v2&width=356&height=241)

### WITS0 Output Replay

The **WITS0 Output Relay** is a new feature in **TLog 26.4.0** that allows the application to act as a data hub or router. It enables you to receive real-time data from one or more WITS0 sources (like a gas analyzer or EDR) and re-transmit selected data codes to other active connections.

### **What it is**

* **Data Routing:** You can take a curve coming in from "Connection A" and send it out through "Connection B."
* **Code Remapping:** You can change the WITS code during transmission (e.g., take source code `0110` and send it as `0200`).
* **Aggregation:** You can combine data from multiple input sources into a single outbound stream.
* **GLC Integration:** You can include calculated results from the Gas Lag Calculator (like Lag MD or Lag in Strokes) in the outbound relay.

---

### **How to use it**

The configuration is managed within the settings of the **Output Connection** (the connection that will be sending the data).

#### **1. Enable Output on a Connection**

1. Go to the **Setup** menu in the top bar and select **WITS0 Data Acquisition**.
2. Select the connection you want to use as an output (or create a new one).
3. On the **General** tab, check the **Output** box. This will enable the **Forwarding** (or Relay) tab.

![image-20260831-171038.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260831-171038.png?version=1&modificationDate=1788196241474&cacheVersion=1&api=v2&width=519&height=296)

#### **2. Configure Forwarding Routes**

The **Forwarding** tab defines which data from *other* connections should be collected and sent out through the connection you are currently editing.

#### **Global Settings (Top of the tab)**

* **Mode:** Choose how often this connection sends the relayed data.

  + **PERIODIC:** Sends data at a fixed time interval (defined in the **Interval** field).
  + **ON\_SOURCE\_UPDATE:** Sends data immediately whenever one of the enabled source connections receives new data.
* **Interval (s):** The frequency of transmission (only active in PERIODIC mode).

![image-20260831-172559.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260831-172559.png?version=1&modificationDate=1788197162762&cacheVersion=1&api=v2&width=745&height=327)

#### **The Forwarding Table**

Each row in the table represents another WITS0 connection in your project that can act as a **Source**.

* **Connection:** The name of the source connection.
* **Enabled:** Check this box to start pulling data from this specific source.
* **Include GLC:** Check this box if you want to include calculated results from the **Gas Lag Calculator** (e.g., Lag MD, Lag Strokes) in the outbound stream for this source.
* **Codes:** This is where you specify which WITS codes to relay. You can enter them as a comma-separated list:

  + `0110`: Relays code 0110 as-is.
  + `0110:0200`: Remaps source code 0110 to output code 0200.
  + `0110-0120`: Relays the entire range of codes from 0110 to 0120.

### Stream from Solo project

1. First step: open the project and choose the well to stream data from. To open a solo project: go to File → Open Cloud Well. Then, choose the project and the corresponding well to stream from. Hit “open” to finish first step

![image-20260323-210321.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-210321.png?version=1&modificationDate=1778067556562&cacheVersion=1&api=v2&width=356&height=164)![image-20260323-211255.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260323-211255.png?version=1&modificationDate=1778067556577&cacheVersion=1&api=v2&width=356&height=300)

2. Step 2: set up Solo streaming. Go to File → Import → Solo Cloud. The “Solo Streaming” dialog will open.

**New to TLog 26.2.0:** new “Solo Streaming” button on top right corner of the menu bar to quickly set up streaming from solo cloud.

![image-20260320-152021.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260320-152021.png?version=1&modificationDate=1778067556592&cacheVersion=1&api=v2&width=356&height=227)![image-20260430-152318.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260430-152318.png?version=1&modificationDate=1778067556607&cacheVersion=1&api=v2&width=356&height=161)

3. Solo streaming dialog:

a. Stay in the “Solo → TLog“ tab to stream data from Solo. To send TLog data back to Solo, use the **TLog → Solo** tab. See Automatic Push to Solo

b. “Solo Mnemonic“: show data from solo well. Choose the corresponding curve in “Mapping with Tlog” to link the data to Tlog track.

c. Hit “Start streaming”

![image-20260320-153916.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260320-153916.png?version=1&modificationDate=1778067556622&cacheVersion=1&api=v2&width=356&height=336)

4. To stop streaming, open the Solo streaming dialog (step 2) again and hit “stop streaming”

![image-20260320-154141.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260320-154141.png?version=1&modificationDate=1778067556637&cacheVersion=1&api=v2&width=356&height=140)

### Enabling Real-Time Logging

The entire TLog log can be broadcast and displayed in real-time to operators and other interested and approved personnel while it is being created, while simultaneously acquiring real-time data from the MLogger, if so desired. In order to push data to clients remotely, a reliable Internet connection via cellular service or satellite should be available to allow Real-Time Broadcasting to continually update the data from the rig to the real-time log.

Just clicking on a link sent by the geologist/logger via a single email from the rig to the appropriate personnel will launch the real-time log. This link will automatically install the necessary TLog application on the PC, even if it was not previously installed, and then download all data and open the current vertical or horizontal log automatically.

Real-Time Logging consists of two parts, *Real-Time Broadcasting* – sending the TLog mudlog broadcasts in real-time to the operator for monitoring/quality review from the rig and *Real-Time Data Acquisition* – acquiring the drilling parameters, such as ROP, Total Gas and Chromatography, in real-time from the MLogger directly into TLog. *Real-Time Broadcasting* and *Real-Time Data Acquisition* can be enabled together or separately. Also, *Real-Time Broadcasting* and *Real-Time Data Acquisition* can be enabled or disabled at any time while building a log if so desired.

NOTE: Currently for Real-Time Data Acquisition to work properly it is absolutely necessary to connect to an MLogger with TLog immediately after nuking the MLogger and **BEFORE** connecting to the MLogger with TControl, in order to establish a UUID which is a unique identifier. If you connect to an MLogger with TControl, prior to connecting to it with TLog, then it will be necessary to nuke the MLogger, then connect to it with TLog.

#### Enabling Real-Time Broadcasting

A prerequisite to enabling Real-Times Broadcasting is to have an Extranet login with your credentials, which include your email address and a password. You can verify your Extranet credentials by going to “*Coming soon*“ and then attempt to log in there. If you do NOT have the proper credentials to log in, then either contact your company’s Extranet administrator or contact [ROGII Support](/TLog+Installation) to have someone create your Extranet credentials.

In order to enable the *Real-Time Broadcasting* part of Real-Time Logging to update remote client mudlogs with real-time data, just select *EDIT -> PREFERENCES -> Enable Real-Time Broadcasting* from within TLog. Three new buttons will appear to the right of the Toolbar menu when *Real-Time Broadcasting* is enabled. They are a *Chat* button, a *MLogger* button and a *TLog Server* button. Clicking on the *TLog Server* button will bring up a menu indicating that status (online or offline), the last synch with server edit number, and the next broadcast edit number. There are also buttons that allow TLog to *Revert to Server*, which reverts to the TLog version stored on the server, and to *Restart the Network Workers* in case the connection goes down between TLog and the TLog Server. You can also *Stop TLog Server Communication (for 1 hour)*, in case the communication to the TLog Server becomes sporadic due to poor cellular or satellite signal on location.

Once you have an Extranet login that works, have *Real-Time Broadcasting* enabled and have a reliable Internet connection to the MLogger, then you need to select *EXTRANET -> SEND TLOG LINK* to send a link to the well to either an operator to view or to a manager for monitoring or quality control. They will receive a link to the well in their email. When they click it, TLog will install a viewer if they don’t have it installed already, and then download the data and then automatically open the log on their PC. The Viewer gives the user the ability to change scales, modify track and curve positions, but NOT change the log data.

Any and all updates made by the logger or geologist to the log in the field will be reflected in the log they have opened almost immediately. IF the person that received the link in an email has an Editor version of TLog, then any changes they make to the log will be sent and updated on the loggers/geologists mudlog. The Viewer version of TLog doesn’t allow any edits to the data itself, remotely or locally

Just type in the Recipient’s first name in the appropriate field and select *ADD*. If the recipient is already in the Extranet, his or her name should appear in a list with other geologists with the same first name. Just click on the appropriate name and select OK to ADD it to the distribution list for the link. Do this for each person that needs a link to the well sent to them, type a brief message in the *MESSAGE* box and then select *SEND FILE*. If the Recipient doesn’t already exist, then select *YES* from the message that appears to add a new recipient. You will need to supply their first and last name, email address and company name from the drop down list.

The *Chat* button can be used when *Real-Time Broadcasting* is enabled to enable a chat session with other users that have the log open. You will be able to determine who is online by virtue of their credentials and send chats back and forth. A number will appear on the *Chat* button to indicate the number of chats that have arrived since you last had *Chat* open.

#### Enabling Real-Time Data Acquisition

In the new version of TLog(26.2 onwards), connect to an MLogger from Setup tab. **Setup → MLogger**

![image-20260823-215421.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118703140/image-20260823-215421.png?version=1&modificationDate=1787522064214&cacheVersion=1&api=v2&width=495&height=255)

Select *MLogger Setup* to establish the connection, or *Edit* to update an existing connection. After the connection is configured, TLog can receive time-based data directly from the MLogger (If an connection exists, the “MLogger Setup…“ option is greyed out).  
Use “*Time Based Data Table”*, “*Time Based Chart”*, or “*Live Data Monitor”* to review incoming data.

To end the data stream, select “*Disconnect From MLogger”* from the *MLogger* menu.