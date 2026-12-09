# ROGII | Help Resources

Source: https://kb.solo.cloud/8.4+FlexNet+Licensing

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [8. Licensing](/8.+Licensing)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

8.4 FlexNet Licensing

## **Setup and Install**

## **Installation Files**

In order to setup and install the Flexnet licensing system, users must first download and unzip the Flexnet License files. If you don’t have the install files please contact [support@rogii.com](mailto:support@rogii.com) and one of our technical support reps will gladly assist in sending you the correct zipped install folder.

Once users have unzipped the install folder, they’ll notice they now have two options available to them.

1. Rogii License Server (Imgrd) folder
2. Microsoft Visual C++ 2015 Redistributable (x64) - 14.0.24123.exe file

Please ensure that you have these files available after unzipping the FlexNet\_software zipped folder as they are critical to the proper install and function of the FlexNet licensing system.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/explorer_pM8ejiHuLO.png?version=1&modificationDate=1662960121010&cacheVersion=1&api=v2&width=340&height=55)

Within the ROGII License Server (Imgrd) folder, users should see that the folder contains 4 files. They are:

1. lmgrd.exe
2. lmtools.exe
3. rogiiflx.exe
4. rogiiflx.opt
5. lmutil.exe
6. Rogii-FlexNet-Troubleshooting-Guide.txt
7. troubleshoot.bat
8. troubleshoot.ps1

Please ensure that the folder contains the above-listed files.

The following sections will guide users through setting up and installing Flexnet once the install folder has been unzipped and the above-listed files are available.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/explorer_NCYHuDz0hS.png?version=1&modificationDate=1662960064145&cacheVersion=1&api=v2&width=267&height=186)

## **License Server Installation**

The following will guide users through Installing the Flexnet license server.  
  
1. Go to the “**License Server**” folder, this is the “**ROGII License Server (Imgrd)”** folder. This will be the folder that users received from support and unzipped.

2. Copy the folder containing the server “**Rogii License Server(Imgrd)**” to your c-drive. C:\

3. Copy License files into “RogiiLicense Server (Imgrd)”

4. Install “**Microsoft Visual C++ 2015 Redistributable (x64) - 14.0.24123.exe**”. This is important for the server to work correctly.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-125603.png?version=1&modificationDate=1634140762429&cacheVersion=1&api=v2)

## **FireWall Setup**

In order to connect to a server, users must set up a special rule for TCP protocol and a connection needs to be added.   
The following guides users through this process and enabling the TCP protocol.

1. Open Windows Defender Firewall. This can be done by searching for “**Firewall**” or “**Windows defender firewall**” from the windows search bar

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130052.png?version=1&modificationDate=1634142731429&cacheVersion=1&api=v2&width=340&height=276)

2. Go to “**Advanced settings”**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130209.png?version=1&modificationDate=1634142771880&cacheVersion=1&api=v2&width=442&height=277)

3. Under “**Inbound Rules**”, right-click and choose “**New Rule**”

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130434.png?version=1&modificationDate=1634142821009&cacheVersion=1&api=v2)

4. Select the **Port** option (Rule that controls connections for a TCP or UDP port). Then click Next

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130617.png?version=1&modificationDate=1634143039460&cacheVersion=1&api=v2&width=442&height=359)

5. For the **lmgrd.exe** server we need to add port **27000**. For **rogiiflx.exe** we need to add port **12201** (or any other port that is deemed appropriate). Click Next.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200615-091849.png?version=1&modificationDate=1634143109411&cacheVersion=1&api=v2&width=442&height=359)

6. Select Allow the connection. Click Next.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130755.png?version=1&modificationDate=1634143181819&cacheVersion=1&api=v2&width=442&height=359)

7. Toggle on the following checkboxes: Domain, Private, Public and Click Next.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-130836.png?version=1&modificationDate=1634143245401&cacheVersion=1&api=v2&width=442&height=359)

8. Type the license server name and description. In this case the name is ROGII License Server, and the description ROGII License Server. Click Next.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-131210.png?version=1&modificationDate=1634143327249&cacheVersion=1&api=v2&width=442&height=359)

## **License File Configuration**

Since we are only allowed a connection to specific local TCP ports, we need to define them in the license file which we are going to use. Open the license file using a text editor and define the local specific ports:

* At the end of the second line (SERVER) type the port number, for example, **27000**. The server will be run on this port. If the port number is not defined, a free port from the range 27000-27009 is used. The firewall must be configured accordingly. It’s recommended to always define the port number.

* At the end of the third line (VENDOR) type the port number, for example, **PORT=12201**. The Vendor Daemon will be run on this port. If the port number is not defined, a free port will be used automatically, and if the Firewall is active, then the server won’t be accessible. It’s recommended to always define the port number.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/dEdRO4Kt7QBmGG7j6cEaZc2-LF4Uz5l1yaRshQBqw5IqrLL1wfa1jnCT8Fzj32aH1iHMGMmwsOTVDWGGaXm3yVI0Z0fW8qpZvnef7t4FmcCtLTjaWXaY4fBqB42UrONzN_gk5GBo?version=1&modificationDate=1634144999342&cacheVersion=1&api=v2)

### **Additional Parameters for Three-Server Redundancy**

If the license file is created for three server working in triad (Three-Server Redundancy):

* **this\_host** must be replaced with the real hostnames or the server IP addresses;
* the port number for the license server must be defined;
* (optional) add **PRIMARY\_IS\_MASTER** to the end of SERVER line, after the specified port. It will allow to start servers in any order.

**Note:** The license file must be deployed on all three servers.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/Annotation%202020-08-27%20182947.png?version=1&modificationDate=1634145225760&cacheVersion=1&api=v2)

## **Setting up the License Server**

The following will guide users through setting up the license server.

Go to the “**ROGII License Server (lmgrd)**“ copied folder and run the **lmtools.exe** utility.

Select the tab **Service/License File** and choose the **Configuration using Services** option.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-131935.png?version=1&modificationDate=1634145701032&cacheVersion=1&api=v2)

From here, the following instructions will guide users through properly setting up the config services tab.  
  
1 - Go to the **Config Services** tab   
2 - Enter the **Service Name**  
3 - Define the path to the server **ROGII License Server (lmgrd)\lmgrd.exe**.  
4 - Define the path to the license file **ROGII License Server (lmgrd)\license.lic**. You can also define the path to the folder where the license files are located. In that case the server will use all the files located in the specified folder.   
5 - Specify the path to the file where debug log will be written **ROGII License Server (lmgrd)\debug.log**.  
6 - Toggle on “**User Services**”.  
7 - Toggle on “**Start Server at Power Up**“.  
8 - Click “**Save Service**”.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-133259.png?version=1&modificationDate=1634146327196&cacheVersion=1&api=v2)

Select the service that has been created. Go to the **Start/Stop/Reread** tab. Click “**Start Server**”. Wait until the server is up and running. If the server is started successfully, you will see the following message: “**Server Start Successful**”.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-134227.png?version=1&modificationDate=1634146394326&cacheVersion=1&api=v2)

In order to check which licenses are available, go to the “**Server Status**” tab and click the **“Perform Status Enquiry**” button. Congratulations! Once this has been completed the License server has been successfully configured. Please see the following section on how to get the server IP address.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-134609.png?version=1&modificationDate=1634146498512&cacheVersion=1&api=v2)

## **Getting the Server IP Address**

The following will guide users through obtaining their server IP address.

To check the server **IP address** click “**Win+R**” and type “**cmd**”:

This will bring up the windows command prompt window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-135911.png?version=1&modificationDate=1634146924723&cacheVersion=1&api=v2&width=399&height=206)

From here Type “**ipconfig**”, click **Enter**. Copy “**IPv4 Address**” info:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-135957.png?version=1&modificationDate=1634147002451&cacheVersion=1&api=v2)

### **Launching servers with Three-Server Redundancy**

If the PRIMARY\_IS\_MASTER option is not set the servers must be launched in the same order that they are listed in the license file. If that option is set the launch order doesn’t matter.

## **StarSteer Configuration**

The following will help guide users through configuring StarSteer using the Flexnet Licensing system.

**Note**: In order for the following process to work, users must first download and install the FlexNet version of StarSteer. In order to obtain the FlexNet version, please contact [support@rogii.com](mailto:support@rogii.com) and one of our reps will gladly provide you with the correct install files.

Once the FlexNet version of StarSteer has been successfully downloaded and installed. Users can open StarSteer.   
They will then be prompted with a **Settings** window.

Open **Settings** and paste the IPv4 address (as described above). Specify the license server port number (which is defined in SERVER line in the license file) to the **Port** field. If the license server port is not defined in the license file, leave **Port** field empty.

Click “**Add**”. The server will be added to the list:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-140235.png?version=1&modificationDate=1634154070900&cacheVersion=1&api=v2&width=442&height=301)

Now the server is set up and running. Under the **Select features** window, the licenses will now be available.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/image-20200521-140402.png?version=1&modificationDate=1634154356896&cacheVersion=1&api=v2&width=442&height=313)

### **StarSteer Configuration for Three-Server Redundancy**

For three server redundancy, enter the three IP addresses to the Server Address field, separated by commas. The **order is important** and must be the **same as it is specified in the license file**.

**Note**: The port must be specified for Three-Server Redundancy configuration.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/Annotation%202020-09-03%20193454.png?version=1&modificationDate=1634154497922&cacheVersion=1&api=v2)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3460726882/Annotation%202020-09-02%20191841.png?version=1&modificationDate=1634154507186&cacheVersion=1&api=v2)