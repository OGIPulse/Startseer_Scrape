# ROGII | Help Resources

Source: https://kb.solo.cloud/Installing+and+Troubleshooting+the+ROGII+Plotly+Package

[StarSteer /](/StarSteer) [Python Script Database](/Python+Script+Database)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Installing and Troubleshooting the ROGII Plotly Package

## Installing Plotly

StarSteer runs using Python environment Python 3.7 ( version 2024.2 and below) and Python 3.12 (version 2024.3 and above). This allows us to use the most up-to-date versions of several of the external libraries (such as plotly and numpy) which have been so invaluable in adding functionality and visualization to StarSteer. This article will go through the process of installing the updated version of the libraries necessary to make use of all of our Templates, as well as some simple first steps you can take to troubleshoot your installation in the event things aren’t working properly.

## One-Click Installer

The easiest way to install the current Python libraries is to use the one-click .exe installer here:

**Download Installer for StarSteer 2024.3 and above (Python 3.12 ):** <https://software.rogii.com/Python/StarSteerPythonLibraries312.exe>

**Download Installer for StarSteer 2024.2 and below (Python 3.7):** <https://software.rogii.com/Python/StarSteerPythonLibraries.exe>

1. Save the installer
2. Run the .exe file
3. Follow the prompts to have your libraries automatically installed

## Legacy Install Methods:

If you are unable to save and run the .exe file provided above, you can continue to follow the steps below.

The latest version of the Rogii Plotly (for StarSteer 2020.2 and above) can be found and downloaded here:

<https://software.rogii.com/Python/PythonLibrariesforStarSteer2020.2.zip>

Once you download the package, you will need to unzip the contents of the folder to a location on your computer using a program like WinZip, WinRAR or 7-Zip. If you don’t have a package for handling compressed folders, WinRAR can be found for free here:

<https://www.rarlab.com/download.htm>

**Before beginning the Installation process, please be sure to Save and close out of all open instances of StarSteer**

The easiest thing to do is to extract all the files directly on to your desktop, as shown here:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-211439.png?version=1&modificationDate=1572988491516&cacheVersion=1&api=v2)

**Step 1:** Open up the file in WinRAR and select “Extract To”

**Step 2:** Navigate to your Desktop, or other desired location in the Extraction Path pop-up

**Step 3:** Select “OK”

Once you have extracted the files from the compressed folder, go to the location where you extracted them and open up the folder named “PythonVisualizationInstallation” as shown below and double click the file called “RunMe” to perform the installation. You should see a command prompt window open up and scroll through many lines of text very quickly - if you do, that means the installation is working! Let it run to completion, at which point it will prompt you to “press any key to continue…”:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-212720.png?version=1&modificationDate=1572989244416&cacheVersion=1&api=v2&width=340&height=194)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-212805.png?version=1&modificationDate=1572989289177&cacheVersion=1&api=v2)

If you do not see this screen appear after double clicking on RunMe, or if it flashes open and closes immediately then your machine’s IT protocols are preventing it from running properly. If this happens, please skip ahead to the “Troubleshooting” section.

At this point, the installation should be complete. Please open up StarSteer and try running one of the Visualization scripts as you would have prior to upgrading. If you continue to run into issues, please see the Troubleshooting section below.

---

## Troubleshooting

If you are still having trouble running the visualization scripts, below are some steps you can take to check the status of the installation, and complete it manually if necessary.

First, open up a File Explorer window, and navigate to the following directory as shown below:

C:\Users\\*\*\*YOUR USERNAME\*\*\*\AppData\Local

Please note, that in order to see the AppData folder in your UserName directory, you may have to click on “View” at the top of the Window, and check the box labeled “Hidden Items”

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-214238.png?version=1&modificationDate=1572990163322&cacheVersion=1&api=v2&width=340&height=194)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-214419.png?version=1&modificationDate=1572990262174&cacheVersion=1&api=v2)

Within the folder called Local, you should see a Folder named “StarSteer”. If you do, open it, if you don’t then right click and create a New Folder, and re-name it “StarSteer

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-214742.png?version=1&modificationDate=1572990466460&cacheVersion=1&api=v2)

**If you were a plotly User in a previous version of StarSteer, you may see a folder titled “PythonLibraries” - this is the old installation of plotly and does not function with StarSteer 2019.4. Please select that folder, and delete it.**

Within the now empty “StarSteer” folder, simply drag and drop the folder named “PythonLibraries”, from the installation package you downloaded and unzipped in the steps above, into this directory:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-215742.png?version=1&modificationDate=1572991066443&cacheVersion=1&api=v2)

Once you have moved the PythonLibraries Folder to the StarSteer directory within C:\Users\\*\*\*YOUR USERNAME\*\*\*\AppData\Local\StarSteer, the final step is to change the name of the Folder slightly so that it is called “PythonLibraries37” as shown below:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1523515654/image-20191105-215944.png?version=1&modificationDate=1572991186965&cacheVersion=1&api=v2)

Now that you’ve manually installed all of the required plotly files to your machine, you should be good to go. Please Save and close out of any instances of StarSteer you had open, then re-open a project and try running one of the visualization scripts again.

If you continue to encounter issues, please don’t hesitate to contact our Support Team at [support@rogii.com](mailto:support@rogii.com)

Thank you!