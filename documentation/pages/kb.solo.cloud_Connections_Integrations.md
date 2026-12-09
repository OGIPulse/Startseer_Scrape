# ROGII | Help Resources

Source: https://kb.solo.cloud/Connections+Integrations

[Data Manager](/Data+Manager)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Connections & Integrations

# **ArcGIS- Data Integration**

The ArcGIS connector in Data Manager allows for the displaying of Arc layers in map view. ArcGIS and SDF layers can be displayed simultaneously on Map View.

## Configure ArcGIS Server and Credentials

1. Click the Data Integrations dropdown in Data Manager’s map panel, and select “Log In”

![ArcLayer Step 1.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/ArcLayer%20Step%201.png?version=1&modificationDate=1762847611039&cacheVersion=1&api=v2&width=356&height=338)

2. Enter the high level Arc URL in “Layer URL”. Data Manager will load all layers associated with this high level URL.
3. Enter username and password
4. Click Connect

![ArcLayer Step 2.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/ArcLayer%20Step%202.png?version=1&modificationDate=1762847611061&cacheVersion=1&api=v2&width=356&height=510)

5. Select Layer to display in Map View
6. Select the Solo Object Name
7. Click Select Layer

![ArcLayer Step 5-7.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/ArcLayer%20Step%205-7.png?version=1&modificationDate=1762847611079&cacheVersion=1&api=v2&width=356&height=515)

8. The selected Arc layer will populate in map view

![ArcLayer Result.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/ArcLayer%20Result.png?version=1&modificationDate=1762847611095&cacheVersion=1&api=v2&width=356&height=265)

Please note: Once configured, Arc server and credentials are stored on a Global project level. This means that that when in the Global Project, users simply need to click the Data Integration dropdown and select ArcGIS

## ArcGIS Filters

Filter objects in your ArcGIS layer in the Filters Panel

1. Connect to ArcGIS
2. Click the “ArcGIS” tab in the Filters Panel
3. Filter the desired objects
4. The Filtered objects will show in the Map View

![ARCGIS Filters.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/ARCGIS%20Filters.png?version=1&modificationDate=1766003272010&cacheVersion=1&api=v2&width=504&height=523)

# **TGS - Public Data Integration**

We are excited to announce our integration with TGS for our US clients!

This collaboration allows users of both companies to download well data from TGS directly into their Solo projects using ROGII's Data Manager.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/1_TGS_Overview%20of%20TGS.png?version=1&modificationDate=1762847506992&cacheVersion=1&api=v2&width=1280&height=641)

---

## **Accessing TGS Data**

* Users will log in to view 3rd party data though our access button in the map view

  + Users will log into TGS with their TGS credentials
  + A second window will pop up asking for a verification code. Click 'Send me the code' to receive the code to your email associated with your TGS account. Then enter the code.
  + The verification code will expire after 10 minutes
  + Users access TGS data will be required to log in and use this 2 factor authentication every 60 minutes

Users will need to be granted special permission to access TGS data. If you do not have access please reach out to ROGII Support at [support@rogii.com.](mailto:support@rogii.com)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/2_TGS_Accessing%20TGS%20Data%20Login.png?version=1&modificationDate=1762847507014&cacheVersion=1&api=v2&width=850&height=340)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/3_TGS_Accessing%20TGS%20Data%20Login%20Pop%20Up.png?version=1&modificationDate=1762847507040&cacheVersion=1&api=v2&width=300&height=461)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/4a_TGS_Accessing%20TGS%20Data-%20send%20me%20the%20code.png?version=1&modificationDate=1762847507057&cacheVersion=1&api=v2&width=250&height=240)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/4b_TGS_Accessing%20TGS%20Data-%20enter%20activation%20code.png?version=1&modificationDate=1762847507074&cacheVersion=1&api=v2&width=300&height=423)

---

## **Viewing TGS Data**

The layer containing 3rd party data, can be toggled on and off by simply clicking on the icon. A blue icon means that the layer is active. A grey icon means that the layer is inactive

There is a significant amount of TGS data, so users will have to start zooming in on the Map View to start seeing TGS data. When users first start to see TGS data, the wells will be blue dots. As they continue to zoom in, they will see black dots. Once zoomed in far enough, blue lateral portions of the wells will show up if the well is a lateral well.

Currently, there is no way to see information contained in the TGS well until it is downloaded. Once downloaded, the user can open the [Well Insight](/Well+Insights) and see the associated well header, survey, and logs.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/5_TGS_Viewing%20TGS%20Data-%20Blue%20wells.png?version=1&modificationDate=1762847507091&cacheVersion=1&api=v2&width=700&height=316)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/6_TGS_Viewing%20TGS%20Data-Black%20Wells.png?version=1&modificationDate=1762847507108&cacheVersion=1&api=v2&width=700&height=314)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/7_TGS_Viewing%20TGS%20Data_Showing%20Laterals.png?version=1&modificationDate=1762847507126&cacheVersion=1&api=v2&width=700&height=315)

---

## **Importing TGS Data Import**

**Available data to import:**

1. Well Headers
2. Well Logs
3. Formation Tops

**How to import the data:**

1. Users will use the selection tools to select the TGS wells they want to download. The selected wells will be yellow
2. The number of wells in the selection will show up next to TGS at the top of the screen and the user will be able to click 'Import'

   1. Users can import up to 500 wells at one time
3. The imported wells will be stored in a newly created folder called TGS Wells in the folder tree under Wells or Typewells depending on the survey's inclination. This folder will be created the first time data is downloaded and will continue to be the spot where all newly downloaded TGS wells will go

   1. Data Manager knows the difference between lateral wells and typewells because of the inclination angles in the survey and will categorize them correctly during the download
   2. Inaccessible wells which only download with a header will be categorized as a typewell
4. The newly imported wells will are now a part of the user's Solo project and will correlate to the Solo Wells legend. In the case to the right, the wells are now red because the wells imported for this example are typewells

All selected wells and typewells will import whether the user has access or not.

Users who download TGS data which they do not have access to, will only download well headers. Users' access is determined by their current TGS subscription. If users would like access to more data, they should reach out to TGS and request more access.

In the future we will have colored TGS layers to let users know their access level within Data Manager.

Downloaded TGS wells should be checked using [Well Insights](/Well+Insights) and organized into new folders. This ensures that users can download the sort through new data that is imported. Newly imported TGS wells will always go to the original TGS Wells Folder.

The units of the wells are dependent on geographic location. Wells in the United States will be downloaded in imperial metrics. Wells downloaded from Canada or Europe will be downloaded in metric units. Please ensure you know where you are downloading from and the units of your global projects in Data Manager. The projects units can be checked by a manager in the Solo Organization on the Admin Panel.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/8_TGS_Importing%20Data.png?version=1&modificationDate=1762847507143&cacheVersion=1&api=v2&width=1280&height=615)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/9_TGS_Importing%20Data%202.png?version=1&modificationDate=1762847507162&cacheVersion=1&api=v2&width=1280&height=615)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/TGS%20Import%20n%20Tops%20720%20(1).gif?version=1&modificationDate=1762847507180&cacheVersion=1&api=v2&width=960&height=720)

---

## **Deleting Downloaded Data**

If the user downloads TGS wells in Data Manger, there are two ways to delete the data

1. Delete the folder containing the data in Data Manager

   1. Unwanted wells will need to be organized into a folder in Data Manger and then the folder can be deleted
   2. Wells can only be moved into existing or created folders under wells. Typewells can only be moved to existing or created folders under typewells
2. Open the Global Project in StarSteer and delete the unwanted well(s) from there

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/10_Deleting%20TGS%20Wells%20in%20DTM.gif?version=1&modificationDate=1762847507200&cacheVersion=1&api=v2&width=1280&height=616)

## **Visualizing TGS Data on the** [**Gun Barrel Plot**](https://kb.solo.cloud/DTM+Gun+Barrel+Plot) **before Downloading**

* Users can display the subsurface position of TGS lateral wells (1) relative to their Solo Wells (2).
* Users have access to TGS well attributes attributes prior to downloading the data to their solo project
* More information about displaying attributes on the gun barrel can be found on the [gun barrel plot page.](http://Gun)

TGS wells are only visible in the gun barrel plot when the interpretation is based on grids

1. Non-downloaded, available wells in the TGS database
2. Solo wells in the Solo project

* Attributes of TGS wells can be displayed alongside solo wells in the gun barrel plot before downloading the well.

  + The only way to view TGS well attributes is from the TGS well. The well attributes will not download with the well into Solo.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/10_TGS_GBP%20Integration.png?version=1&modificationDate=1762847507217&cacheVersion=1&api=v2&width=1280&height=471)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5532319759/TGS%20Well%20Attributes.gif?version=1&modificationDate=1762847507237&cacheVersion=1&api=v2&width=960&height=720)