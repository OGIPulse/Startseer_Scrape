# ROGII | Help Resources

Source: https://kb.solo.cloud/Resistivity

[StarSteer /](/StarSteer) [Additional Modules](/Additional+Modules)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Resistivity

## **Introduction**

Rogii is the first independent geosteering software provider that has a Resistivity module. We bring **vendor-independent**, fast, and user-friendly **resistivity interpretations** in-house that allow you to choose the right tool for your formation inside of StarSteer.

In the conventional, heavy oil or carbonate reservoirs when GR contrast in the target is muted and unsuitable geosteering, or when exiting the target may lead to a sidetrack, you need to use additional logs such as Propagation Resistivity. Resistivity interpretation technique is different from GR, it cannot be directly compared with the Typewell due to a number of physical effects.  StarSteer allows you to easily model boundary/shoulder and proximity effects with polarization horns, as well as the anisotropy of the formation.

Our forward resistivity modeling is the fastest on the market due to parallel processing calculations. The Earth Model feature allows you to create a cross-section and populate it with the resistivity properties like never before. StarSteer is the first geosteering software with the resistivity **inversion** module regardless of the tool provider. Feed the real-time resistivity logs to StarSteer and have the distance to boundary calculated for your real-time proactive decisions!

The Resistivity Module is not included with the standard StarSteer package and is an add-on module. For more information or to be set up with the Resistivity Module please contact your account rep or [northamerica@rogii.com](mailto:northamerica@rogii.com)

---

## **Resistivity Mode**

---

## **Log Squaring**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image-20211025-203725.png?version=1&modificationDate=1635194248881&cacheVersion=1&api=v2&width=544&height=53)

First step is to prepare a resistivity typelog for Earth Model.

* In Resistivity Mode ribbon, click on Log Squaring sub-mode (1).
* Select a typelog you want to square (2).
* Click *Create squared log*(3).
* After you created a squared log, you can display it in a vertical track and tune it by changing sliders *Contrast* and *Thickness*. You can change the interval where you want to have squared logs (by changing MD range).

Choose resistivity typelog with the deepest DOI. This will ensure that you take true formation resistivity instead of invaded zone etc. But make sure it has the proper resolution in order to distinguish layers and beds.

![Squared log in TVD](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image2020-4-28_11-1-49.png%3Fversion=1%26modificationDate=1588093308810%26cacheVersion=1%26api=v2%26width=235?version=1&modificationDate=1635194342563&cacheVersion=1&api=v2)

---

## **Earth Model**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image-20211025-204054.png?version=1&modificationDate=1635194457781&cacheVersion=1&api=v2)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/EM%2520spreadsheet1.png%3Fversion=1%26modificationDate=1600375242686%26cacheVersion=1%26api=v2%26width=338?version=1&modificationDate=1635194512718&cacheVersion=1&api=v2)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/EM%2520format%2520tab.png%3Fversion=1%26modificationDate=1600361804501%26cacheVersion=1%26api=v2%26width=571?version=2&modificationDate=1635194545379&cacheVersion=1&api=v2)

Once you have entered Resistivity mode, the Earth Model is embedded under the active interpretation.

The Earth Model can be filled with layers of different resistivity values either:

1. through the Log Squaring sub-mode
2. manually (in EM spreadsheet)
3. interactively using EM log in vertical track

These options in details:

1. To update EM through Log Squaring sub-mode, select the squared log and click Update Earth Model. However, be cautious as this step will overwrite all data in the active Earth Model.
2. Layers position, thickness, Rh and Anisotropy values can be adjusted for each individual segment or for all segments in the Earth Model Spreadsheet (right-click on Earth Model in the data tree -> Spreadsheet) or under EM Format Tab -> Spreadsheet.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/Earth%2520Model%2520spreadsheet.png%3Fversion=1%26modificationDate=1588094452089%26cacheVersion=1%26api=v2?version=1&modificationDate=1635195132770&cacheVersion=1&api=v2)

Earth Model spreadsheet looks as per the image to the left. It consists of interpretation segments, every segment will have its own thickness, Rh, and Anisotropy (if there is no Anisotropy, keep value 1 by default).

If you put the Thickness value with minus, it will change the layer thickness from its bottom. If you put the thickness values without minus, it will change the layer thickness from its top.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/EM%2520editing1.GIF%3Fversion=1%26modificationDate=1600372689915%26cacheVersion=1%26api=v2%26width=1586?version=1&modificationDate=1635195206990&cacheVersion=1&api=v2)

Only one Earth model can be stored in each Interpretation.

3. To interactively update Resistivity Earth Model, select the geosteering segment and display EM log on the vertical track. You can see the earth model as a log on a vertical track for any active segment.

* Stretch and squeeze the layers to update the thickness.
* Move the curve left-right to change the resistivity values value.
* Split layers in two by right-clicking on a EM log, then select ‘Split layers’
* Earth model will be updated automatically.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/EM%2520spreadsheet.gif%3Fversion=1%26modificationDate=1600365098375%26cacheVersion=1%26api=v2%26width=1252?version=1&modificationDate=1635195283727&cacheVersion=1&api=v2)

After you interactively adjusted Earth Model in vertical track for the active segment, you can populate it to any other segments. For that, go to EarthModel spreadsheet (right-click on it in the data tree), select and copy tree columns – ‘Thickness | Rh | Anisotropy’, then select all Segments in the most right column, paste copied values into the spreadsheet.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/EM%2520format%2520tab1.png%3Fversion=1%26modificationDate=1600371323700%26cacheVersion=1%26api=v2%26width=755?version=1&modificationDate=1635195315532&cacheVersion=1&api=v2)

You can set the Earth Model format in EM FORMAT tab.

You can change the Palette, scale, enable fill in vertical track, access EM spreadsheet and create pseudo typelog from active segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/Horizon%2520fill.gif%3Fversion=2%26modificationDate=1600372063932%26cacheVersion=1%26api=v2%26width=1520?version=1&modificationDate=1635195347022&cacheVersion=1&api=v2)

Fill the horizons with the Earth model by selecting horizons in the Data tree, under **Horizon Format tab -> Fill -> Earth Model (1,2).**

You can see the earth model as a log on a vertical track for any active segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image-20211025-205600.png?version=1&modificationDate=1635195363374&cacheVersion=1&api=v2)

You can create a **pseudo typelog from active segment** from the Earth Model by clicking appropriate button in EM Format tab. Later, this pseudo typelog can be used for the adjacent wells on the same pad.

---

## **Forward Modelling**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/Forward%2520modeling%2520ribbon.png%3Fversion=2%26modificationDate=1600372141075%26cacheVersion=1%26api=v2?version=1&modificationDate=1635195698675&cacheVersion=1&api=v2&width=544&height=214)

The Earth Model under the active Interpretation will be taken as an input for Resistivity Forward Modeling.

In the MODE ribbon, go to **Resistivity -> Forward Modeling.** Select Vendor-Tool that you want to model.

Select the logs from that tool that you want to model. Click Run.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/FM%2520logs.png%3Fversion=1%26modificationDate=1600373011891%26cacheVersion=1%26api=v2%26width=1270?version=1&modificationDate=1635195715499&cacheVersion=1&api=v2)

Resistivity Logs will be stored in the Interpretation in the Data Tree.

You can compare modeled resistivity logs vs. actual resistivity logs, observe logs separations and horn effects. By adjusting geosteering dip and Resistivity EM, log matching should be obtained. Distance to the boundary can then be determined based on the acquired geosteering model.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/Modeled%2520and%2520actual%2520logs.png%3Fversion=1%26modificationDate=1600373215305%26cacheVersion=1%26api=v2%26width=1247?version=1&modificationDate=1635195766485&cacheVersion=1&api=v2)

---

## **Two-layer Resistivity Inversion**

The name of the inversion interpretation will consist names with all the inputs and parameters for your reference:

"Vendor\_Tool\_Logs\_Inversion Method\_Input resistivity ranges\_Input distance to boundary ranges".

E.g. HLB\_EWR-P4\_R(09|39|27|15)P\_IC\_R30-35/1.5-3.0\_D2B-5.0/5.0 means:

* Hallliburton
* EWR-Phase 4
* Logs - R09P, R39P, R27P, R15P
* Independent computation (IC) method
* Top Rh was restricted by 30-35 Ohm.m, Bottom Rh was restricted by 1.5-3.0 Ohm.m,
* D2B was restricted by 5.0 m above / 5.0 m below the borehole.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/Inversion%2520results.png%3Fversion=2%26modificationDate=1600373875833%26cacheVersion=1%26api=v2%26width=1560?version=1&modificationDate=1635196031984&cacheVersion=1&api=v2)

---

## **Multi-layer Stochastic Resistivity Inversion**

The Multi-layer Resistivity Inversion requires additional license. For more information or to be set up with the demo please contact your account rep or [northamerica@rogii.com](mailto:northamerica@rogii.com)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image2023-5-19_10-42-28.png%3Fversion=1%26modificationDate=1684514550602%26cacheVersion=1%26api=v2?version=1&modificationDate=1696620798749&cacheVersion=1&api=v2)

Actual logs in an active well will be taken as an input for Resistivity Inversion.

In the MODE ribbon, go to **Resistivity -> Multi-layer Inversion.**

**Section 1**

* Select the **interpretation** if you want to continue calculations for existing inversion, or “Create new”
* Select **Vendor - Tool**
* Actual **logs** in Active well will be taken as an input. Match mnemonics with actual logs. StarSteer will try to match it automatically based on the name. Determine with logs you would like to use in inversion calculation

**Section 2**

* Choose **MD range** where you would like to calculate res inversion
* **Interval length** – the shorter it is, the more sections you will get in the inversion EM. It is recommended to use 1m / 3 ft interval. However, the longer it will take for calculations
* **Sliding window** – Inversion will take into account the adjacent data. It is recommended to use no more than 2m / 6 ft

**Section 3**

* **Layer count** – maximum layer count for each model. Best practice – limit layers to 3-4 if you do not expect more. This will increate calculation speed
* **Res range** – by reducing the resistivity range to expected values, it will allow inversion to find and prioritize better models faster
* **Anisotropy** – define anisotropy value if you expect any. If you are unsure if formation is anisotropic, run inversion without it (default 1)

**Section 4**

* **Layer count** – maximum layer count for each model. Best practice – limit layers to 3-4 if you do not expect more. This will increate calculation speed
* **Res range** – by reducing the resistivity range to expected values, it will allow inversion to find and prioritize better models faster
* **Anisotropy** – define anisotropy value if you expect any. If you are unsure if formation is anisotropic, run inversion without it (default 1)

**Section 5**

* **Start/Stop** inversion. You can also **Resume** to continue calculations for the existing one

**Section 6**

* **Processing**. Choose between Local Processing or use an outside server in the **Server Settings** menu.

## **Resistivity as a Service (RaaS)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image2023-5-19_10-45-9.png%3Fversion=1%26modificationDate=1684514711444%26cacheVersion=1%26api=v2?version=1&modificationDate=1696620798772&cacheVersion=1&api=v2)

Rogii offers **resistivity server integration**, or **RaaS** (Resistivity as a Service), allowing users to send stochastic inversion calculations directly from StarSteer to a devoted resistivity server. This ensures faster computing time, and more importantly, keeps the user's personal computer running fast. The high-performance computer (HPC) specifications are listed below. Each HPC has the same configuration:

**AMD EPYC 96 Cores, 256GB RAM**  
**And are named like:**  
**resistivity1.solo.cloud**  
**resistivtiy2.solo.cloud**  
**resistivity3.solo.cloud**

Depending on the complexity of the calculations and the data, it will take some time to calculate the Inversion with given parameters. You will see the percentage remaining until the calculation is complete.

![Probabilities](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image2021-9-17_15-33-29.png%3Fversion=1%26modificationDate=1631914410518%26cacheVersion=1%26api=v2?version=1&modificationDate=1635196351039&cacheVersion=1&api=v2)

The results of a inversion calculation appears as several Earth Models in one interpretation in the object tree – each for different probabilities – P10, P50, P90 and Most\_Probable.

You will be able to display EM in cross-section or in TVT track

Example of Stochastic Inversion

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3495755777/image2021-9-17_15-36-20.png%3Fversion=1%26modificationDate=1631914582611%26cacheVersion=1%26api=v2?version=1&modificationDate=1635196381070&cacheVersion=1&api=v2)

Stochastic inversion calculation produces two additional logs per inversion:

* **Misfit log** is a standard deviation normalized on the accuracy of the measurements.
* **Confidence log** is qualitative estimate of the inversion on a 100% scale, calculated as 100% \* (1 - min(1, Misfit / 20))

## **List of Tools supported for Forward Modeling and Inversion**

**Baker Hughes**

* MPR
* NaviGator
* Ultra Slim MPR
* DPR
* DeepTrak
* AziTrak `(Deep Azimuthal Resistivity Tool)`
* VisiTrak 675 `(Ultra-Deep Azimuthal Resistivity Tool)`

**Halliburton**

* EWR
* EWR-M5
* EWR-Phase 4
* ADR `(Deep Azimuthal Resistivity Tool)`

**Schlumberger**

* CDR
* MCR
* ImPulse
* ARC
* PeriScope / PeriScopeHD `(Deep Azimuthal Resistivity Tool)`
* GeoSphere HD `(Ultra-Deep Azimuthal Resistivity Tool)`

**Weatherford**

* MFR
* MFR-PLUS
* GuideWave `(Deep Azimuthal Resistivity Tool)`

**Well Resolutions Technology**

* Boundary Tracker `(Deep Azimuthal Resistivity Tool)`

**Oliden**

* DartFusion `(Deep Azimuthal Resistivity Tool)`

**APS technology**

* WPR

**Pathfinder**

* AWR
* CWR
* SCWR

**Ryan Directional Services**

* ASR

**Scientific Drilling**

* SPR
* Sci-Quest (PRT)+

**Bench Tree Group**

* ForeSight HPR

**GE Oil & Gas**

* Centerfire