# ROGII | Help Resources

Source: https://kb.solo.cloud/TLog+Gas+Lag+Calculator+How+to+Configure+and+Use

[TLog](/TLog)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

TLog Gas Lag Calculator — How to Configure and Use

# Overview

The Gas Lag Calculator in TLog computes Gas Lag (time and depth shift) so gas curves received via WITS0/EDR are displayed at the depth where the gas originated. It combines live rig data (Depth, ROP, SPM/Flow) with static wellbore, drillstring, and pump parameters that you enter. The resulting lag-corrected depth index is applied to gas curves for on-screen display and can be streamed or relayed via WITS0 Output.

Prerequisites: **TLog 26.2.0** or later with WITS0 acquisition configured; access to mudlogging/EDR channels: Hole Depth (0110), Pump Stroke Rates (0123/0124/0125) and/or Flow (0130), and gas data (GAS).

# Accessing the Gas Lag Calculator

1. Open TLog and load your well project.
2. Go to the top bar Setup menu and select Lag Calculator.
3. The Lag Calculator window shows three editable blocks (Wellbore, Drillstring, Pumps) and a read-only Status/Result block.

![image-20260509-191613.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6126272571/image-20260509-191613.png?version=1&modificationDate=1778354175625&cacheVersion=1&api=v2&width=760&height=446)

# Concepts and Data Used

* Live data (WITS/EDR): Hole Depth (0110), ROP, Time, Pump SPM (code 0123, 0124 or 0125); optionally Flow In with code 0130.
* Static inputs (manual): Wellbore geometry (Casing/Liner/Open Hole), Drillstring geometry (BHA/Collars/Pipe), Pump parameters, Surface Lag Time, optional Washout(%) for Open Hole.
* Output: Downhole Lag Time, Total Lag Time, Depth Shift (MD Lag), Lag MD (corrected depth), Lag in Strokes, plus a status indicator showing whether recalculation is required.

# Step-by-Step Setup

## 1. Wellbore Geometry

Enter inner diameter and length for each section. Use Washout(%) only for the Open Hole.

* Casing/Liners: Enter the Inner Diameter (ID) and Length. These usually stay the same as you drill.
* Open Hole: Enter the bit size for ID.

  + Note: Length is auto-derived from current Hole Depth
  + Washout (%): if the hole is “beaten out” and larger than the bit, enter the percentage here (e.g 10%). This tells TLog to consider there is more mud (and more lag) in that section.

Typical case is one Casing + one Open Hole. Complex telescopic strings may have multiple casings/liners above a single Open Hole.

## 2. Drillstring Geometry Section

Provide Outside Diameter (OD) and length for Bottom Hole Assembly (BHA) and Drill Collars. Drill Pipe length is calculated automatically:

> Drill Pipe Length = Current Hole Depth − Σ(lengths of all fixed BHA and Collar sections)

* BHA/Collars: Enter the OD and total length of BHA.
* Drill Pipe: just enter the OD. TLog calculates the length for you by subtracting the BHA from the current depth

## 3. Configure Pumps

For each surface pump (up to three):

* SPM (stroke per minute): how fast the pump is cycling - pulled live from WITS channels (0123, 0124 or 0125) when available
* Output: the amount of fluid moved every time the pump completes one single stroke

  + Direct: direct enter if known. (the rig pump’s sheet…)
  + By geometry: enter the pump’s Stroke Diameter + Stroke Length.
* Efficiency: Usually set between 95%-98%. If the pumps are old, this might be lower.
* Mark the pump “On Hole” when it contributes to flow. Only active pumps with SPM > 0 should be included.
* Enter “Surface Lag Time (minutes)” to account for sample line/degasser transit on surface.

If WITS 0130 channel (Flow In, GPM) is available, TLog can use it as the total flow. Otherwise it sums each pump’s SPM × Output × Efficiency.

## 4. Save and Calculate

* After editing any static field, click Save. A status “Recalculation required” will appear.
* Click Calculate to run immediately, or wait for the next chromatograph/gas packet — TLog auto-recalculates on gas data arrival.

Best practice: Save after any change in hole size, BHA/collars, or pump parameters. Recalculate before relying on lag-corrected displays or streaming.

# How the Calculation Works (What TLog Computes)

## 1) Pump Output (Stroke Volume)

* Direct entry: use your rig-verified bbl/strk.
* From geometry: derive stroke volume using stroke diameter and stroke length. Efficiency is applied later in flow.

## 2) Flow Rate

* If WITS 0130 is available, convert GPM to bbl/min and use as total flow.
* Else sum per-pump flow: Flow\_i = SPM\_i × bbl/strk\_i × (Efficiency\_i/100); Total Flow = Σ Flow\_i.

## 3) Annular Volume

* Gross hole volume from all wellbore sections (with washout on Open Hole).
* Minus drillstring displacement from BHA, Collars, and Drill Pipe sections.
* Incremental volume per foot is based on Open Hole ID and Drill Pipe OD (the only lengths changing with depth).

## 4) Downhole and Total Lag

* Downhole Lag Time = Annular Volume / Total Flow Rate.
* Total Lag Time = Downhole Lag Time + Surface Lag Time.
* Depth Shift (MD Lag) = (ROP/60) × Total Lag Time; Lag MD = Hole Depth − Depth Shift.

Streaming-robust algorithm notes

In streaming mode TLog accumulates per-frame pumped volume from SPM and pump volume (or from Flow 0130) and walks back in time until the accumulated volume matches or exceeds the annular volume. The time delta to that frame is the Downhole Lag Time. Then it finds the corresponding Hole Depth at that time to compute Lag MD precisely.

# Applying Lag in TLog

* Display: Gas curves (Total Gas, Chromats) plot versus Lag MD for correct depth alignment.
* Streaming: Choose corrected indexing when streaming gas data to Solo Cloud or other consumers.
* WITS0 Output Relay: Enable corrected mode to transmit lag-adjusted gas depth and, optionally, the lag values.

# UI Reference

## Status Panel

* Current Depth (Hole Depth 0110), Current ROP.
* Status: “Actual” or “Recalculation required.”

## Results Panel

* Annular Volume (bbl)
* Incremental Volume per Foot (bbl/ft)
* Flow Rate (bbl/min)
* Downhole Lag Time (min)
* Total Lag Time (min)
* Depth Shift (ft)
* Lag MD (ft)
* Lag in Strokes (per pump)

# Tips, Validation, and Common Pitfalls

* Always verify pump bbl/strk with rig documentation; efficiency often 95–100% but varies.
* Open Hole length is driven by live Hole Depth. If your casing/liner lengths are incorrect, Drill Pipe auto-length and volumes will be wrong.
* Multiple pumps can be active simultaneously; ensure On Hole is checked only for contributing pumps.
* 0130 Flow is totalized; it does not indicate which pumps are running. If individual pump behavior matters, prefer 0123/0124/0125 with per-pump volumes.
* Unit conversions: In metric projects, ensure pump output provided in L/min or L/hr is correctly converted to bbl/min prior to lag time calculation.

If you change any static parameter and do not recalculate, TLog will show “Recalculation required.” Calculations will update automatically on the next gas data packet, but until then, displayed lag may be stale.

# Troubleshooting

* Check that you clicked Save and then Calculate (or waited for the next gas packet).
* Confirm live channels: Hole Depth 0110 and either SPM 0123/0124/0125 or Flow 0130 are updating.
* Recheck Open Hole ID and Drill Pipe OD; verify washout% and BHA/Collar lengths.
* Confirm pump bbl/strk and efficiency values; compare with rig pump charts.
* Ensure pumps marked On Hole; verify SPM > 0; confirm nonzero bbl/strk and efficiency.
* Verify corrected index (Lag MD) is selected in your streaming/export configuration.

# FAQs

When does TLog recalculate lag?

On each incoming packet from the chromatograph/gas stream. You can also trigger a manual recalculation with the Calculate button after saving parameter changes.

Is lag applied to non-gas sensors?

No. Lag correction here targets gas data (e.g., Total Gas and chromatograph components). Cutting lag or other sensor-specific lags are out of scope.

What if only Flow 0130 is available?

TLog uses Flow 0130 as total flow (converted to bbl/min). You cannot infer the number of active pumps from 0130 alone; per-pump details are not required for lag when 0130 is present.

# Release Notes and Version Behavior

* 26.2.0: new top bar Setup menu includes Lag Calculator, gas curves can be shifted to correct depth based on lag settings.
* Metric projects: Ensure pump outputs in L/min or L/hr are converted so Downhole Lag Time is correct.