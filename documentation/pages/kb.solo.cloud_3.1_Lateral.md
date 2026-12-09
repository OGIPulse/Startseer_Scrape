# ROGII | Help Resources

Source: https://kb.solo.cloud/3.1+Lateral

# **Importing Lateral Well Data**

Creating a new lateral well, or adding a well survey to an existing lateral well, is a straightforward process that can be done via "drag and drop" or by manually importing the data. Additionally, entire wells, including all the objects within a well and the associated typelog, can be imported from other projects in a .sswell format.

**Supported file types**: \*.xls, \*.xlsx, \*.txt, \*.csv and .sswell files.

For more information on lateral wells see [Section 2.1](/2.1+Wells). For more information on exporting Lateral Wells see [Section 4.1](/4.1+Lateral+Wells).

---

## **StarSteer supports single well, batch, and multi-well import methods.**

* **Single well import (one well, one file) see** [**3.1 Lateral#Single Well Import**](https://kb.solo.cloud/3.1+Lateral#:~:text=a%20quick%20import.-,Single%20Well%20Import%20(One%20well%2C%20One%20file),-Step%201%3A)**below**
* **Batch well import for multiple wells (one well per file, multiple files) see** [**3.1 Lateral#Batch Well Import**](https://kb.solo.cloud/3.1+Lateral#:~:text=Batch%20Well%20Import%20(One%20well%20per%20file%2C%20Multiple%20files)) **below**
* **Multi-well import (one file containing multiple wells) see** [**3.1 Lateral#Multi-well Import**](https://kb.solo.cloud/3.1+Lateral#:~:text=%3A%20Select%20%27Import%27.-,Multi%2Dwell%20Import%20(One%20file%20containing%20multiple%20wells),-Multi%2Dwell) **below**

For importing data with XY values, please see our Python Script Database: [Import XY Trajectories](https://kb.solo.cloud/Import+XY+Trajectories)

Trajectories can also be brought into StarSteer via WITSML streaming. To learn more about this process, see [3.12 Streaming WITSML](https://kb.solo.cloud/3.12+Streaming+WITSML) or learn more about our [Solo Box and WITSML Server](https://kb.solo.cloud/Solo+Box+and+WITSML+Server).

---

# **Creating a New Lateral**

New lateral wells can be created from \*.xls, \*.xlsx, \*.txt or \*.csv files.

![image-20250930-101709.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-101709.png?version=1&modificationDate=1759227432052&cacheVersion=1&api=v2&width=600&height=226)

---

# **Adding trajectory data for an existing well**

![image-20250930-113012.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-113012.png?version=1&modificationDate=1759231815196&cacheVersion=1&api=v2&width=596&height=478)

The process of adding a trajectory to an existing well is the same as described above.

Right click on the well > Import > Trajectory.

![image-20250930-113135.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-113135.png?version=1&modificationDate=1759231897829&cacheVersion=1&api=v2&width=596&height=312)

Alternatively, just drag and drop a .xls, .csv, .las, .txt files from File Explorer or MS Outlook to StarSteer for a quick import.

---

# **Single Well Import (One well, One file)**

![image-20250930-114052.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-114052.png?version=1&modificationDate=1759232455343&cacheVersion=1&api=v2&width=596&height=335)

**Step 1:** Drag and drop survey file on top of 'Wells'.

![image-20250930-114020.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-114020.png?version=1&modificationDate=1759232422719&cacheVersion=1&api=v2&width=596&height=307)

**Step 2:**Check/select 'Single Well' import setting.

**Step 3:** Fill out the well header information. If the well header information is in the file, use Right Click on each box with information and designate it with the correct header from the drop down. Or manually enter the values in the well header information boxes.

**Step 4:** Select the first row of data and using the drop down tabs, designate the columns (MD, Inc, and Azm are all that are required)

**Step 5:** Select 'Import'. In the Object Tree, expand your 'Wells' to view your imported well.

---

# **Batch Well Import (One well per file, Multiple files)**

![image-20250930-115043.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-115043.png?version=1&modificationDate=1759233046768&cacheVersion=1&api=v2&width=596&height=322)

Starsteer supports batch imports of trajectories of both **Laterals** and **Typewells**. (See [Section 3.3](/3.3+Typewell))

This is performed by dragging the files onto the wells tab in the **Object tree** as illustrated in the picture, or by:

Right-click on "Wells" in the object tree > Import → Trajectories. Then **Shift + Click**or **Ctrl +Click** the files you'd like imported.

**Step 1:** Multi select (ctr or Shift) to select all the wells you wish to import.

**Step 2:** Drag and drop the survey files on top of 'Wells'.

![image-20250930-115130.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-115130.png?version=1&modificationDate=1759233093429&cacheVersion=1&api=v2&width=596&height=311)

**Step 3:** Check well names and that they match the file associated (on the right), or manually change the names for import.

**Step 4:** Double check the file is creating a lateral (or select from the drop down if you would like to create a typewell, or merge/replace data for an existing well).

**Step 5:** Select 'Next'.

![image-20250930-115405.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-115405.png?version=1&modificationDate=1759233247994&cacheVersion=1&api=v2&width=596&height=318)

**Step 6:** Right click on cells to designate their respective well header attributes. This will grab the value from this cell from all well files being imported. (Users can leave this blank to manually enter later, or use the Well Header import function)

**Step 7:** Select the first row of data and using the drop down tabs, designate the columns (MD, Inc, and Az are all that are required).

Trajectory import will follow column designations of the first well. (MD, INC, AZI, etc.) If the headings of the subsequent wells vary the user will be notified of an **(IMPORT ERROR MESSAGE)**.

This will allow the user to decide which wells to attempt to load by skipping individual wells or skipping all.

**Step 8:** Select 'Import'.

---

# **Multi-well Import (One file containing multiple wells)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/multiwell1.png?version=1&modificationDate=1659043840012&cacheVersion=1&api=v2&width=600&height=350)

Multi-well Import can import laterals and typewells from within one file. This "Bulk import wells" file examples contains multiple laterals and 1 typewell.

**Minimum requirement for data**

Columns needed for this import are: Well name **or** API, MD, Inc, AZI.

Other columns of data are optional. Dseignating Xsrf, Ysrf, and KBelev

(If the data for trajectory import is X and Y coordinates, use the Python script template under "Import Data" - 'Import XY trajectories')

**Step 1:** Drag and drop survey file into the Object Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/multiwell2-6.png?version=1&modificationDate=1659112594645&cacheVersion=1&api=v2&width=700&height=328)

**Step 2:** Select Multi Well to change the Import Trajectory fields (to look like the example)

**Step 3:** Select your preferred method of matching. Match by 'Well Name' or 'API'. This will use the designated column in the import spreadsheet.

**Step 4:** Use the drop down menu to choose which action you require. Users can create new wells, replace or merge data to existing wells. (For existing wells, make sure the Well Name or API matches exactly to the existing well.)

**Step 5:** Multi-well import can import laterals and typewells within one file. By selecting "Lateral inclination above" and designating a degree, StarSteer will create any well with an inclination over that value as a lateral 'Well', and any well under that inclination as a 'Typewell'

**Step 6:** Select the first row of data then use the drop down above each column to designate each correctly.

The first row of every new well is marked in blue. (Scroll within the 'Import Trajectory' window to see the start of each new well highlighted). The data within this first highlighted row is used to populate the Well header information for each well.

See Multi-well header import below for the workflow.

**Step 7:** Select 'Import'.

## Multi-well header import workflow

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/multiwellwiheader1.png?version=1&modificationDate=1659546643393&cacheVersion=1&api=v2&width=750&height=428)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/multiwellwiheader2.png?version=1&modificationDate=1659546685197&cacheVersion=1&api=v2&width=750&height=403)

The first row of every new well is marked in blue. (Scroll within the 'Import Trajectory' window to see the start of each new well highlighted).

The data within this first highlighted row is used to populate the Well header information for each well.

---

In this example, the columns have been appropriately designated to populate Xsrf, Ysrf, KB Elevation, Azimuth VS, and Grid Convergence for each of the wells within the file.

Once imported, right clicking on each well and displaying it's spreadsheet, shows that the data in each Well Header corresponds to the data from the Import window within each of the highlighted rows for the start of each new well.

---

# **Importing a well from another project: .sswell**

The export format for lateral wells is \*.sswell, an internal format used to share common wells among projects. The exported file contains all lateral well data, including the logs, interpretations, horizons, topsets, images, target lines and comments, as well as the linked and referenced typewell(s). The benefit of this format is the .sswell files can be emailed among colleagues as a smaller file rather than sending the entire project.

![image-20250930-120207.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-120207.png?version=1&modificationDate=1759233730375&cacheVersion=1&api=v2&width=431&height=327)

**Step 1:** Right-click on "Wells" in the object tree.  
**Step 2:** Import → Well (\*.sswell).

---

# **Merge vs. Replace**

When you import a trajectory into an existing lateral, you can merge your existing lateral well trajectory with the loading data or completely replace it with the data from the file.

![image-20250930-123144.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image-20250930-123144.png?version=1&modificationDate=1759235507375&cacheVersion=1&api=v2&width=600&height=346)

* Use Merge (default) when you are updating lateral trajectory with new data.
* Use Replace when you want to completely replace lateral well trajectory.
* In Replace mode, if the data you import starts from a deeper MD than the interpretation start MD, then all your geosteering interpretations for this lateral will be deleted. StarSteer will show you a warning notice before deleting them.

The difference between Merge and Replace looks as follow:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/419856406/image2018-5-2_17-31-41.png?version=1&modificationDate=1525293105014&cacheVersion=1&api=v2&width=702&height=399)

---