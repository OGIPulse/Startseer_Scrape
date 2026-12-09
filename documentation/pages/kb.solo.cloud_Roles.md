# ROGII | Help Resources

Source: https://kb.solo.cloud/Roles

[Admin Panel](/Admin+Panel)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Roles

In this article:

## **Managing Project Rights:**

Below is a list of the different Project Roles and what access each role grants.

[Please click here for more detailed information on roles and permissions for each ROGII product](https://kb.solo.cloud/Solo+Roles+and+Permissions)

1. **NO\_ACCESS:**The user doesn't have access to SOLO through either SOLO Desktop or SOLO Mobile. The user is not accounted for in the "User Limit".  
   **Data Manager:** Role does not have any access to the Data Manager. Nor does it have the ability to access or view Global or Virtual projects
2. **VIEWER:**The user can access SOLO as a SOLO Mobile user through either the [mobile app](/StarLite) or the [Web Viewer](/StarLite+Web)  
   **Data Manager:** Role has the ability to access the Data Manager. No ability to change/edit/modify Virtual or Global Projects.
3. **POWER\_INTERPRETER:**Currently a full right user for the project that he/she has access to. Will be changed in the future.  
   **Data Manager:** Role has full access rights to both Global and Virtual Projects within the Data Manager. The only exception being they cannot add Global Projects.
4. **GEOTECH:**Currently a full right user for the project that he/she has access to. Will be changed in the future.  
   **Data Manager:**Role has full access rights to both Global and Virtual Projects within the Data Manager. The only exception being they cannot add Global Projects.
5. **INTERPRETER:**Currently a full right user for the project that he/she has access to. Will be changed in the future.  
   **Data Manager:** Role has the ability to view the Data Manager. No ability to change/edit/modify Virtual or Global Projects.
6. **MANAGER:** Ability to access the Admin Panel. Currently a full right user for the project that he/she has access to. Will be changed in the future.  
   **Data Manager:** Role has full access rights within the Data Manager. Ability to add/remove data, create and delete Global projects as well as the ability to create, add/remove data and delete Virtual Projects.

## **Global vs Virtual Projects roles:**

Project roles can also be assigned or edited after a Global or Virtual project has been created.

**Step 1**: Click on any Project and a new window will appear.

**Step 2**: Once inside the project-specific settings you can change the "Project Role" of each individual SOLO user or of any User Group. Any groups that were assigned a role when creating the project will appear on the right side. The user that created the project will be assigned a Manager role by default.

To assign a project role to an individual users or a user group simply use the drop down menu under Project role on the left

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5531992178/image2024-8-13_10-55-36.png?version=1&modificationDate=1762864766750&cacheVersion=1&api=v2&width=680&height=287)

If you need to edit or remove or remove access to any user or user group you can modify their Project Role using the drop down menu on the right. To fully remove access to any user or group, set the project role to No access.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5531992178/image2024-8-13_10-58-20.png?version=1&modificationDate=1762864766777&cacheVersion=1&api=v2&width=680&height=291)

When assigning roles to a Solo project, there are 3 types of roles that can be assigned, Global Projects, Virtual Projects and Private Projects roles. Each has its own unique characteristics for managing projects within Solo. A more detailed description of each is found below.

### **Global Projects Role**

This role is for managing access to [Global projects](/Global+Projects+Overview). Once a project has been added through the Solo Admin panel it is automatically designated as a Global project. To assign users access to Global projects click on the Global projects tab next to the Users tab in the Admin panel, select the project and user, and assign rights as needed.

Assigning a role for a Global project will grant that user or group access to that project. If a user has not been assigned a role for a Global project, they will not have access to it.

### **Virtual Projects Role**

This role is for managing access to [Virtual projects](/Virtual+Projects+Overview). Once a Virtual Project has been created ( more information on managing [Global](/Global+Projects+Overview) and [Virtual](/Virtual+Projects+Overview) projects can be found within the [Data Manager](/Data+Manager+Manual)) users can manage the Virtual projects access rights with the Admin panel by finding the parent Global project under the Global Projects tab, selecting the Global Project, then selecting the Virtual project under the Virtual projects tab and assigning user rights as needed.

Assigning a role for a Virtual project will override any role that a user has been assigned for the Global Project. If a user has not been assigned a role for a Virtual Project, they will automatically take the assigned Global Project role. If no Global Project role has been assigned the user will not have access to it.

### **Personal Projects Type**

This type of project allows users to create and manage private workspaces within the SOLO environment. By default, a Personal project is accessible only to its creator, who is automatically assigned the **Manager** role, while all other users are set to **No Access**.

Users can create Personal projects directly through the web interfaces (such as DTM or Drillspot) or by saving existing local projects to SOLO via Starsteer. It is possible to share them with the team by converting them into **Global projects**, making them visible to colleagues and subject to standard Global access controls.