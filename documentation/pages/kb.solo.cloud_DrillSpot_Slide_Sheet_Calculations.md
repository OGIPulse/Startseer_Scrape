# ROGII | Help Resources

Source: https://kb.solo.cloud/DrillSpot+Slide+Sheet+Calculations

[DrillSpot /](/DrillSpot) [Archive (old articles)](/Archive+old+articles)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

DrillSpot Slide Sheet Calculations

Slide sheet Calculator - a calculator that performs calculations during directional drilling.

Slide sheet is a summary table of drilling modes describing directional drilling operations. A slide sheet is usually collected within one run of the assembly. It includes intervals of drilling by slide/oscillation or rotary, drilling parameters, tool face, and also calculated values ​​of obtained curvature intensities from trajectory measurements (DLS, RTA, Motor Yield). Historically, slide sheets are filled by directional drillers and are one of the reporting documents during drilling.

It is used to evaluate the operation of assemblies and equipment during directional drilling, during the investigation of incidents related to failure to achieve build angle and/or failure to follow the planned trajectory, etc.

Since DrillSpot contains all the data that is filled in the slide sheets manually, the robot automates the collection of this data.

## Calculation Equation

Input data: RAC time data + curves for indices: Hole depth, GTF, MTF, RPM, Torque, WOB, Flow in (or SPMs), SPP, ROP, Diff Pressure for averaging, and also the trajectory from Solo. Later - measurement

![image-20240313-122001.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-122001.png?version=1&modificationDate=1746544463523&cacheVersion=1&api=v2&width=1076&height=488)

## Starting the Calculator

In real life, slide sheets use telemetry measurements in their work, but we do not control what measurements are used in Solo as a trajectory: interpolated (at 10/30 feet or meters), actual MWD points, or corrected by other services.

Therefore, **the trigger for recalculating the slide sheet** is any change in the trajectory (or adding a new measurement point). And also recalculating the RAC robot

In real time, drilling in depth is always ahead of the received measurement points / (in time). For example, at 15:00 the last measurement point is 2760 m, the bottomhole (drilled) is at a depth of 3000 m - accordingly, the RAC calculation is performed up to 3000 m. The slide sheet robot is also designed for up to 3000 m. At 15:15, a measurement arrived at a depth of 2790 m, so the robot recalculation must also be performed **starting from the previous measurement point, i.e. from 2760 m to the bottomhole of 3000 m.** The previous points, in the absence of changes in RAC and trajectory, are left unchanged.

**Version 1**

Calculation trigger - streaming trajectory from Feed (new points / trajectory update / new source)

**Data Model**

```
[{
  "start": "YYYY-MM-DDTHH:MM:SSZ", 
  "end": "YYYY-MM-DDTHH:MM:SSZ", 
  "start_depth": "123", [м]
  "end_depth": "125",[м]
  "value": "1",                        - 0 - NaN; 1 - drilling interval
  "attributes": {
    "Mode": rotary,                    - Drilling mode
    "Distance": 2,                     - Distance Drilled [m]
    "ROP": 8.3,                        - Rate of Penetration [m/s]
    "WOB": 92432.8,                    - Weight on Bit [kgf]
    "MFI": 92432.8,                    - Mud flow Rate [м3/с]
    "Diff_P": 92432.8,                 - Differential Pressure [Pa]
    "RPM": 92432.8,                    - Rotory Speed [RPM]
    "GTF": 92432.8,                    - Average Tool Face Angle [°]
    "GTF Effective": 2,                - Effective Tool Face Angle [°]
    "Svy_MD": 2,                       - Measured Depth of Survey [м]
    "Inc": 75,                         - Inclination Angle [°]
    "Az": 182,                         - Azimuth Angle [°]
    "TVD": 1500,                       - True Vertical Depth [м]
    "DLS": 1.5,                        - Dog Leg Severity [°/м]
    "BR": 12,                          - Build Rate [°/м]
    "TR": 2,                           - Turn Rate [°/м]
    "MY": 2,                           - Motor Yield [°/м]
  }
}]
```

## Calculation formulas in slide sheets

### Dogleg Severity, DLS

Calculated between 2 measurement points.

![image-20240313-084309.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-084309.png?version=1&modificationDate=1746544463547&cacheVersion=1&api=v2&width=675&height=78)

*Lubinsky's calculation formula (radius of curvature)*

DL dogleg in radians

where I 1 , I 2 - Zenith angle (incl) at the measurement points in radians

A 1 , A 2 - Azimuth angle (azim) at measurement points in radians

![image-20240313-085649.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-085649.png?version=1&modificationDate=1746544463552&cacheVersion=1&api=v2&width=352&height=87)

in the robot in deg/m, (\*in reports in project units translation to deg/30 m or deg/100 ft depending on the project unit on the front/in powerBI)

### Calculated position of the deflector, TF effective

Calculated between 2 measurement points.

An effective toolface is essentially a calculated toolface between measurements (“how it turned out”).

Будущий виджет тулфейса (\*метрика стабильности)

![image-20240313-091947.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-091947.png?version=1&modificationDate=1746544463557&cacheVersion=1&api=v2&width=760&height=205)

![image-20240313-092651.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-092651.png?version=1&modificationDate=1746544463563&cacheVersion=1&api=v2&width=415&height=180)

To obtain the TF direction, it is necessary to compare the azimuths between measurements - in case of increase - “+”, decrease “-”

## Rotary Trend Analysis (RTA)

Rotor trend analysis is needed to assess the stability of the BHA - i.e. the ability to drill smoothly while rotating, without arbitrary angle changes. **It is considered only if there are no sliding/oscillating intervals between 2 measurement stations.**

### The rate at which the rotor gains angle.

![image-20240313-093129.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-093129.png?version=1&modificationDate=1746544463567&cacheVersion=1&api=v2&width=314&height=107)

where I 1 , I 2 - Zenith angle (incl) at the measurement points in radians

*\*in reports in project units conversion to degrees/30 m or degrees/100 ft depending on the project unit on the frontend/in powerBI*

### The intensity of the rotation angle in the rotor. Turn rate

![image-20240313-093304.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-093304.png?version=1&modificationDate=1746544463573&cacheVersion=1&api=v2&width=300&height=98)

where A 1 , A 2 - Azimuth angle (azim) at the measurement points in radians

*\*in reports in project units conversion to degrees/30 m or degrees/100 ft depending on the project unit on the frontend/in powerBI*

## Analysis of maximum intensity of VZD, Motor Yield, deg/m

MY [motor yield] is the maximum possible theoretical motor yield. **It is considered only if there are sliding/oscillating intervals between 2 measurement stations.**

![image-20240313-093932.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-093932.png?version=1&modificationDate=1746544463577&cacheVersion=1&api=v2&width=353&height=78)

Total Slide Length - Length of all directional drilling (22 and 23 status) between measurement points

\*in reports in project units conversion to degrees/30 m or degrees/100 ft depending on the project unit on the frontend/in powerBI

## Average parameters (GTF, MTF, RPM, WOB, SPP & others)

The averaging of values ​​for the slide/rotor interval is based on the time-weighted average values ​​for the face depth index:

![image-20240313-124229.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20240313-124229.png?version=1&modificationDate=1746544463582&cacheVersion=1&api=v2&width=688&height=145)

## Export Slide

1. Select well from the top hearder
2. Select Export
3. Click Export slide sheet

A slide sheet in .xls format will download

Open the file to view the slides sheet

![image-20250505-152347.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20250505-152347.png?version=1&modificationDate=1773640777769&cacheVersion=1&api=v2&width=356&height=221)![image-20250505-152614.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5140676655/image-20250505-152614.png?version=1&modificationDate=1773640777808&cacheVersion=1&api=v2&width=371&height=105)