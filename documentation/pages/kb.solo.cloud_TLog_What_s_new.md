# ROGII | Help Resources

Source: https://kb.solo.cloud/TLog+What+s+new

[What's New in ROGII Products!](/What+s+New+in+ROGII+Products)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

TLog What's new

[Link to our latest version](https://software.rogii.com/tlog/TLog.exe)

# November 2026

## TLog 2026.6.0

### **Features**

* [**Multiple Solo Accounts**](https://kb.solo.cloud/Solo+Cloud+Integration)**:** Sign in with several Solo accounts and switch between them from the main window, without entering your credentials again.
* [**WellSight, Geologix and MainLog import**](https://kb.solo.cloud/Data+Import)**:** Open or import third-party projects (WellSight `.ml8`, `.sl8`, `.hl8`; Geologix; MainLog) through **File → Import → Reference Project**. TLog lists what was imported and what was skipped. You can export the import logs to a ZIP file from **Help → Save Reference Project Logs…**.
* [**PeakSimple Chromatograph Import**](https://kb.solo.cloud/Data+Import)**:** Stream from Folder reads PeakSimple chromatograph `.LOG` files. It places each gas reading at the right depth using time-to-depth data from a WITS0 connection.
* [**Automatic Push to Solo**](https://kb.solo.cloud/Solo+Cloud+Integration)**:** Curves, % Lith, Interp Lith and lithology descriptions are sent to your Solo well automatically when you edit them. They are available in StarSteer and other Solo products right away, with no need to click **PUSH**. The new **TLog → Solo** tab in Solo Streaming lets you choose what to send. For each item, you can send it to an existing Solo object or create a new one.
* [**Editable Report Title**](https://kb.solo.cloud/TLog+Report+Templates)**:** Double-click the report title ("Composite Log") in the report header to rename it. When you save a custom layout, you can also set its title or leave it blank.
* **Calculated Curves:** Calculated and derived curves now recalculate faster.

### **Bug Fixes**

This release fixes several issues:

* The Horizontal View jumping back to the start of the well after an import
* Note alignment for notes pasted from the clipboard, with a new **Applies to** setting
* LAS files with short section names (`~V`, `~W`) not importing
* LAS and ASCII exports dropping the first or last row on fractional depths
* The report header width with **Grow Enabled**
* SPWLA/AER headers and line rendering in print, PDF and TIFF
* Dogleg Severity in Survey Data for projects measured in feet
* WITS0 streaming in local projects stopping, and data loss when changing the **Depth Range**
* Replacing an MLogger at the same IP address

# September 2026

## Tlog 2026.5.0

### **Features**

* [**Page Content Zoom**](https://kb.solo.cloud/Ribbons)**:** Zoom the on-screen page view from the View menu, the bottom panel slider, or keyboard shortcuts, including Zoom to Fit and Zoom to Rectangle. Track scale, printing, and export are unaffected.
* [**Resize Tracks**](https://kb.solo.cloud/Templates+and+Tracks+Management)**:** Drag track borders in the track header or in the Print Dimensions strip to resize tracks, and drag headers to reorder them. Changes are saved in the project.
* [**Spreadsheet for Lithology Descriptions**](https://kb.solo.cloud/Insert+Lithology+Description)**:** View and edit a track's lithology descriptions in a table. You can edit, add, bulk-delete, hide, and search descriptions, and see abbreviations spelled out. Selection stays synced with the track.
* **Symbol Management:** The Solo Lithology group can be renamed and hidden from the report.
* **Report Templates:** The report toolbar is now available in Spanish.
* **Depth Precision:** Depths are now stored with double precision, which eliminates rounding errors on large values.
* **Open Recent:** The menu opens instantly and shows a loading indicator while cloud projects are checked. If the server doesn't respond, only local projects remain.

### **Bug Fixes**

This release fixes issues with data import (sampling mode, empty or dropped rows, shifted markers), SPWLA header printing and font sizing, truncated Note Template values, the Notes Reports export layout, and long symbol names being cut off in PDF exports.

![image-20261001-233529.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20261001-233529.png?version=1&modificationDate=1790897732530&cacheVersion=1&api=v2&width=352&height=301)

![image-20261001-233558.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20261001-233558.png?version=1&modificationDate=1790897760345&cacheVersion=1&api=v2&width=352&height=168)

![image-20261001-233827.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20261001-233827.png?version=1&modificationDate=1790897909879&cacheVersion=1&api=v2&width=352&height=202)

# August 2026

## Tlog 26.4.0

### **New Features**

* **Report Templates:** A major update to reporting that includes editable templates with Header and Footer sections.

  + **Customization:** Users can upload logos and freely edit attribute fields in a table layout.
  + **Automation:** The "Well Data" and "Partners" sections auto-populate from the linked Solo well.
  + **Persistence:** All entered data and uploaded files (logos, images) are saved and remain available.
  + **Sharing:** Report presets can be saved company-wide, making layouts available to all users in the same organization.
  + **Export:** Completed reports can be exported directly to PDF.
* **LAS Import Improvements:** Restrictions have been relaxed to improve workflow efficiency.
* **WITS0 Output Relay:** Users can now configure outbound WITS0 data relaying from two or more active input sources. The interface allows for specific selection of which codes to transmit.
* **Gas Lag Calculator:**

  + **Custom Codes:** Users can now assign custom WITS0 output codes to calculation results via a new "Output Codes" dialog, replacing the previous hardcoded system.
  + **New Metrics:** A new code for **Lag in Strokes** has been added.
* **Print Detailed Headers:** Added the ability to choose which lithology groups are displayed in the "Rock Types" section of Detailed Headers.
* **Log Scale Input:** Users can now type exact log scale values directly. The +/- step controls have been optimized to move only between round scale values.

### **Bug Fixes**

* **LAS Import:** Fixed a validation error for the `STEP` header that occurred when importing files for wells deeper than 16,000 ft.
* **Track Visibility:** Resolved an issue where tracks with "Track Priority" set would disappear when zooming out and fail to reappear when zooming back in.
* **UI Stability:** Fixed a bug where the Sandbox window could occasionally open outside the visible screen area.

![image-20260830-182756.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20260830-182756.png?version=1&modificationDate=1788114482073&cacheVersion=1&api=v2&width=352&height=339)![image-20260830-182832.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20260830-182832.png?version=1&modificationDate=1788114515199&cacheVersion=1&api=v2&width=352&height=360)

# June 2026

## TLog release 26.3.0

### **New Features**

* **Solo Lithology Styles:** Apply StarSteer lithology styling directly within TLog. Symbol Management now includes a preset group supporting Solid Color, Pattern, and Pattern Color. These parameters automatically sync to StarSteer for both **% Lith** and **Interp Lith**.
* **Multi-Project Windowing:** The Main screen now remains active in the background, allowing users to open an unlimited number of projects in separate windows and switch between them freely.
* **Non-Modal Gas Lag Calculator:** The Gas Lag Calculator window has been updated to be non-modal, allowing you to interact with your project workflows while the calculator window stays open.
* **Onboarding Help Link:** Added a "How to Get Started with TLog" resource link directly on the Welcome page for quick onboarding access.

### **Bug Fixes**

* **Template Export & Import:** Resolved an issue where curve, trajectory, and lithology data were retained during template exports. Imported templates now correctly overwrite existing local data.
* **Formula Calculation Engine:** Fixed a compilation failure within the formula engine; curve calculations based on custom formulas are now fully operational.

# April 2026

## TLog version 26.2.0

### Features

**Gas Lag Calculation:** Gas curves received via WITS0 can now be shifted and displayed at the correct depth based on the Lag settings.

[**New Top Bar Setup Menu**](https://kb.solo.cloud/Importing+Data+into+TLog)**:** The menu contains three distinct sections: MLogger, WITS0 Data Acquisition, and Lag Calculator (image 1).

[**New Setting Main text size**](https://kb.solo.cloud/Configuring+Templates+and+Tracks+in+TLog)**:** This option allows users to adjust the base font size across the application interface.

**Survey Data Performance:** Improved performance when adding or deleting large numbers of rows.

**Updated Top Navigation Bar**

* [Solo Connection Status](https://kb.solo.cloud/Solo+Cloud+Integration): Displays the real-time connection status with integrated tooltips/hints (image 2).
* [Solo Streaming](https://kb.solo.cloud/Importing+Data+into+TLog): Start streaming in one click directly from the main menu.

![image-20260430-145458.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20260430-145458.png?version=1&modificationDate=1777560899885&cacheVersion=1&api=v2&width=207&height=105)

![image-20260430-145431.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/image-20260430-145431.png?version=1&modificationDate=1777560873414&cacheVersion=1&api=v2&width=354&height=414)

# March 2026

## TLog Version 26.1.0

### **Features**

* [**WITS0 Data Connectivity**](https://kb.solo.cloud/Importing+Data+into+TLog)

  + **Flexible Sourcing:** Now supports WITS0 data via both **TCP** and **COM port** connections.
  + **Multi-Source Support:** Enabled simultaneous connections to multiple WITS0 sources for improved data aggregation.
* [**Solo Cloud Integration**](https://kb.solo.cloud/Importing+Data+into+TLog)

  + **Real-Time Streaming:** Seamlessly stream surveys and curve data directly from Solo Cloud.
  + **Customizable Streams:** Optimized bandwidth by allowing users to select only the specific curves required for the project.

**Bug Fixes**

* **LAS Import Accuracy:** Resolved an issue where reversed depth sequences caused data errors. Depth values are now automatically reordered, and float data processing has been stabilized for consistent accuracy.

# December 2025

## TLog Version 25.9.2

**Features**

* [**Load Template:**](https://kb.solo.cloud/Configuring+Templates+and+Tracks+in+TLog) Added ability to load a Template from a local file for existing projects via File → Import → Template.

**Bug Fixes**

* **Report Generation**: Fixed issues affecting report creation and export.
* **Scales Rendering:** Fixed incorrect scale rendering in the UI and PDF reports.
* **Units Export**: Fixed incorrect units display in generated reports.

# November 2025

## TLog Version 25.9.1

**Features**

* **Open TLog from Boss Dashboard & SS (pictured top)**: You can now jump into TLog directly from Boss Dashboard or SS — the correct project opens automatically.
* **Auto-Create TLog Well**: If no TLog project is linked to the selected Solo Well, a new TLog Well is created and linked instantly.
* **Create Solo Well (pictured bottom)**: Added a Create Solo Well button allowing creation of Solo Wells directly from TLog.
* **In-App Authorization**: You can now log in through the Welcome Window without browser redirection (Ctrl+4).
* **License Limit Handling:** Added a notification when all licenses are in use.

**Bug Fixes**

* **Sign-out Stability**: Fixed an issue causing the app to become unresponsive after sign-out.
* **Startup Optimization**: Reduced offline startup delays.
* **Cloud Project Access:** Fixed an issue preventing admin accounts from opening cloud projects.

![TLog_Boss.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/TLog_Boss.png?version=1&modificationDate=1764607074271&cacheVersion=1&api=v2&width=162&height=322)![Select Solo Well.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/Select%20Solo%20Well.png?version=1&modificationDate=1764607323265&cacheVersion=1&api=v2&width=356&height=200)

# October 2025

## TLog Version 25.9.0

[**Stream from Folder**](https://kb.solo.cloud/Importing+Data+into+TLog)

* Select a CSV file, configure field mapping once — and TLog will automatically monitor the file in your local folder and import new data in real time.
* Supports any type of curves, including XRF and XRD.

**Offline Editing for Local Projects**

* You can now open and edit local TLog projects even without an internet connection.

**Solo Authorization**

* Resolved multiple issues with Solo Authorization

# July 2025

## TLog Version 25.7.0

* **New Branding:** Fresh logo and splash screen.

![Logo and Splash Screen.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/Logo%20and%20Splash%20Screen.png?version=1&modificationDate=1752244643195&cacheVersion=1&api=v2&width=207&height=211)

* [**Canadian AER Headers:**](/Printing+TLog+Logs) Edit and export Canadian-specific attributes: UWI, License Number, API Code, GL, and KB.

![Edit-Header-AER-Menu.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/Edit-Header-AER-Menu.png?version=1&modificationDate=1752244809355&cacheVersion=1&api=v2&width=227&height=94)

![Edit-AER-EditScreen.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/Edit-AER-EditScreen.png?version=1&modificationDate=1752244853522&cacheVersion=1&api=v2&width=356&height=407)

* [**Language Support:**](/TLog+Installation) Added a Spanish interface and a language selector for quick switching.

![EditPreferencesEspanol_Window.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5108826324/EditPreferencesEspanol_Window.png?version=1&modificationDate=1752244919293&cacheVersion=1&api=v2&width=258&height=229)

* **Date Format Standardization:** Date and time formats are now consistent across all parts of the application, including exported files.

# April 2025

## TLog Version 5200

* Removed outdated and unused functionality from the *Extranet* tab
* Added option to select a *Solo Project* and *Well* for data push
* Enabled data stream from TLog to Solo: % Lith, Lithology Descriptions, Interp Lith, Colors & Patterns