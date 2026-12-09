# ROGII | Help Resources

Source: https://kb.solo.cloud/Slide+Sheet

[DrillSpot /](/DrillSpot) [Modes and Module /](/Modes+and+Module) [Directional Drilling](/Directional+Drilling)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Slide Sheet

### **What is a Slide Sheet**

A Slide Sheet is an automatically generated interval-based log of all drilling modes within a specified well. For each interval, the following information is defined:

* From what depth to what depth drilling was performed;
* Time interval of drilling;
* The drilling mode (slide/slide oscillate/rotary);
* Averaged parameters in each interval;
* Calculated parameters.

The interval detection is based on automatically identified rig activity.

Currently in DrillSpot Slide Sheet is automatically generated and can not be edited manually, e.g. for DD corrections. In next releases DD slide sheet could be implemented.

### **Slide Sheet Input Requirements**

The Slide Sheet is calculated based on time-based traces provided in the input feed. The input data includes various drilling parameter traces (Such as Bit depth, Hole Depth, Hookload, Surface RPM, Flow in Rate (or SPM), MTF and GTF. For automatic generation of the Slide Sheet, a well trajectory is also required. This trajectory can be obtained in several ways: in real time from WITSML server, via email, or through manual copy-paste input in DrillSpot or Starsteer.

![image-20260409-131858.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-131858.png?version=1&modificationDate=1775740740307&cacheVersion=1&api=v2&width=539&height=552)

### **Slide Sheet in the Object Tree**

Once data for Slide Sheet is mapped, it will automatically calculated. To open Slide Sheet right click on Slide Sheet object under the well and click on Spreadsheet

![image-20260409-133304.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-133304.png?version=1&modificationDate=1775741587200&cacheVersion=1&api=v2&width=434&height=244)

### **Slide Sheet view**

![image-20260409-145020.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-145020.png?version=1&modificationDate=1775746223296&cacheVersion=1&api=v2&width=1435&height=740)

### **Parameter Averaging**

Within each interval, parameters obtained from time-based traces are averaged over depth. As a result, each drilling mode is represented by averaged parameter values corresponding to that interval.

Additionally, the **GTF / MTF (Gravity/Magnetic Toolface)** parameters are calculated and averaged, but only for directional drilling modes such as:

* slide;
* slide oscillate.

### **Survey-Based Calculations**

Survey measurements are then incorporated, including:

* Measured Depth (MD);
* Inclination;
* Azimuth.

Based on these measurements, the following parameters are calculated using standard formulas:

* Effective Toolface - calculated toolface between survey points;
* Dogleg Severity (DLS) -

![image-20260409-150533.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-150533.png?version=1&modificationDate=1775747134656&cacheVersion=1&api=v2&width=670&height=236)

### **Derived Parameters**

A separate section contains calculated parameters:

* Build Rate (deg/100 ft);
* Turn Rate (deg/100 ft);
* Motor Yield (deg/100 ft).

Where:

* **Build Rate** and **Turn Rate** describe the natural tendency of the Bottom Hole Assembly (BHA), i.e., how the assembly behaves in intervals of rotary drilling;
* **Motor Yield** represents the maximum achievable drilling intensity delivered by the motor during sliding calculated by formula

  ![image-20260409-150444.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-150444.png?version=1&modificationDate=1775747087310&cacheVersion=1&api=v2&width=523&height=56)

### **Additional Metrics**

Two additional ROGII metrics are also implemented in DrillSpot:

#### Toolface Control %

The weighted average toolface over an interval is calculated by formulas:

![image-20260409-151759.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-151759.png?version=1&modificationDate=1775747882399&cacheVersion=1&api=v2&width=601&height=262)

Where:

* **TFj​** — the j-th depth-weighted average toolface calculated over the drilled slide length up to the current point
* **TFi​** — the i-th toolface measurement
* **n** — the number of toolface measurements

The result is expressed as a percentage.

* Above 70% — good control
* 50% to 70% — moderate control
* Below 50% — poor control

#### Burn Distance, ft

**Burn Distance** represents the portion of sliding footage that does not contribute effectively to drilling performance (eg - slide footage where TF exceed ±30° degrees of average TF). In practice, it is equal to the length of intervals with poor toolface control.

### **RSS in Slide Sheet**

For Slb RSS tools Slide Sheet can automatically aggregate RSS commands and convert them into states/modes. To have that RSS time traces should be available.

![image-20260409-155650.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-155650.png?version=1&modificationDate=1775750212215&cacheVersion=1&api=v2&width=1097&height=572)

* Mode will contain RSS state instead of slide/rotary as for mud motor - it will be obtained from RSS state word1, RSS state word2, RSS state word3 combinations.
* Additional columns of RSS target toolface, inclination, azimuth and RSS steering ratio will appear

![image-20260409-161515.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-161515.png?version=1&modificationDate=1775751318574&cacheVersion=1&api=v2&width=498&height=583)

### **Slide Sheet Export**

The Slide Sheet can be exported as an XLS file for further user processing by clicking the Export button in the Well Format tab.

![image-20260409-162241.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6020595786/image-20260409-162241.png?version=1&modificationDate=1775751764316&cacheVersion=1&api=v2&width=760&height=277)