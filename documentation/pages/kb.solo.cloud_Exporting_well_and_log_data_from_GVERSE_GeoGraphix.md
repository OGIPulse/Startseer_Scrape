# ROGII | Help Resources

Source: https://kb.solo.cloud/Exporting+well+and+log+data+from+GVERSE+GeoGraphix

[StarSteer /](/StarSteer) [Best Geosteering Practices /](/Best+Geosteering+Practices) [Bulk Export from 3rd Party Geoscience Software](/Bulk+Export+from+3rd+Party+Geoscience+Software)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Exporting well and log data from GVERSE/GeoGraphix

### How to export well data from GVERSE/GeoGraphix

Well survey and formation tops data can be exported in a .csv file and log data can be exported in a .las format.

---

### **Exporting well survey and formation tops**

**Exporting well survey**

* Open Querybuilder.
* Go to Drag and drop item(s) from tree to grid > Table Tree.

  + Expand Well header > find Well ID > drag and drop it to the grid window.
  + Expand Surveys > select MD, inclination and Azimuth > drag and drop each one to different columns.
  + Run the query and check the information looks OK.
* Click on the Export Results icon on the tool bar to export the data as a .csv file.

**Exporting formation tops**

* Open Querybuilder.
* On Drag and drop item(s) from tree to grid > Table Tree.

  + Expand Formations > find Top MD> drag and drop it to the grid window.
  + Expand Formations > find Formation Alias> drag and drop it to the grid window.
  + Run the query and check the information looks OK.
* Click on the Export Results icon on the tool bar to export the data as a .csv file.

---

### **Exporting Log data from GVERSE/GeoGraphix**

**Exporting log data in .las format**

* Open GVESE Petrophysics.

  + On the main window > click on the GVERSE Petrophysics icon on the upper left corner > Export > Export Curves.
  + The Export Curves window appeared.

    - Under Wells, select if you want to export the current well or all the project wells.
    - Under Curves > Select the Curve Set.
    - Select Wells Curves > the curves name will display > select the curve(s).
    - On the Data Interval > select the Top and Base (if applicable) interval to be use during the export.
    - On Depth Index and Depth Units > select if you need the data in Feet or Meters and if you need it in: MD, TVD, TVH or TST.
    - Select the curve Steps.
    - Select the .las Parameters.
    - Select the location for the output file and the file type. Las.
* Click Export.

**Note:** GVERSE / GeoGraphix used two types of coordinate systems, one for the project and one for mapping and the project and mapping coordinate system could be the same or not. The well data use the project coordinate system, before exporting any information please check the project coordinate system