# ROGII | Help Resources

Source: https://kb.solo.cloud/ROP+Heatmap

## Overview

The ROP Heatmap is a visualization feature in StarLite Web that fills the active well's horizons with a gradient color based on the **median ROP of selected offset wells**. It helps users identify fast-drilling zones (ROP sweetspots) relative to geological horizons, enabling better steering decisions during drilling operations.

Currently, the ROP heatmap does **not** use any data from the active lateral well — only offset well data. This will be updated in the future

## Prerequisites

For the ROP Heatmap to calculate, **all** of the following must be true:

1. The **active well** and desired **offset wells** must have **Starred Interpretations** in StarSteer
2. Offset wells must be in the **same Solo project**
3. Offset wells must have **time traces streamed through Solo Feed** in the past
4. The active well and offset wells must have **matching horizon names** for at least the desired target — StarLite fills between horizons with matching names

## How to Enable

1. Open a lateral in StarLite Web
2. In the **Group Tree**, locate the **ROP Heatmap** category
3. Toggle the **ROP Heatmap** checkbox on
4. Use the **Offset slider** in the Object Tree to adjust the search radius for offset wells. Increase to find more available wells
5. Toggle individual offset wells on/off to include or exclude them from the calculation

![image-20260612-160908.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6239027208/image-20260612-160908.png?version=1&modificationDate=1781280548770&cacheVersion=1&api=v2&width=676&height=332)

## How It Works

* The heatmap collects ROP data from selected offset wells
* Data is displayed from **75° inclination onward** in the lateral
* StarLite matches horizon names between the active and offset wells, and fills those matching horizons
* Offset wells turned on from the Group Tree will fill **any target drilled in those offset wells**, whether or not it is the same target as the active lateral
* ROP values are aggregated using a **median calculation per TVT bin**
* **Sliding intervals are automatically removed** — slides are determined using a rig activity algorithm based on streaming time trace data

## Interpreting the Heatmap

* The color gradient represents relative ROP values **within each horizon**
* **Hover tooltip** shows: TVD, Median ROP, and a percentage indicating deviation from the average ROP at that depth

ROP heatmap legend is interactive. Hovering over the bar will show changes in the heatmap immediately

[Your browser does not support the HTML5 video element](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6239027208/2026-06-12_10-12-06.mp4)

## Troubleshooting

| Issue | Cause | Solution |
| --- | --- | --- |
| No offset wells available | Offset wells don't meet prerequisites | Ensure offsets have Starred Interpretations, are in the same Solo project, and have time traces streamed via Solo Feed |
| Heatmap not filling expected horizons | Horizon names don't match between active and offset wells | Verify horizon names match exactly in both active and offset well interpretations |
| Too few offset wells listed | Search radius too small | Increase the Offset slider |