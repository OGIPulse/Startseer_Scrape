# ROGII | Help Resources

Source: https://kb.solo.cloud/4.0+Solo+Box+Installer

[Solo Box and WITSML Server](/Solo+Box+and+WITSML+Server)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

4.0 Solo Box Installer

# Solo Box Desktop Installation Procedure

System requirements:  
Minimum 2 GHz processor, 4 GB of RAM, and 500 GB of hard disk  
OS: Windows 11 and later

## **Database installation**

1. Install PostgreSQL <https://www.postgresql.org/download/windows/> (Install also comes with PgAdmin). Create the password for administration panel, for example, "12345". (during the PostgresSql installation)
2. Run PgAdmin
3. Go to “Object Explorer”, open the tab “Servers” -> Postgres SQL 13, right mouse button click on “Login/Group Roles”, choose from the context menu “Create” > “LoginGroup Role”

   ![image-20240819-122125.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5732237314/image-20240819-122125.png?version=1&modificationDate=1768513903387&cacheVersion=1&api=v2&width=736&height=573)
4. In the opened window type to the field “Name” - wits-prototype (This value is not yet configured for the Connection database in the installer; further there will be arbitrary user data)
5. Go to the tab “Definition”, type to the field “Password” - WQAunLnUaTFRTs6Q (This value is not yet configured for the Connection database in the installer; further there will be arbitrary user data)
6. Go to the tab “Privileges” and activate all switches (check-boxes)
7. Left click on “Save” button
8. Right click mouse button on section “Databases”, in the opened context menu choose “Create” -> “Database”

   ![image-20240819-122227.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5732237314/image-20240819-122227.png?version=1&modificationDate=1768513903406&cacheVersion=1&api=v2&width=668&height=330)
9. In the opened menu type to the field “Database” - wits-prototype (This value is not yet configured for the Connection database in the installer; further there will be arbitrary user data)
10. Choose as an “owner” your user “wits-prototype”, which was created earlier, then click on “Save”.

    ![image-20240819-122348.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5732237314/image-20240819-122348.png?version=1&modificationDate=1768513903436&cacheVersion=1&api=v2&width=662&height=343)

## **Installation of Solo Box Windows service**

1. Run installer   
   <https://software.rogii.com/solobox/SoloBox-26.2.0.429-x64.msi>
2. Click on “Next” button -> Activate the license agreement acceptance checkbox ->Click on “Next” button -> Select Solo Box installation path -> Click on “Next” button -> Click on “Install” button -> Click on “Finish” button
3. Launch “Solo Box” via a shortcut on your desktop or via a shortcut in the start menu

## **Uninstallation of Solo Box Windows service**

1. Open “Control panel” on your computer.

   ![image-20240912-084343.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5732237314/image-20240912-084343.png?version=1&modificationDate=1768513903467&cacheVersion=1&api=v2&width=736&height=690)
2. Click on “Uninstall a program”.

   ![image-20240912-084442.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5732237314/image-20240912-084442.png?version=1&modificationDate=1768513903481&cacheVersion=1&api=v2&width=736&height=385)

3. Choose the “Solo Box” from opened list, then uninstall it.