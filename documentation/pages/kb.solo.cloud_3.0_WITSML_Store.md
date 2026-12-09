# ROGII | Help Resources

Source: https://kb.solo.cloud/3.0+WITSML+Store

[Solo Box and WITSML Server](/Solo+Box+and+WITSML+Server)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

3.0 WITSML Store

## **Overview**

The WITSML store serves as a data viewer. In the WITSML store, users can find a list of all the wells, wellbores and the corresponding data objects available for an account. The WITSML store allows users to create, edit, and delete WITSML objects like wells, wellbores, logs, mudlogs and trajectory. Email parsing for logs and trajectories can also be configured through the store. The WITSML store consists of three (3) floating windows; **The Object Tree**, **Object Properties**, and **Statistics**. These windows are ‘floating’ in the sense that they can be rearranged and moved around according to users' preference. These windows can be rearranged by dragging the different headers.   
  
Overall, the WITSML store allows users to view the data that was streamed to a well either for data acquisition or for QA/QC purposes. This is beneficial to the data consumers (geosteerers, geo-techs, drilling engineers, data engineers, data scientists, etc.)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3659726957/image-20220511-204857.png?version=1&modificationDate=1652302138370&cacheVersion=1&api=v2)

---

## **Accessing the WITSML Store**

To access the WITSML store, enter the address **witsml.solo.cloud** into your browser. This will direct you to a page where you'll be asked to enter your login and password. The user name and password are usually sent to you after signing up for the service.

---

# **Object Tree**

## Creating a Well/Wellbore

Creating a well and a wellbore is the first step to getting your data stream. Other WITSML objects (Logs, Mudlogs, Email Imports and Trajectory) can be created after the well and wellbore has been created.

## Importing Logs and Trajectories from Email

Logs and trajectories can be imported into your WITSML store from emails. The Log data is usually sent as a .las file, while the Trajectory data is sent either as a .csv, .xls and .xlsx files.

---

## **Object Properties**

If you click on any of the objects (well, wellbore, logs, log curves, mudlogs, and trajectory) displayed in the object tree column, it will show its properties in the **object properties** column.

---

## **Statistics**

The **Statistics** window displays how up-to-date the log curves are by showing the **Last Values** and **End Indexes**. The WITSML store web page requests data every 5 seconds from the WITSML server and if the data is updated, it will be reflected in the table. To see statistics of a log curve, drag and drop it from the **Object** **Tree** to the **Statistics** window. This should display the;