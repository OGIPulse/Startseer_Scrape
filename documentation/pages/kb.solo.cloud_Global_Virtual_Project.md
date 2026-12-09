# ROGII | Help Resources

Source: https://kb.solo.cloud/Global+Virtual+Project

[Data Manager](/Data+Manager)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Global & Virtual Project

## **What is a Global Project?**

Global Projects brings users full database management capabilities, including data filtering and sorting options. These Global Projects, an be broken down into [Virtual Projects](/Virtual+Projects+Overview) to work with a smaller subset of the global project data.

---

## **How to create a Global Project**

Global Projects are set up following the exact same workflow as setting up projects through the Solo Cloud Admin Panel. A detailed explanation of how to create projects in Solo Cloud can be [found here](/Accessing+the+Admin+Panel+in+Starsteer+Documentation#SettingupSOLOProjects).

Global Projects are created in the Admin Panel by and Administrator of the organization.

---

## **Who can set up Global Projects?**

Global Projects can be created by an Administrator in the Admin Panel.

Remember, MANAGER, GEOTECH, POWER INTERPRETER, INTERPRETER, VIEWER roles can access the Data Manager. Some users may be "view only" and will not be able to create Virtual Projects or move data into or out of them.

Various roles and their rights:

1. **NO\_ACCESS:** The user is not accounted for in the "User Limit". Users are prevented from seeing, modifying or deleting projects. This user will only have access to the Knowledge Base.
2. **VIEWER:**Read-only access via the [mobile app](/StarLite) or the [Web Viewer](/StarLite+Web). Often used by stakeholders not directly involved in the act of geosteering.
3. **POWER\_INTERPRETER:** Full capabilities, including the ability to load, copy, edit and create all objects within StarSteer. Can not create or delete projects or users. Often used by those involved with building projects as well as planning and geosteering wells
4. **GEOTECH:**The ability to load data into existing projects, including wells, logs and existing interpretations. No ability to interpret. Often used by those involved in the building of projects and planning of wells but not directly involved in the act of geosteering.
5. **INTERPRETER:** The ability to load logs and interpret wells. No ability to create new wells or copy existing ones. Often used by dedicated geosteerers
6. **MANAGER:** Full capabilities, including the ability to load, copy, edit and create all objects within StarSteer. Has the ability to create or delete projects and users. Often used by those involved with project creation and administration as well as well planning and interpretation.

The table below gives an overview of the above roles and their ability to access, create, and modify data within the Data Manager.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1567392944/Data%20Manager%20Access%20Rights.png?version=1&modificationDate=1638827216258&cacheVersion=1&api=v2&width=1080&height=200)

---

## **What can Global Projects be used for?**

A company may set up as many or as few Global Projects as they see fit. Ideas for Global Projects include:

**All Company Data:**

One large project containing all of the company's data.

**Acreage Specific:**

Smaller-scale Global Projects, with data from one specific area.

**Formation Specific:**

Small-scale Global Projects, with data from one specific formation.

## **What is a Virtual Project?**

Virtual projects are comprised of a user-defined subset of data found in a Global Project. Virtual projects have their own user rights access roles as defined in the SOLO Admin Panel so can be easily managed for specific users. The subset of data that is worked on in a Virtual project is dynamically tied to the Global Project so any changes made are updated across the database. Any data that is added to a Virtual Project is also added to the corresponding Global Project.

---

## **Who can set up Virtual Projects?**

Virtual Projects can be created by MANAGER, GEOTECH, and POWER INTERPRETER roles in the corresponding Global Project.

Remember, MANAGER, DATA MANAGER, GEOTECH, INTERPRETER, VIEWER roles can access the Data Manager. Some users may be "view only" and will not be able to create Virtual Projects or move data into or out of them.

An overview of the different roles and their access rights can be found below.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1636696445/image2021-7-27_15-42-37.png?version=1&modificationDate=1627422158287&cacheVersion=1&api=v2&width=1010&height=171)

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