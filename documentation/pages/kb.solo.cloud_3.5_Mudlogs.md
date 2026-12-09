# ROGII | Help Resources

Source: https://kb.solo.cloud/3.5+Mudlogs

# **Importing Mudlogs**

Mudlogs can be imported via traditional methods for horizontal wells, or **[streamed via WITSML](/3.12+Streaming+WITSML)**. StarSteer supports any type of log, as long as an MD value and corresponding log value are present. The following procedure applies for both wells or typewell log import.  For more information on Mudlogs see [Section 2.6](/2.6+Mudlogs).

**Supported file types:** .txt, .xls, .las, .xlsx, .xlsm

Logs for horizontal, deviated or slanted wells must be in MD.

---

## **1. Import .txt or .xls Mudlog data into StarSteer.**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml1.png?version=1&modificationDate=1551828570411&cacheVersion=1&api=v2&width=310&height=250)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml2.png?version=1&modificationDate=1551829237463&cacheVersion=1&api=v2&width=479&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml3.png?version=1&modificationDate=1551829583493&cacheVersion=1&api=v2&width=435&height=241)

**Mudlogs (.txt or .xls)**

1. **********Step 1********:**Create new logs.  
   Right mouse click on the **Lateral** in the **Object Tree** > Import > Log.
2. **********Step 2********:**Select the .xls or .txt mudlog file. Define MD column and channels (by typing the names) and click **OK**. Logs will be loaded under the lateral in the object tree.
3. **********Step 3********:**Create new mudlog. Select the new logs of interest by **Shift + Click** > right click > Create mudlog. This will create a new object (Mudlog1) under the **Lateral**.
4. **********Step 4********:**Select the newly created Mudlog1 and click the **Mudlog Format Tab**. For more information on the Mudlog format tab visit [section 2.6](/2.6+Mudlogs).

**To add new data to existing mudlog.**

1. Right click on the lateral > Import > Log.
2. Select latest mudlog .xls or .txt file. Choose **Merge Channel - Mudlog1** for the Respective channel to add the data.
3. New data will be added to existing mudlog preserving the settings that was defined by the user earlier.

---

## **2. Import .las Mudlog data into StarSteer**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml1.png?version=1&modificationDate=1551828570411&cacheVersion=1&api=v2&width=309&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml4.png?version=1&modificationDate=1551830050992&cacheVersion=1&api=v2&width=607&height=250)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/ml3.png?version=1&modificationDate=1551829583493&cacheVersion=1&api=v2)

**Mudlogs (.las)**

1. **********Step 1********:** Create new logs Right click on the **Lateral** in the **Object Tree** > select Import > Log.
2. ******Step 2****:** Select the .las mudlog file. Select checkboxes of the channels that you would like to load. Click **OK.**Logs will be loaded under the **Lateral** in the Object tree.
3. ******Step 3****:** Create new mudlog. Select the new logs of interest by **shift + click** > right click > Create mudlog. This will create a new object (mudlog1) under the **Lateral.**
4. ******Step 4****:**Select the newly created Mudlog1 and click **Mudlog Format Tab**. For more information on the mudlog format tab visit [section 2.6](/2.6+Mudlogs).

**To add new data to existing mudlog:**

1. Import the latest .las Log and choose **Merge Channel - Mudlog1**.
2. By default the software automatically chooses the corresponding channels for you.
3. The new data will be merged with existing Mudlog.

Below is an example of a mudlog with 4 different lithologies:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1195671679/mudlog%20full.png?version=1&modificationDate=1649708809653&cacheVersion=1&api=v2&width=878&height=400)

---