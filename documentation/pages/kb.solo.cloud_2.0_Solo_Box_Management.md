# ROGII | Help Resources

Source: https://kb.solo.cloud/2.0+Solo+Box+Management

[Solo Box and WITSML Server](/Solo+Box+and+WITSML+Server)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

2.0 Solo Box Management

# G**etting to the Solo Box web interface**

The SoloBox can be accessed remotely either from the [Solo Landing page](https://solo.cloud) or from [box.solo.cloud](https://box.solo.cloud). Each user will need to have a Solo login, password, and SoloBox license assigned to them.  
From April, 2026 new domain for Solobox is **https://boxes.solo.cloud**. Users navigate to old URL **box.solo.cloud** will be automatically redirected new address.

![image-20240508-155233.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-155233.png?version=1&modificationDate=1715183554207&cacheVersion=1&api=v2&width=758&height=422)

![image-20240508-154952.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-154952.png?version=1&modificationDate=1715183392360&cacheVersion=1&api=v2&width=758&height=388)

---

Once logged in, a page would appear showing 3 tabs; **‘Streaming’**, **'Settings'** and **'WITSML Viewer'** tabs.

---

## **Streaming Tab**

---

# **Setting up the Data Stream**

## **Data Input**

For SoloBox to stream out data, it needs to receive WITS0 data from a WITS source. On the Input tab, SoloBox uses 3 communication protocols to receive data - COM, TCP Servers, and TCP Clients.

**COM Connection**: This communication protocol uses a serial/RS232 cable to send data to SoloBox.   
To setup the COM connection, click on the '**+'** symbol on the far right of the COM tab. This should bring up a pop-up window. In the pop-up window fill in the required details and click okay. If the data source is an EDR workstation, please refer to [Connecting-Solo-Box-to-an-EDR-Workstation](/1.0+Initial+Setup+on+the+Rig#1.02-Connecting-Solo-Box-to-an-EDR-Workstation)

Required details:

1. **Name:** Use a preferred COM Connection name of your choice

2. **Port:** Select any of the ports from the drop-down list. It will be recognized by the data source

3. **Data bits:** Select your preferred data bits, we recommend using **8 bits**

4. **Parity:** In most cases, there’s no parity required, so **None** would be the preferred selection

5. **Baud rate:** Select your preferred bound rate from the drop-down list. We recommend using a baud rate of **9600**

6. **Stop bits:** Select your preferred stop bit from the drop-down list. We recommend using a stop bit of **One**

7. **Handshake:** Under the drop-down list under the handshake column, select **None**.

8. **Transmit mode:** There are 2 options for transmit mode: **Common** and **Pason**.

i. **Common** - Use common when using EDR workstations that are not Pason.  
ii. **Pason** - Use Pason as the transmit mode if the data source is a Pason EDR. If Pason is selected, it will bring up extra dialogue boxes;  Handshaking Period & Handshaking String. For handshaking Period  - We recommend using **10** seconds. The handshaking string should automatically populate as:

**&&**  
**0111-9999**  
**!!**

![image-20240508-211305.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-211305.png?version=1&modificationDate=1715202785743&cacheVersion=1&api=v2&width=784&height=457)![image-20240508-195930.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-195930.png?version=1&modificationDate=1715198371431&cacheVersion=1&api=v2&width=351&height=688)

**TCP Server**: This communication protocol requires a **Server Port #**, and the **SoloBox IP address**. The IP address is typically provided by the Rogii Support team before this communication mode is setup.   
  
To setup the TCP Server connection;  
1. Click on the dialogue box beside the TCP Server to activate the connection.  
2. Click on the '**+'** symbol on the far right of the TCP server tab. This should open up a dialogue box. On the dialogue box;

i. Type in the desired name of the TCP connection  
 ii. Select the default port number, or type in a preferred port number from ‘**1025 - 65535**’  
 iii. Select the required transmit mode. If the transmit mode requires a handshake, select the Pason option. This brings up a **Handshaking Period and String**. We recommend using a Handshake period of **10 seconds**.

![image-20240508-205153.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-205153.png?version=1&modificationDate=1715201513830&cacheVersion=1&api=v2&width=566&height=331)

![image-20240508-204243.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-204243.png?version=1&modificationDate=1715200964899&cacheVersion=1&api=v2&width=449&height=502)

**TCP Clients**: In this communication protocol, SoloBox acts as a server. This protocol requires a **Host IP Address, and Host Port #**.

To setup the TCP Client connection;

1. Click on the '**+'** symbol on the far right of the TCP Client tab. This should open up a dialogue box. On the dialogue box;

i. Type in the desired **Name** of the TCP Client connection  
 ii. Type in the **Host IP address**  
 iii. Select the **Host Port number**  
 iv. Select the required **Transmit Mode**. If the transmit mode requires a handshake, select the Pason option. This brings up a **Handshaking Period and String**. We recommend using a Handshake period of **10 seconds**.

Host refers to the device where the data is being sent from.

![image-20240508-210731.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-210731.png?version=1&modificationDate=1715202452139&cacheVersion=1&api=v2&width=758&height=83)![image-20240508-210700.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240508-210700.png?version=1&modificationDate=1715202420745&cacheVersion=1&api=v2&width=402&height=359)

---

## **Data Output**

For the SoloBox to send data to the WITSML server, the different WITSML/Data Objects need to be setup.

**New Job**: The New Job section is . Before the data is streamed to the WITSML server, it needs to be assigned to a well. This is done in the new job tab. In this tab, a new well/wellbore is created or a pre-existing well/wellbore is selected.

To create a new well and wellbore:

1. Click on **New job**, this should bring up a pop up window    
   a. On the pop up window click on **Add well**, and type in your well name and desired time zone and click **OK**  
   b. Click on **Add Wellbore** and type in your desired wellbore name and click **OK**  
   c. **Start time and date** should automatically populate, but in a case where you’re restarting a well that started a while ago, you can type the desired start time and date. Note, this will only work if Solo Box was connected and receiving data at the set start time and date  
   d. **StartDepth** - Type in the desired Star depth, if you’re not sure, you can assign '**1**' as the start depth, and Solo Box will automatically stream he data from the depth it received the data at.  
   e. Click **OK** to save.

![image-20240510-163205.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240510-163205.png?version=1&modificationDate=1715358727629&cacheVersion=1&api=v2&width=758&height=441)

**WITS MAPPING**: The WITS mapping section is where the WITS Codes/curves are setup to b streamed to the WITSML server.

To setup the WITS mapping;

1. Click on the ‘**+**' button on the far right of WITS tab. This will bring up 3 options - ‘**Log Time**’, ‘**Log Depth**’, and '**Trajectory**’.  
   a. Click on **Add mapping**, this should bring up another window  
   b. On the **WITS** column, select or type in your desired **WITS code**, e.g 0110 - DEPTMEAS    
   c. **Mnemonic** - Use the preferred mnemonic of your choice. You have the option of customizing your mnemonics or using the standard mnemonic that populates when you select the WITS code.  
   d. **Unit**: Type in the unit of measurement for the log curve that coincides with data source units,    
   e. **Type**: For type, use **Double** for numbers and **String** for letters   
   f. **NullValue**: You can leave this section blank, this is Null Value for the log curve if it is different from global log Null Value  
    g. **Offset to Bit**: Type in the offset being used for the curve (if one is being used) to make sure the data streams at the correct depth  
   h. **Description**: This should automatically populate when you select the WITS code, but your preferred description can be used  
   i. **Depth Index**: Depth index is used when the log curve has it own depth index. This is also preferable to using offset to bit. e.g, **0824 - Gamma ray** would have a depth index of **0821 - Gamma depth.**    
   j. Select the source you want to stream the WITS code from. This will be very useful if Solo Box is getting data from multiple sources.  
   k.  Click **OK** when you’re done adding mapping groups  
   l. Repeats the above steps if you’re going to create multiple mapping groups.

![image-20241025-161255.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20241025-161255.png?version=1&modificationDate=1729872777084&cacheVersion=1&api=v2&width=722&height=216)

---

# Templates

SoloBox comes with a mapping Template, and it also allows users set a template for their organization across all the Solo Boxes.  
  
**To use the SoloBox template;**  
Click on the ‘**Template**’ button on the far right of WITS tab. This should bring up a pop up window. On the Pop up window, there’ll be 2 select Template options ‘**Company Template**’ and ‘**Global Template**’

If there is no Company Template setup yet, select the Global Template option. On the Global Template, there are prefilled WITS codes, in different data objects. Once selected, these WITS codes, mnemonics and descriptions and units can be edited, if they don’t match your preference.

After making edits and additions to the mapping groups, you can save this mapping group as a ‘**Company Template**’.

**To save as a Company Template;**  
- Click on the ‘**Template**’ button on the far right of WITS tab.  
- Select the Company Template Option, and click on ‘**Update Template**’  
There’ll be a pop up window that says that says 'T*he Company Template will be replaced with the current Output table parameters*, select the **Update** Option, and this will save your current WITS mapping as your company template, and it can be used across all the Solo Boxes assigned to your organization.

![image-20240510-170925.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240510-170925.png?version=1&modificationDate=1715360967365&cacheVersion=1&api=v2&width=758&height=375)![image-20240510-173051.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3647701151/image-20240510-173051.png?version=1&modificationDate=1715362252916&cacheVersion=1&api=v2&width=484&height=580)