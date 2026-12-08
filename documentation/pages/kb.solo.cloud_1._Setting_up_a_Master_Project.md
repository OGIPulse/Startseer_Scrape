# ROGII | Help Resources

Source: https://kb.solo.cloud/1.+Setting+up+a+Master+Project

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Pre-Drill Articles](/Pre-Drill+Articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

1. Setting up a Master Project

Old Article!

 

Most of what is discussed below has been solved by the **[SOLO Platform](/Solo+Cloud)** which was developed to handle large collaborative environments. Please contact [starsteer@rogii.com](mailto:starsteer@rogii.com) for more information!

**Introduction:**

Depending on the size of your acreage, wells, and overall size of geosteering related data it may be beneficial to set up a Master Project for the company. The idea of the Master Project is a central space that holds all relevant geosteering data in one place. It is not a project that is meant to be actively worked in but a project from which individual smaller projects can be spun off of. Normally, this project will sit on a shared drive within the company where everyone can access it. It is normally maintained by a single person within the organization. The benefit here is that there is no duplication of loading data into StarSteer. For example, if User A used a set of typewells in the past, User B can now simply copy those typewells from the Master Project into their local project to work on.  The Reference Project tool allows for quick importing and exporting of all objects (wells, logs, interpretations, grids, and polygons) from one StarSteer project to another.  Using this, a user can quickly pull only the information needed for their well or well pad, plan and steer their well(s), and send their interpretations back into the master project with only a few button clicks.

**Creating a Master Project:**

The first state of a master project is no different than a regular StarSteer project.  Load all of the data you intend to include in your entire project.

It will make things easier later if you make sure there is an established and consistent method for naming tops and horizons.  You'll also want to verify well location and KB elevation information as you'll be exporting these data to your smaller sub-projects later.

**Creating a smaller, sub-project ([Reference Project Tool](/3.13+Reference+Project+Tool)):**

Using the [Reference Project tool](/3.13+Reference+Project+Tool), a user can quickly load any StarSteer supported object or data type from a larger "master project" into a new "working" sub-project.  You will have access to the entire object tree from the master project from which you can import anything you need.  This process can be repeated later on as many times as is required.

**Updating Master Project ([Reference Project Tool](/3.13+Reference+Project+Tool)):**

Updating the master project with the interpretations of your sub-project is effectively the same process in reverse.  As before, this allows you import anything from the sub-project's object tree back into the master project, or another sub-project.  Also as before, this process can be repeated as often as is required.

It's recommended that only designated keepers of the Master Project import data from sub-projects.

**Updating Master Project (.sswell and .ssinterp):**

Another method of moving data from one project to another is via the ***.sswell*** and ***.ssinterp*** file formats.  These are useful in the event that the user is not connected to the data for both wells and doesn't want to export their entire project.

***.sswell***  This export file contains all the information from every object related to the selected well as well as its linked typewell.

1. Right-click on the well of interest.
2. Select "export".
3. Type the name you wish to save the file under and click "save".
4. This file can now be imported into another StarSteer project by right-clicking "Wells" at the top on the object tree and selecting "Import...Well (sswell)".

***.ssinterp***  This export file is similar to ***.sswell***, but only contains information related to a given interpretation instead of the whole well.  This may be useful for evaluating alternate interpretations from the same well in cases where the two machines are not connected to the same network.

1. Right-click on the interpretation of interest.
2. Select "export".
3. Type the name you wish to save the file under and click "save".
4. This file can now be imported into another StarSteer project by right-clicking the appropriate well in the object tree and selecting "Import...Interpretation (ssinterp)".

For .ssinterp files, you must make sure the well from which the file was exported is the same on both machines.  You'll probably also want to make sure the related tops in the typewell are named the same as well.  Also, the [typewell shift](/5.1+Typewell+Referencing) does not transfer to the new machine.