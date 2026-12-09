# ROGII | Help Resources

Source: https://kb.solo.cloud/4.11+Petrel+Plugin

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [4. Data Export](/4.+Data+Export)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

4.11 Petrel Plugin

The **A-StarTMGeosteering Connector Plugin for Petrel** allows users to share data between Petrel, StarSteer, and Solo Cloud. Lateral well trajectories, well plans, logs, tops, typelogs, and geosteering interpretations (horizons, faults) are all supported.

The Plugin is available through our Rogii reps. Please feel free to contact them via [northamerica@rogii.com](mailto:northamerica@rogii.com).

Beginning with the plugin to StarSteer 2023.2, we have a connector that does not need a PAPI Secret. If you are using the latest version of StarSteer, contact your account executive for the link to download the new connector.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/image2018-5-4_12-42-40.png?version=1&modificationDate=1525448562521&cacheVersion=1&api=v2&width=578&height=446)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/2021-09-08_10-22-42.png?version=1&modificationDate=1631118221090&cacheVersion=1&api=v2)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/image2018-5-4_12-44-48.png?version=1&modificationDate=1525448690248&cacheVersion=1&api=v2&width=578&height=455)

## **Installation**

---

**PIP-Installer:**  
Launch Petrel, Go to the “File” menu and select “Options” -> “Ocean Plug-in Manager”. Click the “Install plug-in…” button and select the file “Rogii.Plugin.GeosteeringConnector.pip”. The plugin will be installed, but you must restart Petrel before you can use it.

**MSI-Installer:**  
Double click the MSI-installer to start the installation process. Follow the instructions to complete the install.

### Note:

A license is required to run the A-Star Geosteering Connector Plugin. The license must either be added to your license file, or to your license folder.  
  
Once the plugin has been installed, it will appear in the list of available features in Petrel’s license package dialog. If no favorite package has been selected, the license package dialog will be shown when Petrel is launched. When Petrel is launched, the A-Star Geosteering Connector Plugin will appear as a process in Petrel’s Processes window.

## **Using the A-Star Petrel Plug-in**

---

Data can be easily imported or exported between Petrel and your StarSteer projects. **Note:** when using StarSteer in Solo, data can only be pushed one way; from Solo to Petrel.

### Warning!

Please be aware that when pushing data from Petrel to StarSteer, your views and display settings for that StarSteer project will be reset/lost. Please read below for a method to preserve the view/display settings.

**Suggested workflow for exporting data from Petrel into StarSteer:**

To preserve your view/display settings or to bring data into a Solo project, users can create an intermediary/blank StarSteer project. Export the desired data from Petrel into an intermediary local StarSteer project. Once the data is in this intermediary StarSteer project, users can bring the data into the users active StarSteer project locally or into a Solo project using the ‘Reference Project Tool’. For more information on ‘Reference Project Tool' [click here](https://kb.solo.cloud/3.13+Reference+Project+Tool).

To see the connector in action, check out the short video below (click to expand).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/StarSteer%20Petrel%20Plugin.gif?version=1&modificationDate=1631121536283&cacheVersion=1&api=v2&width=680&height=380)

# Export Trajectories as Sticks to Solo Cloud Project

When exporting well trajectories from Petrel to Solo, Petrel converts these to Stick objects in Solo under certain conditions. This behavior is triggered when selecting “to Sticks” as the export target.

![image-20250512-163718.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/image-20250512-163718.png?version=1&modificationDate=1747067841297&cacheVersion=1&api=v2&width=740&height=457)

**Stick Export Rules:**

* **Not Exported**: Single- or two-point MD-only trajectories.
* **Two-point (with x, y, z)**:

  + 1st point → Landing Point (LP)
  + 2nd point → Total Depth (TD)
* **3+ points**:

  + Start (MD = 0) → Surface Hole Location (SHL); else SHL is blank
  + End → TD
  + LP → Point before first with inclination > 80°; if none, second-to-last point
  + Others → WayPoints

**Notes**:

* Only linear (x, y, z) trajectories can be exported as Sticks.
* Applies **only** to **Solo** projects.
* Curved paths trigger a Petrel warning.

# Duplicate Object Warning

When transferring objects between **Petrel** and **Solo/StarSteer** projects, users will now see an enhanced warning message if any of the selected objects already exist in the destination project. This update provides clearer options for handling duplicates.

**New Warning Dialog:**

**Overwrite Duplicates?**  
*The selected object(s) already exist in the project.*

**Options available:**

* **Overwrite** – Replaces the existing object with the new one.
* **Create as New** – Adds the incoming object as a new instance (e.g., with a suffix like “\_1”).
* **Skip** – Ignores the duplicate and retains the existing object.

  ![image-20250512-170140.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/426639408/image-20250512-170140.png?version=1&modificationDate=1747069302931&cacheVersion=1&api=v2&width=325&height=152)