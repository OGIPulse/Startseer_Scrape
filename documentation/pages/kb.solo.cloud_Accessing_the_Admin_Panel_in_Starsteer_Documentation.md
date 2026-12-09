# ROGII | Help Resources

Source: https://kb.solo.cloud/Accessing+the+Admin+Panel+in+Starsteer+Documentation

[Solo Cloud /](/Solo+Cloud) [Solo Cloud Management](/Solo+Cloud+Management)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Accessing the Admin Panel in Starsteer Documentation

# **Introduction**

The admin panel can be accessed by users that have user rights set to "Administrator" (see below for more information). The admin panel is usually accessed only by users that manage the entire SOLO Platform cloud environment. The admin panel performs the following main functions:

1. [Admin Panel Setup | Accessing the Admin Panel](https://kb.solo.cloud/Getting+in+to+Admin+Panel)
2. [Creates and manages individual StarSteer projects on SOLO Platform](https://kb.solo.cloud/Projects.)
3. [Sets up Public API access](https://kb.solo.cloud/Authentication+Setup)
4. [Manages security protocols for the entire organization](https://kb.solo.cloud/Solo+Access+Rights+Overview.)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2023-11-1_10-44-3.png?version=1&modificationDate=1698857045551&cacheVersion=1&api=v2&width=238&height=89)

---

# **Accessing the Admin Panel**

**1. Setting up the first user**

The initial setup of SOLO requires the organization hosting the SOLO Platform to nominate a single user as the first Admin Panel "Administrator". Additional administrators can be added by this user to grant multiple people access to the Admin Panel. Once the user's information (name, e-mail) has been submitted to ROGII, that user will receive an email from [noreply@rogii.com](mailto:noreply@togii.com) to complete the setup by setting a password (see image on right). Once the user completes the registration, he/she will be able to log into the Admin Panel

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/UserRegistration.png?version=1&modificationDate=1543342412283&cacheVersion=1&api=v2&width=272&height=226)

**2. Logging into the Admin Panel**

The Admin Panel can be accessed at: <https://admin.rogii.com>

The user from above can use his/her credentials to log in.

Only users with Administrator role can access the Admin Panel!

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2023-11-1_10-45-7.png?version=1&modificationDate=1698857109456&cacheVersion=1&api=v2&width=238&height=245)

---

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/Unedited%20with%20text-long%20video-V2-high%20res.mp4)

The Data Manager can be accessed at [dtm.rogii.com](http://dtm.rogii.com)

# **Setting up SOLO Projects**

**2. Managing Project Rights:**

Below is a list of the different Project Roles and what access each role grants:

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

**3. Global vs Virtual Projects roles:**

Project roles can also be assigned or edited after a Global or Virtual project has been created.

**Step 1**: Click on any Project and a new window will appear.

**Step 2**: Once inside the project-specific settings you can change the "Project Role" of each individual SOLO user or of any User Group. Any groups that were assigned a role when creating the project will appear on the right side. The user that created the project will be assigned a Manager role by default.

To assign a project role to an individual users or a user group simply use the drop down menu under Project role on the left

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2024-8-13_10-55-36.png?version=1&modificationDate=1723568137373&cacheVersion=1&api=v2&width=680&height=287)

If you need to edit or remove or remove access to any user or user group you can modify their Project Role using the drop down menu on the right. To fully remove access to any user or group, set the project role to No access.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2024-8-13_10-58-20.png?version=1&modificationDate=1723568301366&cacheVersion=1&api=v2&width=680&height=291)

When assigning roles to a Solo project, there are 2 types of roles that can be assigned, Global Projects role, and Virtual Projects role. Each has its own unique characteristics for managing projects within Solo. A more detailed description of each is found below.   
  
**Global Projects Role:** This role is for managing access to [Global projects](/Global+Projects+Overview). Once a project has been added through the Solo Admin panel it is automatically designated as a Global project. To assign users access to Global projects click on the Global projects tab next to the Users tab in the Admin panel, select the project and user, and assign rights as needed.

Assigning a role for a Global project will grant that user or group access to that project. If a user has not been assigned a role for a Global project, they will not have access to it.

**Virtual Projects Role:** This role is for managing access to [Virtual projects](/Virtual+Projects+Overview). Once a Virtual Project has been created ( more information on managing [Global](/Global+Projects+Overview) and [Virtual](/Virtual+Projects+Overview) projects can be found within the [Data Manager](/Data+Manager+Manual)) users can manage the Virtual projects access rights with the Admin panel by finding the parent Global project under the Global Projects tab, selecting the Global Project, then selecting the Virtual project under the Virtual projects tab and assigning user rights as needed. 

Assigning a role for a Virtual project will override any role that a user has been assigned for the Global Project. If a user has not been assigned a role for a Virtual Project, they will automatically take the assigned Global Project role. If no Global Project role has been assigned the user will not have access to it.

**Creating and Editing User groups in Admin Panel**

**Step 1**: Select Add Group and top of page under User Groups tab

**Step 2**: Fill in information for Name, Tag, and Description

**Step 3**: Select users from Users list to add into group. Users can be added to multiple groups.

You can also edit and delete any User Groups under this tab

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2024-8-13_11-21-32.png?version=1&modificationDate=1723569693250&cacheVersion=1&api=v2&width=1280&height=124)

If you need to add users to a group or remove them you can do so using the Edit option. On the right of the Edit User Group you can select which users you need to remove or select Remove all if necessary.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2024-8-13_11-15-52.png?version=1&modificationDate=1723569353416&cacheVersion=1&api=v2&width=1280&height=583)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2024-8-13_11-20-28.png?version=1&modificationDate=1723569628653&cacheVersion=1&api=v2&width=380&height=242)

---

# **Setting up Public API Access (OAuth2)**

SOLO Platform can be accessed through public API (Application Programming Interface). This will allow you to pull data off of the SOLO database using API code. To set up API, click the "Generate Secret". For more help, please contact [support@rogii.com.](mailto:support@rogii.com.)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2023-11-1_11-21-17.png?version=1&modificationDate=1698859279578&cacheVersion=1&api=v2&width=680&height=246)

---

# **Two Factor Authentication**

To increase user login security, SOLO Platform offers 2 different Two Factor Authentication (TFA) methods: Google Authenticator and SMS. The admin can set either TFA as a global setting. Every user in the organization will be required to use TFA. If the admin decides to change the TFA method, all users will have to reauthenticate their devices.

Once TFA is enabled and a specific user cannot access their authentication, it can be reset for specific users under the "User" tab in the Admin Panel.  This is accomplished by finding the user, click "off" the keys and reset the 2 factor authentication for that user.  The next time the user tries to access a web base Rogii product, they will be prompted for their new number to setup 2FA.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/image2023-11-1_11-22-15.png?version=1&modificationDate=1698859337625&cacheVersion=1&api=v2&width=1280&height=341)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/990248982/TFA.png?version=1&modificationDate=1550856008322&cacheVersion=1&api=v2&width=578&height=203)