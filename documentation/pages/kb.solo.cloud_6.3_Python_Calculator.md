# ROGII | Help Resources

Source: https://kb.solo.cloud/6.3+Python+Calculator

[StarSteer /](/StarSteer) [StarSteer Manual /](/StarSteer+Manual) [6. Additional Features](/6.+Additional+Features)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

6.3 Python Calculator

# **Introduction**

---

In StarSteer, we have access to a fully embedded Python Script Editor, which functions as a calculator and much more. In this section, we'll go over some basics of Python, navigating through the Editor and some of the Editor tools and functionality. In section 6.3.1 Python scripts, we go more in-depth with Python and cover  
variable types, StarSteer Objects that can be called and manipulated.   
  
Lastly, section 6.3.1 wraps up with some straightforward calculations in the editor in order to make useful changes to our data in StarSteer - things like multiplying or dividing Log Objects by constant values, or other Logs and applying bulk shifts to our Structural Grids. And finally, we'll take a look at some of the Templates provided in StarSteer to perform more complex calculations and how to go about setting up and using these Templates.

A quick overview and reference to any of the topics and headers in this section can be found below.

# **Navigating the Editor**

---

**A:** Syntax Folder - This folder contains a section for each type of StarSteer Object that can be called upon when writing new scripts. These functions can be used to retrieve or alter data specific to each object (such as Log values, or Well Trajectory values), or create new Objects. As you can see based on the Syntax Folder, we can use the Python Editor to access and manipulate data for virtually any Object Type in StarSteer. If you'd like to create your own custom scripts, this Syntax Folder will be a great resource!

**B:** Template Folder - This is where all of the pre-built Scripts provided by Rogii are kept, they range from Log operations like splicing 2 Logs together or bulk shifting them all the way to more advanced scripts that can output graphs and analyses of your Wells and Interpretations.

**C:** Favorites Folder - A convenient place for users to drag and drop in all of their favorite scripts. Once a script is set up and added to favorites it will show up in the python ribbon under favorites.

**D:** Script Inventory - This is where we keep the various scripts for this project. We can right-click and select "New Script" to open a new blank script

**E:** Editor Tools - These tools allow users to import and export scripts, along with the ability to show or hide certain sections of the editor. We'll touch on this in more detail below.

**F:** Script Description - Here is where users will find a brief description of their selected script. Note this will only appear if using one of the built-in Template scripts. This is where users will find an overview of the script, what it does, the necessary inputs, and lastly a description of the output of the script.

**G:** Script Variables window - In this window users can easily define the necessary inputs for executing the script. Each variable contains a brief description of the input, a value column for either dragging and dropping or manually inputting a variable, a type column for defining the variable, and the name column which names the variable being defined.

**H:** Main Script Editor Panel - This is where users can get a full overview of the script, all while maintaining the classic functionality of the editor with the ability to drag and drop inputs as well as add custom script modifications.

**I:** Output Console - This is where we can output results from our script using the print() function. Additionally, if we have any Syntax Errors (improper formatting, spelling, etc.) in our Script when we try and run it, an error message will appear in the console with information on where Python got hung up.

**J:** Run Button - whenever we're ready to run our calculation we'll use this button to execute the script commands.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1787625550/image2020-9-9_14-38-26.png?version=1&modificationDate=1599683908660&cacheVersion=1&api=v2&width=700)

---

# **Editor Functionality**

The following sections will look into the functionality surrounding the python editor. For more information on running the [pre-defined templates](/6.3.1+-+Python+Scripts#PreDefined-Templates), [performing calculations on Starsteer objects](/6.3.1+-+Python+Scripts#Performing-Calculations), or [basic operations](/6.3.1+-+Python+Scripts#Basic-Operations) please refer to section [6.3.1 - Python Scripts](/6.3.1+-+Python+Scripts).

## **Editor Tools**

With all the amazing features and capability that python has to offer, sometimes we just need a few tools to help make our lives a little bit easier. In this section, we'll go into detail and explain the tools in the editor that can help to make everyone's workflows that much better.  
  
**1**. Import Script: Allows users to easily import a script into the python editor. Additionally, users can drag'n'drop .ssscript files from a local folder or an email client like Outlook.

**2**. Export Script: Allows users to easily export and share scripts from the python editor. 

Both the Import and Export tools recognize scripts in the format of \*.ssscript

**3**. Show / Hide Script description: This option will show/hide the description section of the script seen at the top of the editor. If the description is enabled, the option will be highlighted in blue.

**4**, Show / Hide Variables: Allows users to show/hide the variables section. If the variables window is enabled, the option will be highlighted in blue.

**5**. Show / Hide Code: Allows users to turn off the code of the selected script. Advanced users, those curious about the details of the script or those familiar with earlier versions will recognize this window. If this option is enabled the box will be highlighted in blue.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1787625550/image2020-9-9_16-52-53.png?version=1&modificationDate=1599691975067&cacheVersion=1&api=v2&width=275)

---

## **Variables Window**

The Variables window allows users to easily input, change, edit, and modify variables for running a script. The following will walk users through this window and its functionality.   
  
When this option is enabled, users will notice that the window is divided into four distinct columns: Description, Value, Type and Name.

### **Description**

The Description column of the Variables window outlines a brief description of the required variable input.   
  
Users can expand the column by hovering their mouse over the column divider until the opposing arrows appear, and then click and drag to the desired column width.   
  
The description column is also fully editable. Simply double click on any of the descriptions to customize the text in the description. This allows for easy reference and customization.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1787625550/image2020-9-10_12-47-54.png?version=1&modificationDate=1599763677065&cacheVersion=1&api=v2)

### **Value**

The Value column of the variables window allows users to enter a value for the described variable. Here users have the option of either:  
1. Dragging and dropping in objects from the object tree

2. Double-clicking a value cell and manually typing in a value for the variable.   
  
With the values column in the Variables window, users no longer have to worry about correct formatting or syntax within python. Simply follow any of the above methods for inputting variables and click run to execute the script.   
  
As with the Description column, users can expand the column by hovering their mouse over the column divider until the opposing arrows appear, and then click and drag to the desired column width.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2020-9-10_12-57-25.png?version=1&modificationDate=1600288378750&cacheVersion=1&api=v2)

### **Type**

The Type column of the variables window allows users to define the variable type within the python editor. The python language uses a number of different types of variables to help it execute scripts and commands.   
  
The Type column helps users to recognize the type of variable that the script is looking for. Users can select from list, string, integer, float, bool, directory path, file path, and dictionary types.   
  
For example in the second row in the image to the right, the 92\_pilot is defined as a string variable, so users would simply have to enter the variable name.   
More information on python, and its variables and their definition can always be found through a simple google search.  
  
When using a script from the templates, these will already be pre-assigned, and thus no need for the user to change any of the variable types when running a script.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1787625550/image2020-9-10_13-0-10.png?version=1&modificationDate=1599764412104&cacheVersion=1&api=v2&width=995)

### **Name**

The Name column in the variables window gives a name to each of the listed variable inputs. The name column assigns a name to each variable that is easy to understand and makes defining and inputting variables a breeze!   
  
For example, in row 2 in the image to the right, the name column tells us the name of the variable the script is asking for. In this case its the name of a Typewell that we want to use. From here we can simply drag and drop in the name of the typewell from the object tree and continue defining variables for our script.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/1787625550/image2020-9-10_13-1-15.png?version=1&modificationDate=1599764477451&cacheVersion=1&api=v2)

### **New Variable**

The New variable button allows users to easily add a new variable to the script of their choice. Here users can enter in a custom description, value, type, and name for their newly added variable.   
  
However please note, that **some python coding experience is necessary** to properly implement each new variable that is added. Adding a new variable to a script **will not** automatically update the script to incorporate the newly added variable.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2020-12-9_15-39-10.png?version=1&modificationDate=1607553551766&cacheVersion=1&api=v2)

## **Improvement in StarSteer 2024.1**

In StarSteer version 2024.1, Python-created objects are now highlighted in the object tree.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/Py1.png?version=1&modificationDate=1714666674476&cacheVersion=1&api=v2)

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/Py2.png?version=1&modificationDate=1714666681238&cacheVersion=1&api=v2&width=345&height=194)

## **Improvements in StarSteer 2024.3**

**Python 3.12.** The interpreter has been updated. Please update your libraries to avoid issues via [this link](https://software.rogii.com/Python/StarSteerPythonLibraries312.exe).

****AI StarSteer Scripter**.** Simplify scripting with the new AI assistant (requires a ChatGPT account).

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2024-12-18_11-46-9.png?version=1&modificationDate=1734547571807&cacheVersion=1&api=v2&width=385&height=400)

**Python Syntax Docs**. Redesigned full, searchable Python syntax documentation.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2024-12-18_11-48-52.png?version=1&modificationDate=1734547734847&cacheVersion=1&api=v2)

**Coordinate Systems.** New method to get the coordinate system for a Solo project.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2024-12-18_11-50-12.png?version=1&modificationDate=1734547814314&cacheVersion=1&api=v2&width=576&height=400)

**Isochore Mapping.**Improved script now supports grids of varying sizes and steps.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/988938243/image2024-12-18_11-51-43.png?version=1&modificationDate=1734547905807&cacheVersion=1&api=v2&width=716&height=399)