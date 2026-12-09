# ROGII | Help Resources

Source: https://kb.solo.cloud/StarSim

[StarSteer /](/StarSteer) [Python Script Database](/Python+Script+Database)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

StarSim

Conventionally, training methods consisted of re-steering old wells. Our Geosteering Simulator is designed to represent a real-time environment providing users with hands-on experience and understanding of the decision-making process.

[Watch](/StarSim,+Geosteering+Simulator:+January+16,+2020) the January 16th, 2020 StarSim [**webinar**](/StarSim+Geosteering+Simulator+January+16+2020) where we go through the process of creating a model and using the simulator.

### Requirements:

1. Verify that you have the latest version of StarSteer (2019.4.1 minimum)
2. Verify that your python libraries are installed (numpy) (Plotly 3.7 minimum, [which can be downloaded at this link](https://software.rogii.com/Python/PythonVisualizationInstallation37.zip))
3. A pre-steered project will be required to build a simulator model
4. The StarSim scripts: available in your Python module. (You may [download the most updated versions here](/StarSim+Scripts))

### Table of Contents:

---

## A. Creating A Geosim Model:

If you already have a GeosimModel and TargetModel you may navigate directly to step C

StarSim requires a model to run the simulator. You may turn any StarSteer project into a GeosimModel by simply using our GeosimModel script. To run the GoesimModel script you will the following in a project:

* A well and interpretation along with:

  + Survey data
  + Logs (compatible with multiple logs including image logs)
  + Two target horizons (top and base)
* A Typewell with the following:

  + Logs
  + A Topset that Includes your tops used to create your target horizons

### Once you have a project with all the items above proceed as follows:

1. Open up Python and locate the GeosimModel Script

2. Set the desired well and interpretation as active

3. Define two horizons to be your target top and base (Preferably,

these should have made from their own Tops in the type well)

```
refHorizonName = "Base Target"
refSecondHorizonName = "Top Target"
```

4. Define your Typewell name

```
modelWellName = "TW1"
```

5. Define your reference Topset name (same location as target tops)

```
modelRefTopsetName = "Topset1"
```

6. Define your target base (top)

```
modelRefTopName = "Base Target"
```

7. Define your target top (top)

```
modelSecondRefTopName = "Top Target"
```

8. Define your typewell logs

```
modelLogNameList = ["GR", ]
```

9. Define your project units (Feet = True, Meters = False)

```
Imperial = True
```

10. Set your “up” and “down” range.

The up-range represents the number of units above your target that will be used for the model. The same is true with the downrange, they are the number of units below your target base that will be used for the model. The larger the range is, the larger your model will become.

```
upRange = 200
downRange = 100
```

11. Set your step Md

The same is true when setting a stepMd in regards to file size

```
stepMd = 2
```

12. Specify the file path that you wish to save your GeosimModel at.

*Keep in mind your TargetModel will have to be saved in the same location.*

*Ensure to type “/” symbol instead of “\” when entering a file path*

```
outputFolder = "C:/Users/User1/Desktop/Simulator/"
```

13. Run the script and check for the “Done” message in the bottom console

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1526333479/image-20191108-204314.png?version=1&modificationDate=1573245796765&cacheVersion=1&api=v2)

---

## B. Creating A TargetsimModel:

The TargetsimModel is used to calculate the percentage in zone once the StarSim model has been geosteered. This script is relatively short and easy to use.

1. Open up Python and locate the TargetsimModel Script

2. Verify the desired well and interpretation are active

3. Define two horizons to be your target top and base (Preferably,

these should have made from their own Tops in the type well)

```
topHorizonName = "Top Target"
bottomHorizonName = "Base Target"
```

4. Specify the file path that you wish to save your GeosimModel at.

*Keep in mind your TargetModel will have to be saved in the same location.*

*Ensure to type “/” symbol instead of “\” when entering a file path*

```
outputFolder = "C:/Users/User1/Desktop/Simulator/"
```

5. Run the script and check for the “Done” message in the bottom console

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1526333479/image-20191108-205126.png?version=1&modificationDate=1573246289019&cacheVersion=1&api=v2)

---

## C. Setting-Up StarSim:

Once you have a project with the GeosimModel and TargetsimModel, you are ready to begin a geosteering simulation with StarSim. Before we begin to use it, we must define our inputs. If the inputs have been completed navigate to the last section of this page.

1. Locate the StarSim Script in the Python module

2. Specify the location of the GeosimModel and TargetsimModel .csv file by replacing the current path in quotation marks.

You may use either line of code to specify the file path location. The first line of code will automatically get your user folder path and only the path in the quotation marks will be replaced.

Example *C:/Users/User1*

The second line is the direct file path location

*Ensure to type “/” symbol instead of “\” when entering a file path*

```
modelFolder = str( Path.home() )+"/Desktop/Exercize 4 - Simulator/Models
```

OR

```
modelFolder = "C:/Users/User1/Desktop/Simulator/"
```

3. Define the name of your GeosimModel .csv file

```
simulatormodel = "2404 2HU_GR_GeoSim_Model.csv"
```

4. Define the name of your TargetsimModel .csv file

```
answermodel = "2404 2HU_GeoSimTarget.csv"
```

5. Define your well name and Target Line (You can create a target line by right-clicking on the well and selecting New> Target line)

```
wells = [["2404_geosim -- WFCP A", "Target Line1"]]
```

6. Define your log and image log (optional.)

```
logs = [["GR", modelFolder + simulatormodel ],]
imageLogs = [["AziGR", modelFolder + simulatormodel ],]
```

7. Adjust your variables as desired/needed

```
# Noise added to log (Gauss distribution)
kk = 0.8
sigma = 20
# Log and Image log sample rate
step = 1
# Extend trajectory by
mdRange = 100
# Simulator Model VS limit
vsLimit = 7499
# Project units (Foot = True, Metric = False)
isFoot = True
# Distance from bit to MWD sensor
dolotoShift = 30 if isFoot else 10
# Well Diameter used in Image Log modelling. It is recommended to keep as default
WellDiameter = 0.8 if isFoot else 0.27
```

8. You are now ready to Steer. At this point, you may save the project as thus the next time you run the simulator, you can start at this place. (Note if the file path is changed, it will need updating the file path)

---

## D. Operating StarSim:

Hint: You may decrease the size of your python module and move it aside as you will need it in every step

1. Select your target tool (right-click - select edit target)

   ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1526333479/image-20191109-233634.png?version=1&modificationDate=1573342596950&cacheVersion=1&api=v2&width=102&height=110)
2. Adjust the target line to plan your path forward

   ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1526333479/image-20191109-234104.png?version=1&modificationDate=1573342868391&cacheVersion=1&api=v2&width=306&height=164)
3. Select run on the python module
4. Geosteer the well

   ![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1526333479/image-20191110-000348.png?version=1&modificationDate=1573344231617&cacheVersion=1&api=v2&width=306&height=161)
5. Re-adjust your target line
6. Repeat steps 3-5 until you reach TD