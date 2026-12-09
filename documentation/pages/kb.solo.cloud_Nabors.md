# ROGII | Help Resources

Source: https://kb.solo.cloud/Nabors

[Integrations](/Integrations)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Nabors

## Overview

The StarSteer–SmartNAV® integration provides a real-time, API-driven data exchange that synchronizes geoscience and drilling workflows. The integration ensures target definition, trajectory planning, and execution guidance remain continuously aligned throughout drilling operations.

![image-20260107-092733.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5662244868/image-20260107-092733.png?version=1&modificationDate=1767778056647&cacheVersion=1&api=v2&width=750&height=532)

## System Architecture

The integration is implemented through a secure backend API that enables real-time data synchronization between the following systems:

* **StarSteer (Rogii)** : Target line creation, geosteering visualization, and geological interpretation
* **SmartNAV® (Nabors)** : Trajectory optimization, slide/rotation recommendation, and drilling execution guidance
* **Solo Cloud** : Source system for relevant operational and subsurface data

Data exchange is automated and event-driven, eliminating manual updates and file-based transfers.

## Data Objects Synchronized

The following data elements are exchanged in real time between StarSteer and SmartNAV®:

* Target line geometry
* Geological tops and markers
* Proposed well path trajectory
* Slide and rotation interval predictions

All updates are propagated immediately to ensure consistency across systems.

## Operational Workflow

1. A geologist defines and finalizes a target line in **StarSteer**
2. Target line and associated geological data are transmitted to **SmartNAV®** via backend API
3. **SmartNAV®** processes the incoming data and generates an optimized drilling trajectory

   * Trajectory is constrained to the target line
   * Includes recommended slide and rotation intervals
4. The proposed well path is returned to **StarSteer** for visualization and validation
5. Updates to the target line or geological interpretation trigger automatic re-synchronization

## Feedback and Collaboration Loop

* Enables a continuous feedback loop between geologists, directional drillers, and drilling engineers
* Reduces latency between target updates and drilling response
* Supports rapid iteration when geological or operational conditions change

## Resulting Capabilities

The integration enables tighter coupling between geosteering decisions and drilling execution, improving trajectory accuracy, reducing rework, and supporting more predictable well delivery.