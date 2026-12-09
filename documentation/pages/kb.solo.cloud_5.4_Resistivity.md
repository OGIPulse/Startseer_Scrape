# ROGII | Help Resources

Source: https://kb.solo.cloud/5.4+Resistivity

# **Introduction**

Rogii is the first independent geosteering software provider that has a Resistivity module. We bring **vendor independent**, fast and user friendly **resistivity interpretations** in house that allows you to choose the right tool for your formation inside of StarSteer.

In the conventional, heavy oil or carbonate reservoirs when GR contrast in the target is muted and unsuitable for geosteering, or when exiting the target may lead to a sidetrack, you need to use additional logs such as Propagation Resistivity. Resistivity interpretation technique is different from GR, it cannot be directly compared with the Typewell due a number of physical effects.  StarSteer allows you to easily model boundary/shoulder and proximity effects with polarization horns, as well as the anisotropy of the formation.

Our forward resistivity modeling is the fastest on the market due to parallel processing calculations. The Earth Model feature allows you to create a cross-section and populate it with the resistivity properties like never before. StarSteer is the first geosteering software with the resistivity **inversion** module regardless of the tool provider. Feed the real-time resistivity logs to StarSteer and have the distance to boundary calculated for you to make real-time proactive decisions!

The Resistivity Module is not included with the standard StarSteer package and is an add on module. For more information, or to be set up with the Resistivity Module, please contact your account rep or [northamerica@rogii.com](mailto:northamerica@rogii.com)

---

# **Resistivity Mode**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2020-9-9_16-33-38.png?version=1&modificationDate=1599690820553&cacheVersion=1&api=v2&width=452&height=104)

The Resistivity feature is a specific "[Mode](/5.+Modes+Modules)" in StarSteer just like [Geosteering](/5.2+Geosteering), [Assisted Geosteering](/5.3+Auto+Steer), [Mapping](/5.6+Mapping), or [Typewell Referencing](/5.1+Typewell+Referencing).  It has its own unique toolbar where the Resistivity functionality resides.

Resistivity mode consists of 4 sub-modes: Log Squaring, Forward Modeling, Two-layer Inversion, and Multi-layer Inversion.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2023-5-19_10-30-50.png?version=1&modificationDate=1684513852610&cacheVersion=1&api=v2&width=367&height=147)

### Hot key

The **hot key** for the Resistivity mode is **I**.

---

# **Log Squaring**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Log%20squaring%20sub-mode.png?version=1&modificationDate=1600360406514&cacheVersion=1&api=v2&width=960&height=94)

The first step is to prepare a resistivity typelog for the Earth Model.

* In the Resistivity Mode ribbon, click on Log Squaring sub-mode (1).
* Select a typelog you want to square (2).
* Click *Create squared log*(3).
* After you created a squared log, you can display it in a vertical track and tune it by changing the *Contrast* and *Thickness*sliders. You can change the square log intervals by changing the MD range.

### Recommendation on choosing resistivity typelog

Choose the resistivity typelog with the deepest DOI. This will ensure that you take true formation resistivity instead of invaded zone etc. But make sure it has the proper resolution in order to distinguish layers and beds.

![Squared log in TVD](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2020-4-28_11-1-49.png?version=1&modificationDate=1588093308810&cacheVersion=1&api=v2&width=231&height=693)

---

# **Earth Model**

Once you have entered Resistivity mode, the Earth Model is embedded under the active interpretation.

The Earth Model can be filled with layers of different resistivity values either:

1. through the Log Squaring sub-mode
2. manually (in EM spreadsheet)
3. interactively using EM log in vertical track

Read more for each option below:

1. To update EM through the Log Squaring sub-mode, select the squared log and click Update Earth Model. However, be cautious as this step will overwrite all data in the active Earth Model.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Update%20EM%20ribbon.png?version=1&modificationDate=1600361725013&cacheVersion=1&api=v2&width=960&height=96)

2. Layers position, thickness, Rh and Anisotropy values can be adjusted for each individual segment or for all segments in the Earth Model Spreadsheet (right-click on Earth Model in the data tree -> Spreadsheet) or under EM Format Tab -> Spreadsheet.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM%20spreadsheet1.png?version=1&modificationDate=1600375242686&cacheVersion=1&api=v2&width=338&height=370)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM%20format%20tab.png?version=1&modificationDate=1600361804501&cacheVersion=1&api=v2&width=571&height=146)

Earth Model spreadsheet looks as per below. It consists of interpretation segments, every segment will have its own thickness, Rh and Anisotropy (if there is no Anisotropy, keep value 1 by default).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Earth%20Model%20spreadsheet.png?version=1&modificationDate=1588094452089&cacheVersion=1&api=v2&width=730&height=557)

### Hint

If you put the Thickness value with minus, it will change the layer thickness from its bottom. If you put the thickness values without minus, it will change the layer thickness from its top.

Only one Earth model can be stored in each Interpretation.

3. To interactively update Resistivity Earth Model, select the geosteering segment and display EM log on the vertical track. You can see the earth model as a log on a vertical track for any active segment.

* Stretch and squeeze the layers to update the thickness.
* Move the curve left-right to change the resistivity values value.
* Split layers in two by right-clicking on a EM log, then select ‘Split layers’
* Earth model will be updated automatically.

Tip: Forward modeling also supports thickness changes and pinchouts in your interpretation

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM%20editing1.GIF?version=1&modificationDate=1600372689915&cacheVersion=1&api=v2&width=960&height=538)![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Resistivity%20pinchouts.png?version=1&modificationDate=1697231642119&cacheVersion=1&api=v2&width=624&height=206)

After you interactively adjusted Earth Model in vertical track for the active segment, you can populate it to any other segments. For that, go to EarthModel spreadsheet (right click on it in data tree), select and copy tree columns – ‘Thickness | Rh | Anisotropy’, then select all Segments in the most right column, paste copied values into the spreadsheet.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM%20spreadsheet.gif?version=1&modificationDate=1600365098375&cacheVersion=1&api=v2&width=960&height=596)

You can set the Earth Model format in EM FORMAT tab.

You can change the Palette, scale, enable fill in vertical track, access EM spreadsheet and create pseudo typelog from active segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM%20format%20tab1.png?version=1&modificationDate=1600371323700&cacheVersion=1&api=v2&width=680&height=105)

Fill the horizons with the Earth model by selecting horizons in the Data tree, under **Horizon Format tab -> Fill -> Earth Model (1,2).**

You can see the earth model as a log on a vertical track for any active segment.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Horizon%20fill.gif?version=2&modificationDate=1600372063932&cacheVersion=1&api=v2&width=960&height=653)

---

You can create a **pseudo typelog from active segment** from the Earth Model by clicking appropriate button in EM Format tab. Later, this pseudo typelog can be used for the adjacent wells on the same pad.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Psuedo%20typelog.png?version=2&modificationDate=1600372474181&cacheVersion=1&api=v2&width=680&height=295)

# Earth Model Update in StarSteer 2025.3

**Fading Factor Layer** can now be applied on top of **statistical mean** Earth Models, allowing low-reliability inversion intervals to be hidden using a simple slider.

Select the statistical mean Earth Model, then navigate to the EM Format tab.

![Fading Factor.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Fading%20Factor.png?version=1&modificationDate=1766514767408&cacheVersion=1&api=v2&width=605&height=344)

# **Earth Model Update in StarSteer2024.1**

Earth Models created by Resistivity Inversions are now automatically cut based on the maximum depth of detection from each resistivity tool.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/EM.png?version=1&modificationDate=1714664565547&cacheVersion=1&api=v2&width=724&height=252)

# **Forward Modeling**

The Earth Model under the active Interpretation will be taken as an input for Resistivity Forward Modeling.

In the MODE ribbon, go to **Resistivity -> Forward Modeling.** Select Vendor-Tool that you want to model.

Select the Earth Model, tool, and logs that you'd like to model. Click Run.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2023-1-10_10-13-30.png?version=1&modificationDate=1673370811596&cacheVersion=1&api=v2&width=736&height=139)

**UDAR Spacings**: You can manually set your receiver spacing based on the specific measurements and configuration of your Ultra-Deep tool. Toggle between R1, R2, and R3 radio buttons to choose between 1, 2, and 3 receivers and their respective spacings. Setting an accurate spacing will give a more accurate model and inversion results.

The log dropdown will automatically show all available logs based on the UDAR Spacing that you've defined.

Resistivity Logs will be stored in the Interpretation in the Data Tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/FM%20logs.png?version=1&modificationDate=1600373011891&cacheVersion=1&api=v2&width=960&height=652)

### Hint

You can compare modeled resistivity logs vs. actual resistivity logs, observe log separations and horn effects. By adjusting geosteering dip and the Resistivity Earth Model, log matching should be obtained. Distance to boundary can then be determined based on the acquired geosteering model.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Modeled%20and%20actual%20logs.png?version=1&modificationDate=1600373215305&cacheVersion=1&api=v2&width=960&height=635)

**Resistivity inversion** now runs up **to the calculated bit projection**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Resistivity%20inversion%20bit%20projection.png?version=1&modificationDate=1697231705132&cacheVersion=1&api=v2&width=582&height=372)

---

# **Two-layer Resistivity Inversion**

Actual logs in an active well will be taken as an input for Resistivity Inversion.

1. In the MODE ribbon, go to **Resistivity -> Two-layer Inversion.**

2. Select the Vendor-Tool that is used

3. Match the mnemonics with the actual logs. Tick the logs that you want to use in inversion calculations.

4. Choose the MD range and Calculation method for inversion.

* **Independent computation** runs an initial guess for each calculated segment
* **Result propagation** tries to comprise previous results for the consequent segment.

Choose Rh ranges for top and bottom layers that you expect. Restrict the vertical search of the boundary from the borehole by putting the distance range (D2B)

5. Click Start

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Inversion%20ribbon.png?version=1&modificationDate=1600373384664&cacheVersion=1&api=v2&width=1288&height=322)

Depending on the complexity of the calculations and the data, it will take some time to calculate the Inversion with a given parameters. Typically, it is less or about a minute. You will see the percentage remaining until the calculation is complete.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Progress%20bar.png?version=1&modificationDate=1600373505035&cacheVersion=1&api=v2&width=238&height=158)

You will see the results of inversion as a separate interpretation in the data tree: the boundary will be called LayerBound. StarSteer will also reconstruct logs with forward modeling for you to compare with actual logs.

### Note

The name of the inversion interpretation will consist names with all the inputs and parameters for your reference:

"Vendor\_Tool\_Logs\_Inversion Method\_Input resistivity ranges\_Input distance to boundary ranges".

E.g. HLB\_EWR-P4\_R(09|39|27|15)P\_IC\_R30-35/1.5-3.0\_D2B-5.0/5.0 means:

* Hallliburton
* EWR-Phase 4
* Logs - R09P, R39P, R27P, R15P
* Independent computation (IC) method
* Top Rh was restricted by 30-35 Ohm.m, Bottom Rh was restricted by 1.5-3.0 Ohm.m,
* D2B was restricted by 5.0 m above / 5.0 m below the borehole.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/Inversion%20results.png?version=2&modificationDate=1600373875833&cacheVersion=1&api=v2&width=960&height=435)

---

# **Multi-layer Stochastic Resistivity Inversion**

The Multi-layer Resistivity Inversion requires additional license. For more information or to be set up with the demo please contact your account rep or [northamerica@rogii.com](mailto:northamerica@rogii.com)

Actual logs in an active well will be taken as an input for Resistivity Inversion.

In the MODE ribbon, go to **Resistivity -> Multi-layer Inversion.**

**Section 1**

* Select the **interpretation** if you want to continue calculations for existing inversion, or “Create new”
* Select **Vendor - Tool**
* Actual **logs** in Active well will be taken as an input. Match mnemonics with actual logs. StarSteer will try to match it automatically based on the name. Determine with logs you would like to use in inversion calculation

**Section 2**

* **Configure receiver spacing** as measured from your UDAR Tool. Enter spacing values as measured on the drill floor. More accurate spacings produce better forward models and inversion results.
* **Radio Buttons -** Choose between 1, 2, and 3 receivers. The maximum number of receivers available are based on the tool defined in Section 1. Set manual spacings between receivers.

  **Note:**

  The list of available logs in Section 1 will depend on the receiver spacing that the user has defined.

**Section 3**

* Choose **MD range** where you would like to calculate res inversion
* **Interval length** – the shorter it is, the more sections you will get in the inversion EM. It is recommended to use 1m / 3 ft interval. However, the longer it will take for calculations
* **Sliding window** – Inversion will take into account the adjacent data. It is recommended to use no more than 2m / 6 ft

**Section 4**

* **Layer count** – maximum layer count for each model. Best practice – limit layers to 3-4 if you do not expect more. This will increate calculation speed
* **Res range** – by reducing the resistivity range to expected values, it will allow inversion to find and prioritize better models faster
* **Anisotropy** – define anisotropy value if you expect any. If you are unsure if formation is anisotropic, run inversion without it (default 1)

**Section 5**

* **Speed Setting**- Multi-layer inversion includes a speed setting. Express mode accelerates processing by up to 50× (DAR) or 10× (UDAR),

**Section 6**

* **Start/Stop** inversion. You can also **Resume** to continue calculations for the existing one

**Section 7**

* **Processing**. Choose between Local Processing or use an outside server in the **Server Settings** menu.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2025-9-9_7-59-32.png?version=1&modificationDate=1757426373891&cacheVersion=1&api=v2&width=1321&height=148)

## **Resistivity as a Service (RaaS)**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2023-5-19_10-45-9.png?version=1&modificationDate=1684514711444&cacheVersion=1&api=v2&width=385&height=163)

Rogii offers **resistivity server integration**, or **RaaS** (Resistivity as a Service), allowing users to send stochastic inversion calculations directly from StarSteer to a devoted resistivity server. This ensures faster computing time, and more importantly, keeps the user's personal computer running fast. The high-performance computer (HPC) specifications are listed below. Each HPC has the same configuration:

**AMD EPYC 96 Cores, 256GB RAM**  
  
  
  
  
  
  
  
**And are named like:**  
  
  
  
  
  
  
  
**resistivity1.solo.cloud**  
  
  
  
  
  
  
  
**resistivtiy2.solo.cloud**  
  
  
  
  
  
  
  
**resistivity3.solo.cloud**

Depending on the complexity of the calculations and the data, it will take some time to calculate the Inversion with a given parameters. You will see the percentage remaining until the calculation is complete.

The results of a inversion calculation appears as several Earth Models in one interpretation in the object tree – each for different probabilities – P10, P50, P90 and Most\_Probable.

You will be able to display EM in cross-section or in TVT track

![Probabilities](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2021-9-17_15-33-29.png?version=1&modificationDate=1631914410518&cacheVersion=1&api=v2&width=619&height=224)

Example of Stochastic Inversion:

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1781498013/image2021-9-17_15-36-20.png?version=1&modificationDate=1631914582611&cacheVersion=1&api=v2&width=1149&height=676)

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
* AziTrak (Deep Azimuthal Resistivity Tool)
* VisiTrak 675 (Ultra-Deep Azimuthal Resistivity Tool)

**Halliburton**

* EWR
* EWR-M5
* EWR-Phase 4
* ADR (Deep Azimuthal Resistivity Tool)

**Schlumberger**

* CDR
* MCR
* ImPulse
* ARC
* PeriScope / PeriScopeHD (Deep Azimuthal Resistivity Tool)
* GeoSphere HD (Ultra-Deep Azimuthal Resistivity Tool)

**Weatherford**

* MFR
* MFR-PLUS
* GuideWave 4.75" (Deep Azimuthal Resistivity Tool)
* GuideWave 6.75" (Deep Azimuthal Resistivity Tool)

**Well Resolutions Technology**

* Boundary Tracker (Deep Azimuthal Resistivity Tool)

**Oliden**

* DartFusion (Deep Azimuthal Resistivity Tool)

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