# ROGII | Help Resources

Source: https://kb.solo.cloud/Data+Sources.

[Solo Feed /](/Solo+Feed) [Well Streaming](/Well+Streaming)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Data Sources.

A source is where a well's data comes from. To add one, open the well on the **Well Streaming** screen and click **Add** next to **Source**. Its data appears on the right side of the screen, ready to drag onto Solo's data types. A well can have several sources

# I. Solo Box

Solo Box is Rogii’s Real-Time Data Aggregator. It works by aggregating WITS0 data from multiple vendors (EDR’s, MWD computers, WITS software, etc.) at the rig site and transmits them to the WTSML server as a compressed data stream. SoloBox supports most data objects including trajectories, drilling logs, MWD/LWD logs, mud logs, as well as other log types from EDR systems.

To add Solo Box as a data source to your well;

* Under the Sources or Well tab, click on the ‘**Add Source**’ button.
* On the Add Source menu, select **Solo Box** option.
* A window will appear displaying all Solo Boxes associated with your organization.
* Select the desired Solo Box
* Click **Select** to confirm your choice.

![The interface displays the Solo Box selection menu, available Solo Boxes list, and Select button.](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/8af7eec3-167b-472f-9734-5b8b275317df.png?version=1&modificationDate=1795718167737&cacheVersion=1&api=v2&width=652&height=318)

---

# II. Other Sources

## 1. Email Parsing

The Email parsing feature automatically parses the data into your project from the email files we receive, thereby eliminating manually importing the data into your project.

To setup the Email ;

* Under the Sources or Well tab, click on the ‘**Add Source**’ button
* On the Add Source menu, select the '**Email**' option.
* Clicking on ‘Email’ should bring up an Email setting window to configure your connection.
* Create several objects plus clicking on “**Add Trajectory**” and “**Add Logs**”

To configure Email settings;

1. **Email To**: In this section, enter the email address where you'd like the data to be sent. Once you obtain a Feed license, we'll usually assign an email address to you for this purpose.
2. **Email From**: In this section, simply type in the email address from which the data will be sent. The sender's party usually provides this email address. If the data is coming from different addresses, you can type in multiple email addresses in this section. Alternatively, if you prefer not to restrict the number of senders to a specific email address, this field can also be left blank. The data sent to the email address will still be updated on Solo Feed.
3. **Trajectory**:

a. **File Name**: The file name mask refers to the name the file was saved as in the email. Trajectory data are mostly sent as .csv, .xls, and .xlsx  
b. **Sheet Name:** Users can leave this column blank. It is not needed to parse the file, except in cases where there are multiple excel sheets, then users will need to specify the excel sheet name to be parsed.  
c. **Data Start Row:** Input row number where data first starts   
 d. Column number: We count the columns from one (1).   
 i. MD: Define column number that contains Measured Depth values.   
 ii. Incl: Define column number that contains Inclination values.  
 iii. Azi: Define column number that contains Azimuth values.

4. **Logs**:

a. **LAS**:  
 i. File Name: The file name refers to the name the file was saved as in the email. e.g, .las, .LAS, etc.  
 b. **Excel**:  
 i. File Name: The file name mask refers to the name the file was saved as in the email. .csv, .xls, and .xlsx  
 ii. Sheet Name: Users can leave this column blank. It is not needed to parse the file, except in cases where there are multiple excel sheets, then users will need to specify the excel sheet name to be parsed.  
 iii. Data Start: Input row number where data first starts Remainder \*We count the columns from zero (0).   
 Column: Input column number where data first starts.  
 Row: Input row number where data first starts.  
 iv. Row  
 Mnemonics: Define the number of mnemonics in the sheet.  
 Units: Define the number of units in the sheet.

![SoloFeedEmailSource.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/SoloFeedEmailSource.png?version=1&modificationDate=1769120315018&cacheVersion=1&api=v2&width=605&height=364)

**1 and 2:**

![image-20251202-115318.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20251202-115318.png?version=1&modificationDate=1764676401002&cacheVersion=1&api=v2&width=628&height=125)

**3.Trajectory:**

![image-20251202-115834.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20251202-115834.png?version=1&modificationDate=1764676716112&cacheVersion=1&api=v2&width=628&height=202)

**4.Logs**

a. Las

![image-20251202-121012.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20251202-121012.png?version=1&modificationDate=1764677414731&cacheVersion=1&api=v2&width=628&height=84)

b. Excel

![image-20251202-120506.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20251202-120506.png?version=1&modificationDate=1764677109359&cacheVersion=1&api=v2&width=628&height=230)

5. a. **Daily Drilling Reports (DDR’s)**  
   Daily Drilling Report PDF’s can [be parsed, and displayed](/DDR+Streaming) as comments in StarSteer, or on the Boss dashboard.

i. PDF File Name: The file name refers to the name the file was saved as in the email. e.g, DailyDrillingReport.pdf

5. b. **Daily Drilling Reports (DDR’s)** - **Multiple Wells from One PDF**

Daily Drilling Reports that contain multiple wells can be configured to parse to each individual well. Follow the same process as above for each well, and ensure that the well name in the report **exactly matches the well name in Solo Feed.**

For each well:

1. Set **Email To:** and **Email From:**
2. Set the **File Name Mask** of the PDF containing multiple well DDRs
3. Ensure the Well Name in Solo Feed is an **exact match** to the well name in the PDF

June, 2026 - DDR images now can be parsed in solo feed.

5. **DDR**

![image-20251202-122522.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20251202-122522.png?version=1&modificationDate=1764678324112&cacheVersion=1&api=v2&width=598&height=83)

6. **Mud Reports**

Mud Reports can be parsed to automatically extract data to:

* Populate in DrillSpot
* Create depth logs with weight parameters in StarSteer

File Name Mask: The file name refers to the name the file was saved as in the email. e.g, .pdf

6. **Mud Reports**

   ![MudReportCropped.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/MudReportCropped.png?version=2&modificationDate=1769120528635&cacheVersion=1&api=v2&width=367&height=68)

Please be advised, if there are no new files received for 5 days from an Email Source, it will deactivate automatically and will display an “inactive” status. To reactivate, click the pencil icon to edit, then save immediately and it will return to active. No need to reconfigure with the steps above.

![Solo Feed_No Email.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Solo%20Feed_No%20Email.png?version=1&modificationDate=1770064887123&cacheVersion=1&api=v2&width=815&height=208)

---

## 2. WITSML

The WITSML Link Configuration is where a user will link the WITSML server to the project they are looking to setup.

**1:** Under the 'Input' tab, click on the ‘**Add Source**’ button

**2:** On the Add Source menu, select the WITSML option.

**3:** Clicking on ‘WITSML’ will bring up a WITSML window to add your connection.

![Solo Feed Input_Add WITSML.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Solo%20Feed%20Input_Add%20WITSML.png?version=1&modificationDate=1763499469214&cacheVersion=1&api=v2&width=543&height=409)

**Adding a New Server**

**Linking to a Well**

Once the WITSML connection has been established, users will need to further navigate to the specific well and link to it.

This involves searching for the *Organization, Field* and *Well.* Once the well has been selected, users can click on *Select* to finish the link.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20231122-181341.png?version=1&modificationDate=1760618151132&cacheVersion=1&api=v2&width=584&height=131)

A successfully connected WITSML server setup can be seen below:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20220922-171815.png?version=1&modificationDate=1760618151163&cacheVersion=1&api=v2&width=340&height=90)

The process can be repeated for multiple wells.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20220922-173745.png?version=1&modificationDate=1760618151179&cacheVersion=1&api=v2&width=340&height=46)

**Linking to an Image Log**

Create an Image Log from WITSML curves and to stream it to StarSteer, select it from the WITSML Connection.

1. Select the WITSML Connection
2. Find ImageLog in object tree
3. Select ImageLog
4. Click Add
5. The ImageLog will stream to StarSteer

![Image Log.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Image%20Log.png?version=1&modificationDate=1772644427117&cacheVersion=1&api=v2&width=384&height=227)

**Pre-listed Popular WITSML Servers**

After adding a new server, Solo Feed will save the connection name and URL. Click the server field to see the list of saved servers, the enter your login details.

![Popular Pre-List.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Popular%20Pre-List.png?version=1&modificationDate=1763498137095&cacheVersion=1&api=v2&width=576&height=307)

**Search WITSML Servers**

In the WITSML Panel, use the search bar to find existing connections.

![Search WITSML Connxn.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Search%20WITSML%20Connxn.png?version=1&modificationDate=1772642146096&cacheVersion=1&api=v2&width=385&height=110)

**Filter WITSML Servers**

In the WITSML Panel, use the following icons to filter existing connections:

1. Connected status only
2. Error status only
3. Org-wide visibility only
4. Project visibility only
5. Reset filters to default

![Filter WITSML Connxn.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/Filter%20WITSML%20Connxn.png?version=1&modificationDate=1772642382324&cacheVersion=1&api=v2&width=385&height=110)

Setting up the WITSML server and establishing a link to a specific well allows users to proceed with [Trace mapping](/Trace+Mapping), [StarSteer Logs Streaming](/StarSteer+Logs+Streaming), and [Trajectory Streaming](/Trajectory+Streaming).

---

## 3. Cloud Platforms

Cloud platforms enable users stream Trajectory data from different drilling cloud platforms. Currently, we support streaming trajectory data directly from **Pason Datahub (CA & US), RigCloud, INNOVA and NOV**.  
For users to use this functionality, they’ll need t have an already existing account with one of the platforms listed below.

Please follow the steps below to setup a cloud platform stream.

To connect to a cloud platform;

* Select the desired well
* Click on the ‘**Add Source**’ button, and select the ‘**Drilling Data Hubs**' tab.
* Click on ‘**Add New Connection**', and choose your preferred data hub from the ‘**Data Hub**’ tab dropdown menu, which offers a list of options
* Enter the login and password associated with your data hub account and click on the ‘**Connect**’ button.
* Once connected, select the desired well and the trajectory object, then click the ‘**Select and Save**’ button at the bottom of the page

After saving this connection, you can stream the trajectory from the ‘**Trajectory Streaming**’ tab.

---

## 4. Survey Servers

Another unique feature of Solo Feed is the ability to directly connect and live stream corrected surveys during real-time operations. We have partnered with both **MagVar** and **SuperiorQC** to provide our users with the most accurate survey data available.

To connect to a Survey Server;

* Select the desired well
* Click on the ‘Add Source’ button, and select the ‘**Survey Server**' tab.
* Click on ‘Add New Connection', and choose your preferred server from the ‘**Provider**’ tab dropdown menu.
* Enter the login and password associated with your server account and click on the ‘Connect’ button.
* Once connected, select the desired well and the trajectory object, then click the ‘Select and Save’ button at the bottom of the page

After saving this connection, you can stream the trajectory from the ‘**Trajectory Streaming**’ tab.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20231130-184422.png?version=1&modificationDate=1760619632271&cacheVersion=1&api=v2&width=714&height=327)![SQC.gif](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/SQC.gif?version=1&modificationDate=1760619632290&cacheVersion=1&api=v2&width=713&height=401)

In order to successfully stream corrected surveys, users will require an account login and password from either [**MagVar**](https://www.magvar.com/) or [**SuperiorQC**](https://superiorqc.com/). We recommend reaching out to your organization's account rep at either company in order to be set up with a login and password.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5420974155/image-20231130-183741.png?version=1&modificationDate=1760619632304&cacheVersion=1&api=v2&width=510&height=79)