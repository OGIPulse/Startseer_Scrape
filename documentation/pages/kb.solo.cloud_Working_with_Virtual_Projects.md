# ROGII | Help Resources

Source: https://kb.solo.cloud/Working+with+Virtual+Projects

[Solo Cloud /](/Solo+Cloud) [Data Manager Manual /](/Data+Manager+Manual) [Data Manager Functionality](/Data+Manager+Functionality)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Working with Virtual Projects

## **How to Use Virtual Projects**

Welcome to the Virtual Projects functionality page. Here we will be able to find information related to:

1. [Creating Virtual Projects](#WorkingwithVirtualProjects-CreatingVirtualProjects)
2. [Accessing Virtual Projects](#WorkingwithVirtualProjects-AccessingVirtualProjects)
3. [Adding and Removing Data](#WorkingwithVirtualProjects-AddingandRemovingData)
4. [Removing Virtual Projects](#WorkingwithVirtualProjects-RemovingVirtualProjects)

---

## **What can Virtual Projects be used for?**

Virtual Projects provide the necessary flexibility to easily filter, view, edit and analyze specific well lists. Here are some possible examples:

#### 3rd Party Service Company:

When using a geosteering service company, often the operator wants to provide them with a subset of data for a specific well. This can easily be done with a Virtual Project. Simply add relevant data to the Virtual Project that the service company has access to. When additional data is needed while drilling the well, simply add it through the Data Manager to the service company Virtual Project and it will appear on their screen. Additionally, the operator geologist can, of course, have the same data as the service company in another Virtual Project with additional more confidential datasets and work alongside the service company. This solves any duplication or manual sharing of data.

#### **Mapping/Target Zone Projects:**

Create a specific Virtual Project that is used for mapping. Add all the wells that are placed in a specific target zone into a single project. Easily use these wells to create regional grids. Once a new one is drilled, simply add it to the Virtual Project and update the map. This can also be used for acreage wide geosteering analytics for a specific zone especially when connecting to the project using API for analytics.

**Acreage Specific:**

If your company has different drilling units/acreage, simple compile wells into a Virtual Project.

**Pad Specific:**

If higher-resolution or light project are necessary down to a pad level, simply have Virtual Projects for each individual pads.

#### Web Viewer Access:

To make the selection of wells in the WebViewer easier for Managers, Directional Drillers, Company Man etc. simply create a Virtual Project with just a single well in it and give the specific viewer Access Role = Viewer to only that specific project in the Admin Panel.

---

## **Creating Virtual Projects**

Once users have logged in to the [Data Manager](http://dtm.rogii.com), they can begin to create virtual projects from their parent Global Projects.

Note: Only users with the roles MANAGER, DATA MANAGER or POWER\_INTERPRETER can create virtual projects within the Data Manager.   
A full breakdown of the different roles and their access rights are located in the [Global Projects Overview](/Global+Projects+Overview).

Virtual Projects can be created in two different ways within the SOLO Data Manager.

1. Through the Projects window
2. By selecting and adding data via the Add to feature

### **Creating a Virtual Project via the Project Window**

Creating Virtual Projects via the Projects window is a quick and easy process:

1. Upon logging into the Data Manager, users will be presented with their organization's list of Global Projects that they have access to. Selecting the Global Project they wish to add Virtual Projects to will display the Virtual Projects and Objects within the Global Project.
2. If users navigate to the bottom right-hand corner of the Virtual Projects window, they'll find a + sign allowing them to create a new Virtual Project.

   The create Virtual Projects ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-9_10-20-22.png?version=1&modificationDate=1668014423725&cacheVersion=1&api=v2&width=20&height=18) sign is only available to those users with either DATA MANAGER or MANAGER Access rights
3. After clicking on the plus sign within the Virtual Projects Window, a new Create Project window will appear. From here users will be able to enter a custom name along with a description for the Virtual Project they wish to create. Once this is done, users can click on the Create button highlighted in blue, to create their new Virtual Project.
4. After users have entered their custom Virtual Projects name, description and clicked on Create, they will now be able to find their newly created Virtual Project listed within the Virtual Projects window.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/2022-11-09_10-43-38.png?version=1&modificationDate=1668016381229&cacheVersion=1&api=v2&width=868&height=504)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/3%20and%204%20png.png?version=1&modificationDate=1668023268081&cacheVersion=1&api=v2&width=755&height=348)

### **Creating a Virtual Project via the Add to Feature**

Creating a Virtual Project via the Add to feature is a great way for users to quickly add data from Global Projects into a new Virtual Project.  
  
The process of creating Virtual Projects via the Add to feature is described below.

1. Upon logging into the Data Manager, users will be presented with their organization's list of Global Projects that they have been granted access to.
2. Selecting the Global Project that they wish to create a Virtual Project for will display all of the Virtual Projects contained within the Global Project, related folders, and all of the data objects contained within the Global Project.  Without selecting any of the already listed Virtual Projects, users can check on the objects that they wish to include in the new virtual project.   
     
   Once users have selected their data, the number of objects selected will be displayed and the "Add to" button will be enabled. 

   If users have mistakenly highlighted an existing Virtual Project, they can navigate back to their Global project and all of its data by clicking on the name of the Global Project in the Projects directory ribbon at the top of their window.  
   ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-9_14-17-34.png?version=1&modificationDate=1668028655646&cacheVersion=1&api=v2&width=452&height=43)
3. Selecting "Add to" will bring up a new window where users can manually search for an existing Virtual Project, choose an existing Virtual Project in the list, or create a new Virtual Project.    
     
   Clicking on the

   ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-9_10-20-22.png?version=1&modificationDate=1668014423725&cacheVersion=1&api=v2&width=20&height=18)

    sign will prompt the "Add to New Virtual Project" window where users can enter a new name. To get back to the Data Manager screen, users can simply click Cancel to close the window.
4. After a name has been entered, users can simply click on "Add Objects" and a new Virtual Project with the selected data will be added to the list of Virtual Projects.
5. Once users have added their new Virtual Project, two prompts at the bottom of the page will appear noting that the Virtual Project has successfully been created and the selected objects have been added.   
     
   .

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/Global%20Project%20Empty.png?version=2&modificationDate=1668025340584&cacheVersion=1&api=v2&width=1280&height=369)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/Add%20to.png?version=1&modificationDate=1668025195371&cacheVersion=1&api=v2&width=1280&height=490)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-12-7_8-44-6.png?version=1&modificationDate=1670427848588&cacheVersion=1&api=v2&width=823&height=618)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-17_13-53-56.png?version=1&modificationDate=1668718438420&cacheVersion=1&api=v2&width=550&height=111)

---

## **Accessing Virtual Projects**

Similar to the steps for assigning user access to Global Projects, users can also set up and define certain roles and limitations to accessing Virtual Projects. 

Currently, only users with the assigned roles of DATA MANAGER and MANAGER have the ability to Create/Delete as well as Add/Remove Data from Virtual Projects.   
  
Similarly, the only assigned role that **can not access** or view Virtual Projects is the user assigned No Access.

Every other assigned role from Power Interpreter to Viewer has the ability to view and access Virtual Projects with their ability to modify and access data dependent on the role to which they are assigned. A full description of User Rights is located under [Global Projects Overview.](/Global+Projects+Overview)

## **Adding and Removing Data**

### **Adding Data**

Adding Data is a simple process whereby users can add data to a Virtual Project from the Global Project.  
  
The process below describes the steps necessary to add data to Virtual Projects from a Global Project.

1. Once users have logged into the Data Manager and selected their Global project, they will be presented with a list of their Virtual Projects, related folders and all of the data available to the Global Project. Without selecting any Virtual project from the list, users can begin to select objects to add them to one or multiple Virtual Projects by checking the box beside the objects.

   Use the "Shift key" to multiselect objects and bulk add them to your virtual project.
2. After users have checked off the objects they would like to add, simply click on "**Add**" and a window will appear with all the virtual project.
3. 1. Users can simply click select the virtual project (s) would like to add the data to by checking the box beside or click anywhere else outside of the window or click on "**Cancel**" to cancel.
4. Congratulations! You have now successfully added data into your Virtual Project!  Whether users have added data to an existing Virtual Project or created a new one with the selected data, we can now view the Virtual Project and all of its contents by selecting it from the Virtual Projects window.

   **Whether you're working in a global project or a virtual project, you can check an object's status by clicking the pencil icon in the "Virtual Project" column. This will show how many virtual projects the object has been added to out of the total created in the global project.**

   **To add the object to other virtual project (s), simply check the box next to the desired project (s) and click "Save."**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_17-4-10.png?version=1&modificationDate=1732802655466&cacheVersion=1&api=v2&width=1900&height=557)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_17-7-35.png?version=1&modificationDate=1732802860116&cacheVersion=1&api=v2&width=219&height=249)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_17-24-9.png?version=1&modificationDate=1732803854993&cacheVersion=1&api=v2&width=995&height=496)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_17-45-25.png?version=1&modificationDate=1732805131120&cacheVersion=1&api=v2&width=1912&height=742)

### **Removing Data**

Removing Data is a simple process whereby users can remove data from a Virtual Project to be added back into the Global Project.  
  
The process below describes the steps necessary to remove data from Virtual projects without fear of losing the data.

1. By selecting a Virtual Project from the Virtual Projects window, users are presented with all of the data currently contained within the Virtual Project.
2. To remove the data, users can simply check the box beside each object.
3. After selecting the data to remove, users can navigate to the top right corner of the screen to Remove from virtual project.

   1. After clicking on Remove from a virtual project, users will be prompted with a screen asking them to confirm if they wish to remove the objects from the Virtual Project.  
        
        
        
        
        
        
        
        
        
        
        
      **If yo are working in a global project, you can bulk select data and remove them from multiple virtual projects at the same time.**

      1. **Select Multiple Objects**: Check the box beside each object you want to select.
      2. **Click on "Remove"**: Once you've selected the objects, click the "Remove" button.
      3. **Choose Virtual Project(s)**: Select the virtual project(s) from which you want to remove the data.
      4. **Confirm Removal**: Click the "Remove" button again to finalize the process.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-17_14-24-59.png?version=1&modificationDate=1668720302311&cacheVersion=1&api=v2&width=1280&height=347)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-17_14-28-9.png?version=1&modificationDate=1668720491722&cacheVersion=1&api=v2&width=255&height=149)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_18-55-3.png?version=1&modificationDate=1732809309369&cacheVersion=1&api=v2&width=1026&height=399)

---

## **Removing Virtual Projects**

We strongly advise that users use extreme caution when deciding to Delete or Remove any Virtual projects. **Please ensure that all parties with access rights are no longer working in the project, or needing to access the project.**

---

The only access roles with the capability to delete and remove Virtual Projects are DATA MANAGERS and MANAGERS.

If after reviewing the above warning, a user still wishes to continue with deleting and removing a virtual project, the following process will guide users step by step on deleting Virtual Projects.

1. Select the the Virtual Project that is to be removed.
2. After selecting the Virtual Project, they will be presented with trash can symbol and a pencil. Click on the trash can to delete the Virtual Project.
3. After the Trash can has been selected, users will be prompted with a final warning window. This will ask users to confirm that they want to delete the selected Virtual Project. Users can then click on Delete to confirm removal or Cancel if they clicked Delete by mistake. 

   **Whether you're working in a global project or a virtual project, you can check an object's status by clicking the pencil icon in the "Virtual Project" column. This will show how many virtual projects the object has been added to out of the total created in the global project.**

   **To delete the object from virtual project (s), simply uncheck the box next to the desired project (s) and click "Save."**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-17_14-43-5.png?version=1&modificationDate=1668721388297&cacheVersion=1&api=v2&width=1280&height=504)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2022-11-17_14-45-45.png?version=1&modificationDate=1668721547676&cacheVersion=1&api=v2&width=255&height=149)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1578729958/image2024-11-28_17-52-7.png?version=1&modificationDate=1732805532290&cacheVersion=1&api=v2&width=1911&height=743)