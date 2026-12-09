# ROGII | Help Resources

Source: https://kb.solo.cloud/Solo+StarSteer+Manual

[Solo Cloud /](/Solo+Cloud) [Solo Cloud Management](/Solo+Cloud+Management)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Solo StarSteer Manual

# **Introduction**

Solo Desktop users have the ability to access the Solo Platform through StarSteer, choose a Solo project to work in (which they have access to based on the Admin Panel Setup) and can add/edit data in that project. Each Solo Desktop user will need access to a StarSteer license as StarSteer licenses are not stored on the cloud. 

Note: Best Practices for projects in Solo is to limit the object and project size to **no larger than 500 MB** for optimal performance.

Legacy versions of StarSteer (older than 2021.X and below) will no longer be supported on the Solo platform. For assistance in upgrading StarSteer to the latest version please contact our support line or [support@rogii.com](mailto:support@rogii.com)

For a quick reference to any StarSteer - Solo related topic, please check the table of contents below:

---

# **Logging into Solo**

![321baf1e-252f-4354-83b9-bd6e88dc6fd9.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/321baf1e-252f-4354-83b9-bd6e88dc6fd9.png?version=1&modificationDate=1747405660362&cacheVersion=1&api=v2&width=768&height=415)

Ignore user profile settings or open projects with another user's settings by right-clicking on any project. Opening a project under another user's profile/view may ensure better collaboration and reporting consistency across your organization.  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/Connecting%20to%20SOLO2021.2.png?version=1&modificationDate=1630604395480&cacheVersion=1&api=v2&width=300&height=104)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2024-12-5_9-25-55.png?version=1&modificationDate=1733412357427&cacheVersion=1&api=v2&width=415&height=233)

**Step 1**: Click "Data" on the top banner.

**Step 2**: Click "Solo server".

**Step 3**: Settings.  
The setting dialog box allows you to set a preference for project cache settings. Here the user can set the directory and size (20MB - 20GB) of cache. Enabling the cache allows Solo projects to load faster after opening them for the first time. Enabling this option will store the cloud projects locally in the computer cache. Upon reopening a previously opened SOLO project, the computer will check changes made on the project in the cloud against the version on the computer cache and only download differences in the projects allowing for a much faster load time. It is recommended the user set a project cache size that is supported by the computer hardware specs. Once set up, this step can be skipped.

**Step 4**:   
Server: [solo.cloud](https://solo.cloud/)  
Login/Password: User email address and password that was originally used to set up the Solo account.

**Step 5**: Connect.  
Once connected to Solo, the projects accessible to that specific user are visible. The displayed list is defined by the preferences set in the Admin Panel for the specific user. To connect to a project, simply click on the project in the list and click "Open Project" at the bottom right.

**Step 6**: Filter.  
Users can use the Filter field to quickly search their project of interest and narrow down the results.

**Step 7**: Open Project.  
Once a project has been selected, 'Open Project' will sync StarSteer to the server for the selected project.

Users can make use of the Filter field to quickly find their project of interest.

**You are now connected to the cloud. Any data that is added or edited in this project is instantly shared with any other Solo Desktop or Solo Mobile users!**

To switch Solo projects, simply click back into the "Solo server" button under "Data" tab. Next, click "Close Project" at the bottom and open up a different Solo project.

As the project loads, you can see a status of it's progress. It will tell you the percent loaded, the speed, number of objects, project size, From the cache, Elapsed time, and remaining time. If "cache enabled" is checked off, the project will not load from the cache, and the number will be zero (see below on Trouble Shooting). If you click "Show Details" you can see what the project is loading as it loads. If StarSteer is taking a long time to load an object, you can identify this under the "Show Details" section.

## Enable Lazy Loading for Solo Projects

![Lazy Loading.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/Lazy%20Loading.png?version=1&modificationDate=1765997591857&cacheVersion=1&api=v2&width=301&height=366)

Lazy Log Loading for Solo Projects reduces startup time and memory usage by downloading logs on demand, only when they are displayed in user views.

1. Log out of Solo, then in the Projects window, Click Settings.
2. Check “Enable Lazy Loading”
3. Click OK
4. Log back into Solo

# Troubleshooting

---

There can be occasions where upon launching a Solo project, users may run into these issues:

**a. The project fails to load and won't launch.**

Resolution: Try to open the project with another profile or open the project ignoring user profile. If you choose to open ignoring your user profile, please be aware that your project settings (tracks, formatting, etc) will be lost.

**b. The project loads very slowly (multiple minutes or more).**

Resolution: In Settings, make sure to 'Enable HTTP Range Requests'. This will drastically reduce the wait time for opening larger Solo projects.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2023-4-27_8-57-53.png?version=1&modificationDate=1682607475273&cacheVersion=1&api=v2&width=843&height=477)

---

# **Offline Work**

If you lose an internet connection while working in a Solo project, after several minutes an error message will pop up noting that the Solo project has lost an internet connection. If will prompt you asking if you would like to work in offline mode. If selected, a local version of the project will open. You now have the option to continue to work locally on the project, and can save any progress.   
  
![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2024-12-23_10-36-40.png?version=1&modificationDate=1734971798669&cacheVersion=1&api=v2)  
  
Once internet access is restored, you can then push any changes to the online version if desired. A message will pop up notifying you of how many changes there are between your local copy and the solo copy of the project. If changes are pushed, they will overwrite any changes that were made in the online solo cloud environment. You will also be given the option to save the project locally.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2024-12-23_10-36-55.png?version=1&modificationDate=1734971813844&cacheVersion=1&api=v2&width=499&height=173)

# **Migrating local projects to Solo**

When you are setting up your Solo Platform for the first time or adding data to a newly created project is it often a requirement to migrate an entire project that is stored locally (or on a shared drive) to Solo . This is best done using the "Reference Project" tool under the "File" menu.

1. Connect to the Solo project as outlined above.
2. Follow the procedure outlined in the [Reference Project Tool Import](/3.13+Reference+Project+Tool) page.

Note: Best Practices for projects in Solo is to limit the object and project size to **no larger than 500 MB** for optimal performance.

---

# **Set Starred:**

While geosteering it's common practice for geosteerers to work with multiple different interpretations, well plans, and target lines. While making an interpretation private (see below), or organizing into folders can both be viable options for helping to clarify what's what, the team at Rogii has developed Starred objects in order to easily highlight and portray the current or final version of the above-mentioned objects.   
  
Starred Objects allow users to quickly and easily clarify the current or working Interpretation, Well plan, and Target line. Starred objects can be easily set by simply  
right-clicking on either an Interpretation, Well plan, or Target line from the object tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2020-12-9_9-41-0.png?version=1&modificationDate=1607532061530&cacheVersion=1&api=v2&width=238&height=298)

# **Private StarSteer Interpretations:**

While geosteering it may also be necessary or wanted to hide certain interpretations of a specific well to be hidden from other users in Solo (both connected from StarSteer or WebViewer).  This can be done through the interpretation objects context menu (see image). If the Solo Desktop user hides an interpretation it will appear with a "lock icon" next to it in both the StarSteer Solo project as well as in the WebViewer if the same user is logged in there. If another user logs into the project or the well in the WebViewer the interpretation will not show up in the object tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2020-12-9_9-36-41.png?version=1&modificationDate=1607531802958&cacheVersion=1&api=v2&width=238&height=298)

# **Created/Modifed Date:**

When working in Solo, StarSteer now tracks who created different objects, and who last modified these objects. This information is found under the Format ribbon for this object. For example, if you click on a well in the object tree, and go to the Well Format tab, there is a details section, which will tell you who created, and last edited the object. 

# **Owners:**

When working in a solo project, managers can now set owners for interpretations and topsets. An owner can then lock/unlock these objects to prevent them from being edited or altered. Once an object is locked, only the owner of that object can unlock it.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2024-12-23_10-36-0.png?version=1&modificationDate=1734971759314&cacheVersion=1&api=v2&width=282&height=142)

![image-20250516-142415.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image-20250516-142415.png?version=1&modificationDate=1747405457720&cacheVersion=1&api=v2&width=176&height=95)![image-20250516-142507.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image-20250516-142507.png?version=1&modificationDate=1747405509975&cacheVersion=1&api=v2&width=458&height=225)

---

# **Removing Data From Virtual Projects**

We at Rogii **always strongly recommend using the Solo Data Manager** to manage, edit and move an organization's data. However, we also recognize that this may not always be an option. 

For situations where using the Data Manager may not be an option, we have added a warning window that will prompt users to choose an option before proceeding with their removal of data from the Virtual project.   
  
**Permanently Delete from Global**: Users should **Exercise Extreme Caution** before choosing this option as it will permanently remove the selected data from both the Virtual project and its parent Global project.

**Remove from Virtual**: This option will delete the selected data from the current Virtual project while maintaining the data within the parent Global project.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1019314221/image2020-12-9_14-47-19.png?version=1&modificationDate=1607550441314&cacheVersion=1&api=v2&width=462&height=187)

---

# **Download Project Revision (Rollback)**

Sometimes users make mistakes. We all do! If you've made a grave error in your project (oops! I overwrote my interpretation!), have no fear! Users can access the Solo Activity Log and restore their Solo Project to a time of their liking. Follow the steps on the [**Activity Log**](/Activity+Log#DownloadPreviousRevision(ProjectRollback)) page for more information.