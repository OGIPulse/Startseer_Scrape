# ROGII | Help Resources

Source: https://kb.solo.cloud/1.0+Initial+Setup+on+the+Rig

[Solo Box and WITSML Server](/Solo+Box+and+WITSML+Server)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

1.0 Initial Setup on the Rig

# **Connecting Solo Box to Internet**

Solo Box can be connected to the internet through any of the following methods

1. Connecting via Ethernet Cable - Solo Box can be connected to the router via ethernet cable. Once this is done, a dynamic IP address would be automatically assigned.
2. Connecting via Wi-Fi connection - Solo Box can be connected to a Wi-Fi connection in 3 different ways;

* Connecting via the SoloBox Interface:
* Connecting via hotspot on your phone - This can be configured by using the following credentials  
   - Network name: solobox-lte  
   - Password: SoloB0x&, where 0 is zero.  
   This should automatically connect Solo Box to the network.
* When the Solo Box starts, it broadcasts a Wi-Fi access point named SOLOBOX-AP. Connect to this network using the password SBRogiiCOM. Once connected, open a terminal and access the Solo Box via SSH by entering either ssh solobox@solobox.local or ssh rogii@solobox.local. After logging in, use 'sudo nmtui' to configure the Rig’s Wi-Fi settings.

---

# **Connecting Solo Box to an EDR Workstation**

Solo Box can mostly be connected to an EDR workstation through a Communication port (com port) using an RS-232 Serial Cable [DB-9 (Female-Female)].

Solo Box can also receive data over TCP/IP, which is a less popular communication standard in North America. In the case of TCP/IP connection, a user just needs to make sure that both the WITS source and Solo Box are located in the same local network at the rig.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3547529230/image-20211215-185655.png?version=1&modificationDate=1639594615948&cacheVersion=1&api=v2&width=698&height=191)

## **Connecting to Pason EDR**

For this to occur, Solo Box and the Pason workstation would have to be in the same unit. Solo Box can be connected to the workstation through a Communication port (com port) using an RS-232 Serial Cable [DB-9 (Female-Female)]

* Connect your Solo Box to the Pason Workstation using the serial cable
* Log on to the Solo Box interface and add COM connection (refer to **2.1.3**). Name the COM connection and select a port from the dropdown list and switch the Transmit Mode to Pason Mode. Handshake period should not exceed 30 seconds. Click Submit the connection and Start Input streaming
* Select your preferred WITS code for streaming from the Pason workstation. To select your preferred WITS code, make sure Solo Box is connected to the workstation.

1. From the main Pason EDR window, go to **Menu → SETUP → WITS** and switch to WITS Monitor Tab **(1)**
2. Left click your mouse button to select our WITS device from the list **(2)**
3. The list from **(2)** may contain several WITS device, our WITS device is characterized with WITS packets **(3)** shown below.

**&&**   
 **0111-9999**   
 **!!**

* Once you’ve selected our WITS device, go to **WITS sent by Pason Workstation tab (1)**
* In the **Standard** button **(2)**, check the WITS codes you wish to stream on the **Enable** check box tab **(3)**
* Ensure the proper units are selected **(4)**
* Once the preferred WITS code selections have been enabled, click the **Save** button **(5)**
* Note the units for each WITS code you've chosen so you could configure them later on Solo Box web interface

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3547529230/image-20211215-191603.png?version=1&modificationDate=1639595763252&cacheVersion=1&api=v2&width=738&height=395)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3547529230/image-20211215-193118.png?version=1&modificationDate=1639596679719&cacheVersion=1&api=v2&width=738&height=343)

---

## **Connecting to NOV Workstation**

For this to occur, Solo Box and the NOV workstation would have to be in the same unit. Solo Box can be connected to the workstation through a Communication port (com port) using an RS-232 Serial Cable [DB-9 (Female-Female)]

* Connect your Solo Box to the Pason Workstation using the serial cable
* Log on to the Solo Box interface and add COM connection (refer to **2.1.3**). Name the COM connection. Click Submit the connection and Start Input streaming
* Once the connection has been established, Select the WITS codes you plan to stream. To select your preferred WITS codes, make sure Solo Box is connected to the workstation.

1. Go to **Manage Configuration (1)**
2. Click on the **New** tab **(1)** to create a new WITS configuration. and name the configuration ( a preferred name of your choice)
3. Move the WITS codes from **Available Items** to **Selected Items (2)** for each required record **(4). Names** and **Units** for each selected item can also be changed **(5)**.
4. Configure **Trigger** for each record in **Settings (6)**
5. Once WITS code selection is done, click on

**Save Config** button **(7)** and **Close** the window.

* Physically go to the workstation Solo Box is connected to and apply the configuration. Select **Current Configuration** to COM Port of your choice from dropdown list **(1)** and click on **Start** **(2)**.

**Note:** This Configuration can always be changed later from any NOV workstation at the rig. You do not need to apply it each time changes are made. Also, with a Serial-to-USB adapter, it is possible to create a virtual COM port if the physical one is busy   
  
Also note the units for each WITS code you've chosen so they can be configured later on Solo Box web interface

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3547529230/image-20211215-204956.png?version=1&modificationDate=1639601399021&cacheVersion=1&api=v2&width=668&height=349)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3547529230/image-20211215-203327.png?version=1&modificationDate=1639600410367&cacheVersion=1&api=v2&width=738&height=315)