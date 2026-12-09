# ROGII | Help Resources

Source: https://kb.solo.cloud/TGS+-+Public+Data+Integration

[Solo Cloud /](/Solo+Cloud) [Data Manager Manual](/Data+Manager+Manual)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

TGS - Public Data Integration

## **Overview of TGS**

We are excited to announce our integration with TGS for our US clients!

This collaboration allows users of both companies to download well data from TGS directly into their Solo projects using ROGII's Data Manager.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/1_TGS_Overview%20of%20TGS.png?version=1&modificationDate=1692286966437&cacheVersion=1&api=v2&width=1280&height=642)

---

## **Accessing TGS Data**

* Users will log in to view 3rd party data though our access button in the map view

  + Users will log into TGS with their TGS credentials
  + A second window will pop up asking for a verification code. Click 'Send me the code' to receive the code to your email associated with your TGS account. Then enter the code.
  + The verification code will expire after 10 minutes
  + Users access TGS data will be required to log in and use this 2 factor authentication every 60 minutes

Users will need to be granted special permission to access TGS data. If you do not have access please reach out to ROGII Support at [support@rogii.com.](mailto:support@rogii.com.)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/2_TGS_Accessing%20TGS%20Data%20Login.png?version=1&modificationDate=1692287559838&cacheVersion=1&api=v2&width=850&height=340)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/3_TGS_Accessing%20TGS%20Data%20Login%20Pop%20Up.png?version=1&modificationDate=1692287580061&cacheVersion=1&api=v2&width=300&height=461)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/4a_TGS_Accessing%20TGS%20Data-%20send%20me%20the%20code.png?version=1&modificationDate=1692300874175&cacheVersion=1&api=v2&width=250&height=240)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/4b_TGS_Accessing%20TGS%20Data-%20enter%20activation%20code.png?version=1&modificationDate=1692300890576&cacheVersion=1&api=v2&width=300&height=423)

---

## **Viewing TGS Data**

The layer containing 3rd party data, can be toggled on and off by simply clicking on the icon. A blue icon means that the layer is active. A grey icon means that the layer is inactive

There is a significant amount of TGS data, so users will have to start zooming in on the Map View to start seeing TGS data. When users first start to see TGS data, the wells will be blue dots. As they continue to zoom in, they will see black dots. Once zoomed in far enough, blue lateral portions of the wells will show up if the well is a lateral well.

Currently, there is no way to see information contained in the TGS well until it is downloaded. Once downloaded, the user can open the [Well Insight](/Well+Insights) and see the associated well header, survey, and logs.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/5_TGS_Viewing%20TGS%20Data-%20Blue%20wells.png?version=1&modificationDate=1692287821436&cacheVersion=1&api=v2&width=700&height=316)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/6_TGS_Viewing%20TGS%20Data-Black%20Wells.png?version=1&modificationDate=1692287829916&cacheVersion=1&api=v2&width=700&height=314)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/7_TGS_Viewing%20TGS%20Data_Showing%20Laterals.png?version=1&modificationDate=1692287837737&cacheVersion=1&api=v2&width=700&height=315)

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

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/8_TGS_Importing%20Data.png?version=1&modificationDate=1692302393671&cacheVersion=1&api=v2&width=1280&height=614)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/9_TGS_Importing%20Data%202.png?version=2&modificationDate=1692303637369&cacheVersion=1&api=v2&width=1280&height=614)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/TGS%20Import%20n%20Tops%20720%20(1).gif?version=1&modificationDate=1695231677786&cacheVersion=1&api=v2&width=960&height=720)

---

## **Deleting Downloaded Data**

If the user downloads TGS wells in Data Manger, there are two ways to delete the data

1. Delete the folder containing the data in Data Manager

   1. Unwanted wells will need to be organized into a folder in Data Manger and then the folder can be deleted
   2. Wells can only be moved into existing or created folders under wells. Typewells can only be moved to existing or created folders under typewells
2. Open the Global Project in StarSteer and delete the unwanted well(s) from there

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/10_Deleting%20TGS%20Wells%20in%20DTM.gif?version=1&modificationDate=1692304264460&cacheVersion=1&api=v2&width=1280&height=616)

## **Visualizing TGS Data on the** [**Gun Barrel Plot**](https://kb.solo.cloud/DTM+Gun+Barrel+Plot) **before Downloading**

* Users can display the subsurface position of TGS lateral wells (1) relative to their Solo Wells (2).
* Users have access to TGS well attributes attributes prior to downloading the data to their solo project
* More information about displaying attributes on the gun barrel can be found on the [gun barrel plot page.](http://Gun Barrel Plot)

TGS wells are only visible in the gun barrel plot when the interpretation is based on grids

1. Non-downloaded, available wells in the TGS database
2. Solo wells in the Solo project

* Attributes of TGS wells can be displayed alongside solo wells in the gun barrel plot before downloading the well.

  + The only way to view TGS well attributes is from the TGS well. The well attributes will not download with the well into Solo.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/10_TGS_GBP%20Integration.png?version=1&modificationDate=1692641940623&cacheVersion=1&api=v2&width=1280&height=471)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4160585753/TGS%20Well%20Attributes.gif?version=1&modificationDate=1695231492820&cacheVersion=1&api=v2&width=960&height=720)