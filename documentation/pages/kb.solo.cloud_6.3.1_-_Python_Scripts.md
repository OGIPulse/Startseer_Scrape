# ROGII | Help Resources

Source: https://kb.solo.cloud/6.3.1+-+Python+Scripts

Welcome to the Python Scripts page! Here we’ll go over and discuss everything related to scripts within Python. We’ll cover basic operations and useful StarSteer Object functions, how to use the pre-defined templates and performing calculations on StarSteer Objects.   
  
Quick access to any of the above-mentioned topics can be found by clicking on any of the links below.

---

## **Basic Operations and Useful StarSteer Object Functions**

In Python, we can perform any of the basic mathematical functions you'd expect to be able to do on a regular calculator, and more:

* Add:  +
* Subtract:  -
* Multiply:  \*
* Divide:  /
* Assign:  =
* Check if Greater Than/Less Than:  >, <, >=, <=
* Check if equivalent: ==

We can perform any of these operations on simple variables like numbers, but more importantly, we can use these same operations on most StarSteer Objects, like Logs (or even on specific cells within Logs).

Before we're able to perform any calculations on StarSteer Objects using the calculator, let's take a look at the steps we need to take to access a specific Object, as well as some useful functions that allow us to access the data within those objects, as well as create new Objects in our StarSteer project. For this exercise, we'll look at functions pertaining to Log Objects specifically, but remember to check the Syntax Folder for documentation on functions that can be used for any object in StarSteer.

Defining a new Log variable:

* myLog = Log()    #This creates a new, blank Log object, and assigns it to a variable named myLog

Copying a Log variable:

* myLogCopy = myLog.copy()    #This creates a copy of myLog and assigns it to a variable named myLogCopy

Calling an existing Log from the Object Tree:

* myLog = Wells[ActiveLateralName].Logs["GR"]    #This looks for the Log Object called GR in our Active Lateral Well and assigns it to the variable myLog

Changing the name of an existing Log from the Object Tree:

* myLog = Wells[ActiveLateralName].Logs[“GR”]  
  myLog.name = “GAMMA”

Now that we know how to create new Logs, and call specific Logs from the Object Tree, let's take a look at some useful functions that can be applied to Logs.

Create a new Log in the Object Tree:

* Logs.create(ActiveLateralName, "New Log", myLog)    #This creates a new Log Object under the Active Lateral Well. The new Object in the Tree is called "New Log" and it contains whatever was in our myLog variable

Edit an existing Log in the Object Tree:

* Logs.edit(ActiveLateralName, "New Log", myLog) #This edits an existing Log Object under the Active Lateral Well. The object called "Edited Log" is now modified to contain whatever was in our myLog variable

**Note:** Templates that created new logs have been addressed as it will now overwrite a log if it exists in a well.

Add a row to a Log variable:

* myMD = 10000    #Create a new variable called myMD which stores the integer 10000
* myValue = 150    #Create a new variable called myValue which stores the integer 150
* myLog.addRow(myMD, myValue)    #This adds a new row to our myLog variable with an md equal to the myMD variable (10000) and a value equal to the myValue variable (150).

  — OR —

* myLog.addRow(10000, 150)    #Alternatively, we can just list the md and value variables directly in the function call as numbers, and we don't need to define variables ahead of time.

Get a specific Log value based on the MD:

* myValue = myLog.valueByMD[10000]    #Checks the value stored in the myLog variable at an MD of 10000 and stores the value in the myValue variable

**Other Notes on Syntax:**

* Rename objects, e.g. Well["WellName"].Log["LogName"].name = "newName"
* for… loop will work with the same name objects.
* for… and len() methods take into account objects created while running the script.
* Set/get colors of supported objects, e.g. log.color = Color(0,0,0)

As mentioned before, this is really just the beginning of the multitude of various functions available for each StarSteer Object - be sure to check out the Syntax Folder!

---

## **Performing Calculations on StarSteer Objects**

As an example, let's go through 2 simple scripts to perform some potentially useful calculations.

First, let's take a look at how we would multiply an existing Log (say our GR Log) by a constant value, in order to scale all of the values in the Log up or down. To do this, we want to create a new Log in the Object Tree, with the name "Scaled GR", and a value of our original Log multiplied by a constant. So first we'll create a variable that contains the original Log, then create a new one that's been scaled:

* myLog = Well[ActiveLateralName].Logs["GR"]    #First we'll create a new variable named myLog that contains the "GR" Log from our Active Lateral Well.
* Logs.create(ActiveLateralName, "Scaled GR", myLog \* 2)    #Next we'll create a New Log in our Active Lateral Well with the name "Scaled GR", and a value of our original GR Log multiplied by 2.

You can see in Fig. 1 what the output of these 2 lines of code looks like. You'll notice also that I've put in a #Description at the beginning of the script, as well as #comments on each line. This is not required by any means but is very good practice to add comments and descriptions so that other users who didn't create the script can have some idea of what it does and how it functions. In Python, when we use the "#" symbol, any text that comes after it is grayed out and ignored by Python, so this allows us to write notes to ourselves without impacting the functionality of the script.

For our second example, let's write another quick script which bulk shifts our Structure\_map Grid down by 150 feet. To do this, we'll want to create a New Grid Object in our project which is equal to the existing grid, with a value of -150 added to it. We could make it such that we edit the existing Grid and overwrite it, but simply creating a new Grid and leaving our original one untouched seems safer. First, we'll create a variable that contains the original Grid, then create a new Grid that's been shifted:

* myGrid = Grids["Structure\_map"]    #First we'll create a new variable name myGrid that contains the original "Structure\_map" Grid.
* Grids.create("Structure\_shifted", myGrid - 150)    #Next we'll create a New Grid Object in our project with the name "Structure\_shifted" which contains the original Grid with all nodes having a value of 150 subtracted from their Z-value.

In Fig. 2 you can see the output of this process. Our original Grid is displayed as the Orange dashed line, with the new Gird showing up as the solid black line. As you can see, the new Grid mirrors the original Grid in every way, but has been shifted down by 150 feet.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2290942192/image-20200916-200800.png?version=1&modificationDate=1600286882932&cacheVersion=1&api=v2&width=573&height=255)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2290942192/image-20200916-200902.png?version=1&modificationDate=1600286944531&cacheVersion=1&api=v2&width=516&height=250)

---

## **Additional Functionality**

### **1. Create**

`ImageLogs.create(...)`  
`Interpretations.create(...)`  
`Logs.create(...)`  
`Grids.create(...)`  
`Polygons.create(...)`  
`Well["Well1"].Comments.create(...)`  
`Well["Well1"].WellPlans.create(...)`  
`Well["Well1"].Mudlogs.create(...)`  
`Well["Well1"].Images.create(...)`

A new objects is created, even if such a name already exists.

### **2. Edit**

`ImageLogs.edit(...)`  
`*Interpretations.create(...)`  
`Logs.edit(...)`  
`Grids.edit(...)`  
`Polygons.edit(...)`  
`Well["Well1"].Comments.edit(...)`  
`Well["Well1"].WellPlans.edit(...)`  
`Well["Well1"].Mudlogs.edit(...)`  
`Well["Well1"].Images.edit(...)`

No new object is created, but the existing object is replaced.

### **3. For… and len…**

|  |  |
| --- | --- |
| `Well["WellName"].Logs` | `len(Well["WellName"].Logs)` |
| `Well["WellName"].TopSets` | `len(Well["WellName"].TopSets["TopsetName"].Tops)` |
| `Well["WellName"].TargetLines` | `len(Well["WellName"].TargetLines)` |
| `Well["WellName"].Comments` | `len(Well["WellName"].Comments)` |
| `Well["WellName"].Interpretations` | `len(Well["WellName"].Interpretations)` |
| `Well["WellName"].WellPlans` | `len(Well["WellName"].WellPlans)` |
| `Well["WellName"].ImageLogs` | `len(Well["WellName"].ImageLogs)` |
| `Well["WellName"].Images` | `len(Well["WellName"].Images)` |
| `Wells` | `len(Wells)` |
| `Grids` | `len(Grids)` |
| `Polygons` | `len(Polygons)` |

### **4. Rename**

You can rename any object with Python, including:

ImageLog, Top, TopSet, TargetLine, Comments, Horizon, Interpretation, Well, WellPlan, Mudlog, Image, Grid, Polygon

Example:  
`Well["WellName"].Log["LogName"].name = "newName"`

### **5. Colors**

- Colors comparison  
`print(log.color == Color(255, 0, 128)) # == or != -> True/False`  
- Object colors set/get  
`oldColor = log.color # keep prev color`  
`log.color = Color(0,0,0) # black`

| **Object** | **Ribbon toolbar title** | **API Python** |
| --- | --- | --- |
| Lateral | Line SurveyPoints BitProjection | color (existed) basePointsColor (existed) bitProjectionColor |
| TypeWell | Line SurveyPoints | color (existed) basePointsColor (existed) |
| WellPlan | Line SurveyPoints Fill Corridor | color  basePointsColor  fillCorridorColor |
| Interpretation | BoundaryPoints | boundaryPointsColor |
| Segment | Color (see spreadsheet) | color |
| Horizon | Line Fill | color (existed) fillColor (existed) |
| Top | Color | color |
| Log | Line Point Solid color | color pointColor fillSolidColor |
| Polygon | Fill Line Point | setFillColor/getFillColor (existed) lineColor pointColor |
| Grid | Line Contour | lineColor contourColor |
| MudLog | Solid color (via separated logs)  Pattern | Via function set/getColor(logName or index) set/getPatternColor(logName or index) |
| TargetLine | Line Fill | color fillColor |
| Comments | Line Fill Font Color | color fillColor fontColor |
| EM | Line | color |

### **6. Discrete Log Palette**

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2290942192/image-20220425-162440.png?version=1&modificationDate=1650903882378&cacheVersion=1&api=v2&width=925&height=612)

## **Using the Pre-Defined Templates**

As was mentioned above, there are a number of pre-defined Templates for performing various useful calculations and analyses in StarSteer, so there's no need to write your own scripts to harness the power of Python! Let's take a look at how these Templates are set up, and how you can use them in your own projects.

**A:** Script Description - When Rogii creates a new Template, we'll include a detailed description of how the script functions and what data it takes as inputs and what data it outputs.

**B:** Inputs - This is the area where all of the inputs are defined. The inputs can be anything from constant values (numbers) to Objects from within your StarSteer project (such as Logs or Grids). If some of the inputs are Objects from your StarSteer project, you can drag and drop these Objects (one at a time or multiple at a time) directly from the Object Tree into the Script Editor window. This is the main area of the script the user will need to interact with.

**C:** Outputs - This is where we define the name of the output data. The inputs and outputs are generally the only portions of a script Template that the User needs to interact with.

**D:** Script Body - This is where the magic happens. If you're interested in seeing how the script calculates the outputs feel free to take a look, but alter the code here at your own peril!

Let's walk through the steps of how to use one of the Templates:

**Step 1:** Right-click in your script Inventory and create a "New Script". Then, copy the entirety of the text in one of the Templates, and paste it into the new script you just created. Feel free to rename it as well.

Tip: To import a new script, simply drag’n’drop your .ssscript file into the left pane of the Python window.

**Step 2:** READ THE DESCRIPTION! This description contains valuable information about how the script runs and if it has any requirements (such as units) or limitations. In order to avoid mistakes it's important to read the description and understand what the script is doing.

**Step 3**: Set up the inputs. Here is where you'll replace the input placeholders with your own Objects (in the case of the example, we'll replace them with our own Log Names). If the inputs are Objects from our StarSteer project, feel free to drag and drop those Objects into the Script Editor window on the appropriate line, and then delete the placeholder name. If appropriate, you can drag multiple objects into the script at once by bulk selecting them in the object tree (hold down the shift key and select the first and last object).

**Step 4**: Set up the output names - in this case we want to give a name to the new Log Object that will be output

**Step 5**: Click Run! Once everything is set up, you can simply click run and the script will execute and perform whatever calculations it's set up to do.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2290942192/image-20200916-201318.png?version=1&modificationDate=1600287200752&cacheVersion=1&api=v2&width=680&height=562)

---

## **Off to the Races!**

That's it! You're all set to start taking advantage of all the functionality of Python, and to start using the pre-defined templates to enhance your workflows!

---

## **2022.2 Syntax Enhancements** (Methods found in the Syntax Object tree)

* *Create Horizon from Tops* (Interpretations)

  + Example syntax:

    - # \*\*\* Create horizon from Top \*\*\*

      top = Wells[InputWellName].TopSets["Topset  
      myInterpretation.createHorizonFromTop(top)
* *EarthModel update (Interpretations)*

  + Example syntax:

    - # \*\*\* Update EarthModel after adding sections or layers in a script \*\*\*

      InputEarthModel.update()
* *Trajectory edit* (Interpretations)

  + Example syntax:

    - # \*\*\* Add, edit, delete well trajectory points \*\*\*  
      InputWell.editRow(md, incl, azim)

## **2023.2 Python Improvements**

* Python scripting now supports **accessing folders and object tree structure** to create custom scripts for tidying complex projects.
* New Methods to **Create, Delete, or Copy a target line**.
* New Method for Extension to Well Plan.

**Python Scripts**

* New script **‘Export Typewell Data’**.
* Existing scripts have been updated and enhanced.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/2290942192/Python_Improvements.png?version=1&modificationDate=1697210440759&cacheVersion=1&api=v2&width=403&height=331)