# ROGII | Help Resources

Source: https://kb.solo.cloud/Import+XY+Trajectories

[StarSteer /](/StarSteer) [Python Script Database /](/Python+Script+Database) [Import Data](/Import+Data)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Import XY Trajectories

This Script will import trajectories in X-Y-Z / X-Y-TVD or DX-DY-TVD formats and convert them into MD-Incl-Az format that is accepted by StarSteer.

The script works with TXT, XLSX, CSV files.

**Import options:**

**1.** From two files in the following formats:

* Trajectory file with two headers:

#Name: 123

#columns with X Y TVD or columns with DX DY TVD or columns with X Y Z

* WellHeader file with one header:

#WellName UWI X-Coord Y-Coord KB

This option also works as a bulk loader. In this case, make sure that WellHeader file contains a well header for each well per row. For well trajectories, make sure that each well is split by 'Name: ...' and appropriate columns identifications.

Be aware, well names in txt files should be as one word (no spaces). To use well names with spaces, load file in .xlsx or .csv formats.

**2.** Into an existing well - make sure Xsrf, Ysrf and KB fields are filled in StarSteer.

2.1. Trajectory can be imported from the specified trajectory file

or

2.2 Trajectory can be imported from a polygon. In this case, make sure the polygon object consists of X-Y-Z or X-Y-TVD or dX-dY-TVD data. Specify the data type for the script to run properly.

**Check the latest StarSteer version for the most up-to-date script.**

---