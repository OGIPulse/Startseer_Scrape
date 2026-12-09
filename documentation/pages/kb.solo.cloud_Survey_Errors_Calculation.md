# ROGII | Help Resources

Source: https://kb.solo.cloud/Survey+Errors+Calculation

[DrillSpot /](/DrillSpot) [Modes and Module /](/Modes+and+Module) [Directional Drilling](/Directional+Drilling)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Survey Errors Calculation

### **Introduction**

All directional surveys are limited in how accurately measurements can be made due to the limitations of the measuring instruments used, leading to some degree of uncertainty about the actual position of the wellbore.

DrillSpot implements the most recent version (revision 5.1) of error modelling framework developed by The Industry Steering Committee on Wellbore Survey Accuracy (ISCWSA)1 to model MWD and Gyro survey tools performance. The ISCWSA error model is a mathematical framework defining how errors or uncertainties in measurements from various sources are accumulated and combined along a wellbore path to give a final description of the positional error, or uncertainty at a position in that wellbore path. The initial version of the model covered MWD surveys and was described in detail in a SPE paper2. This work was later extended with the publication of a gyro model3 and a depth error paper4.

### **Survey Errors Calculations**

#### **Survey Errors computations are initiated if the following data is defined:**

* **Project CRS:** Coordinate Reference System should be selected to convert between grid coordinates (Xsrf/Ysrf) and Latitude/Longitude values which are used in geomagnetic calculator and in error models.
* In **Surface Location** section**:** Xsrf/Ysrf has to be defined for Latitude/Longitude calculations

![image-20250401-164335.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-164335.png?version=1&modificationDate=1746211116008&cacheVersion=1&api=v2&width=363&height=164)

* In **Magnetics** section: geomagnetic reference data (Btotal, Dip, Declination) should be defined. It is possible to sample date to calculate them for the well location and sample date using geomagnetic models available in the DrillSpot or define them manually choosing user define option

DrillSpot uses the latest **IGRF14** and **WMMHR2025** geomagnetic models. These are low resolution geomagnetic models as per ISCWSA definition5 thus it is recommended to input manually this values if data from models with higher resolution is available.

![image-20250401-164309.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-164309.png?version=1&modificationDate=1746211116017&cacheVersion=1&api=v2&width=362&height=206)

* In **Survey Program** section: survey legs and appropriate toolcodes should be defined. Where:

  + Survey leg is a group of directional measurements taken with a single tool, either in a single run or over several runs during which the operating conditions are assumed to be constant.
  + Toolcode (also known as IPM - Instrument Performance Model or PUM - Position Uncertainty Model) is a group of error terms (error sources) which define the performance of a survey system over a survey leg.

DrillSpot incorporates the most recent standard set of generic toolcodes ([OWSG set A and set B revision 5.1](https://www.iscwsa.net/error-model-documentation/)) as a default toolcodes library. However it is possible to upload your own custom toolcode (see [**Toolcode management**](/Survey+Errors+Calculation#Toolcode-management)).

![image-20250401-164437.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-164437.png?version=1&modificationDate=1746211116031&cacheVersion=1&api=v2&width=367&height=138)

**Survey Errors computations** **results is** the total variance covariance matrix. A covariance matrix is a 3x3 symmetric matrix defining the uncertainty ellipsoid in the principle directions of the NEV (North, East, Vertical) reference frame at one standard deviation (1-𝜎).

Additional mathematical techniques are applied to derive the size and orientation of the three main ellipsoid's axes in specified confidence level and project ellipsoid to different planes (vertical, horizontal and perpendicular to the wellpath).

![Illustration 1_White (1).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/Illustration%201_White%20(1).png?version=1&modificationDate=1746211116035&cacheVersion=1&api=v2&width=1016&height=571)

Definition of ellipses axes in different projections:

* Horizontal Plane (Map View):

  + Semi-major error — largest semi-axis of the ellipse
  + Semi-minor error — minor semi-axis of the ellipse
  + Semi-minor azimuth — direction of the horizontal minor axis from the grid north
* Vertical Section Plane (X-Section view):

  + Vertical error — semi-axis value in the vertical direction from the wellbore depth
  + Along-hole error — semi-axis value in the along-hole direction
* Cross-borehole Plane (Gun-barrel view)

  + High-side error — semi-axis error in position on the high side of the hole (toolface 0/180)
  + Lateral errors — semi-axis value of error lateral to wellpath in horizontal plane (toolface 90/270)

### **Toolcode management**

In some cases it is necessary to use custom toolcode for survey error calculations to model the survey performance of a specific tool (especially gyro).

In such a case it is possible to use dedicated DrillSpot PAPI methods or simply address the issue to ROGII Support team. Uploaded toolcodes will be available throughout all projects of Solo Organization.

#### **Uploading toolcode via PAPI:**

It is common in industry to use the `.IPM` file format for toolcodes. In order to upload it following steps are required:

1. Authenticate in Solo
2. Upload .IPM file using `post toolcodes` method

![image-20250401-180048.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-180048.png?version=1&modificationDate=1746211116040&cacheVersion=1&api=v2&width=760&height=388)

Method to get toolcodes list from Solo Organization library, to get specific .IPM file from it and delete custom toolcodes are also available.

Note:

* Toolcode short names must be unique, it is possible to overwrite custom toolcode by post new one with same short name
* Toolcode from default library cannot be deleted or overwritten

### **Implementation Validation**

To ensure correct implementation validation was performed according to the ISCWSA recommendations1. For validation of the error models, ISCWSA has defined and published on website (<https://www.iscwsa.net/committees/error-model/> ) datasets with diagnostic files for three test wells (an extended North Sea well, a Gulf of Mexico fishhook well and a Bass Strait designer well).

Diagnostic files provide wellpath reference data and variance covariance matrix elements values in NEV reference frame for each error source at each survey station as well as total covariances. It is stated that results within 1% (or 2 units when the absolute covariance matrix value is less than 200) for total covariance matrix would generally be considered a correct implementation.

DrillSpot Survey Error Model implementation was successfully verified by comparing calculated total variance covariance matrix elements and reference values from ISCWSA diagnostics datasets.

![image-20250401-194921.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-194921.png?version=1&modificationDate=1746211116045&cacheVersion=1&api=v2&width=760&height=444)

![image-20250401-194932.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-194932.png?version=1&modificationDate=1746211116049&cacheVersion=1&api=v2&width=760&height=444)

![image-20250401-194944.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5136482374/image-20250401-194944.png?version=1&modificationDate=1746211116053&cacheVersion=1&api=v2&width=762&height=445)

### **Acknowledgements**

1. ISCWSA, 2023. Definition of the ISCWSA Error Model Rev5.13. <https://www.iscwsa.net/error-model-documentation/>
2. Williamson H.S., 2000. Accuracy Prediction for Directional Measurement While Drilling. SPE-67616-PA. <https://doi.org/10.2118/67616-PA>
3. Torkildsen T., Harvardstein S., Weston J., Ekseth R., 2008. Prediction of Wellbore Position Accuracy When Surveyed With Gyroscopic Tools. SPE 90408. <https://doi.org/10.2118/90408-PA>
4. Brooks A., Wilson H., Jamieson A., McRobbie D., Holehouse S.G., 2005. Quantification of Depth Accuracy. SPE-95611. <https://doi.org/10.2118/95611-MS>
5. ISCWSA, Five Primary Geomagnetic Reference Model Categories. <https://www.iscwsa.net/media/files/files/c23e8374/five-primary-geomagnetic-reference-model-categories-rev2.pdf>
6. ISCWSA, 2017. Collision Avoidance Lexicon. <https://www.iscwsa.net/media/files/files/4cadb6d7/collision-avoidance-lexicon-2017-english.pdf>