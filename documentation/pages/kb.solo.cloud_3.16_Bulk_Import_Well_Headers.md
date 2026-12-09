# ROGII | Help Resources

Source: https://kb.solo.cloud/3.16+Bulk+Import+Well+Headers

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [3. Data Import](/3.+Data+Import)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3.16 Bulk Import Well Headers

# **Well Headers Overview**

Well header data that has been exported out of a 3rd party geoscience software can be bulk imported into StarSteer. This allows you to quickly update your well inventory in StarSteer, even before drilling has started.

**Supported file types:** \*.xls, \*.xlsx, \*.csv, \*.txt

---

# **Importing Well Headers**

---

## **Importing Spreadsheets**

Once an Excel file has been selected, the following steps outline the import process:

1. **Import Preview Window:** Once the Excel file has been imported, an Import preview window will appear. This window will contain dropdown menus for defining all fields that exist in the header section of the trajectory spreadsheet window, including: Well name, Well type, API, Xsrf, Ysrf, KB Elevation, and Operator.
2. **Define Columns:** In order to begin the import process users must click on the first row containing the data to import. This will populate the drop-down menus for each column allowing users to define each column of data before importing. Any columns the user does not want to import can be left blank.
3. **Define Well Type:** In an undefined column, right-click and **Choose Well type**. The column will turn **red**. Right-click on any red cells to define them as a **Lateral or Type Well**. Use CTRL or SHIFT to help with multi-selecting.
4. **Import data:** Once all of the columns have been defined from the drop-downs, click the OK button in the bottom right-hand corner and your Object Tree will be updated with new Wells and Typewells.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3677454337/2022-04-11_11-37-45%20arrows2.png?version=1&modificationDate=1649707171770&cacheVersion=1&api=v2&width=887&height=400)

---

## **Warning: Duplicates of Well Names or APIs**

You may see a 'Warning' window pop up when importing well headers. This will appear when StarSteer recognizes when either the Well Name or the API for a header already exists in the project. You will be presented with a few options.

Users will be notified that a certain well is already in the project, and asks if the user would like to update the well header for that specific well.

**A: Apply to all** - Select this option to apply your following choice to all wells that were found to have duplicates. Keep unchecked if you would like to select different options for individual wells. (You will be prompted for a choice for each well found with a duplicate entry)

**B:Skip** - Skipping this well will not update the well header information and will leave the well unchanged.

**C: Update** - Updating this well will apply the new information from the file, overwriting the existing well header information for this well.

**D: Create new** - Creates a new well with the well header information in the file. You will see two wells with the same API or Well Name in your object tree.

**E: Cancel** - Stops the import and will not import any well header information to your project.

**F:Import Summary** - Once all wells with duplicates have had an action applied, users will see a final window displaying a summary of the imported well headers.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3677454337/duplicatewindow.png?version=1&modificationDate=1659549788739&cacheVersion=1&api=v2&width=500&height=307)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3677454337/summary.png?version=1&modificationDate=1659549824449&cacheVersion=1&api=v2&width=350&height=264)

---

## **Multi-well header import with trajectories**

StarSteer has the ability to import multiple well's well header information along with the trajectory data from within one file.

For this process, see [3.1 Multi-well Import](https://kb.solo.cloud/3.1+Lateral#id-3.1Lateral-Multi-wellImport) and the Multi-well header import workflow.

---