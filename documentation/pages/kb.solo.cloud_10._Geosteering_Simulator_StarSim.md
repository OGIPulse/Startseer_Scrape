# ROGII | Help Resources

Source: https://kb.solo.cloud/10.+Geosteering+Simulator+StarSim

[StarSteer /](/StarSteer) [StarSteer Manual](/StarSteer+Manual)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

10. Geosteering Simulator (StarSim)

# Introduction

---

With **StarSim**, all StarSteer users have the ability to simulate any completed well of their choosing! The Geosteering Simulator (also known as StarSim) is designed to represent a real-time geosteering environment, providing users with hands-on experience and real-time decision-making skills. It can be used to prepare for an upcoming well or act as the perfect training tool for new team members. Traditional training methods often consisted of re-steering/back-steering old wells in StarSteer, which doesn’t offer the full experience of steering a well. This guide is intended to allow you to create your own simulator project from scratch!

---

# Project Setup

## Pre-requisites:

1. Make sure the latest version of the Python Libraries are installed. Download them [**here**](/Installing+and+Troubleshooting+the+ROGII+Plotly+Package)
2. A well that has been pre-steered with your Final/Answer interpretation. Any well names with an underscore (“\_”) or back/forward slashes (“/”) will cause StarSim not to run. Underscores should be replaced with a dash (“-”), or other.
3. Current StarSim scripts. If you’re using the newest StarSteer release, these are included in the ‘Geosteering Simulator’ templates folder in the Python calculator. Otherwise, you can find the most recent scripts.

## Organizing Your StarSteer Project

1. Start with a pre-steered well that you wish to simulate. For simplicity's sake, we recommend that you start with a single well in your StarSteer project.
2. The well should have a completed “Final” interpretation that will later become the Answer Key to your simulated well. This interpretation can have any name.
3. Log curves we intend to model should exist in a linked Typewell. If no typewell log data exists, we cannot model that curve along our lateral well. The most common log we will model is GR. Additional curves can be modeled with some additional steps, outlined in a section below.

---

# Geosteering Simulator Python Scripts

---

In order to create models and run a simulation, we will use StarSteer’s [**Python Calculator.**](#)

To set up the necessary scripts, follow the steps below:

1. Navigate to the Python tab and click ‘Python’ to open the calculator.
2. Under the Templates folder, expand open the Geosteering Simulator folder.
3. Copy all 4 scripts.
4. Paste all scripts below. This will allow us to edit each script as we follow the steps in the sections below.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221004-161730.png?version=1&modificationDate=1664900252521&cacheVersion=1&api=v2)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221004-161735.png?version=1&modificationDate=1664900256775&cacheVersion=1&api=v2)

## Model Generator

---

### Model Project

Once your well has been steered and you’re happy with your geosteering interpretation, the **Model Generator** script can be run.

---

## Answer Model

---

---

## Well Cutting

---

---

## StarSim Script

---

Before we set up the StarSim script, let’s spend some time making sure our Sim Project is in order before we continue.

### Sim Project Setup

1. Ensure your lateral logs and typewell logs are all turned on and visible in your vertical tracks.
2. Create a **Target Line** under your well.

   1. Set the max DLS for your target line extension you’ll be using for landing.
   2. Click ‘Edit target’ and set your Target Line near your landing zone.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221013-162017.png?version=1&modificationDate=1665678019530&cacheVersion=1&api=v2&width=512&height=399)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221013-162424.png?version=1&modificationDate=1665678265696&cacheVersion=1&api=v2&width=340&height=454)

3. Turn on some **horizon extension** (optional). This can be done by highlighting your interpretation, clicking on the Interpretation Format Tab, and setting an extension length.

4. Enter **Geosteering Mode**. Adjust your interpretation before we start pushing new data and landing the well.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221013-162952.png?version=1&modificationDate=1665678594615&cacheVersion=1&api=v2&width=680&height=233)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3874193420/image-20221013-163213.png?version=1&modificationDate=1665678735074&cacheVersion=1&api=v2)

---

---

## **Running the Simulator**

---