# ROGII | Help Resources

Source: https://kb.solo.cloud/Solo+Service

[Solo Feed /](/Solo+Feed) [Project Exchange](/Project+Exchange)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Solo Service

Solo Service is a small Windows app that connects Solo to systems inside your company network: a local SQL database (MS SQL Server, PostgreSQL or Snowflake) or a Petrel Studio repository. Install it on a computer that can reach both the internet and that system. For a database Solo can reach over the internet, use Cloud Databases instead. No app is needed

## Solo Service

Solo Service replaces the older Solo Connect app. If you used Solo Connect, see **Moving from Solo Connect** below.

1. **Download and install**

* Download the latest Solo Service: <https://software.rogii.com/soloservice/SoloService.zip>
* Unzip it, run the installer, and follow the steps on screen.

2. **Sign in to Solo**

* Open Solo Service.
* Go to the **Solo** connection tab and click **Solo Sign In**. A browser window opens.
* Sign in with your Solo account. The Solo connection turns green.

3. **Add a database connection**

* The output tab shows connection list, open the database you want: **MS SQL Server**, **PostgreSQL** or **Snowflake**.

![image-20261130-010705.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20261130-010705.png?version=1&modificationDate=1796000828544&cacheVersion=1&api=v2&width=625&height=417)

* Enter the database name, host address, port (MS SQL Server's default is 1433) and schema.

![image-20261130-011017.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20261130-011017.png?version=1&modificationDate=1796001018830&cacheVersion=1&api=v2&width=623&height=410)

* Enter the database login and password, or select **Use Windows credentials**.
* Save. A green status means the connection works.

4. **Add a Petrel Studio connection**

* In the connection list, choose **Exchange**.
* Enter a connection name, the Petrel Studio **Host** and **Port**, and a **Login** and **Password**. Or select **Use Windows Account Credentials**.
* Click **Save**. The connection is saved only if it validates. A green status means it works.

![image-20261130-011201.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20261130-011201.png?version=1&modificationDate=1796001123539&cacheVersion=1&api=v2&width=634&height=422)

You can add up to 10 Petrel Studio connections to one Solo Service.

5. **Use it in Solo Feed**

* Go to feed.solo.cloud, open your project, and open **Project Exchange**.
* Click **+ Connect to Database** and choose the database type or **Petrel Studio**.
* Your computer appears in the list as a server. Click it to create your first process. See Processes and Schedules.

Your Solo Service connection settings can only be changed in the app on that computer. In Solo Feed you can still rename the output.

If using windows credentials gto to Windows Services, Find SoloService, right click and click on properties. Under log on tab, click on This account and provide windows log on credentials.

**NOTE:**

When connecting to MSSQL, make sure these Environment Variables are set on your machine.

1. Variable name: SC2\_MSSQL\_TRUST\_CERT  
   Variable value: true
2. Variable name: SCS\_DEBUG  
   Variable value: true

Solo Service will have to be restarted after this on the system services window.

![App_Screen_04.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/App_Screen_04.png?version=1&modificationDate=1760623031578&cacheVersion=1&api=v2&width=559&height=492)![App_Screen_05.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/App_Screen_05.png?version=1&modificationDate=1760623031592&cacheVersion=1&api=v2&width=308&height=355)![image-20250918-211135.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250918-211135.png?version=1&modificationDate=1760623031606&cacheVersion=1&api=v2&width=290&height=559)![image-20250918-211334.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250918-211334.png?version=1&modificationDate=1760623031621&cacheVersion=1&api=v2&width=559&height=425)![image-20250918-211357.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250918-211357.png?version=1&modificationDate=1760623031635&cacheVersion=1&api=v2&width=559&height=270)![image-20250918-211404.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250918-211404.png?version=1&modificationDate=1760623031649&cacheVersion=1&api=v2&width=559&height=410)

## Transfer profiles from Solo Connect to Feed Output

This is a guide for the transfer process of profiles from Solo Connect to Feed Output.

### Migration Process

1. Migration Steps:

   1. Download the migration script to the Desktop where Solo Connect is currently installed.

      1. <https://rogii.sharefile.com/public/share/web-saeaa88edabeb49fbaa5554f3e7c0207d>
   2. Right-click the script on your Desktop and choose Copy as path (or you could manually navigate to the script location)
   3. Open Windows Terminal as Administrator. In the Terminal window, paste the full path you copied in step 2 or navigate to the directory ( ex. cd downloads as per example photo)
   4. Wait for the export to complete: The script will copy the profiles from the Solo Connect currently installed and create a .json export file.
   5. The JSON file will be saved to your Desktop (or the same folder where you saved the script).
   6. Send us the export JSON file as well as the email of the Solo Connect user
   7. We’ll migrate the profiles to Solo Feed Output.

![image-20250829-151614.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250829-151614.png?version=1&modificationDate=1762242143357&cacheVersion=1&api=v2&width=1065&height=599)![image-20250829-152246.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250829-152246.png?version=1&modificationDate=1762242143386&cacheVersion=1&api=v2&width=1071&height=608)![image-20250829-152346.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250829-152346.png?version=1&modificationDate=1762242143403&cacheVersion=1&api=v2&width=970&height=916)![image-20250829-153001.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250829-153001.png?version=1&modificationDate=1762242143420&cacheVersion=1&api=v2&width=1071&height=602)![image-20250829-153019.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5423431688/image-20250829-153019.png?version=1&modificationDate=1762242143438&cacheVersion=1&api=v2&width=704&height=112)