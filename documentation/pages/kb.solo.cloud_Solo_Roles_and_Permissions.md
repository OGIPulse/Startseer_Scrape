# ROGII | Help Resources

Source: https://kb.solo.cloud/Solo+Roles+and+Permissions

This page explains the standard Solo roles, what each role can do with your data, and how these abilities appear in different ROGII products (Data Manager, StarLite, StarSteer, DrillSpot, Feed, Solo Alerts, Admin Panel). Review this page to decide which roles to give to your users, then use the Admin panel set their respective roles.

These roles are set in the Admin Panel. [Please click here for instructions.](https://kb.solo.cloud/Roles)

**On this Page**

1. How roles work in Solo
2. Solo roles at a glance  
   2.1 Role definitions
3. What each role can do with data  
   3.1 Data operations by role
4. Permissions by role and by product  
   4.1 Projects and objects: global view  
   4.1.1 Project permissions by role  
   4.1.2 Object permissions by role
5. Data Manager (DTM)  
   5.1 DTM capabilities by role
6. StarLite  
   6.1 StarLite capabilities by role
7. StarSteer  
   7.1 StarSteer capabilities by role
8. DrillSpot and Feed  
   8.1 DrillSpot and Feed capabilities by role
9. Solo Alerts  
   9.1 Solo Alerts capabilities by role
10. TLog

10.1 TLog capabilities by role

11. Admin Panel
12. Choosing the right role

---

## 1. How roles work in Solo

Solo uses **project roles** to control access.

* Every user gets a **role per project** (`ProjectRole`).
* The role on a project controls what the user can **see** and **do** with:

  + Projects (global and virtual)
  + Wells and other “parent” objects
  + Interpretations, tops and other “child” objects
  + Folders and dashboards
* A user may have **different roles on different projects**. Their abilities are always checked against the role of the project they are using.

---

## 2. Solo roles at a glance

### 2.1 Role definitions

| Role | What this role is for | Typical users |
| --- | --- | --- |
| **MANAGER** | Full control of data and projects. Can create, edit and delete all objects, manage users and projects, and use Admin Panel. | Geology / geosteering managers, team leads, Solo administrators |
| **POWER INTERPRETER** | Advanced project work and geosteering with full editing rights on data, but **no** global project or user administration. | Senior geosteering geologists, lead interpreters |
| **INTERPRETER** | Day‑to‑day interpretation and geosteering. Can read, create and edit objects but **cannot delete parent objects** or projects. | Geosteering specialists, staff interpreters |
| **GEOTECH** | Populating and maintaining data in existing projects. Can create objects but has very limited ability to modify or delete them. | Geotechnicians, data loaders, planners who do not steer wells |
| **VIEWER** | Read‑only access to project data through Solo products. | Managers, engineers, operations staff who only need to review data |
| **NO ACCESS** | No access to project data at all. | Used to explicitly block access to a project, for example for contractors or external service companies |

---

## 3. What each role can do with data

This table summarizes what each role can do with project data in general (across Solo products). “Parent objects” means wells, grids, polygons, typewells and similar top‑level items. “Child objects” are objects under them such as interpretations, tops, horizons, well plans and so on.

### 3.1 Data operations by role

| **Data operation** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Read data | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create objects (parent and child) | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Change objects (parent and child) | ✓ | ✓ | ✓ | ✗ *(see note below)* | ✗ | ✗ |
| Delete child objects | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete parent objects (wells etc.) | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |

**Important exception for GEOTECH**  
For **Zones** and **Stages** objects and their attributes:

* GEOTECH **can** create, change and delete both parent and child objects of these types.
* This is because these objects are handled in a single operation in the backend.

---

## 4. Permissions by role and by product

This section shows how roles behave in specific ROGII products. All tables assume that the user **can at least see the project** (they are not `NO ACCESS`).

### 4.1 Projects and objects: global view

Before going product by product, here is how project‑level and object‑level permissions map to roles.

#### 4.1.1 Project permissions by role

These permissions affect **projects** (mainly used in Data Manager / DTM and Admin Panel).

| **Project permission** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| View project | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create virtual projects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Edit virtual project properties (name, description) | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete virtual projects | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |

#### 4.1.2 Object permissions by role

These permissions affect **objects within projects** (wells, interpretations, folders, dashboards, etc.).

| **Object permission** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Create parent / child objects and folders | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Change parent / child objects and folders, delete child objects | ✓ | ✓ | ✓ | ✗ *(except Zones / Stages)* | ✗ | ✗ |
| Delete parent objects and top‑level folders | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |

---

## 5. Data Manager (DTM)

Data Manager is where you see global and virtual project hierarchies, create and organize objects and manage imports. The table below summarizes DTM behavior for each role.

### 5.1 DTM capabilities by role

| **DTM action** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Open projects and view data | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| See virtual projects in lists (where allowed) | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create virtual projects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Rename / edit description of virtual projects | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete virtual projects | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Create wells and other parent objects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Create interpretations, tops and other child objects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Create top‑level folders and child‑level folders | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Change object hierarchy and folder structure | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Rename folders | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Convert well ↔ typewell, logs to other log types | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete wells and other parent objects from the global project | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Remove objects only from a virtual project (exclude without deleting globally) | ✓ *(when allowed on VP)* | ✓ *(when allowed on VP)* | ✗ if delete is forbidden on VP | ✗ | ✗ | ✗ |
| Import public data to **add** wells, logs, tops, attributes (Skip / Add modes) | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Import public data in **Replace / Overwrite** modes (overwrite trajectories / attributes) | ✓ | ✓ | ✓ | ✗ *(no overwrite)* | ✗ | ✗ |
| Import Well Attributes in **Merge** mode | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Import Well Attributes in **Replace** mode | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |

**Selection behavior in DTM**

* All roles that can see a project can **select objects** on the map or in tables (for example, to analyze them in widgets like Gun Barrel), even if buttons like “Add to” are disabled.

---

## 6. StarLite

StarLite is used mainly for visualization, custom views and geosteering.

### 6.1 StarLite capabilities by role

| **StarLite action** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Open wells and interpretations in StarLite | ✓ *(if project is visible)* | ✓ | ✓ | ✓ | ✓ | ✗ |
| Use **Custom View** mode | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Save **Default View** (Set Default StarLite View) | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Use **Geosteering** mode | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |

**Notes**

* The ability to start geosteering is tied to the **UPDATE permission on laterals**. By design, this is available for MANAGER, POWER INTERPRETER and INTERPRETER.
* Permissions to create, edit and delete objects do **not** control the creation of AS interpretations in StarLite. That behavior is handled separately inside StarLite.

---

## 7. StarSteer

StarSteer uses the same project‑role model and permissions to manage what users can do with wells, interpretations, folders and local copies.

### 7.1 StarSteer capabilities by role

| **StarSteer action** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Open projects and data in StarSteer | ✓ *(if project is visible)* | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create new wells, interpretations and other objects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Create folders and organize objects | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Rename objects and folders | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Change object and folder hierarchy | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete wells and top‑level folders | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Delete child objects | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| **Download revision** (save a project revision locally) | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ |
| **Save as local project** (Save As) | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Set **Default StarLite View** from StarSteer | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |

---

## 8. DrillSpot and Feed

DrillSpot and Feed also rely on the same object‑level permissions to control what users can do with wells, wellbores and dashboards.

### 8.1 DrillSpot and Feed capabilities by role

| **DrillSpot / Feed action** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| View projects and wells | ✓ *(if project is visible)* | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create wells / wellbores / dashboards / templates | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Edit wells / wellbores / dashboards / templates | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete wells / wellbores / dashboards / templates | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |

> Note: For detailed deletion behavior between global and virtual projects (for example, deleting versus excluding a wellbore from a virtual project), Solo applies the same rules as described in the general **Delete object** permission. In practice this means:
>
> * Deletion from the **global** project requires delete rights on the global project.
> * Excluding from a **virtual** project requires delete rights on that virtual project.

---

## 9. Solo Alerts

Solo Alerts permissions are controlled by the `ALERT` permission, which is tied to project roles.

### 9.1 Solo Alerts capabilities by role

| **Solo Alerts action** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| View alerts (for visible projects) | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create alerts | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Edit alerts | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete alerts | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |

When `ALERT` is forbidden:

* The **Create alert** button is hidden.
* Checkboxes, edit fields, activity toggle and delete controls are disabled.

---

## 10. TLog

TLog is used for creating and maintaining mudlogs and striplogs during drilling.

TLog on startup has two options, open as a Solo User, or View Mode.

* Users that click “View Mode” can only view wells that are locally saved, with no editing capabilities.
* Users that login with Solo Sign In use a Solo Account, that relies on Solo project roles (`ProjectRole`) you assign in the Admin Panel.

The table below summarizes what each Solo role can typically do in TLog when they have access to a project.

### 10.1 TLog capabilities by role

| **TLog capability** | **MANAGER** | **POWER INTERPRETER** | **INTERPRETER** | **GEOTECH** | **VIEWER** | **NO ACCESS** |
| --- | --- | --- | --- | --- | --- | --- |
| Open TLog for a project | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| View project data in TLog | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Create new content in TLog | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ |
| Modify existing content in TLog | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Push wells to Solo Cloud | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete Child objects in TLog | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Delete Parent objects in TLog | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |

**Notes**

* TLog access is controlled by both:

  + A valid **TLog license** assigned to the user (see installation and licensing details at [TLog Installation](/TLog+Installation) and
  + The user’s **Solo project role** on the project they connect to.
* `NO ACCESS` on a project means the user cannot see that project or its wells in TLog.
* VIEWER is intended for read‑only review of TLog outputs; they cannot change log content or templates.

---

## 11. Admin Panel

The Admin Panel is used to manage your organization's users, user groups, licenses, security settings and projects.

Access to the Admin Panel is **not** set by project roles. Every user can open this. What they see depends on whether they are an **Administrator** of the organization.

### Administrators

Administrators are listed on the **Administrators** tab of the Admin Panel. To make a user an administrator, open **Administrators**, click **Add Admin** and select the user. To revoke admin access, remove the user from this list.

![image-20261130-171303.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5798952987/image-20261130-171303.png?version=1&modificationDate=1796058786750&cacheVersion=1&api=v2&width=760&height=55)

When an organization is first set up, ROGII creates its first administrator. That person can then add more.

Being an administrator is separate from project roles:

* The MANAGER role does **not** make a user an administrator.
* Making a user an administrator does **not** change their role on any project.

### Admin Panel capabilities by role

| **Admin Panel action** | **Administrator** | **Non-Administrator** |
| --- | --- | --- |
| Sign in to the Admin Panel | ✓ (all tabs) | ✓ (Projects tab only) |
| Create global projects (**Add project**) | ✓ | ✓ |
| See projects and their virtual projects | ✓ (all projects) | ✓ (only Personal Projects and projects where they are MANAGER) |
| Assign, change and remove project roles for users and user groups | ✓(all projects) | ✓ (only projects where they are MANAGER) |
| Add, edit and deactivate users; assign licenses | ✓ | ✗ |
| Create and manage user groups | ✓ | ✗ |
| Add and remove administrators | ✓ | ✗ |
| Manage SSO, 2FA and Organization API keys | ✓ | ✗ |

---

## 12. Choosing the right role

Use the summary below when deciding which role to assign.

* **Assign MANAGER** when the user:

  + Administers projects and users in Solo.
  + Needs full control over creating, editing and deleting data and projects.
  + Needs to share a project with colleagues and manage who has access to it.
* **Assign POWER INTERPRETER** when the user:

  + Leads geosteering or interpretation work.
  + Needs full edit and delete rights on wells and interpretations.
  + Does **not** need to administer users or global projects.
* **Assign INTERPRETER** when the user:

  + Performs geosteering and day‑to‑day interpretation.
  + Needs to create and edit data.
  + Should **not** be able to delete entire wells or projects.
* **Assign GEOTECH** when the user:

  + Loads and prepares data, maintains attributes and planning data.
  + Should be able to create objects but have limited ability to change or delete them.
  + May fully manage Zones and Stages objects.
* **Assign VIEWER** when the user:

  + Only needs to **view** data in Solo products.
  + Should never change or delete any project data.
* **Use NO ACCESS** when:

  + You must explicitly block a user from a project, for example external contractors or service companies.

**Add the user as an Administrator** (Admin Panel → Administrators) when they need to manage users, licenses, user groups or security settings for the whole organization. This is independent of the role you choose above.